from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.mt5_exposure_list_api_response import MT5ExposureListApiResponse
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    *,
    currency: str | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_request_timeout, Unset):
        headers["X-Request-Timeout"] = str(x_request_timeout)




    

    params: dict[str, Any] = {}

    params["currency"] = currency


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v2/MT5/{trade_platform}/ExposureGetAll".format(trade_platform=quote(str(trade_platform), safe=""),),
        "params": params,
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | MT5ExposureListApiResponse | None:
    if response.status_code == 200:
        response_200 = MT5ExposureListApiResponse.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | MT5ExposureListApiResponse]:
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
    currency: str | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | MT5ExposureListApiResponse]:
    """ Exposure of the company for every asset

     Returns the whole exposure table: one record per asset with the volume the clients hold,
    the volume the company holds on its hedging account and the conversion rate of the net
    total. The table ends with the net total record, which carries an empty asset name. Every record
    carries the currency its net
    total is expressed in. Pass `currency` to read in another currency without changing the
    setting of the platform: concurrent reads and changes of the currency of one platform are
    served one at a time, so the figures always match the currency named in the answer; a request
    that waits too long for its turn is answered as busy and may be repeated.

    **Timeout:** 30 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    Args:
        trade_platform (UUID):
        currency (str | Unset):
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT5ExposureListApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
currency=currency,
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
    currency: str | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Any | MT5ExposureListApiResponse | None:
    """ Exposure of the company for every asset

     Returns the whole exposure table: one record per asset with the volume the clients hold,
    the volume the company holds on its hedging account and the conversion rate of the net
    total. The table ends with the net total record, which carries an empty asset name. Every record
    carries the currency its net
    total is expressed in. Pass `currency` to read in another currency without changing the
    setting of the platform: concurrent reads and changes of the currency of one platform are
    served one at a time, so the figures always match the currency named in the answer; a request
    that waits too long for its turn is answered as busy and may be repeated.

    **Timeout:** 30 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    Args:
        trade_platform (UUID):
        currency (str | Unset):
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT5ExposureListApiResponse
     """


    return sync_detailed(
        trade_platform=trade_platform,
client=client,
currency=currency,
x_request_timeout=x_request_timeout,

    ).parsed

async def asyncio_detailed(
    trade_platform: UUID,
    *,
    client: AuthenticatedClient | Client,
    currency: str | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | MT5ExposureListApiResponse]:
    """ Exposure of the company for every asset

     Returns the whole exposure table: one record per asset with the volume the clients hold,
    the volume the company holds on its hedging account and the conversion rate of the net
    total. The table ends with the net total record, which carries an empty asset name. Every record
    carries the currency its net
    total is expressed in. Pass `currency` to read in another currency without changing the
    setting of the platform: concurrent reads and changes of the currency of one platform are
    served one at a time, so the figures always match the currency named in the answer; a request
    that waits too long for its turn is answered as busy and may be repeated.

    **Timeout:** 30 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    Args:
        trade_platform (UUID):
        currency (str | Unset):
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT5ExposureListApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
currency=currency,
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
    currency: str | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Any | MT5ExposureListApiResponse | None:
    """ Exposure of the company for every asset

     Returns the whole exposure table: one record per asset with the volume the clients hold,
    the volume the company holds on its hedging account and the conversion rate of the net
    total. The table ends with the net total record, which carries an empty asset name. Every record
    carries the currency its net
    total is expressed in. Pass `currency` to read in another currency without changing the
    setting of the platform: concurrent reads and changes of the currency of one platform are
    served one at a time, so the figures always match the currency named in the answer; a request
    that waits too long for its turn is answered as busy and may be repeated.

    **Timeout:** 30 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    Args:
        trade_platform (UUID):
        currency (str | Unset):
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT5ExposureListApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
client=client,
currency=currency,
x_request_timeout=x_request_timeout,

    )).parsed
