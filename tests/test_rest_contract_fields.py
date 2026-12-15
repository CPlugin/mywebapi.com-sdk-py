"""REST contract of the v2 fields added with the 15.12.2026 specification.

Covers the Base64 reserved blocks and the restore input of the MT4 user record,
the MT5 ApiData and external-account links, and the safety of a reused
idempotency key (HTTP 422 is a validation error, not something to retry).
No network and no live server.
"""

from __future__ import annotations

import base64
import uuid

import httpx
import pytest
import respx

from cplugin_webapi_sdk import ApiError, CPluginWebApiClient, is_safe_to_retry
from cplugin_webapi_sdk._generated.api.mt4_v_2_backup_destructive import (
    post_api_v_2_mt4_trade_platform_backup_restore_users as restore_users,
)
from cplugin_webapi_sdk._generated.models import (
    Mt4BodyState,
    MT4NewsTopic,
    MT4User,
    MT4UserRestoreInput,
    MT5ApiDataEntry,
    MT5ExternalAccount,
    MT5User,
)
from tests.conftest import API, AUTH, envelope_err

TP = "57e1d286-0000-0000-0000-000000000001"
RESERVED2 = base64.b64encode(bytes(range(16))).decode("ascii")
UNUSED = base64.b64encode(b"\x00" * 40).decode("ascii")


def _client() -> CPluginWebApiClient:
    return CPluginWebApiClient(
        env="custom", api_base_url=API, authority=AUTH, token="t"
    )


def test_mt4_user_reserved2_and_api_data_stay_base64_strings() -> None:
    user = MT4User.from_dict(
        {
            "login": 1001,
            "reserved2": RESERVED2,
            "unused": UNUSED,
            "apiData": base64.b64encode(b"\x00" * 16).decode("ascii"),
        }
    )

    assert user.reserved2 == RESERVED2
    assert base64.b64decode(user.reserved2) == bytes(range(16))
    assert user.unused == UNUSED
    assert user.api_data == base64.b64encode(b"\x00" * 16).decode("ascii")

    wire = user.to_dict()
    assert wire["reserved2"] == RESERVED2
    assert wire["unused"] == UNUSED
    assert wire["apiData"] == base64.b64encode(b"\x00" * 16).decode("ascii")


def test_mt4_user_restore_input_publishes_reserved_blocks_verbatim() -> None:
    restore = MT4UserRestoreInput(
        login=1001,
        reserved2=RESERVED2,
        unused=UNUSED,
        api_data=base64.b64encode(b"\x00" * 16).decode("ascii"),
        enable_reserved=[0],
    )

    kwargs = restore_users._get_kwargs(uuid.UUID(TP), body=[restore], confirm=True)
    sent = kwargs["json"][0]
    assert sent["reserved2"] == RESERVED2
    assert sent["unused"] == UNUSED
    assert sent["enableReserved"] == [0]
    assert base64.b64decode(sent["reserved2"]) == bytes(range(16))

    parsed = MT4UserRestoreInput.from_dict(sent)
    assert parsed.reserved2 == RESERVED2
    assert parsed.unused == UNUSED


def test_mt4_news_topic_body_fields_and_all_body_states() -> None:
    assert {state.value for state in Mt4BodyState} == {
        "Available",
        "Malformed",
        "NotIncluded",
        "NotReported",
    }

    for state in Mt4BodyState:
        topic = MT4NewsTopic.from_dict(
            {
                "key": 1,
                "body": "synthetic body",
                "bodyState": state.value,
                "reportedBodyByteLength": 14,
            }
        )
        assert topic.body == "synthetic body"
        assert topic.body_state is state
        assert topic.reported_body_byte_length == 14
        wire = topic.to_dict()
        assert wire["bodyState"] == state.value
        assert wire["reportedBodyByteLength"] == 14

    empty = MT4NewsTopic.from_dict(
        {
            "key": 2,
            "body": None,
            "bodyState": Mt4BodyState.NOTINCLUDED.value,
            "reportedBodyByteLength": None,
        }
    )
    assert empty.body is None
    assert empty.body_state is Mt4BodyState.NOTINCLUDED
    assert empty.reported_body_byte_length is None
    wire = empty.to_dict()
    assert wire["body"] is None
    assert wire["reportedBodyByteLength"] is None
    assert wire["bodyState"] == "NotIncluded"


def test_mt5_api_data_entry_round_trip() -> None:
    wire = {"appId": 7, "id": 3, "bits": "0123456789abcdef"}
    entry = MT5ApiDataEntry.from_dict(wire)

    assert (entry.app_id, entry.id, entry.bits) == (7, 3, "0123456789abcdef")
    assert entry.to_dict() == wire


def test_mt5_user_publishes_api_data_external_accounts_and_visitor_id() -> None:
    wire = {
        "login": 1001,
        "apiData": [{"appId": 7, "id": 3, "bits": "0123456789abcdef"}],
        "externalAccounts": [
            {"gatewayId": "18446744073709551615", "account": "EXT-EXACT-7"}
        ],
        "visitorID": "18446744073709551615",
    }

    user = MT5User.from_dict(wire)

    assert user.visitor_id == "18446744073709551615"
    assert user.api_data is not None
    assert user.api_data[0].bits == "0123456789abcdef"
    assert user.external_accounts is not None
    link = user.external_accounts[0]
    assert isinstance(link, MT5ExternalAccount)
    assert link.gateway_id == "18446744073709551615"
    assert link.account == "EXT-EXACT-7"

    sent = user.to_dict()
    assert sent["visitorID"] == "18446744073709551615"
    assert sent["apiData"] == [{"appId": 7, "id": 3, "bits": "0123456789abcdef"}]
    assert sent["externalAccounts"] == [
        {"gatewayId": "18446744073709551615", "account": "EXT-EXACT-7"}
    ]


def test_mt5_user_external_accounts_null_when_empty() -> None:
    user = MT5User.from_dict({"login": 1001, "externalAccounts": None, "apiData": None})
    assert user.external_accounts is None
    assert user.api_data is None
    sent = user.to_dict()
    assert sent["externalAccounts"] is None
    assert sent["apiData"] is None


@pytest.mark.parametrize(
    "message",
    [
        "idempotency key reused with another request",
        "idempotency key belongs to another caller",
        "legacy idempotency key owner is unknown",
    ],
)
@respx.mock
def test_idempotency_422_is_not_retried(message: str) -> None:
    """A 422 may follow an operation that already ran: never repeat it blindly."""
    url = f"{API}/api/v2/MT4/{TP}/UserRecord/1001"
    route = respx.patch(url).mock(
        return_value=httpx.Response(422, json=envelope_err("Validation", message))
    )

    with _client() as c, pytest.raises(ApiError) as exc_info:
        c.mt4.patch_user_record(
            TP, 1001, {"leverage": 200}, idempotency_key="reused-key-42"
        )

    err = exc_info.value
    assert (err.code, err.status) == ("Validation", 422)
    assert err.outcome is None and not err.outcome_unknown
    assert message in (err.description or "")
    assert not is_safe_to_retry(err)
    assert len(route.calls) == 1, "the SDK must not repeat a write on its own"
    assert route.calls.last.request.headers["Idempotency-Key"] == "reused-key-42"
