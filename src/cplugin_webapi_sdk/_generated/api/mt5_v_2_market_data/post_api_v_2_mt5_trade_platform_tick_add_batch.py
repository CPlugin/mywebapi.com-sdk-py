from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.boolean_api_response import BooleanApiResponse
from ...models.mt5_market_tick_add_batch_request import MT5MarketTickAddBatchRequest
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    *,
    body: MT5MarketTickAddBatchRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_request_timeout, Unset):
        headers["X-Request-Timeout"] = str(x_request_timeout)




    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v2/MT5/{trade_platform}/TickAddBatch".format(trade_platform=quote(str(trade_platform), safe=""),),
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
    *,
    client: AuthenticatedClient | Client,
    body: MT5MarketTickAddBatchRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | BooleanApiResponse]:
    """ Add several quotes into the price stream

     <br>
                Publishes a batch of quotes into the live price stream of the trade server in one call.
                Each record carries its own symbol, so one batch may feed several instruments. Records
    are
                published in the order they are sent, and no sorting or window check is performed by the
                service.

    <br>
                The call changes the stream other participants see and is not reversible — a wrong price
                reaches every connected terminal at once. The trade server applies the batch as a whole:
                the response reports the outcome of the call, and a platform error code means the batch
                was refused, not partially applied.


    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        body (MT5MarketTickAddBatchRequest | Unset): Quotes to add into the price stream in one
            call.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | BooleanApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
body=body,
x_request_timeout=x_request_timeout,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    trade_platform: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: MT5MarketTickAddBatchRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Any | BooleanApiResponse | None:
    """ Add several quotes into the price stream

     <br>
                Publishes a batch of quotes into the live price stream of the trade server in one call.
                Each record carries its own symbol, so one batch may feed several instruments. Records
    are
                published in the order they are sent, and no sorting or window check is performed by the
                service.

    <br>
                The call changes the stream other participants see and is not reversible — a wrong price
                reaches every connected terminal at once. The trade server applies the batch as a whole:
                the response reports the outcome of the call, and a platform error code means the batch
                was refused, not partially applied.


    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        body (MT5MarketTickAddBatchRequest | Unset): Quotes to add into the price stream in one
            call.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | BooleanApiResponse
     """


    return sync_detailed(
        trade_platform=trade_platform,
client=client,
body=body,
x_request_timeout=x_request_timeout,

    ).parsed

async def asyncio_detailed(
    trade_platform: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: MT5MarketTickAddBatchRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | BooleanApiResponse]:
    """ Add several quotes into the price stream

     <br>
                Publishes a batch of quotes into the live price stream of the trade server in one call.
                Each record carries its own symbol, so one batch may feed several instruments. Records
    are
                published in the order they are sent, and no sorting or window check is performed by the
                service.

    <br>
                The call changes the stream other participants see and is not reversible — a wrong price
                reaches every connected terminal at once. The trade server applies the batch as a whole:
                the response reports the outcome of the call, and a platform error code means the batch
                was refused, not partially applied.


    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        body (MT5MarketTickAddBatchRequest | Unset): Quotes to add into the price stream in one
            call.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | BooleanApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
body=body,
x_request_timeout=x_request_timeout,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    trade_platform: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: MT5MarketTickAddBatchRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Any | BooleanApiResponse | None:
    """ Add several quotes into the price stream

     <br>
                Publishes a batch of quotes into the live price stream of the trade server in one call.
                Each record carries its own symbol, so one batch may feed several instruments. Records
    are
                published in the order they are sent, and no sorting or window check is performed by the
                service.

    <br>
                The call changes the stream other participants see and is not reversible — a wrong price
                reaches every connected terminal at once. The trade server applies the batch as a whole:
                the response reports the outcome of the call, and a platform error code means the batch
                was refused, not partially applied.


    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        body (MT5MarketTickAddBatchRequest | Unset): Quotes to add into the price stream in one
            call.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | BooleanApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
client=client,
body=body,
x_request_timeout=x_request_timeout,

    )).parsed
