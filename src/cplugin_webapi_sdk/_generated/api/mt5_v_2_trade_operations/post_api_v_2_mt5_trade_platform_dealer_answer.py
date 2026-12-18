from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.boolean_api_response import BooleanApiResponse
from ...models.mt5_confirm import MT5Confirm
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    *,
    body: MT5Confirm | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_request_timeout, Unset):
        headers["X-Request-Timeout"] = str(x_request_timeout)




    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v2/MT5/{trade_platform}/DealerAnswer".format(trade_platform=quote(str(trade_platform), safe=""),),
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
    body: MT5Confirm | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | BooleanApiResponse]:
    """ Answer the trade request taken for processing

     <br>
                Completes the request taken with `DealerGet` or `DealerLock`: the confirmation
                carries the answer code and, depending on the request, the confirmed volume, price and
                the identifiers of the order and the deal created in an external trading system. The
                request is processed by the trade server immediately and cannot be answered twice.

    <br>
                The answer code (`retCode`) is required: a confirmation without it is rejected
                before the request is answered. The identifier in the confirmation is the identifier of
                the original request, not the caller-side one. The queue must be opened with
                `DealerStart` first. A rejected answer is returned as the platform error that
                explains it, and the request then stays for the platform to expire.

    <br>
                An uncertain result code is answered as `OutcomeUnknown`: the request may have been
                answered. `MT_RET_REQUEST_DONE` and `MT_RET_REQUEST_DONE_PARTIAL` are reported
                the same way, with a wording that the operation was executed. The request cannot be
                answered twice — check its state instead of repeating the call.


    **Timeout:** 5 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        body (MT5Confirm | Unset):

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
    body: MT5Confirm | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Any | BooleanApiResponse | None:
    """ Answer the trade request taken for processing

     <br>
                Completes the request taken with `DealerGet` or `DealerLock`: the confirmation
                carries the answer code and, depending on the request, the confirmed volume, price and
                the identifiers of the order and the deal created in an external trading system. The
                request is processed by the trade server immediately and cannot be answered twice.

    <br>
                The answer code (`retCode`) is required: a confirmation without it is rejected
                before the request is answered. The identifier in the confirmation is the identifier of
                the original request, not the caller-side one. The queue must be opened with
                `DealerStart` first. A rejected answer is returned as the platform error that
                explains it, and the request then stays for the platform to expire.

    <br>
                An uncertain result code is answered as `OutcomeUnknown`: the request may have been
                answered. `MT_RET_REQUEST_DONE` and `MT_RET_REQUEST_DONE_PARTIAL` are reported
                the same way, with a wording that the operation was executed. The request cannot be
                answered twice — check its state instead of repeating the call.


    **Timeout:** 5 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        body (MT5Confirm | Unset):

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
    body: MT5Confirm | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | BooleanApiResponse]:
    """ Answer the trade request taken for processing

     <br>
                Completes the request taken with `DealerGet` or `DealerLock`: the confirmation
                carries the answer code and, depending on the request, the confirmed volume, price and
                the identifiers of the order and the deal created in an external trading system. The
                request is processed by the trade server immediately and cannot be answered twice.

    <br>
                The answer code (`retCode`) is required: a confirmation without it is rejected
                before the request is answered. The identifier in the confirmation is the identifier of
                the original request, not the caller-side one. The queue must be opened with
                `DealerStart` first. A rejected answer is returned as the platform error that
                explains it, and the request then stays for the platform to expire.

    <br>
                An uncertain result code is answered as `OutcomeUnknown`: the request may have been
                answered. `MT_RET_REQUEST_DONE` and `MT_RET_REQUEST_DONE_PARTIAL` are reported
                the same way, with a wording that the operation was executed. The request cannot be
                answered twice — check its state instead of repeating the call.


    **Timeout:** 5 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        body (MT5Confirm | Unset):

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
    body: MT5Confirm | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Any | BooleanApiResponse | None:
    """ Answer the trade request taken for processing

     <br>
                Completes the request taken with `DealerGet` or `DealerLock`: the confirmation
                carries the answer code and, depending on the request, the confirmed volume, price and
                the identifiers of the order and the deal created in an external trading system. The
                request is processed by the trade server immediately and cannot be answered twice.

    <br>
                The answer code (`retCode`) is required: a confirmation without it is rejected
                before the request is answered. The identifier in the confirmation is the identifier of
                the original request, not the caller-side one. The queue must be opened with
                `DealerStart` first. A rejected answer is returned as the platform error that
                explains it, and the request then stays for the platform to expire.

    <br>
                An uncertain result code is answered as `OutcomeUnknown`: the request may have been
                answered. `MT_RET_REQUEST_DONE` and `MT_RET_REQUEST_DONE_PARTIAL` are reported
                the same way, with a wording that the operation was executed. The request cannot be
                answered twice — check its state instead of repeating the call.


    **Timeout:** 5 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        body (MT5Confirm | Unset):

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
