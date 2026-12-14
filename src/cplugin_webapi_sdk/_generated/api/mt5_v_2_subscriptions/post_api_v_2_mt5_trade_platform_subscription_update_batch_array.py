from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.mt5_result_list_api_response import MT5ResultListApiResponse
from ...models.mt5_subscription import MT5Subscription
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    *,
    body:    list[MT5Subscription]  |     list[MT5Subscription]  |     list[MT5Subscription]  | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_request_timeout, Unset):
        headers["X-Request-Timeout"] = str(x_request_timeout)




    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v2/MT5/{trade_platform}/SubscriptionUpdateBatchArray".format(trade_platform=quote(str(trade_platform), safe=""),),
    }

    if isinstance(body, list[MT5Subscription]):
        
        if not isinstance(body, Unset):
            _kwargs["json"] = []
            for body_item_data in body:
                body_item = body_item_data.to_dict()
                _kwargs["json"].append(body_item)



        headers["Content-Type"] = "application/*+json"
    if isinstance(body, list[MT5Subscription]):
        
        if not isinstance(body, Unset):
            _kwargs["json"] = []
            for body_item_data in body:
                body_item = body_item_data.to_dict()
                _kwargs["json"].append(body_item)



        headers["Content-Type"] = "application/json"
    if isinstance(body, list[MT5Subscription]):
        
        if not isinstance(body, Unset):
            _kwargs["json"] = []
            for body_item_data in body:
                body_item = body_item_data.to_dict()
                _kwargs["json"].append(body_item)



        headers["Content-Type"] = "application/json-patch+json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> MT5ResultListApiResponse | None:
    if response.status_code == 200:
        response_200 = MT5ResultListApiResponse.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[MT5ResultListApiResponse]:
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
    body:    list[MT5Subscription]  |     list[MT5Subscription]  |     list[MT5Subscription]  | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[MT5ResultListApiResponse]:
    """ Update subscription records in bulk (plain array form)

     <br>
                Same operation and same response as the batch form: every record is addressed by its
                `id` and only the fields present in it are written. The two bulk routes are kept
                apart because the trade server accepts the records in two shapes; over the API both
                take the same JSON array and return the same result codes.

    <br>
                The response carries one result code per record, in request order. As in the batch
                form, a processed batch carries no `error` in the top-level envelope even when
                only part of it was applied, so read the code of every record.


    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: The operation may still be completed by the server
    (`X-Request-Outcome: unknown`): check its result before repeating it.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        body (list[MT5Subscription] | Unset):
        body (list[MT5Subscription] | Unset):
        body (list[MT5Subscription] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MT5ResultListApiResponse]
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
    body:    list[MT5Subscription]  |     list[MT5Subscription]  |     list[MT5Subscription]  | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> MT5ResultListApiResponse | None:
    """ Update subscription records in bulk (plain array form)

     <br>
                Same operation and same response as the batch form: every record is addressed by its
                `id` and only the fields present in it are written. The two bulk routes are kept
                apart because the trade server accepts the records in two shapes; over the API both
                take the same JSON array and return the same result codes.

    <br>
                The response carries one result code per record, in request order. As in the batch
                form, a processed batch carries no `error` in the top-level envelope even when
                only part of it was applied, so read the code of every record.


    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: The operation may still be completed by the server
    (`X-Request-Outcome: unknown`): check its result before repeating it.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        body (list[MT5Subscription] | Unset):
        body (list[MT5Subscription] | Unset):
        body (list[MT5Subscription] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MT5ResultListApiResponse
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
    body:    list[MT5Subscription]  |     list[MT5Subscription]  |     list[MT5Subscription]  | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[MT5ResultListApiResponse]:
    """ Update subscription records in bulk (plain array form)

     <br>
                Same operation and same response as the batch form: every record is addressed by its
                `id` and only the fields present in it are written. The two bulk routes are kept
                apart because the trade server accepts the records in two shapes; over the API both
                take the same JSON array and return the same result codes.

    <br>
                The response carries one result code per record, in request order. As in the batch
                form, a processed batch carries no `error` in the top-level envelope even when
                only part of it was applied, so read the code of every record.


    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: The operation may still be completed by the server
    (`X-Request-Outcome: unknown`): check its result before repeating it.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        body (list[MT5Subscription] | Unset):
        body (list[MT5Subscription] | Unset):
        body (list[MT5Subscription] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MT5ResultListApiResponse]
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
    body:    list[MT5Subscription]  |     list[MT5Subscription]  |     list[MT5Subscription]  | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> MT5ResultListApiResponse | None:
    """ Update subscription records in bulk (plain array form)

     <br>
                Same operation and same response as the batch form: every record is addressed by its
                `id` and only the fields present in it are written. The two bulk routes are kept
                apart because the trade server accepts the records in two shapes; over the API both
                take the same JSON array and return the same result codes.

    <br>
                The response carries one result code per record, in request order. As in the batch
                form, a processed batch carries no `error` in the top-level envelope even when
                only part of it was applied, so read the code of every record.


    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: The operation may still be completed by the server
    (`X-Request-Outcome: unknown`): check its result before repeating it.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        body (list[MT5Subscription] | Unset):
        body (list[MT5Subscription] | Unset):
        body (list[MT5Subscription] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MT5ResultListApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
client=client,
body=body,
x_request_timeout=x_request_timeout,

    )).parsed
