from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.chart_period import ChartPeriod
from ...models.mt4_chart_bar_list_api_response import MT4ChartBarListApiResponse
from ...models.request_mode import RequestMode
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    trade_platform: UUID,
    symbol: str,
    *,
    period: ChartPeriod | Unset = UNSET,
    start: datetime.datetime | Unset = UNSET,
    end: datetime.datetime | Unset = UNSET,
    mode: RequestMode | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_request_timeout, Unset):
        headers["X-Request-Timeout"] = str(x_request_timeout)


    if not isinstance(x_mt4_text_encoding, Unset):
        headers["X-MT4-Text-Encoding"] = x_mt4_text_encoding



    

    params: dict[str, Any] = {}

    json_period: str | Unset = UNSET
    if not isinstance(period, Unset):
        json_period = period.value

    params["period"] = json_period

    json_start: str | Unset = UNSET
    if not isinstance(start, Unset):
        json_start = start.isoformat()
    params["start"] = json_start

    json_end: str | Unset = UNSET
    if not isinstance(end, Unset):
        json_end = end.isoformat()
    params["end"] = json_end

    json_mode: str | Unset = UNSET
    if not isinstance(mode, Unset):
        json_mode = mode.value

    params["mode"] = json_mode


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v2/MT4/{trade_platform}/ChartRequest/{symbol}".format(trade_platform=quote(str(trade_platform), safe=""),symbol=quote(str(symbol), safe=""),),
        "params": params,
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | MT4ChartBarListApiResponse | None:
    if response.status_code == 200:
        response_200 = MT4ChartBarListApiResponse.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 422:
        response_422 = cast(Any, None)
        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | MT4ChartBarListApiResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    trade_platform: UUID,
    symbol: str,
    *,
    client: AuthenticatedClient | Client,
    period: ChartPeriod | Unset = UNSET,
    start: datetime.datetime | Unset = UNSET,
    end: datetime.datetime | Unset = UNSET,
    mode: RequestMode | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Response[Any | MT4ChartBarListApiResponse]:
    """ Get chart bars

     OHLC chart bars for a symbol over a date range.

    Asks the trade server directly. Resolves the symbol's `ConSymbol` first
    (needed by the platform to set scale/digits), then asks for bars of
    the given `period` in the date window. `mode` defaults to
    `RangeInExcludeOutOfRage` — bars whose time falls strictly
    inside the window.

    `end` must be later than `start`, and both must lie between 1901-12-13 and 2038-01-19 (the platform
    stores the time in 32 bits); otherwise the call is refused with `Validation`.

    **Timeout:** 30 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    **Text encoding (MT4 v2):** send `X-MT4-Text-Encoding` to choose how this call's 8-bit native
    strings are interpreted; without it the trade platform connection's configured codec applies. The
    choice is request-scoped and never changes another caller's answer or the connection. One answer
    decodes with one codec only: a value written by a caller under a different encoding may come back
    distorted — wrong but valid characters, or U+FFFD where its bytes are invalid in the chosen codec. A
    partial update encodes only the fields it carries and leaves every other native field byte-for-byte
    untouched.

    Args:
        trade_platform (UUID):
        symbol (str):
        period (ChartPeriod | Unset):
        start (datetime.datetime | Unset):
        end (datetime.datetime | Unset):
        mode (RequestMode | Unset):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT4ChartBarListApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
symbol=symbol,
period=period,
start=start,
end=end,
mode=mode,
x_request_timeout=x_request_timeout,
x_mt4_text_encoding=x_mt4_text_encoding,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    trade_platform: UUID,
    symbol: str,
    *,
    client: AuthenticatedClient | Client,
    period: ChartPeriod | Unset = UNSET,
    start: datetime.datetime | Unset = UNSET,
    end: datetime.datetime | Unset = UNSET,
    mode: RequestMode | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Any | MT4ChartBarListApiResponse | None:
    """ Get chart bars

     OHLC chart bars for a symbol over a date range.

    Asks the trade server directly. Resolves the symbol's `ConSymbol` first
    (needed by the platform to set scale/digits), then asks for bars of
    the given `period` in the date window. `mode` defaults to
    `RangeInExcludeOutOfRage` — bars whose time falls strictly
    inside the window.

    `end` must be later than `start`, and both must lie between 1901-12-13 and 2038-01-19 (the platform
    stores the time in 32 bits); otherwise the call is refused with `Validation`.

    **Timeout:** 30 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    **Text encoding (MT4 v2):** send `X-MT4-Text-Encoding` to choose how this call's 8-bit native
    strings are interpreted; without it the trade platform connection's configured codec applies. The
    choice is request-scoped and never changes another caller's answer or the connection. One answer
    decodes with one codec only: a value written by a caller under a different encoding may come back
    distorted — wrong but valid characters, or U+FFFD where its bytes are invalid in the chosen codec. A
    partial update encodes only the fields it carries and leaves every other native field byte-for-byte
    untouched.

    Args:
        trade_platform (UUID):
        symbol (str):
        period (ChartPeriod | Unset):
        start (datetime.datetime | Unset):
        end (datetime.datetime | Unset):
        mode (RequestMode | Unset):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT4ChartBarListApiResponse
     """


    return sync_detailed(
        trade_platform=trade_platform,
symbol=symbol,
client=client,
period=period,
start=start,
end=end,
mode=mode,
x_request_timeout=x_request_timeout,
x_mt4_text_encoding=x_mt4_text_encoding,

    ).parsed

async def asyncio_detailed(
    trade_platform: UUID,
    symbol: str,
    *,
    client: AuthenticatedClient | Client,
    period: ChartPeriod | Unset = UNSET,
    start: datetime.datetime | Unset = UNSET,
    end: datetime.datetime | Unset = UNSET,
    mode: RequestMode | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Response[Any | MT4ChartBarListApiResponse]:
    """ Get chart bars

     OHLC chart bars for a symbol over a date range.

    Asks the trade server directly. Resolves the symbol's `ConSymbol` first
    (needed by the platform to set scale/digits), then asks for bars of
    the given `period` in the date window. `mode` defaults to
    `RangeInExcludeOutOfRage` — bars whose time falls strictly
    inside the window.

    `end` must be later than `start`, and both must lie between 1901-12-13 and 2038-01-19 (the platform
    stores the time in 32 bits); otherwise the call is refused with `Validation`.

    **Timeout:** 30 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    **Text encoding (MT4 v2):** send `X-MT4-Text-Encoding` to choose how this call's 8-bit native
    strings are interpreted; without it the trade platform connection's configured codec applies. The
    choice is request-scoped and never changes another caller's answer or the connection. One answer
    decodes with one codec only: a value written by a caller under a different encoding may come back
    distorted — wrong but valid characters, or U+FFFD where its bytes are invalid in the chosen codec. A
    partial update encodes only the fields it carries and leaves every other native field byte-for-byte
    untouched.

    Args:
        trade_platform (UUID):
        symbol (str):
        period (ChartPeriod | Unset):
        start (datetime.datetime | Unset):
        end (datetime.datetime | Unset):
        mode (RequestMode | Unset):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT4ChartBarListApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
symbol=symbol,
period=period,
start=start,
end=end,
mode=mode,
x_request_timeout=x_request_timeout,
x_mt4_text_encoding=x_mt4_text_encoding,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    trade_platform: UUID,
    symbol: str,
    *,
    client: AuthenticatedClient | Client,
    period: ChartPeriod | Unset = UNSET,
    start: datetime.datetime | Unset = UNSET,
    end: datetime.datetime | Unset = UNSET,
    mode: RequestMode | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Any | MT4ChartBarListApiResponse | None:
    """ Get chart bars

     OHLC chart bars for a symbol over a date range.

    Asks the trade server directly. Resolves the symbol's `ConSymbol` first
    (needed by the platform to set scale/digits), then asks for bars of
    the given `period` in the date window. `mode` defaults to
    `RangeInExcludeOutOfRage` — bars whose time falls strictly
    inside the window.

    `end` must be later than `start`, and both must lie between 1901-12-13 and 2038-01-19 (the platform
    stores the time in 32 bits); otherwise the call is refused with `Validation`.

    **Timeout:** 30 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    **Text encoding (MT4 v2):** send `X-MT4-Text-Encoding` to choose how this call's 8-bit native
    strings are interpreted; without it the trade platform connection's configured codec applies. The
    choice is request-scoped and never changes another caller's answer or the connection. One answer
    decodes with one codec only: a value written by a caller under a different encoding may come back
    distorted — wrong but valid characters, or U+FFFD where its bytes are invalid in the chosen codec. A
    partial update encodes only the fields it carries and leaves every other native field byte-for-byte
    untouched.

    Args:
        trade_platform (UUID):
        symbol (str):
        period (ChartPeriod | Unset):
        start (datetime.datetime | Unset):
        end (datetime.datetime | Unset):
        mode (RequestMode | Unset):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT4ChartBarListApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
symbol=symbol,
client=client,
period=period,
start=start,
end=end,
mode=mode,
x_request_timeout=x_request_timeout,
x_mt4_text_encoding=x_mt4_text_encoding,

    )).parsed
