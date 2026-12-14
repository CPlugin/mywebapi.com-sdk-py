"""Tests for unwrap.py — generated Response → data / ApiError + meta bridge.

FakeResp stands in for the generated `_generated.types.Response` dataclass.
Only `.status_code` and `.content` are exercised here (the two attributes that
`unwrap` actually reads).
"""
from __future__ import annotations

import json

import pytest

from cplugin_webapi_sdk.errors import ApiError
from cplugin_webapi_sdk.unwrap import unwrap, unwrap_async, unwrap_with_meta, unwrap_with_meta_async


# ---------------------------------------------------------------------------
# Minimal stand-in for cplugin_webapi_sdk._generated.types.Response
# ---------------------------------------------------------------------------

class FakeResp:
    """Minimal stand-in that mirrors the two attributes unwrap() reads."""

    def __init__(self, payload: dict, status: int = 200) -> None:
        self.status_code = status
        self.content = json.dumps(payload).encode()


# ---------------------------------------------------------------------------
# unwrap — sync, success path
# ---------------------------------------------------------------------------

def test_unwrap_returns_data_string():
    r = FakeResp({"data": "ok", "error": None, "meta": {"activityId": "a"}})
    assert unwrap(r) == "ok"


def test_unwrap_returns_data_list():
    r = FakeResp({"data": [1, 2, 3], "error": None, "meta": None})
    assert unwrap(r) == [1, 2, 3]


def test_unwrap_returns_data_dict():
    r = FakeResp({"data": {"key": "val"}, "error": None, "meta": None})
    assert unwrap(r) == {"key": "val"}


def test_unwrap_returns_data_numeric():
    r = FakeResp({"data": 42, "error": None, "meta": None})
    assert unwrap(r) == 42


def test_unwrap_null_data_no_error_returns_none():
    # * Success envelope with null data is valid (e.g. 204-style v2 responses).
    r = FakeResp({"data": None, "error": None, "meta": None})
    assert unwrap(r) is None


# ---------------------------------------------------------------------------
# unwrap — sync, error path
# ---------------------------------------------------------------------------

def test_unwrap_raises_apierror_on_error():
    r = FakeResp(
        {
            "data": None,
            "error": {"code": "NotFound", "managerCode": None, "message": "resource not found"},
            "meta": {"activityId": "trace-xyz"},
        }
    )
    with pytest.raises(ApiError) as exc_info:
        unwrap(r)
    err = exc_info.value
    assert err.code == "NotFound"
    assert err.description == "resource not found"
    assert err.activity_id == "trace-xyz"
    assert err.status == 200


def test_unwrap_raises_apierror_with_manager_code():
    r = FakeResp(
        {
            "data": None,
            "error": {"code": "Internal", "managerCode": "3", "message": "mt4 error"},
            "meta": None,
        },
        status=200,
    )
    with pytest.raises(ApiError) as exc_info:
        unwrap(r)
    err = exc_info.value
    assert err.manager_code == "3"
    assert err.activity_id is None  # meta was None


def test_unwrap_raises_apierror_carries_status_code():
    r = FakeResp(
        {"data": None, "error": {"code": "Unauthorized", "managerCode": None, "message": "jwt expired"}, "meta": None},
        status=401,
    )
    with pytest.raises(ApiError) as exc_info:
        unwrap(r)
    assert exc_info.value.status == 401


# ---------------------------------------------------------------------------
# unwrap_with_meta — success path
# ---------------------------------------------------------------------------

def test_unwrap_with_meta_returns_data_and_meta():
    r = FakeResp(
        {
            "data": [1, 2],
            "error": None,
            "meta": {
                "activityId": "act-1",
                "paging": {"nextCursor": "cursor-abc", "hasMore": True},
            },
        }
    )
    data, meta = unwrap_with_meta(r)
    assert data == [1, 2]
    assert meta is not None
    assert meta.activity_id == "act-1"
    assert meta.paging is not None
    assert meta.paging.next_cursor == "cursor-abc"
    assert meta.paging.has_more is True


def test_unwrap_with_meta_returns_none_meta_when_absent():
    r = FakeResp({"data": "x", "error": None, "meta": None})
    data, meta = unwrap_with_meta(r)
    assert data == "x"
    assert meta is None


def test_unwrap_with_meta_raises_apierror_on_error():
    r = FakeResp(
        {
            "data": None,
            "error": {"code": "Forbidden", "managerCode": None, "message": "access denied"},
            "meta": {"activityId": "t-9"},
        }
    )
    with pytest.raises(ApiError) as exc_info:
        unwrap_with_meta(r)
    assert exc_info.value.code == "Forbidden"


# ---------------------------------------------------------------------------
# unwrap_async — async success + error paths
# ---------------------------------------------------------------------------

@pytest.mark.asyncio
async def test_unwrap_async_awaits_and_returns_data():
    async def coro():
        return FakeResp({"data": 99, "error": None, "meta": None})

    assert await unwrap_async(coro()) == 99


@pytest.mark.asyncio
async def test_unwrap_async_raises_apierror():
    async def coro():
        return FakeResp(
            {"data": None, "error": {"code": "NotFound", "managerCode": None, "message": "nope"}, "meta": None}
        )

    with pytest.raises(ApiError) as exc_info:
        await unwrap_async(coro())
    assert exc_info.value.code == "NotFound"


# ---------------------------------------------------------------------------
# unwrap_with_meta_async
# ---------------------------------------------------------------------------

@pytest.mark.asyncio
async def test_unwrap_with_meta_async_returns_data_and_meta():
    async def coro():
        return FakeResp(
            {
                "data": "page-result",
                "error": None,
                "meta": {"activityId": "async-trace", "paging": {"nextCursor": "tok", "hasMore": False}},
            }
        )

    data, meta = await unwrap_with_meta_async(coro())
    assert data == "page-result"
    assert meta.paging.next_cursor == "tok"
    assert meta.paging.has_more is False


@pytest.mark.asyncio
async def test_unwrap_with_meta_async_raises_apierror():
    async def coro():
        return FakeResp(
            {"data": None, "error": {"code": "Internal", "managerCode": "7", "message": "crash"}, "meta": None}
        )

    with pytest.raises(ApiError):
        await unwrap_with_meta_async(coro())


# ---------------------------------------------------------------------------
# Malformed body on a 2xx answer → InvalidResponse; a non-2xx status names the error
# ---------------------------------------------------------------------------

class RawResp:
    """Stand-in that accepts arbitrary raw bytes (not a JSON-serialisable dict)."""

    def __init__(self, content: bytes, status: int = 200) -> None:
        self.status_code = status
        self.content = content


def test_empty_body_non_2xx_raises_status_error():
    # * The status decides the code; an empty body does not make it a success.
    r = RawResp(b"", status=502)
    with pytest.raises(ApiError) as exc_info:
        unwrap(r)
    err = exc_info.value
    assert err.code == "Internal"
    assert err.status == 502
    assert "empty response body" in (err.description or "")


def test_html_body_non_2xx_raises_status_error():
    # * A proxy HTML error page: the status is the reliable signal.
    r = RawResp(b"<html><body>503 Service Unavailable</body></html>", status=503)
    with pytest.raises(ApiError) as exc_info:
        unwrap(r)
    err = exc_info.value
    assert err.code == "Internal"
    assert err.status == 503
    assert "503 Service Unavailable" in (err.description or "")


def test_structurally_wrong_json_raises_invalid_response():
    # Valid JSON but not an ApiEnvelope — pydantic ValidationError → ApiError.
    r = RawResp(b'["not", "an", "envelope"]', status=200)
    with pytest.raises(ApiError) as exc_info:
        unwrap(r)
    assert exc_info.value.code == "InvalidResponse"


@pytest.mark.asyncio
async def test_empty_body_async_raises_status_error():
    # Async path delegates to sync _parse — one async case confirms the bridge works.
    async def coro():
        return RawResp(b"", status=503)

    with pytest.raises(ApiError) as exc_info:
        await unwrap_async(coro())
    err = exc_info.value
    assert err.code == "Internal"
    assert err.status == 503


# ---------------------------------------------------------------------------
# Transport statuses — HTTP 400/401/403/404/5xx never decode to ``None``
# ---------------------------------------------------------------------------

def test_validation_problem_details_becomes_apierror():
    """HTTP 400 ValidationProblemDetails is not a v2 envelope: it must not unwrap to None."""
    r = RawResp(
        json.dumps(
            {
                "type": "https://tools.ietf.org/html/rfc9110#section-15.5.1",
                "title": "One or more validation errors occurred.",
                "status": 400,
                "errors": {"account": ["The account field is required."]},
                "traceId": "00-abc",
            }
        ).encode(),
        status=400,
    )
    with pytest.raises(ApiError) as exc_info:
        unwrap(r)
    err = exc_info.value
    assert err.code == "Validation"
    assert err.status == 400
    assert "One or more validation errors occurred." in (err.description or "")
    assert "account: The account field is required." in (err.description or "")


def test_problem_details_without_errors_keeps_the_title():
    r = RawResp(b'{"title": "Bad request.", "status": 400}', status=400)
    with pytest.raises(ApiError) as exc_info:
        unwrap(r)
    assert exc_info.value.code == "Validation"
    assert exc_info.value.description == "HTTP 400: Bad request."


def test_plain_text_400_is_validation():
    r = RawResp(b"invalid", status=400)
    with pytest.raises(ApiError) as exc_info:
        unwrap(r)
    assert exc_info.value.code == "Validation"
    assert exc_info.value.description == "HTTP 400: 'invalid'"


def test_unauthorized_problem_details_becomes_forbidden():
    r = RawResp(b'{"title": "Unauthorized", "status": 401}', status=401)
    with pytest.raises(ApiError) as exc_info:
        unwrap(r)
    assert exc_info.value.code == "Forbidden"
    assert exc_info.value.status == 401


def test_missing_resource_404_becomes_not_found():
    r = RawResp(b"", status=404)
    with pytest.raises(ApiError) as exc_info:
        unwrap(r)
    assert exc_info.value.code == "NotFound"


def test_server_error_500_plain_text_becomes_internal():
    r = RawResp(b"Internal Server Error", status=500)
    with pytest.raises(ApiError) as exc_info:
        unwrap(r)
    assert exc_info.value.code == "Internal"
    assert exc_info.value.status == 500


def test_non_2xx_envelope_without_error_is_still_a_transport_error():
    # * A proxy or gateway can wrap a v2-shaped body in its own error status.
    r = RawResp(
        json.dumps({"data": None, "error": None, "meta": {"activityId": "trace-9"}}).encode(),
        status=502,
    )
    with pytest.raises(ApiError) as exc_info:
        unwrap(r)
    err = exc_info.value
    assert err.code == "Internal"
    assert err.status == 502
    assert err.activity_id == "trace-9"


def test_non_2xx_envelope_error_keeps_the_server_code():
    r = RawResp(
        json.dumps(
            {"data": None, "error": {"code": "Busy", "managerCode": None, "message": "busy"}, "meta": None}
        ).encode(),
        status=429,
    )
    with pytest.raises(ApiError) as exc_info:
        unwrap(r)
    assert exc_info.value.code == "Busy"
    assert exc_info.value.status == 429


def test_created_2xx_with_envelope_returns_data():
    r = FakeResp({"data": {"id": 1}, "error": None, "meta": None}, status=201)
    assert unwrap(r) == {"id": 1}
