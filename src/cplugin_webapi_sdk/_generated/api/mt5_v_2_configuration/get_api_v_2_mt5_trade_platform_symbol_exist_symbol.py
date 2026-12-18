from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.mt5_symbol_exist_result_api_response import MT5SymbolExistResultApiResponse
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    symbol: str,
    *,
    group: str,
    x_request_timeout: float | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_request_timeout, Unset):
        headers["X-Request-Timeout"] = str(x_request_timeout)




    

    params: dict[str, Any] = {}

    params["group"] = group


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v2/MT5/{trade_platform}/SymbolExist/{symbol}".format(trade_platform=quote(str(trade_platform), safe=""),symbol=quote(str(symbol), safe=""),),
        "params": params,
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | MT5SymbolExistResultApiResponse | None:
    if response.status_code == 200:
        response_200 = MT5SymbolExistResultApiResponse.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | MT5SymbolExistResultApiResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    trade_platform: UUID,
    symbol: str,
    *,
    client: AuthenticatedClient | Client,
    group: str,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | MT5SymbolExistResultApiResponse]:
    """ Check whether a group allows a symbol

     <br>
                Checks whether the settings of the given client group allow working with the given
    symbol,
                and returns both the answer and the platform code it came with: the symbol is available
    when
                the code is the platform success code.

    <br>
                Both the symbol record and the group record are read from the trade server first; a read
                that fails is answered with its platform code instead of the check result. The call
    changes
                nothing.


    **Timeout:** 10 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    Args:
        trade_platform (UUID):
        symbol (str):
        group (str):
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT5SymbolExistResultApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
symbol=symbol,
group=group,
x_request_timeout=x_request_timeout,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    trade_platform: UUID,
    symbol: str,
    *,
    client: AuthenticatedClient | Client,
    group: str,
    x_request_timeout: float | Unset = UNSET,

) -> Any | MT5SymbolExistResultApiResponse | None:
    """ Check whether a group allows a symbol

     <br>
                Checks whether the settings of the given client group allow working with the given
    symbol,
                and returns both the answer and the platform code it came with: the symbol is available
    when
                the code is the platform success code.

    <br>
                Both the symbol record and the group record are read from the trade server first; a read
                that fails is answered with its platform code instead of the check result. The call
    changes
                nothing.


    **Timeout:** 10 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    Args:
        trade_platform (UUID):
        symbol (str):
        group (str):
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT5SymbolExistResultApiResponse
     """


    return sync_detailed(
        trade_platform=trade_platform,
symbol=symbol,
client=client,
group=group,
x_request_timeout=x_request_timeout,

    ).parsed

async def asyncio_detailed(
    trade_platform: UUID,
    symbol: str,
    *,
    client: AuthenticatedClient | Client,
    group: str,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | MT5SymbolExistResultApiResponse]:
    """ Check whether a group allows a symbol

     <br>
                Checks whether the settings of the given client group allow working with the given
    symbol,
                and returns both the answer and the platform code it came with: the symbol is available
    when
                the code is the platform success code.

    <br>
                Both the symbol record and the group record are read from the trade server first; a read
                that fails is answered with its platform code instead of the check result. The call
    changes
                nothing.


    **Timeout:** 10 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    Args:
        trade_platform (UUID):
        symbol (str):
        group (str):
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT5SymbolExistResultApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
symbol=symbol,
group=group,
x_request_timeout=x_request_timeout,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    trade_platform: UUID,
    symbol: str,
    *,
    client: AuthenticatedClient | Client,
    group: str,
    x_request_timeout: float | Unset = UNSET,

) -> Any | MT5SymbolExistResultApiResponse | None:
    """ Check whether a group allows a symbol

     <br>
                Checks whether the settings of the given client group allow working with the given
    symbol,
                and returns both the answer and the platform code it came with: the symbol is available
    when
                the code is the platform success code.

    <br>
                Both the symbol record and the group record are read from the trade server first; a read
                that fails is answered with its platform code instead of the check result. The call
    changes
                nothing.


    **Timeout:** 10 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    Args:
        trade_platform (UUID):
        symbol (str):
        group (str):
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT5SymbolExistResultApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
symbol=symbol,
client=client,
group=group,
x_request_timeout=x_request_timeout,

    )).parsed
