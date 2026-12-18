from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.mt5_con_group_list_api_response import MT5ConGroupListApiResponse
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    mask: str,
    *,
    x_request_timeout: float | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_request_timeout, Unset):
        headers["X-Request-Timeout"] = str(x_request_timeout)




    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v2/MT5/{trade_platform}/GroupRequestArray/{mask}".format(trade_platform=quote(str(trade_platform), safe=""),mask=quote(str(mask), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | MT5ConGroupListApiResponse | None:
    if response.status_code == 200:
        response_200 = MT5ConGroupListApiResponse.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | MT5ConGroupListApiResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    trade_platform: UUID,
    mask: str,
    *,
    client: AuthenticatedClient | Client,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | MT5ConGroupListApiResponse]:
    r""" Groups by mask

     Returns the configuration of every group matching the mask. The mask takes full group
    names including the path (`demo\demoforex`), several names separated by commas, and
    the wildcards `*` (any value) and `!` (exclude), for example
    `demo*,!demoforex` — every group whose name starts with `demo` except
    `demoforex`.
    Every group is returned as its whole platform record, including the SMTP credentials of
    the mail reports server (`ReportsSMTPLogin`, `ReportsSMTPPass`), which are
    masked when the record is written to the service log.

    **Timeout:** 10 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    Args:
        trade_platform (UUID):
        mask (str):
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT5ConGroupListApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
mask=mask,
x_request_timeout=x_request_timeout,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    trade_platform: UUID,
    mask: str,
    *,
    client: AuthenticatedClient | Client,
    x_request_timeout: float | Unset = UNSET,

) -> Any | MT5ConGroupListApiResponse | None:
    r""" Groups by mask

     Returns the configuration of every group matching the mask. The mask takes full group
    names including the path (`demo\demoforex`), several names separated by commas, and
    the wildcards `*` (any value) and `!` (exclude), for example
    `demo*,!demoforex` — every group whose name starts with `demo` except
    `demoforex`.
    Every group is returned as its whole platform record, including the SMTP credentials of
    the mail reports server (`ReportsSMTPLogin`, `ReportsSMTPPass`), which are
    masked when the record is written to the service log.

    **Timeout:** 10 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    Args:
        trade_platform (UUID):
        mask (str):
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT5ConGroupListApiResponse
     """


    return sync_detailed(
        trade_platform=trade_platform,
mask=mask,
client=client,
x_request_timeout=x_request_timeout,

    ).parsed

async def asyncio_detailed(
    trade_platform: UUID,
    mask: str,
    *,
    client: AuthenticatedClient | Client,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | MT5ConGroupListApiResponse]:
    r""" Groups by mask

     Returns the configuration of every group matching the mask. The mask takes full group
    names including the path (`demo\demoforex`), several names separated by commas, and
    the wildcards `*` (any value) and `!` (exclude), for example
    `demo*,!demoforex` — every group whose name starts with `demo` except
    `demoforex`.
    Every group is returned as its whole platform record, including the SMTP credentials of
    the mail reports server (`ReportsSMTPLogin`, `ReportsSMTPPass`), which are
    masked when the record is written to the service log.

    **Timeout:** 10 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    Args:
        trade_platform (UUID):
        mask (str):
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT5ConGroupListApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
mask=mask,
x_request_timeout=x_request_timeout,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    trade_platform: UUID,
    mask: str,
    *,
    client: AuthenticatedClient | Client,
    x_request_timeout: float | Unset = UNSET,

) -> Any | MT5ConGroupListApiResponse | None:
    r""" Groups by mask

     Returns the configuration of every group matching the mask. The mask takes full group
    names including the path (`demo\demoforex`), several names separated by commas, and
    the wildcards `*` (any value) and `!` (exclude), for example
    `demo*,!demoforex` — every group whose name starts with `demo` except
    `demoforex`.
    Every group is returned as its whole platform record, including the SMTP credentials of
    the mail reports server (`ReportsSMTPLogin`, `ReportsSMTPPass`), which are
    masked when the record is written to the service log.

    **Timeout:** 10 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    Args:
        trade_platform (UUID):
        mask (str):
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT5ConGroupListApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
mask=mask,
client=client,
x_request_timeout=x_request_timeout,

    )).parsed
