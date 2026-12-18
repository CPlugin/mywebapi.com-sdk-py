"""X-MT4-Text-Encoding: a client-wide default and a per-call override, sent on MT4 v2 calls only."""
from __future__ import annotations

import httpx
import pytest
import respx

from cplugin_webapi_sdk import CPluginWebApiAsyncClient, CPluginWebApiClient
from cplugin_webapi_sdk._generated.api.mt4_v_2_common import (
    get_api_v_2_mt4_trade_platform_server_time as server_time_op,
)
from tests.conftest import API, AUTH, envelope_ok

TP = "57e1d286-0000-0000-0000-000000000001"
MT4_TIME = f"{API}/api/v2/MT4/{TP}/ServerTime"
MT5_TIME = f"{API}/api/v2/MT5/{TP}/TimeServer"
MT4_PATCH = f"{API}/api/v2/MT4/{TP}/UserRecord/1001"
HEADER = "X-MT4-Text-Encoding"


def _client(**kw) -> CPluginWebApiClient:
    return CPluginWebApiClient(env="custom", api_base_url=API, authority=AUTH, token="t", **kw)


def _async_client(**kw) -> CPluginWebApiAsyncClient:
    return CPluginWebApiAsyncClient(env="custom", api_base_url=API, authority=AUTH, token="t", **kw)


@respx.mock
def test_default_is_sent_on_an_mt4_v2_call():
    route = respx.get(MT4_TIME).mock(return_value=httpx.Response(200, json=envelope_ok("t")))
    with _client(mt4_text_encoding="windows-1251") as c:
        c.mt4.get_server_time(TP)
    assert route.calls.last.request.headers[HEADER] == "windows-1251"


@respx.mock
def test_default_is_sent_on_an_mt4_write():
    route = respx.patch(MT4_PATCH).mock(return_value=httpx.Response(200, json=envelope_ok({})))
    with _client(mt4_text_encoding="utf-8") as c:
        c.mt4.patch_user_record(TP, 1001, {"comment": "vip"})
    assert route.calls.last.request.headers[HEADER] == "utf-8"


@respx.mock
def test_default_is_not_sent_on_an_mt5_call():
    route = respx.get(MT5_TIME).mock(return_value=httpx.Response(200, json=envelope_ok("t")))
    with _client(mt4_text_encoding="windows-1251") as c:
        c.mt5.get_server_time(TP)
    assert HEADER not in route.calls.last.request.headers


@respx.mock
def test_per_call_value_overrides_the_default():
    route = respx.get(MT4_TIME).mock(return_value=httpx.Response(200, json=envelope_ok("t")))
    with _client(mt4_text_encoding="windows-1251") as c:
        c.mt4.get_server_time(TP, mt4_text_encoding="utf-8")
    assert route.calls.last.request.headers[HEADER] == "utf-8"


@respx.mock
def test_per_call_value_works_without_a_default():
    route = respx.get(MT4_TIME).mock(return_value=httpx.Response(200, json=envelope_ok("t")))
    with _client() as c:
        c.mt4.get_server_time(TP, mt4_text_encoding="windows-1251")
    assert route.calls.last.request.headers[HEADER] == "windows-1251"


@respx.mock
def test_absent_when_unset():
    route = respx.get(MT4_TIME).mock(return_value=httpx.Response(200, json=envelope_ok("t")))
    with _client() as c:
        c.mt4.get_server_time(TP)
    assert HEADER not in route.calls.last.request.headers


@respx.mock
def test_name_is_not_validated_by_the_client():
    """The server answers Validation for an empty or unsupported name; the SDK sends it as given."""
    route = respx.get(MT4_TIME).mock(return_value=httpx.Response(200, json=envelope_ok("t")))
    with _client() as c:
        c.mt4.get_server_time(TP, mt4_text_encoding="not-a-codec")
    assert route.calls.last.request.headers[HEADER] == "not-a-codec"
    with _client() as c:
        c.mt4.get_server_time(TP, mt4_text_encoding="")
    assert route.calls.last.request.headers[HEADER] == ""


@respx.mock
def test_raw_accepts_both_names_and_the_default_applies():
    route = respx.get(MT4_TIME).mock(return_value=httpx.Response(200, json=envelope_ok("t")))
    with _client(mt4_text_encoding="windows-1251") as c:
        c.mt4.raw(server_time_op, trade_platform=TP, x_mt4_text_encoding="utf-8")
        assert route.calls.last.request.headers[HEADER] == "utf-8"
        c.mt4.raw(server_time_op, trade_platform=TP, mt4_text_encoding="windows-1252")
        assert route.calls.last.request.headers[HEADER] == "windows-1252"
        c.mt4.raw(server_time_op, trade_platform=TP)
        assert route.calls.last.request.headers[HEADER] == "windows-1251"
        with pytest.raises(ValueError, match="disagree"):
            c.mt4.raw(server_time_op, trade_platform=TP, mt4_text_encoding="a", x_mt4_text_encoding="b")


@respx.mock
@pytest.mark.asyncio
async def test_async_default_override_and_mt5():
    mt4 = respx.get(MT4_TIME).mock(return_value=httpx.Response(200, json=envelope_ok("t")))
    mt5 = respx.get(MT5_TIME).mock(return_value=httpx.Response(200, json=envelope_ok("t")))
    async with _async_client(mt4_text_encoding="windows-1251") as c:
        await c.mt4.get_server_time(TP)
        assert mt4.calls.last.request.headers[HEADER] == "windows-1251"
        await c.mt4.get_server_time(TP, mt4_text_encoding="utf-8")
        assert mt4.calls.last.request.headers[HEADER] == "utf-8"
        await c.mt5.get_server_time(TP)
        assert HEADER not in mt5.calls.last.request.headers
