from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.mt5_geo_resolve_result_list_api_response import MT5GeoResolveResultListApiResponse
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    *,
    addresses: list[str],
    flags: int | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_request_timeout, Unset):
        headers["X-Request-Timeout"] = str(x_request_timeout)




    

    params: dict[str, Any] = {}

    json_addresses = addresses


    params["addresses"] = json_addresses

    params["flags"] = flags


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v2/MT5/{trade_platform}/GeoResolveBatch".format(trade_platform=quote(str(trade_platform), safe=""),),
        "params": params,
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | MT5GeoResolveResultListApiResponse | None:
    if response.status_code == 200:
        response_200 = MT5GeoResolveResultListApiResponse.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | MT5GeoResolveResultListApiResponse]:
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
    addresses: list[str],
    flags: int | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | MT5GeoResolveResultListApiResponse]:
    """ Describe a list of IP addresses

     Resolves several IPv4 and IPv6 addresses in one call. The entries of the answer follow the
    order of the request and each carries its own result code, so an address the platform could
    not resolve does not hide the outcome of the others: the answer as a whole is a success when
    at least one address was resolved and the platform reports a partial result.

    The flags choose which data is requested, exactly as for a single address. The record of a
    resolved address carries the IPv4 bounds of its range; the IPv6 bounds are not returned.

    **Timeout:** 10 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    Args:
        trade_platform (UUID):
        addresses (list[str]):
        flags (int | Unset):
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT5GeoResolveResultListApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
addresses=addresses,
flags=flags,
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
    addresses: list[str],
    flags: int | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Any | MT5GeoResolveResultListApiResponse | None:
    """ Describe a list of IP addresses

     Resolves several IPv4 and IPv6 addresses in one call. The entries of the answer follow the
    order of the request and each carries its own result code, so an address the platform could
    not resolve does not hide the outcome of the others: the answer as a whole is a success when
    at least one address was resolved and the platform reports a partial result.

    The flags choose which data is requested, exactly as for a single address. The record of a
    resolved address carries the IPv4 bounds of its range; the IPv6 bounds are not returned.

    **Timeout:** 10 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    Args:
        trade_platform (UUID):
        addresses (list[str]):
        flags (int | Unset):
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT5GeoResolveResultListApiResponse
     """


    return sync_detailed(
        trade_platform=trade_platform,
client=client,
addresses=addresses,
flags=flags,
x_request_timeout=x_request_timeout,

    ).parsed

async def asyncio_detailed(
    trade_platform: UUID,
    *,
    client: AuthenticatedClient | Client,
    addresses: list[str],
    flags: int | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | MT5GeoResolveResultListApiResponse]:
    """ Describe a list of IP addresses

     Resolves several IPv4 and IPv6 addresses in one call. The entries of the answer follow the
    order of the request and each carries its own result code, so an address the platform could
    not resolve does not hide the outcome of the others: the answer as a whole is a success when
    at least one address was resolved and the platform reports a partial result.

    The flags choose which data is requested, exactly as for a single address. The record of a
    resolved address carries the IPv4 bounds of its range; the IPv6 bounds are not returned.

    **Timeout:** 10 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    Args:
        trade_platform (UUID):
        addresses (list[str]):
        flags (int | Unset):
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT5GeoResolveResultListApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
addresses=addresses,
flags=flags,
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
    addresses: list[str],
    flags: int | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Any | MT5GeoResolveResultListApiResponse | None:
    """ Describe a list of IP addresses

     Resolves several IPv4 and IPv6 addresses in one call. The entries of the answer follow the
    order of the request and each carries its own result code, so an address the platform could
    not resolve does not hide the outcome of the others: the answer as a whole is a success when
    at least one address was resolved and the platform reports a partial result.

    The flags choose which data is requested, exactly as for a single address. The record of a
    resolved address carries the IPv4 bounds of its range; the IPv6 bounds are not returned.

    **Timeout:** 10 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    Args:
        trade_platform (UUID):
        addresses (list[str]):
        flags (int | Unset):
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT5GeoResolveResultListApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
client=client,
addresses=addresses,
flags=flags,
x_request_timeout=x_request_timeout,

    )).parsed
