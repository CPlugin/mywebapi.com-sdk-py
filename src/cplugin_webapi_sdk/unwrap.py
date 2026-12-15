"""Bridge generated endpoint ``Response`` objects to unwrapped ``data``.

Generated ``*_detailed`` / ``asyncio_detailed`` functions return a
``cplugin_webapi_sdk._generated.types.Response`` whose ``.content`` attribute
holds the raw v2 envelope JSON bytes. We re-parse those bytes with our pydantic
``ApiEnvelope`` to get a uniform ``{data, error, meta}`` seam:

- If ``envelope.error`` is non-null → raise ``ApiError``.
- If the HTTP status is not 2xx → raise ``ApiError`` even when the body is not an
  envelope (HTTP 400 ``ValidationProblemDetails``, 401/403 from the gateway, 5xx and
  proxy pages). The code comes from the status — ``Validation`` for 400/422,
  ``Forbidden`` for 401/403, ``NotFound`` for 404, otherwise ``Internal`` — and the
  description keeps the server's ``title``/``errors`` when it sent them.
- Otherwise → return ``envelope.data`` (and ``envelope.meta`` for paged callers).

We deliberately re-parse the raw JSON instead of reading ``Response.parsed``
because the generated ``*ApiResponse`` model already strips the envelope one
level, making ``meta`` (and therefore ``paging``) inaccessible. Re-parsing is
cheap (single JSON round-trip) and gives the ergonomic client a reliable, typed
``(data, meta)`` pair for every response.

Public surface
--------------
``unwrap(response)``
    Sync — returns ``data`` or raises ``ApiError``.
``unwrap_with_meta(response)``
    Sync — returns ``(data, meta | None)``.
``unwrap_async(awaitable)``
    Async — awaits then delegates to ``unwrap``.
``unwrap_with_meta_async(awaitable)``
    Async — awaits then delegates to ``unwrap_with_meta``.
"""
from __future__ import annotations

import json
from collections.abc import Awaitable
from dataclasses import dataclass
from typing import Any

from pydantic import ValidationError

from .envelope import ApiEnvelope, ApiErrorBody, ApiMeta
from .errors import ApiError
from .timeouts import ErrorCode

# * Keys that make a JSON object a v2 envelope. A dict without any of them is not
# * one: HTTP 400 ValidationProblemDetails and other framework answers are rejected
# * instead of decoding to ``data: None``.
_ENVELOPE_KEYS = ("data", "error", "meta")


def _is_success(status: int) -> bool:
    return 200 <= status < 300


def _code_for_status(status: int) -> str:
    """Transport-level code for a non-2xx answer that carries no v2 envelope."""
    if status in (400, 422):
        return ErrorCode.VALIDATION
    if status in (401, 403):
        return ErrorCode.FORBIDDEN
    if status == 404:
        return ErrorCode.NOT_FOUND
    return ErrorCode.INTERNAL


def _problem_message(status: int, payload: Any, text: str) -> str:
    """Human-readable message for a non-2xx answer, preferring ProblemDetails fields."""
    if isinstance(payload, dict):
        title = payload.get("title") or payload.get("detail")
        errors = payload.get("errors")
        if isinstance(errors, dict) and errors:
            details = "; ".join(
                f"{field}: {', '.join(str(item) for item in value)}"
                if isinstance(value, list) else f"{field}: {value}"
                for field, value in errors.items()
            )
            return f"HTTP {status}: {title or 'validation failed'} — {details}"
        if title:
            return f"HTTP {status}: {title}"
    preview = text[:200].replace("\n", " ").strip()
    return f"HTTP {status}: {preview!r}" if preview else f"HTTP {status}: empty response body"


# ---------------------------------------------------------------------------
# Internal helper
# ---------------------------------------------------------------------------

@dataclass
class Unwrapped:
    """Internal seam for the paged accessor (Task 6).

    Holds the two values we surface: the typed payload and the optional meta
    block that carries the pagination cursor.
    """

    data: Any
    meta: ApiMeta | None


def _parse(response: Any) -> tuple[Any, ApiMeta | None]:
    """Parse ``response.content`` into ``(data, meta)`` or raise ``ApiError``.

    ``response`` is duck-typed: any object with ``.status_code`` (int or
    ``http.HTTPStatus``) and ``.content`` (bytes) attributes is accepted.
    This matches the generated ``cplugin_webapi_sdk._generated.types.Response``
    without importing it here and creating a coupling to the generated layer.
    An optional ``.headers`` mapping is handed to ``ApiError`` so it can report
    ``X-Request-Outcome`` / ``X-Request-Timeout-Applied``.
    """
    raw: bytes = response.content
    headers = getattr(response, "headers", None)
    status = int(response.status_code)
    # * Decode bytes → str so json.loads always receives a str/bytes it can handle.
    text = raw.decode("utf-8") if isinstance(raw, (bytes, bytearray)) else raw

    payload: Any = None
    try:
        payload = json.loads(text)
    except json.JSONDecodeError:
        payload = None

    env: ApiEnvelope[Any] | None = None
    if isinstance(payload, dict) and any(key in payload for key in _ENVELOPE_KEYS):
        try:
            # * model_validate parses camelCase JSON via field aliases defined in ApiEnvelope.
            env = ApiEnvelope[Any].model_validate(payload)
        except ValidationError:
            env = None

    if env is not None and env.error is not None:
        # ! Raise before touching env.data — error payload may carry a non-null
        # ! data field on some future server versions; ignore it on error.
        # ! The server's own code wins over a status-derived one: it is more specific.
        raise ApiError(env.error, env.meta, status, headers)

    if not _is_success(status):
        # ! A non-2xx answer is never a v2 envelope to unwrap: HTTP 400 model-binding
        # ! problems, 401/403 from the gateway, 5xx and proxy pages all arrive here.
        # ! Returning ``data`` (usually None) would hide the failure from the caller.
        body = ApiErrorBody(
            code=_code_for_status(status),
            message=_problem_message(status, payload, text),
            manager_code=None,
        )
        raise ApiError(body, env.meta if env is not None else None, status, headers)

    if env is not None:
        return env.data, env.meta

    # ! A 2xx body that is not an envelope: a proxy or a misrouted host answered
    # ! instead of the API. Re-raise as the SDK's own error type so callers need
    # ! only catch ApiError.
    preview = text[:200].replace("\n", " ")
    body = ApiErrorBody(
        code=ErrorCode.INVALID_RESPONSE,
        message=f"HTTP {status}: unparseable response body — {preview!r}",
        manager_code=None,
    )
    raise ApiError(body, None, status, headers)


# ---------------------------------------------------------------------------
# Public sync API
# ---------------------------------------------------------------------------

def unwrap(response: Any) -> Any:
    """Return the ``data`` field of the v2 envelope, or raise ``ApiError``.

    Typical usage::

        response = get_api_v2_mt4_server_time.sync_detailed(tp, client=client)
        server_time: datetime = unwrap(response)
    """
    data, _ = _parse(response)
    return data


def unwrap_with_meta(response: Any) -> tuple[Any, ApiMeta | None]:
    """Return ``(data, meta)`` from the v2 envelope, or raise ``ApiError``.

    The ``meta`` value carries ``paging`` (cursor + ``has_more`` flag) for list
    endpoints. Non-list endpoints return ``meta.paging = None``.

    Typical usage::

        response = list_trades.sync_detailed(tp, client=client)
        trades, meta = unwrap_with_meta(response)
        cursor = meta.paging.next_cursor if meta and meta.paging else None
    """
    return _parse(response)


# ---------------------------------------------------------------------------
# Public async API
# ---------------------------------------------------------------------------

async def unwrap_async(awaitable_response: Awaitable[Any]) -> Any:
    """Await the async endpoint call, then return ``data`` or raise ``ApiError``.

    Typical usage::

        server_time = await unwrap_async(
            get_api_v2_mt4_server_time.asyncio_detailed(tp, client=client)
        )
    """
    response = await awaitable_response
    return unwrap(response)


async def unwrap_with_meta_async(awaitable_response: Awaitable[Any]) -> tuple[Any, ApiMeta | None]:
    """Await the async endpoint call, then return ``(data, meta)`` or raise ``ApiError``.

    Typical usage::

        trades, meta = await unwrap_with_meta_async(
            list_trades.asyncio_detailed(tp, client=client)
        )
    """
    response = await awaitable_response
    return unwrap_with_meta(response)
