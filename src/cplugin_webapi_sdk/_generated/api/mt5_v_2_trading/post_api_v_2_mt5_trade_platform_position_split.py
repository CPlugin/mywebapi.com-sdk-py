from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.mt5_position_split_request import MT5PositionSplitRequest
from ...models.mt5_result_list_api_response import MT5ResultListApiResponse
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    *,
    body: MT5PositionSplitRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_request_timeout, Unset):
        headers["X-Request-Timeout"] = str(x_request_timeout)




    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v2/MT5/{trade_platform}/PositionSplit".format(trade_platform=quote(str(trade_platform), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | MT5ResultListApiResponse | None:
    if response.status_code == 200:
        response_200 = MT5ResultListApiResponse.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | MT5ResultListApiResponse]:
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
    body: MT5PositionSplitRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | MT5ResultListApiResponse]:
    """ Split or consolidate positions

     Converts the volumes and prices of the listed positions by the ratio of the request (a
    corporate action, for example) and answers one result code per ticket, at the same index
    as in the request. Omit `adjustments` to let the server calculate the balance
    adjustments itself; pass an array of zeros to skip them. `newShares` and `oldShares`
    must be greater than zero, their ratio at most 10,000 to 1 either way, and every adjustment a finite
    number. A partial failure answers the
    array as well.
    The operation is not idempotent — a repeat after an unclear outcome splits the positions a
    second time by the same ratio.

    **Timeout:** 5 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        body (MT5PositionSplitRequest | Unset): Request body of the position split: the positions
            to convert, the conversion ratio and the
            rounding rules applied to the recalculated prices and volumes.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT5ResultListApiResponse]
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
    body: MT5PositionSplitRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Any | MT5ResultListApiResponse | None:
    """ Split or consolidate positions

     Converts the volumes and prices of the listed positions by the ratio of the request (a
    corporate action, for example) and answers one result code per ticket, at the same index
    as in the request. Omit `adjustments` to let the server calculate the balance
    adjustments itself; pass an array of zeros to skip them. `newShares` and `oldShares`
    must be greater than zero, their ratio at most 10,000 to 1 either way, and every adjustment a finite
    number. A partial failure answers the
    array as well.
    The operation is not idempotent — a repeat after an unclear outcome splits the positions a
    second time by the same ratio.

    **Timeout:** 5 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        body (MT5PositionSplitRequest | Unset): Request body of the position split: the positions
            to convert, the conversion ratio and the
            rounding rules applied to the recalculated prices and volumes.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT5ResultListApiResponse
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
    body: MT5PositionSplitRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | MT5ResultListApiResponse]:
    """ Split or consolidate positions

     Converts the volumes and prices of the listed positions by the ratio of the request (a
    corporate action, for example) and answers one result code per ticket, at the same index
    as in the request. Omit `adjustments` to let the server calculate the balance
    adjustments itself; pass an array of zeros to skip them. `newShares` and `oldShares`
    must be greater than zero, their ratio at most 10,000 to 1 either way, and every adjustment a finite
    number. A partial failure answers the
    array as well.
    The operation is not idempotent — a repeat after an unclear outcome splits the positions a
    second time by the same ratio.

    **Timeout:** 5 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        body (MT5PositionSplitRequest | Unset): Request body of the position split: the positions
            to convert, the conversion ratio and the
            rounding rules applied to the recalculated prices and volumes.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT5ResultListApiResponse]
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
    body: MT5PositionSplitRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Any | MT5ResultListApiResponse | None:
    """ Split or consolidate positions

     Converts the volumes and prices of the listed positions by the ratio of the request (a
    corporate action, for example) and answers one result code per ticket, at the same index
    as in the request. Omit `adjustments` to let the server calculate the balance
    adjustments itself; pass an array of zeros to skip them. `newShares` and `oldShares`
    must be greater than zero, their ratio at most 10,000 to 1 either way, and every adjustment a finite
    number. A partial failure answers the
    array as well.
    The operation is not idempotent — a repeat after an unclear outcome splits the positions a
    second time by the same ratio.

    **Timeout:** 5 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        body (MT5PositionSplitRequest | Unset): Request body of the position split: the positions
            to convert, the conversion ratio and the
            rounding rules applied to the recalculated prices and volumes.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT5ResultListApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
client=client,
body=body,
x_request_timeout=x_request_timeout,

    )).parsed
