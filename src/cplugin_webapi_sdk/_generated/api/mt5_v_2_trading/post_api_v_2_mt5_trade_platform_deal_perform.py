from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.mt5_deal import MT5Deal
from ...models.mt5_deal_api_response import MT5DealApiResponse
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    *,
    body: MT5Deal | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_request_timeout, Unset):
        headers["X-Request-Timeout"] = str(x_request_timeout)




    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v2/MT5/{trade_platform}/DealPerform".format(trade_platform=quote(str(trade_platform), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | MT5DealApiResponse | None:
    if response.status_code == 200:
        response_200 = MT5DealApiResponse.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | MT5DealApiResponse]:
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
    body: MT5Deal | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | MT5DealApiResponse]:
    """ Perform a deal

     <br>
                Executes a trade on the account: the balance and the positions change as the trade
                requires, which is what separates this call from storing a deal record. The account must
                belong to the server this request is addressed to. The reply is the deal as the server
                stored it, with the ticket and time it assigned.

    <br>
                The `action` is required and must name one of the defined actions: a body without it,
                or with a value that is not an action, is rejected before the trade is attempted. Other
                fields are optional, and a field left out is not written: it keeps the platform's
    default
                for the operation — the entry defaults to a market entry. A buy or sell needs the
                `symbol` of the instrument, a positive `volume` and a finite `price`; closing
                a position under the hedged accounting mode also needs its identifier. For `Balance`,
                `Credit` and `Correction` no symbol, volume or price is required: `profit`
                carries the amount and is required and finite, a positive value adds it to the account
    and
                a negative one subtracts it.

    <br>
                The operation is not idempotent — a repeat after an unclear outcome performs the trade a
                second time and moves the balance twice.


    **Timeout:** 5 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        body (MT5Deal | Unset): Deal, v2 read record: the whole v1 deal record plus the per-
            application ApiData store.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT5DealApiResponse]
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
    body: MT5Deal | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Any | MT5DealApiResponse | None:
    """ Perform a deal

     <br>
                Executes a trade on the account: the balance and the positions change as the trade
                requires, which is what separates this call from storing a deal record. The account must
                belong to the server this request is addressed to. The reply is the deal as the server
                stored it, with the ticket and time it assigned.

    <br>
                The `action` is required and must name one of the defined actions: a body without it,
                or with a value that is not an action, is rejected before the trade is attempted. Other
                fields are optional, and a field left out is not written: it keeps the platform's
    default
                for the operation — the entry defaults to a market entry. A buy or sell needs the
                `symbol` of the instrument, a positive `volume` and a finite `price`; closing
                a position under the hedged accounting mode also needs its identifier. For `Balance`,
                `Credit` and `Correction` no symbol, volume or price is required: `profit`
                carries the amount and is required and finite, a positive value adds it to the account
    and
                a negative one subtracts it.

    <br>
                The operation is not idempotent — a repeat after an unclear outcome performs the trade a
                second time and moves the balance twice.


    **Timeout:** 5 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        body (MT5Deal | Unset): Deal, v2 read record: the whole v1 deal record plus the per-
            application ApiData store.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT5DealApiResponse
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
    body: MT5Deal | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | MT5DealApiResponse]:
    """ Perform a deal

     <br>
                Executes a trade on the account: the balance and the positions change as the trade
                requires, which is what separates this call from storing a deal record. The account must
                belong to the server this request is addressed to. The reply is the deal as the server
                stored it, with the ticket and time it assigned.

    <br>
                The `action` is required and must name one of the defined actions: a body without it,
                or with a value that is not an action, is rejected before the trade is attempted. Other
                fields are optional, and a field left out is not written: it keeps the platform's
    default
                for the operation — the entry defaults to a market entry. A buy or sell needs the
                `symbol` of the instrument, a positive `volume` and a finite `price`; closing
                a position under the hedged accounting mode also needs its identifier. For `Balance`,
                `Credit` and `Correction` no symbol, volume or price is required: `profit`
                carries the amount and is required and finite, a positive value adds it to the account
    and
                a negative one subtracts it.

    <br>
                The operation is not idempotent — a repeat after an unclear outcome performs the trade a
                second time and moves the balance twice.


    **Timeout:** 5 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        body (MT5Deal | Unset): Deal, v2 read record: the whole v1 deal record plus the per-
            application ApiData store.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT5DealApiResponse]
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
    body: MT5Deal | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Any | MT5DealApiResponse | None:
    """ Perform a deal

     <br>
                Executes a trade on the account: the balance and the positions change as the trade
                requires, which is what separates this call from storing a deal record. The account must
                belong to the server this request is addressed to. The reply is the deal as the server
                stored it, with the ticket and time it assigned.

    <br>
                The `action` is required and must name one of the defined actions: a body without it,
                or with a value that is not an action, is rejected before the trade is attempted. Other
                fields are optional, and a field left out is not written: it keeps the platform's
    default
                for the operation — the entry defaults to a market entry. A buy or sell needs the
                `symbol` of the instrument, a positive `volume` and a finite `price`; closing
                a position under the hedged accounting mode also needs its identifier. For `Balance`,
                `Credit` and `Correction` no symbol, volume or price is required: `profit`
                carries the amount and is required and finite, a positive value adds it to the account
    and
                a negative one subtracts it.

    <br>
                The operation is not idempotent — a repeat after an unclear outcome performs the trade a
                second time and moves the balance twice.


    **Timeout:** 5 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        body (MT5Deal | Unset): Deal, v2 read record: the whole v1 deal record plus the per-
            application ApiData store.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT5DealApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
client=client,
body=body,
x_request_timeout=x_request_timeout,

    )).parsed
