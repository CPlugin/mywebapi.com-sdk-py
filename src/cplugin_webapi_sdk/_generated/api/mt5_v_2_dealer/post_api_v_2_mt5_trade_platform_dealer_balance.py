from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.dealer_balance_request import DealerBalanceRequest
from ...models.u_int_64_api_response import UInt64ApiResponse
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    *,
    body: DealerBalanceRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_request_timeout, Unset):
        headers["X-Request-Timeout"] = str(x_request_timeout)




    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v2/MT5/{trade_platform}/DealerBalance".format(trade_platform=quote(str(trade_platform), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | UInt64ApiResponse | None:
    if response.status_code == 200:
        response_200 = UInt64ApiResponse.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | UInt64ApiResponse]:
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
    body: DealerBalanceRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | UInt64ApiResponse]:
    """ Send a balance operation on behalf of the dealer

     <br>
                Credits or debits the balance of the account with the given login, creating a balance
                deal on the server. When the request type is omitted the balance operation is used;
                buy and sell types make no sense here. The comment is stored with the deal.

    <br>
                The operation is validated by the server against the standard credit and margin rules.
                On success the response carries the identifier of the created deal; a rejection is
                returned as the platform error that explains it.

    <br>
      `MT_RET_REQUEST_DONE` is success: this is the normal answer of a created balance deal
                and it carries the identifier of that deal. `MT_RET_REQUEST_DONE_PARTIAL` is answered
                as `OutcomeUnknown` with a wording that the operation was executed; check the account
                before repeating the request. A repeat with the same idempotency key answers that the
                request is still in progress, so once the account has been checked a deliberate retry
    needs
                a new key.


    **Timeout:** 5 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        body (DealerBalanceRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | UInt64ApiResponse]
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
    body: DealerBalanceRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Any | UInt64ApiResponse | None:
    """ Send a balance operation on behalf of the dealer

     <br>
                Credits or debits the balance of the account with the given login, creating a balance
                deal on the server. When the request type is omitted the balance operation is used;
                buy and sell types make no sense here. The comment is stored with the deal.

    <br>
                The operation is validated by the server against the standard credit and margin rules.
                On success the response carries the identifier of the created deal; a rejection is
                returned as the platform error that explains it.

    <br>
      `MT_RET_REQUEST_DONE` is success: this is the normal answer of a created balance deal
                and it carries the identifier of that deal. `MT_RET_REQUEST_DONE_PARTIAL` is answered
                as `OutcomeUnknown` with a wording that the operation was executed; check the account
                before repeating the request. A repeat with the same idempotency key answers that the
                request is still in progress, so once the account has been checked a deliberate retry
    needs
                a new key.


    **Timeout:** 5 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        body (DealerBalanceRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | UInt64ApiResponse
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
    body: DealerBalanceRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | UInt64ApiResponse]:
    """ Send a balance operation on behalf of the dealer

     <br>
                Credits or debits the balance of the account with the given login, creating a balance
                deal on the server. When the request type is omitted the balance operation is used;
                buy and sell types make no sense here. The comment is stored with the deal.

    <br>
                The operation is validated by the server against the standard credit and margin rules.
                On success the response carries the identifier of the created deal; a rejection is
                returned as the platform error that explains it.

    <br>
      `MT_RET_REQUEST_DONE` is success: this is the normal answer of a created balance deal
                and it carries the identifier of that deal. `MT_RET_REQUEST_DONE_PARTIAL` is answered
                as `OutcomeUnknown` with a wording that the operation was executed; check the account
                before repeating the request. A repeat with the same idempotency key answers that the
                request is still in progress, so once the account has been checked a deliberate retry
    needs
                a new key.


    **Timeout:** 5 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        body (DealerBalanceRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | UInt64ApiResponse]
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
    body: DealerBalanceRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Any | UInt64ApiResponse | None:
    """ Send a balance operation on behalf of the dealer

     <br>
                Credits or debits the balance of the account with the given login, creating a balance
                deal on the server. When the request type is omitted the balance operation is used;
                buy and sell types make no sense here. The comment is stored with the deal.

    <br>
                The operation is validated by the server against the standard credit and margin rules.
                On success the response carries the identifier of the created deal; a rejection is
                returned as the platform error that explains it.

    <br>
      `MT_RET_REQUEST_DONE` is success: this is the normal answer of a created balance deal
                and it carries the identifier of that deal. `MT_RET_REQUEST_DONE_PARTIAL` is answered
                as `OutcomeUnknown` with a wording that the operation was executed; check the account
                before repeating the request. A repeat with the same idempotency key answers that the
                request is still in progress, so once the account has been checked a deliberate retry
    needs
                a new key.


    **Timeout:** 5 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        body (DealerBalanceRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | UInt64ApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
client=client,
body=body,
x_request_timeout=x_request_timeout,

    )).parsed
