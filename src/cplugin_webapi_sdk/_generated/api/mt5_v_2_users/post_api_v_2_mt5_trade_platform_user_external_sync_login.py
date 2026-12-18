from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.mt5_external_sync_request import MT5ExternalSyncRequest
from ...models.mt5_result_api_response import MT5ResultApiResponse
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    login: int,
    *,
    body: MT5ExternalSyncRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_request_timeout, Unset):
        headers["X-Request-Timeout"] = str(x_request_timeout)




    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v2/MT5/{trade_platform}/UserExternalSync/{login}".format(trade_platform=quote(str(trade_platform), safe=""),login=quote(str(login), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | MT5ResultApiResponse | None:
    if response.status_code == 200:
        response_200 = MT5ResultApiResponse.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | MT5ResultApiResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    trade_platform: UUID,
    login: int,
    *,
    client: AuthenticatedClient | Client,
    body: MT5ExternalSyncRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | MT5ResultApiResponse]:
    """ Synchronize an account with an external trading system

     <br>
                Asks the gateway to bring the trading state of the account in line with the external
                trading system it is linked to, and creates the correcting operations that follow from
                the difference. Such operations appear in the trading history of the account.

    <br>
                The scope of the synchronization is chosen by the request: the whole state, the balance,
                the open positions or the pending orders. The call works only when the gateway in use
                provides trading-state synchronization and the account is linked to the external system;
                otherwise the platform error is returned and nothing changes.

    <br>
                The operation is not idempotent — a repeat after an unclear outcome may create the
                correcting operations a second time.


    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        login (int): A whole number up to 18446744073709551615. A JavaScript client, or any reader
            that parses JSON numbers as 64-bit floating point, is exact only up to 9007199254740991
            (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
        x_request_timeout (float | Unset):
        body (MT5ExternalSyncRequest | Unset): Request to synchronize an account with an external
            trading system through a gateway.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT5ResultApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
login=login,
body=body,
x_request_timeout=x_request_timeout,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    trade_platform: UUID,
    login: int,
    *,
    client: AuthenticatedClient | Client,
    body: MT5ExternalSyncRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Any | MT5ResultApiResponse | None:
    """ Synchronize an account with an external trading system

     <br>
                Asks the gateway to bring the trading state of the account in line with the external
                trading system it is linked to, and creates the correcting operations that follow from
                the difference. Such operations appear in the trading history of the account.

    <br>
                The scope of the synchronization is chosen by the request: the whole state, the balance,
                the open positions or the pending orders. The call works only when the gateway in use
                provides trading-state synchronization and the account is linked to the external system;
                otherwise the platform error is returned and nothing changes.

    <br>
                The operation is not idempotent — a repeat after an unclear outcome may create the
                correcting operations a second time.


    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        login (int): A whole number up to 18446744073709551615. A JavaScript client, or any reader
            that parses JSON numbers as 64-bit floating point, is exact only up to 9007199254740991
            (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
        x_request_timeout (float | Unset):
        body (MT5ExternalSyncRequest | Unset): Request to synchronize an account with an external
            trading system through a gateway.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT5ResultApiResponse
     """


    return sync_detailed(
        trade_platform=trade_platform,
login=login,
client=client,
body=body,
x_request_timeout=x_request_timeout,

    ).parsed

async def asyncio_detailed(
    trade_platform: UUID,
    login: int,
    *,
    client: AuthenticatedClient | Client,
    body: MT5ExternalSyncRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | MT5ResultApiResponse]:
    """ Synchronize an account with an external trading system

     <br>
                Asks the gateway to bring the trading state of the account in line with the external
                trading system it is linked to, and creates the correcting operations that follow from
                the difference. Such operations appear in the trading history of the account.

    <br>
                The scope of the synchronization is chosen by the request: the whole state, the balance,
                the open positions or the pending orders. The call works only when the gateway in use
                provides trading-state synchronization and the account is linked to the external system;
                otherwise the platform error is returned and nothing changes.

    <br>
                The operation is not idempotent — a repeat after an unclear outcome may create the
                correcting operations a second time.


    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        login (int): A whole number up to 18446744073709551615. A JavaScript client, or any reader
            that parses JSON numbers as 64-bit floating point, is exact only up to 9007199254740991
            (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
        x_request_timeout (float | Unset):
        body (MT5ExternalSyncRequest | Unset): Request to synchronize an account with an external
            trading system through a gateway.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT5ResultApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
login=login,
body=body,
x_request_timeout=x_request_timeout,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    trade_platform: UUID,
    login: int,
    *,
    client: AuthenticatedClient | Client,
    body: MT5ExternalSyncRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Any | MT5ResultApiResponse | None:
    """ Synchronize an account with an external trading system

     <br>
                Asks the gateway to bring the trading state of the account in line with the external
                trading system it is linked to, and creates the correcting operations that follow from
                the difference. Such operations appear in the trading history of the account.

    <br>
                The scope of the synchronization is chosen by the request: the whole state, the balance,
                the open positions or the pending orders. The call works only when the gateway in use
                provides trading-state synchronization and the account is linked to the external system;
                otherwise the platform error is returned and nothing changes.

    <br>
                The operation is not idempotent — a repeat after an unclear outcome may create the
                correcting operations a second time.


    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        login (int): A whole number up to 18446744073709551615. A JavaScript client, or any reader
            that parses JSON numbers as 64-bit floating point, is exact only up to 9007199254740991
            (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
        x_request_timeout (float | Unset):
        body (MT5ExternalSyncRequest | Unset): Request to synchronize an account with an external
            trading system through a gateway.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT5ResultApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
login=login,
client=client,
body=body,
x_request_timeout=x_request_timeout,

    )).parsed
