from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.mt4_symbol_info_list_api_response import MT4SymbolInfoListApiResponse
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    *,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_request_timeout, Unset):
        headers["X-Request-Timeout"] = str(x_request_timeout)


    if not isinstance(x_mt4_text_encoding, Unset):
        headers["X-MT4-Text-Encoding"] = x_mt4_text_encoding



    

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["cursor"] = cursor


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v2/MT4/{trade_platform}/SymbolInfoUpdated".format(trade_platform=quote(str(trade_platform), safe=""),),
        "params": params,
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | MT4SymbolInfoListApiResponse | None:
    if response.status_code == 200:
        response_200 = MT4SymbolInfoListApiResponse.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | MT4SymbolInfoListApiResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    trade_platform: UUID,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Response[Any | MT4SymbolInfoListApiResponse]:
    """ List latest symbol records (cached)

     Latest full record of every symbol the platform has quoted since this instance began
    receiving its quotes, one entry per symbol, keyed by symbol name. This is the live state of each
    symbol, not a log of every quote: a symbol quoted between two reads shows only its newest
    record, and the answer is built from this instance's cache, so it can change between pages
    and can differ between instances that serve the same trade platform.

    Cached read — instant local lookup, no trade-server round-trip, and it does not consume the
    native symbol-update queue: it is filled by the same quotes the SignalR tick streams
    deliver, so polling it takes nothing away from the stream or from `TickInfoLast`.
    For every tick use SignalR; this call is for a one-shot refresh of a quote panel or
    watchlist. Sort key is the symbol name; cursors are opaque base64 strings. A cursor selects
    the position in the order, so a record updated between pages keeps its place and is not
    returned twice; a symbol first quoted between pages appears in its sorted position, which
    can be before the cursor and therefore not on a later page. An empty list means no quote
    has been received yet; it is not an error.

    **Timeout:** 10 s by default, adjustable per request with the `X-Request-Timeout` header. When the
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
        limit (int | Unset):
        cursor (str | Unset):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT4SymbolInfoListApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
limit=limit,
cursor=cursor,
x_request_timeout=x_request_timeout,
x_mt4_text_encoding=x_mt4_text_encoding,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    trade_platform: UUID,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Any | MT4SymbolInfoListApiResponse | None:
    """ List latest symbol records (cached)

     Latest full record of every symbol the platform has quoted since this instance began
    receiving its quotes, one entry per symbol, keyed by symbol name. This is the live state of each
    symbol, not a log of every quote: a symbol quoted between two reads shows only its newest
    record, and the answer is built from this instance's cache, so it can change between pages
    and can differ between instances that serve the same trade platform.

    Cached read — instant local lookup, no trade-server round-trip, and it does not consume the
    native symbol-update queue: it is filled by the same quotes the SignalR tick streams
    deliver, so polling it takes nothing away from the stream or from `TickInfoLast`.
    For every tick use SignalR; this call is for a one-shot refresh of a quote panel or
    watchlist. Sort key is the symbol name; cursors are opaque base64 strings. A cursor selects
    the position in the order, so a record updated between pages keeps its place and is not
    returned twice; a symbol first quoted between pages appears in its sorted position, which
    can be before the cursor and therefore not on a later page. An empty list means no quote
    has been received yet; it is not an error.

    **Timeout:** 10 s by default, adjustable per request with the `X-Request-Timeout` header. When the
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
        limit (int | Unset):
        cursor (str | Unset):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT4SymbolInfoListApiResponse
     """


    return sync_detailed(
        trade_platform=trade_platform,
client=client,
limit=limit,
cursor=cursor,
x_request_timeout=x_request_timeout,
x_mt4_text_encoding=x_mt4_text_encoding,

    ).parsed

async def asyncio_detailed(
    trade_platform: UUID,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Response[Any | MT4SymbolInfoListApiResponse]:
    """ List latest symbol records (cached)

     Latest full record of every symbol the platform has quoted since this instance began
    receiving its quotes, one entry per symbol, keyed by symbol name. This is the live state of each
    symbol, not a log of every quote: a symbol quoted between two reads shows only its newest
    record, and the answer is built from this instance's cache, so it can change between pages
    and can differ between instances that serve the same trade platform.

    Cached read — instant local lookup, no trade-server round-trip, and it does not consume the
    native symbol-update queue: it is filled by the same quotes the SignalR tick streams
    deliver, so polling it takes nothing away from the stream or from `TickInfoLast`.
    For every tick use SignalR; this call is for a one-shot refresh of a quote panel or
    watchlist. Sort key is the symbol name; cursors are opaque base64 strings. A cursor selects
    the position in the order, so a record updated between pages keeps its place and is not
    returned twice; a symbol first quoted between pages appears in its sorted position, which
    can be before the cursor and therefore not on a later page. An empty list means no quote
    has been received yet; it is not an error.

    **Timeout:** 10 s by default, adjustable per request with the `X-Request-Timeout` header. When the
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
        limit (int | Unset):
        cursor (str | Unset):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT4SymbolInfoListApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
limit=limit,
cursor=cursor,
x_request_timeout=x_request_timeout,
x_mt4_text_encoding=x_mt4_text_encoding,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    trade_platform: UUID,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Any | MT4SymbolInfoListApiResponse | None:
    """ List latest symbol records (cached)

     Latest full record of every symbol the platform has quoted since this instance began
    receiving its quotes, one entry per symbol, keyed by symbol name. This is the live state of each
    symbol, not a log of every quote: a symbol quoted between two reads shows only its newest
    record, and the answer is built from this instance's cache, so it can change between pages
    and can differ between instances that serve the same trade platform.

    Cached read — instant local lookup, no trade-server round-trip, and it does not consume the
    native symbol-update queue: it is filled by the same quotes the SignalR tick streams
    deliver, so polling it takes nothing away from the stream or from `TickInfoLast`.
    For every tick use SignalR; this call is for a one-shot refresh of a quote panel or
    watchlist. Sort key is the symbol name; cursors are opaque base64 strings. A cursor selects
    the position in the order, so a record updated between pages keeps its place and is not
    returned twice; a symbol first quoted between pages appears in its sorted position, which
    can be before the cursor and therefore not on a later page. An empty list means no quote
    has been received yet; it is not an error.

    **Timeout:** 10 s by default, adjustable per request with the `X-Request-Timeout` header. When the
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
        limit (int | Unset):
        cursor (str | Unset):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT4SymbolInfoListApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
client=client,
limit=limit,
cursor=cursor,
x_request_timeout=x_request_timeout,
x_mt4_text_encoding=x_mt4_text_encoding,

    )).parsed
