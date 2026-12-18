from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.boolean_api_response import BooleanApiResponse
from ...models.mt5_market_tick_write_request import MT5MarketTickWriteRequest
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    trade_platform: UUID,
    symbol: str,
    *,
    body: MT5MarketTickWriteRequest | Unset = UNSET,
    from_: datetime.datetime,
    to: datetime.datetime,
    x_request_timeout: float | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_request_timeout, Unset):
        headers["X-Request-Timeout"] = str(x_request_timeout)




    

    params: dict[str, Any] = {}

    json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to = to.isoformat()
    params["to"] = json_to


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v2/MT5/{trade_platform}/TickHistoryReplace/{symbol}".format(trade_platform=quote(str(trade_platform), safe=""),symbol=quote(str(symbol), safe=""),),
        "params": params,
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
    body: MT5MarketTickWriteRequest | Unset = UNSET,
    from_: datetime.datetime,
    to: datetime.datetime,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | BooleanApiResponse]:
    """ Replace the stored ticks of a period

     <br>
                Replaces the whole tick history of the symbol inside the given window with the records
                sent: every stored tick whose time falls into the window is removed, and the sent ones
    are
                written instead. A window left out is rejected — an empty body of records would
    otherwise
                erase the whole history of the symbol.

    <br>
                The window is given in the trading time of the trade server and is inclusive of its
                bounds. At least one record is required: the call replaces the window with what it is
                given, so an empty list would only erase the period.

    <br>
                Every record must carry its quote time — `time` or `timeMsc`, after 1970 — and
                finite bid and ask prices greater than zero, and a finite `last` price (zero means
                there was no last trade). A record without a time would be stored in 1970 and a record
                without a price would write zero over the stored one, so an incomplete record is refused
                together with its position in the batch and the window is left untouched.

    <br>
                The call changes the history of the trade server and is not reversible: the removed
    ticks
                are not kept anywhere, so keep a backup of the trade server before writing. The response
                confirms the trade server accepted the call, not that terminals have already reloaded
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
        from_ (datetime.datetime):
        to (datetime.datetime):
        x_request_timeout (float | Unset):
        body (MT5MarketTickWriteRequest | Unset): Ticks to write into the tick history of a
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
from_=from_,
to=to,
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
    body: MT5MarketTickWriteRequest | Unset = UNSET,
    from_: datetime.datetime,
    to: datetime.datetime,
    x_request_timeout: float | Unset = UNSET,

) -> Any | BooleanApiResponse | None:
    """ Replace the stored ticks of a period

     <br>
                Replaces the whole tick history of the symbol inside the given window with the records
                sent: every stored tick whose time falls into the window is removed, and the sent ones
    are
                written instead. A window left out is rejected — an empty body of records would
    otherwise
                erase the whole history of the symbol.

    <br>
                The window is given in the trading time of the trade server and is inclusive of its
                bounds. At least one record is required: the call replaces the window with what it is
                given, so an empty list would only erase the period.

    <br>
                Every record must carry its quote time — `time` or `timeMsc`, after 1970 — and
                finite bid and ask prices greater than zero, and a finite `last` price (zero means
                there was no last trade). A record without a time would be stored in 1970 and a record
                without a price would write zero over the stored one, so an incomplete record is refused
                together with its position in the batch and the window is left untouched.

    <br>
                The call changes the history of the trade server and is not reversible: the removed
    ticks
                are not kept anywhere, so keep a backup of the trade server before writing. The response
                confirms the trade server accepted the call, not that terminals have already reloaded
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
        from_ (datetime.datetime):
        to (datetime.datetime):
        x_request_timeout (float | Unset):
        body (MT5MarketTickWriteRequest | Unset): Ticks to write into the tick history of a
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
from_=from_,
to=to,
x_request_timeout=x_request_timeout,

    ).parsed

async def asyncio_detailed(
    trade_platform: UUID,
    symbol: str,
    *,
    client: AuthenticatedClient | Client,
    body: MT5MarketTickWriteRequest | Unset = UNSET,
    from_: datetime.datetime,
    to: datetime.datetime,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | BooleanApiResponse]:
    """ Replace the stored ticks of a period

     <br>
                Replaces the whole tick history of the symbol inside the given window with the records
                sent: every stored tick whose time falls into the window is removed, and the sent ones
    are
                written instead. A window left out is rejected — an empty body of records would
    otherwise
                erase the whole history of the symbol.

    <br>
                The window is given in the trading time of the trade server and is inclusive of its
                bounds. At least one record is required: the call replaces the window with what it is
                given, so an empty list would only erase the period.

    <br>
                Every record must carry its quote time — `time` or `timeMsc`, after 1970 — and
                finite bid and ask prices greater than zero, and a finite `last` price (zero means
                there was no last trade). A record without a time would be stored in 1970 and a record
                without a price would write zero over the stored one, so an incomplete record is refused
                together with its position in the batch and the window is left untouched.

    <br>
                The call changes the history of the trade server and is not reversible: the removed
    ticks
                are not kept anywhere, so keep a backup of the trade server before writing. The response
                confirms the trade server accepted the call, not that terminals have already reloaded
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
        from_ (datetime.datetime):
        to (datetime.datetime):
        x_request_timeout (float | Unset):
        body (MT5MarketTickWriteRequest | Unset): Ticks to write into the tick history of a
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
from_=from_,
to=to,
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
    body: MT5MarketTickWriteRequest | Unset = UNSET,
    from_: datetime.datetime,
    to: datetime.datetime,
    x_request_timeout: float | Unset = UNSET,

) -> Any | BooleanApiResponse | None:
    """ Replace the stored ticks of a period

     <br>
                Replaces the whole tick history of the symbol inside the given window with the records
                sent: every stored tick whose time falls into the window is removed, and the sent ones
    are
                written instead. A window left out is rejected — an empty body of records would
    otherwise
                erase the whole history of the symbol.

    <br>
                The window is given in the trading time of the trade server and is inclusive of its
                bounds. At least one record is required: the call replaces the window with what it is
                given, so an empty list would only erase the period.

    <br>
                Every record must carry its quote time — `time` or `timeMsc`, after 1970 — and
                finite bid and ask prices greater than zero, and a finite `last` price (zero means
                there was no last trade). A record without a time would be stored in 1970 and a record
                without a price would write zero over the stored one, so an incomplete record is refused
                together with its position in the batch and the window is left untouched.

    <br>
                The call changes the history of the trade server and is not reversible: the removed
    ticks
                are not kept anywhere, so keep a backup of the trade server before writing. The response
                confirms the trade server accepted the call, not that terminals have already reloaded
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
        from_ (datetime.datetime):
        to (datetime.datetime):
        x_request_timeout (float | Unset):
        body (MT5MarketTickWriteRequest | Unset): Ticks to write into the tick history of a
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
from_=from_,
to=to,
x_request_timeout=x_request_timeout,

    )).parsed
