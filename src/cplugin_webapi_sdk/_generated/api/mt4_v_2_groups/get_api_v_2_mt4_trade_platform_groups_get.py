from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.mt4_group_list_api_response import MT4GroupListApiResponse
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    *,
    x_request_timeout: float | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_request_timeout, Unset):
        headers["X-Request-Timeout"] = str(x_request_timeout)




    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v2/MT4/{trade_platform}/GroupsGet".format(trade_platform=quote(str(trade_platform), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> MT4GroupListApiResponse | None:
    if response.status_code == 200:
        response_200 = MT4GroupListApiResponse.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[MT4GroupListApiResponse]:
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
    x_request_timeout: float | Unset = UNSET,

) -> Response[MT4GroupListApiResponse]:
    """ List trading groups (cached)

     All trading groups configured on the MT4 server from the cached copy.

    Cached read. Each record is the complete group the platform holds: the mail-server
    settings including the SMTP password, the statement template path, the securities hash,
    the reserved blocks and the nested `SecGroups`/`SecMargins` tables (also served
    on their own by `GroupSecGroupsGet` and `GroupSecMarginsGet`). The answer can
    therefore contain the broker's SMTP credential: treat it as sensitive. Typical group counts
    are small (dozens), so no pagination is needed.

    **Timeout:** 10 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MT4GroupListApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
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
    x_request_timeout: float | Unset = UNSET,

) -> MT4GroupListApiResponse | None:
    """ List trading groups (cached)

     All trading groups configured on the MT4 server from the cached copy.

    Cached read. Each record is the complete group the platform holds: the mail-server
    settings including the SMTP password, the statement template path, the securities hash,
    the reserved blocks and the nested `SecGroups`/`SecMargins` tables (also served
    on their own by `GroupSecGroupsGet` and `GroupSecMarginsGet`). The answer can
    therefore contain the broker's SMTP credential: treat it as sensitive. Typical group counts
    are small (dozens), so no pagination is needed.

    **Timeout:** 10 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MT4GroupListApiResponse
     """


    return sync_detailed(
        trade_platform=trade_platform,
client=client,
x_request_timeout=x_request_timeout,

    ).parsed

async def asyncio_detailed(
    trade_platform: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_request_timeout: float | Unset = UNSET,

) -> Response[MT4GroupListApiResponse]:
    """ List trading groups (cached)

     All trading groups configured on the MT4 server from the cached copy.

    Cached read. Each record is the complete group the platform holds: the mail-server
    settings including the SMTP password, the statement template path, the securities hash,
    the reserved blocks and the nested `SecGroups`/`SecMargins` tables (also served
    on their own by `GroupSecGroupsGet` and `GroupSecMarginsGet`). The answer can
    therefore contain the broker's SMTP credential: treat it as sensitive. Typical group counts
    are small (dozens), so no pagination is needed.

    **Timeout:** 10 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MT4GroupListApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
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
    x_request_timeout: float | Unset = UNSET,

) -> MT4GroupListApiResponse | None:
    """ List trading groups (cached)

     All trading groups configured on the MT4 server from the cached copy.

    Cached read. Each record is the complete group the platform holds: the mail-server
    settings including the SMTP password, the statement template path, the securities hash,
    the reserved blocks and the nested `SecGroups`/`SecMargins` tables (also served
    on their own by `GroupSecGroupsGet` and `GroupSecMarginsGet`). The answer can
    therefore contain the broker's SMTP credential: treat it as sensitive. Typical group counts
    are small (dozens), so no pagination is needed.

    **Timeout:** 10 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MT4GroupListApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
client=client,
x_request_timeout=x_request_timeout,

    )).parsed
