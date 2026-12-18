from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.mt5_order_list_api_response import MT5OrderListApiResponse
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    trade_platform: UUID,
    login: int,
    *,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    offset: int | Unset = 0,
    total: int | Unset = 100,
    x_request_timeout: float | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_request_timeout, Unset):
        headers["X-Request-Timeout"] = str(x_request_timeout)




    

    params: dict[str, Any] = {}

    json_from_: str | Unset = UNSET
    if not isinstance(from_, Unset):
        json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to: str | Unset = UNSET
    if not isinstance(to, Unset):
        json_to = to.isoformat()
    params["to"] = json_to

    params["offset"] = offset

    params["total"] = total


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v2/MT5/{trade_platform}/HistoryRequestPage/{login}".format(trade_platform=quote(str(trade_platform), safe=""),login=quote(str(login), safe=""),),
        "params": params,
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | MT5OrderListApiResponse | None:
    if response.status_code == 200:
        response_200 = MT5OrderListApiResponse.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | MT5OrderListApiResponse]:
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
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    offset: int | Unset = 0,
    total: int | Unset = 100,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | MT5OrderListApiResponse]:
    """ One page of the order history of an account

     Returns a slice of the history orders of the account, read from the server. The window and
    the slice are given in the query; an omitted window means the whole history. The page may
    be shorter than `total` at the end of the range — walk it by adding the returned count
    to `offset`.
    `total` is at most 5,000 and `from` must not be later than `to`.

    **Timeout:** 30 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    Args:
        trade_platform (UUID):
        login (int): A whole number up to 18446744073709551615. A JavaScript client, or any reader
            that parses JSON numbers as 64-bit floating point, is exact only up to 9007199254740991
            (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
        offset (int | Unset):  Default: 0.
        total (int | Unset):  Default: 100.
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT5OrderListApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
login=login,
from_=from_,
to=to,
offset=offset,
total=total,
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
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    offset: int | Unset = 0,
    total: int | Unset = 100,
    x_request_timeout: float | Unset = UNSET,

) -> Any | MT5OrderListApiResponse | None:
    """ One page of the order history of an account

     Returns a slice of the history orders of the account, read from the server. The window and
    the slice are given in the query; an omitted window means the whole history. The page may
    be shorter than `total` at the end of the range — walk it by adding the returned count
    to `offset`.
    `total` is at most 5,000 and `from` must not be later than `to`.

    **Timeout:** 30 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    Args:
        trade_platform (UUID):
        login (int): A whole number up to 18446744073709551615. A JavaScript client, or any reader
            that parses JSON numbers as 64-bit floating point, is exact only up to 9007199254740991
            (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
        offset (int | Unset):  Default: 0.
        total (int | Unset):  Default: 100.
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT5OrderListApiResponse
     """


    return sync_detailed(
        trade_platform=trade_platform,
login=login,
client=client,
from_=from_,
to=to,
offset=offset,
total=total,
x_request_timeout=x_request_timeout,

    ).parsed

async def asyncio_detailed(
    trade_platform: UUID,
    login: int,
    *,
    client: AuthenticatedClient | Client,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    offset: int | Unset = 0,
    total: int | Unset = 100,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | MT5OrderListApiResponse]:
    """ One page of the order history of an account

     Returns a slice of the history orders of the account, read from the server. The window and
    the slice are given in the query; an omitted window means the whole history. The page may
    be shorter than `total` at the end of the range — walk it by adding the returned count
    to `offset`.
    `total` is at most 5,000 and `from` must not be later than `to`.

    **Timeout:** 30 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    Args:
        trade_platform (UUID):
        login (int): A whole number up to 18446744073709551615. A JavaScript client, or any reader
            that parses JSON numbers as 64-bit floating point, is exact only up to 9007199254740991
            (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
        offset (int | Unset):  Default: 0.
        total (int | Unset):  Default: 100.
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT5OrderListApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
login=login,
from_=from_,
to=to,
offset=offset,
total=total,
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
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    offset: int | Unset = 0,
    total: int | Unset = 100,
    x_request_timeout: float | Unset = UNSET,

) -> Any | MT5OrderListApiResponse | None:
    """ One page of the order history of an account

     Returns a slice of the history orders of the account, read from the server. The window and
    the slice are given in the query; an omitted window means the whole history. The page may
    be shorter than `total` at the end of the range — walk it by adding the returned count
    to `offset`.
    `total` is at most 5,000 and `from` must not be later than `to`.

    **Timeout:** 30 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    Args:
        trade_platform (UUID):
        login (int): A whole number up to 18446744073709551615. A JavaScript client, or any reader
            that parses JSON numbers as 64-bit floating point, is exact only up to 9007199254740991
            (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
        offset (int | Unset):  Default: 0.
        total (int | Unset):  Default: 100.
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT5OrderListApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
login=login,
client=client,
from_=from_,
to=to,
offset=offset,
total=total,
x_request_timeout=x_request_timeout,

    )).parsed
