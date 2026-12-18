from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.boolean_api_response import BooleanApiResponse
from ...models.mt5_market_chart_delete_request import MT5MarketChartDeleteRequest
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    symbol: str,
    *,
    body: MT5MarketChartDeleteRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_request_timeout, Unset):
        headers["X-Request-Timeout"] = str(x_request_timeout)




    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v2/MT5/{trade_platform}/ChartDelete/{symbol}".format(trade_platform=quote(str(trade_platform), safe=""),symbol=quote(str(symbol), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | BooleanApiResponse | None:
    if response.status_code == 200:
        response_200 = BooleanApiResponse.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | BooleanApiResponse]:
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
    body: MT5MarketChartDeleteRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | BooleanApiResponse]:
    """ Delete minute bars of a symbol

     <br>
                Removes the stored minute bars with the given opening times from the chart history of
    the
                symbol. Times are the trading times of the trade server, in seconds since 01.01.1970 —
    the
                same values the chart read returns.

    <br>
                The call changes the history of the trade server and is not reversible: a deleted bar is
    not
                kept anywhere, so keep a backup of the trade server before writing. A time that has no
                stored bar is ignored, so repeating the call with the same times is harmless. The
    response
                confirms the trade server accepted the times, not that terminals have already reloaded
    the
                history.


    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        symbol (str):
        x_request_timeout (float | Unset):
        body (MT5MarketChartDeleteRequest | Unset): Bars to delete from the chart history of a
            symbol.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | BooleanApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
symbol=symbol,
body=body,
x_request_timeout=x_request_timeout,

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
    body: MT5MarketChartDeleteRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Any | BooleanApiResponse | None:
    """ Delete minute bars of a symbol

     <br>
                Removes the stored minute bars with the given opening times from the chart history of
    the
                symbol. Times are the trading times of the trade server, in seconds since 01.01.1970 —
    the
                same values the chart read returns.

    <br>
                The call changes the history of the trade server and is not reversible: a deleted bar is
    not
                kept anywhere, so keep a backup of the trade server before writing. A time that has no
                stored bar is ignored, so repeating the call with the same times is harmless. The
    response
                confirms the trade server accepted the times, not that terminals have already reloaded
    the
                history.


    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        symbol (str):
        x_request_timeout (float | Unset):
        body (MT5MarketChartDeleteRequest | Unset): Bars to delete from the chart history of a
            symbol.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | BooleanApiResponse
     """


    return sync_detailed(
        trade_platform=trade_platform,
symbol=symbol,
client=client,
body=body,
x_request_timeout=x_request_timeout,

    ).parsed

async def asyncio_detailed(
    trade_platform: UUID,
    symbol: str,
    *,
    client: AuthenticatedClient | Client,
    body: MT5MarketChartDeleteRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | BooleanApiResponse]:
    """ Delete minute bars of a symbol

     <br>
                Removes the stored minute bars with the given opening times from the chart history of
    the
                symbol. Times are the trading times of the trade server, in seconds since 01.01.1970 —
    the
                same values the chart read returns.

    <br>
                The call changes the history of the trade server and is not reversible: a deleted bar is
    not
                kept anywhere, so keep a backup of the trade server before writing. A time that has no
                stored bar is ignored, so repeating the call with the same times is harmless. The
    response
                confirms the trade server accepted the times, not that terminals have already reloaded
    the
                history.


    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        symbol (str):
        x_request_timeout (float | Unset):
        body (MT5MarketChartDeleteRequest | Unset): Bars to delete from the chart history of a
            symbol.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | BooleanApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
symbol=symbol,
body=body,
x_request_timeout=x_request_timeout,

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
    body: MT5MarketChartDeleteRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Any | BooleanApiResponse | None:
    """ Delete minute bars of a symbol

     <br>
                Removes the stored minute bars with the given opening times from the chart history of
    the
                symbol. Times are the trading times of the trade server, in seconds since 01.01.1970 —
    the
                same values the chart read returns.

    <br>
                The call changes the history of the trade server and is not reversible: a deleted bar is
    not
                kept anywhere, so keep a backup of the trade server before writing. A time that has no
                stored bar is ignored, so repeating the call with the same times is harmless. The
    response
                confirms the trade server accepted the times, not that terminals have already reloaded
    the
                history.


    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        symbol (str):
        x_request_timeout (float | Unset):
        body (MT5MarketChartDeleteRequest | Unset): Bars to delete from the chart history of a
            symbol.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | BooleanApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
symbol=symbol,
client=client,
body=body,
x_request_timeout=x_request_timeout,

    )).parsed
