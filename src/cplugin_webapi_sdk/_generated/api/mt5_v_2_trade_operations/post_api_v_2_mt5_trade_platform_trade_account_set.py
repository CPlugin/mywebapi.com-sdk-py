from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.boolean_api_response import BooleanApiResponse
from ...models.trade_account_set_request import TradeAccountSetRequest
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    *,
    body: TradeAccountSetRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_request_timeout, Unset):
        headers["X-Request-Timeout"] = str(x_request_timeout)




    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v2/MT5/{trade_platform}/TradeAccountSet".format(trade_platform=quote(str(trade_platform), safe=""),),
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
    body: TradeAccountSetRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | BooleanApiResponse]:
    """ Bring orders, positions and balance of an account in line with an external system

     <br>
                Makes the orders, positions and balance of the account match the passed state. The trade
                server compares the lists with its own data and performs the difference as deals with
    the
                `sync` reason: positions missing on one side are opened or closed, positions whose
                direction, price or contract size changed are reopened, a volume change is corrected,
    and
                a balance difference becomes a balance or correction deal. All of it stays in the
    trading
                history of the client.

    <br>
                The operation is heavy and changes money and positions: it must be used by the system
    that
                owns the account, not as a general-purpose edit. An omitted order or position list
    leaves
                that part untouched; an empty list states that the account has none and closes the
                existing ones. The call answers as soon as the trade server has accepted it, and the
                resulting state of the account is reported to the platform journal.

    <br>
                Every number of the body (the balance and the prices of orders and positions) must be
    finite, and
                an order or position that carries both a volume and its extended form must give the same
    volume
                in both.


    **Timeout:** 5 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        body (TradeAccountSetRequest | Unset): State of an account taken from an external trading
            system, v2 request record.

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
    body: TradeAccountSetRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Any | BooleanApiResponse | None:
    """ Bring orders, positions and balance of an account in line with an external system

     <br>
                Makes the orders, positions and balance of the account match the passed state. The trade
                server compares the lists with its own data and performs the difference as deals with
    the
                `sync` reason: positions missing on one side are opened or closed, positions whose
                direction, price or contract size changed are reopened, a volume change is corrected,
    and
                a balance difference becomes a balance or correction deal. All of it stays in the
    trading
                history of the client.

    <br>
                The operation is heavy and changes money and positions: it must be used by the system
    that
                owns the account, not as a general-purpose edit. An omitted order or position list
    leaves
                that part untouched; an empty list states that the account has none and closes the
                existing ones. The call answers as soon as the trade server has accepted it, and the
                resulting state of the account is reported to the platform journal.

    <br>
                Every number of the body (the balance and the prices of orders and positions) must be
    finite, and
                an order or position that carries both a volume and its extended form must give the same
    volume
                in both.


    **Timeout:** 5 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        body (TradeAccountSetRequest | Unset): State of an account taken from an external trading
            system, v2 request record.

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
    body: TradeAccountSetRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | BooleanApiResponse]:
    """ Bring orders, positions and balance of an account in line with an external system

     <br>
                Makes the orders, positions and balance of the account match the passed state. The trade
                server compares the lists with its own data and performs the difference as deals with
    the
                `sync` reason: positions missing on one side are opened or closed, positions whose
                direction, price or contract size changed are reopened, a volume change is corrected,
    and
                a balance difference becomes a balance or correction deal. All of it stays in the
    trading
                history of the client.

    <br>
                The operation is heavy and changes money and positions: it must be used by the system
    that
                owns the account, not as a general-purpose edit. An omitted order or position list
    leaves
                that part untouched; an empty list states that the account has none and closes the
                existing ones. The call answers as soon as the trade server has accepted it, and the
                resulting state of the account is reported to the platform journal.

    <br>
                Every number of the body (the balance and the prices of orders and positions) must be
    finite, and
                an order or position that carries both a volume and its extended form must give the same
    volume
                in both.


    **Timeout:** 5 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        body (TradeAccountSetRequest | Unset): State of an account taken from an external trading
            system, v2 request record.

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
    body: TradeAccountSetRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Any | BooleanApiResponse | None:
    """ Bring orders, positions and balance of an account in line with an external system

     <br>
                Makes the orders, positions and balance of the account match the passed state. The trade
                server compares the lists with its own data and performs the difference as deals with
    the
                `sync` reason: positions missing on one side are opened or closed, positions whose
                direction, price or contract size changed are reopened, a volume change is corrected,
    and
                a balance difference becomes a balance or correction deal. All of it stays in the
    trading
                history of the client.

    <br>
                The operation is heavy and changes money and positions: it must be used by the system
    that
                owns the account, not as a general-purpose edit. An omitted order or position list
    leaves
                that part untouched; an empty list states that the account has none and closes the
                existing ones. The call answers as soon as the trade server has accepted it, and the
                resulting state of the account is reported to the platform journal.

    <br>
                Every number of the body (the balance and the prices of orders and positions) must be
    finite, and
                an order or position that carries both a volume and its extended form must give the same
    volume
                in both.


    **Timeout:** 5 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        body (TradeAccountSetRequest | Unset): State of an account taken from an external trading
            system, v2 request record.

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
