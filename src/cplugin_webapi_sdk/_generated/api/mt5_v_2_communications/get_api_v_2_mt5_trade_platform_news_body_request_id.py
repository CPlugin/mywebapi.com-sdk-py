from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.mt5_news_api_response import MT5NewsApiResponse
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    id: int,
    *,
    x_request_timeout: float | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_request_timeout, Unset):
        headers["X-Request-Timeout"] = str(x_request_timeout)




    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v2/MT5/{trade_platform}/NewsBodyRequest/{id}".format(trade_platform=quote(str(trade_platform), safe=""),id=quote(str(id), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | MT5NewsApiResponse | None:
    if response.status_code == 200:
        response_200 = MT5NewsApiResponse.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | MT5NewsApiResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    trade_platform: UUID,
    id: int,
    *,
    client: AuthenticatedClient | Client,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | MT5NewsApiResponse]:
    """ Read a news item with its body

     Fetches the whole news item — subject, category, time, language, flags and body — from the
    trade server. The list route returns headers alone, so this is the call that carries the body.

    The identifier is the one the server assigned to the news item, as returned by the list
    route. An identifier the server does not know is answered with the platform error that
    explains it.

    **Timeout:** 10 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    Args:
        trade_platform (UUID):
        id (int): A whole number up to 18446744073709551615. A JavaScript client, or any reader
            that parses JSON numbers as 64-bit floating point, is exact only up to 9007199254740991
            (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT5NewsApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
id=id,
x_request_timeout=x_request_timeout,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    trade_platform: UUID,
    id: int,
    *,
    client: AuthenticatedClient | Client,
    x_request_timeout: float | Unset = UNSET,

) -> Any | MT5NewsApiResponse | None:
    """ Read a news item with its body

     Fetches the whole news item — subject, category, time, language, flags and body — from the
    trade server. The list route returns headers alone, so this is the call that carries the body.

    The identifier is the one the server assigned to the news item, as returned by the list
    route. An identifier the server does not know is answered with the platform error that
    explains it.

    **Timeout:** 10 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    Args:
        trade_platform (UUID):
        id (int): A whole number up to 18446744073709551615. A JavaScript client, or any reader
            that parses JSON numbers as 64-bit floating point, is exact only up to 9007199254740991
            (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT5NewsApiResponse
     """


    return sync_detailed(
        trade_platform=trade_platform,
id=id,
client=client,
x_request_timeout=x_request_timeout,

    ).parsed

async def asyncio_detailed(
    trade_platform: UUID,
    id: int,
    *,
    client: AuthenticatedClient | Client,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | MT5NewsApiResponse]:
    """ Read a news item with its body

     Fetches the whole news item — subject, category, time, language, flags and body — from the
    trade server. The list route returns headers alone, so this is the call that carries the body.

    The identifier is the one the server assigned to the news item, as returned by the list
    route. An identifier the server does not know is answered with the platform error that
    explains it.

    **Timeout:** 10 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    Args:
        trade_platform (UUID):
        id (int): A whole number up to 18446744073709551615. A JavaScript client, or any reader
            that parses JSON numbers as 64-bit floating point, is exact only up to 9007199254740991
            (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT5NewsApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
id=id,
x_request_timeout=x_request_timeout,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    trade_platform: UUID,
    id: int,
    *,
    client: AuthenticatedClient | Client,
    x_request_timeout: float | Unset = UNSET,

) -> Any | MT5NewsApiResponse | None:
    """ Read a news item with its body

     Fetches the whole news item — subject, category, time, language, flags and body — from the
    trade server. The list route returns headers alone, so this is the call that carries the body.

    The identifier is the one the server assigned to the news item, as returned by the list
    route. An identifier the server does not know is answered with the platform error that
    explains it.

    **Timeout:** 10 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    Args:
        trade_platform (UUID):
        id (int): A whole number up to 18446744073709551615. A JavaScript client, or any reader
            that parses JSON numbers as 64-bit floating point, is exact only up to 9007199254740991
            (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT5NewsApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
id=id,
client=client,
x_request_timeout=x_request_timeout,

    )).parsed
