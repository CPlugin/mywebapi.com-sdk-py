from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.mt5_online_page_api_response import MT5OnlinePageApiResponse
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    *,
    from_: int | Unset = UNSET,
    count: int | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_request_timeout, Unset):
        headers["X-Request-Timeout"] = str(x_request_timeout)




    

    params: dict[str, Any] = {}

    params["from"] = from_

    params["count"] = count


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v2/MT5/{trade_platform}/OnlineRequest".format(trade_platform=quote(str(trade_platform), safe=""),),
        "params": params,
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | MT5OnlinePageApiResponse | None:
    if response.status_code == 200:
        response_200 = MT5OnlinePageApiResponse.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | MT5OnlinePageApiResponse]:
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
    from_: int | Unset = UNSET,
    count: int | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | MT5OnlinePageApiResponse]:
    """ Read the live connection list of the trade server

     <br>
                Returns the connections of every type the trade server currently holds — client
                terminals, mobile applications, manager terminals and API clients — except the
    platform's
                own server-to-server links, which are not part of the list.

    <br>
                The window is positional: `from` is the position it starts at and `count` its
                size. The list is live and shifts while it is read, so a repeated call may return
    entries
                that moved between pages; read the whole list in one pass when consistency matters more
                than the page size. `total` in the answer is the connection count at the moment of
                the request — a list shorter than `total` means the window ended, not that the
                remaining positions are empty.


    **Timeout:** 30 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    Args:
        trade_platform (UUID):
        from_ (int | Unset):
        count (int | Unset):
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT5OnlinePageApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
from_=from_,
count=count,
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
    from_: int | Unset = UNSET,
    count: int | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Any | MT5OnlinePageApiResponse | None:
    """ Read the live connection list of the trade server

     <br>
                Returns the connections of every type the trade server currently holds — client
                terminals, mobile applications, manager terminals and API clients — except the
    platform's
                own server-to-server links, which are not part of the list.

    <br>
                The window is positional: `from` is the position it starts at and `count` its
                size. The list is live and shifts while it is read, so a repeated call may return
    entries
                that moved between pages; read the whole list in one pass when consistency matters more
                than the page size. `total` in the answer is the connection count at the moment of
                the request — a list shorter than `total` means the window ended, not that the
                remaining positions are empty.


    **Timeout:** 30 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    Args:
        trade_platform (UUID):
        from_ (int | Unset):
        count (int | Unset):
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT5OnlinePageApiResponse
     """


    return sync_detailed(
        trade_platform=trade_platform,
client=client,
from_=from_,
count=count,
x_request_timeout=x_request_timeout,

    ).parsed

async def asyncio_detailed(
    trade_platform: UUID,
    *,
    client: AuthenticatedClient | Client,
    from_: int | Unset = UNSET,
    count: int | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | MT5OnlinePageApiResponse]:
    """ Read the live connection list of the trade server

     <br>
                Returns the connections of every type the trade server currently holds — client
                terminals, mobile applications, manager terminals and API clients — except the
    platform's
                own server-to-server links, which are not part of the list.

    <br>
                The window is positional: `from` is the position it starts at and `count` its
                size. The list is live and shifts while it is read, so a repeated call may return
    entries
                that moved between pages; read the whole list in one pass when consistency matters more
                than the page size. `total` in the answer is the connection count at the moment of
                the request — a list shorter than `total` means the window ended, not that the
                remaining positions are empty.


    **Timeout:** 30 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    Args:
        trade_platform (UUID):
        from_ (int | Unset):
        count (int | Unset):
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT5OnlinePageApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
from_=from_,
count=count,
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
    from_: int | Unset = UNSET,
    count: int | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Any | MT5OnlinePageApiResponse | None:
    """ Read the live connection list of the trade server

     <br>
                Returns the connections of every type the trade server currently holds — client
                terminals, mobile applications, manager terminals and API clients — except the
    platform's
                own server-to-server links, which are not part of the list.

    <br>
                The window is positional: `from` is the position it starts at and `count` its
                size. The list is live and shifts while it is read, so a repeated call may return
    entries
                that moved between pages; read the whole list in one pass when consistency matters more
                than the page size. `total` in the answer is the connection count at the moment of
                the request — a list shorter than `total` means the window ended, not that the
                remaining positions are empty.


    **Timeout:** 30 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    Args:
        trade_platform (UUID):
        from_ (int | Unset):
        count (int | Unset):
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT5OnlinePageApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
client=client,
from_=from_,
count=count,
x_request_timeout=x_request_timeout,

    )).parsed
