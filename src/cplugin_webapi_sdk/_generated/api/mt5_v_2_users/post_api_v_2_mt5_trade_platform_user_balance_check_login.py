from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.mt5_balance_check_result_api_response import MT5BalanceCheckResultApiResponse
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    login: int,
    *,
    fix: bool | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_request_timeout, Unset):
        headers["X-Request-Timeout"] = str(x_request_timeout)




    

    params: dict[str, Any] = {}

    params["fix"] = fix


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v2/MT5/{trade_platform}/UserBalanceCheck/{login}".format(trade_platform=quote(str(trade_platform), safe=""),login=quote(str(login), safe=""),),
        "params": params,
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | MT5BalanceCheckResultApiResponse | None:
    if response.status_code == 200:
        response_200 = MT5BalanceCheckResultApiResponse.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | MT5BalanceCheckResultApiResponse]:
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
    fix: bool | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | MT5BalanceCheckResultApiResponse]:
    """ Check the balance and credit of an account against its deals history

     <br>
                Adds up the deals of the account and compares the result with the balance and credit
    held
                by the account record. The response carries both pairs of values, so the caller sees the
                size of a discrepancy even when no correction was requested.

    <br>
                With `fix` set, the record is corrected to match the history before the response is
                built; without it nothing is written. A mismatch is not an error: it is reported by the
                `mismatch` flag of the response, while the platform error is returned for an unknown
                account or a failed check.


    **Timeout:** 5 s by default, adjustable per request with the `X-Request-Timeout` header. When the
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
        fix (bool | Unset):
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT5BalanceCheckResultApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
login=login,
fix=fix,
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
    fix: bool | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Any | MT5BalanceCheckResultApiResponse | None:
    """ Check the balance and credit of an account against its deals history

     <br>
                Adds up the deals of the account and compares the result with the balance and credit
    held
                by the account record. The response carries both pairs of values, so the caller sees the
                size of a discrepancy even when no correction was requested.

    <br>
                With `fix` set, the record is corrected to match the history before the response is
                built; without it nothing is written. A mismatch is not an error: it is reported by the
                `mismatch` flag of the response, while the platform error is returned for an unknown
                account or a failed check.


    **Timeout:** 5 s by default, adjustable per request with the `X-Request-Timeout` header. When the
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
        fix (bool | Unset):
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT5BalanceCheckResultApiResponse
     """


    return sync_detailed(
        trade_platform=trade_platform,
login=login,
client=client,
fix=fix,
x_request_timeout=x_request_timeout,

    ).parsed

async def asyncio_detailed(
    trade_platform: UUID,
    login: int,
    *,
    client: AuthenticatedClient | Client,
    fix: bool | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | MT5BalanceCheckResultApiResponse]:
    """ Check the balance and credit of an account against its deals history

     <br>
                Adds up the deals of the account and compares the result with the balance and credit
    held
                by the account record. The response carries both pairs of values, so the caller sees the
                size of a discrepancy even when no correction was requested.

    <br>
                With `fix` set, the record is corrected to match the history before the response is
                built; without it nothing is written. A mismatch is not an error: it is reported by the
                `mismatch` flag of the response, while the platform error is returned for an unknown
                account or a failed check.


    **Timeout:** 5 s by default, adjustable per request with the `X-Request-Timeout` header. When the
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
        fix (bool | Unset):
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT5BalanceCheckResultApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
login=login,
fix=fix,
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
    fix: bool | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Any | MT5BalanceCheckResultApiResponse | None:
    """ Check the balance and credit of an account against its deals history

     <br>
                Adds up the deals of the account and compares the result with the balance and credit
    held
                by the account record. The response carries both pairs of values, so the caller sees the
                size of a discrepancy even when no correction was requested.

    <br>
                With `fix` set, the record is corrected to match the history before the response is
                built; without it nothing is written. A mismatch is not an error: it is reported by the
                `mismatch` flag of the response, while the platform error is returned for an unknown
                account or a failed check.


    **Timeout:** 5 s by default, adjustable per request with the `X-Request-Timeout` header. When the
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
        fix (bool | Unset):
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT5BalanceCheckResultApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
login=login,
client=client,
fix=fix,
x_request_timeout=x_request_timeout,

    )).parsed
