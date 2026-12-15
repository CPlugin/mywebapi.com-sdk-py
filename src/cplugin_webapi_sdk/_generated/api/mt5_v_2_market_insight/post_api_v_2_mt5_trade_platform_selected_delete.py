from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.boolean_api_response import BooleanApiResponse
from ...models.mt5_selected_delete_request import MT5SelectedDeleteRequest
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    *,
    body:    MT5SelectedDeleteRequest  |     MT5SelectedDeleteRequest  |     MT5SelectedDeleteRequest  | Unset = UNSET,
    confirm: bool | Unset = False,
    x_request_timeout: float | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_request_timeout, Unset):
        headers["X-Request-Timeout"] = str(x_request_timeout)




    

    params: dict[str, Any] = {}

    params["confirm"] = confirm


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v2/MT5/{trade_platform}/SelectedDelete".format(trade_platform=quote(str(trade_platform), safe=""),),
        "params": params,
    }

    if isinstance(body, MT5SelectedDeleteRequest):
        
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/*+json"
    if isinstance(body, MT5SelectedDeleteRequest):
        
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, MT5SelectedDeleteRequest):
        
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json-patch+json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> BooleanApiResponse | None:
    if response.status_code == 200:
        response_200 = BooleanApiResponse.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[BooleanApiResponse]:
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
    body:    MT5SelectedDeleteRequest  |     MT5SelectedDeleteRequest  |     MT5SelectedDeleteRequest  | Unset = UNSET,
    confirm: bool | Unset = False,
    x_request_timeout: float | Unset = UNSET,

) -> Response[BooleanApiResponse]:
    """ Remove a symbol from the selected-symbol list

     <br>
                Removes one symbol either by its name or by its position in the list; give exactly one
    of
                the two. Removing a symbol that is not in the list fails with a platform error.

    <br>
                A symbol that has open orders or open positions cannot be removed while the manager
                application receives orders or positions — such symbols stay in the list and the call
                fails with a platform error.

    <br>
                The list belongs to the connection of the whole platform, not to the caller: every REST
                caller and every streaming subscriber of the platform reads the prices of these symbols,
                so a removal empties their feeds until the list is rebuilt. The call therefore requires
                `confirm=true` and, immediately after the removal, restores the list with every symbol
                the manager account may see — the same state a reconnect builds, so a successful call
                leaves no permanent change to the list. When the list cannot be restored, the call fails
                with an internal error instead of reporting success.


    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: The operation may still be completed by the server
    (`X-Request-Outcome: unknown`): check its result before repeating it.

    Args:
        trade_platform (UUID):
        confirm (bool | Unset):  Default: False.
        x_request_timeout (float | Unset):
        body (MT5SelectedDeleteRequest | Unset): Request body removing one symbol from the
            selected list, v2 write record.
        body (MT5SelectedDeleteRequest | Unset): Request body removing one symbol from the
            selected list, v2 write record.
        body (MT5SelectedDeleteRequest | Unset): Request body removing one symbol from the
            selected list, v2 write record.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BooleanApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
body=body,
confirm=confirm,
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
    body:    MT5SelectedDeleteRequest  |     MT5SelectedDeleteRequest  |     MT5SelectedDeleteRequest  | Unset = UNSET,
    confirm: bool | Unset = False,
    x_request_timeout: float | Unset = UNSET,

) -> BooleanApiResponse | None:
    """ Remove a symbol from the selected-symbol list

     <br>
                Removes one symbol either by its name or by its position in the list; give exactly one
    of
                the two. Removing a symbol that is not in the list fails with a platform error.

    <br>
                A symbol that has open orders or open positions cannot be removed while the manager
                application receives orders or positions — such symbols stay in the list and the call
                fails with a platform error.

    <br>
                The list belongs to the connection of the whole platform, not to the caller: every REST
                caller and every streaming subscriber of the platform reads the prices of these symbols,
                so a removal empties their feeds until the list is rebuilt. The call therefore requires
                `confirm=true` and, immediately after the removal, restores the list with every symbol
                the manager account may see — the same state a reconnect builds, so a successful call
                leaves no permanent change to the list. When the list cannot be restored, the call fails
                with an internal error instead of reporting success.


    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: The operation may still be completed by the server
    (`X-Request-Outcome: unknown`): check its result before repeating it.

    Args:
        trade_platform (UUID):
        confirm (bool | Unset):  Default: False.
        x_request_timeout (float | Unset):
        body (MT5SelectedDeleteRequest | Unset): Request body removing one symbol from the
            selected list, v2 write record.
        body (MT5SelectedDeleteRequest | Unset): Request body removing one symbol from the
            selected list, v2 write record.
        body (MT5SelectedDeleteRequest | Unset): Request body removing one symbol from the
            selected list, v2 write record.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BooleanApiResponse
     """


    return sync_detailed(
        trade_platform=trade_platform,
client=client,
body=body,
confirm=confirm,
x_request_timeout=x_request_timeout,

    ).parsed

async def asyncio_detailed(
    trade_platform: UUID,
    *,
    client: AuthenticatedClient | Client,
    body:    MT5SelectedDeleteRequest  |     MT5SelectedDeleteRequest  |     MT5SelectedDeleteRequest  | Unset = UNSET,
    confirm: bool | Unset = False,
    x_request_timeout: float | Unset = UNSET,

) -> Response[BooleanApiResponse]:
    """ Remove a symbol from the selected-symbol list

     <br>
                Removes one symbol either by its name or by its position in the list; give exactly one
    of
                the two. Removing a symbol that is not in the list fails with a platform error.

    <br>
                A symbol that has open orders or open positions cannot be removed while the manager
                application receives orders or positions — such symbols stay in the list and the call
                fails with a platform error.

    <br>
                The list belongs to the connection of the whole platform, not to the caller: every REST
                caller and every streaming subscriber of the platform reads the prices of these symbols,
                so a removal empties their feeds until the list is rebuilt. The call therefore requires
                `confirm=true` and, immediately after the removal, restores the list with every symbol
                the manager account may see — the same state a reconnect builds, so a successful call
                leaves no permanent change to the list. When the list cannot be restored, the call fails
                with an internal error instead of reporting success.


    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: The operation may still be completed by the server
    (`X-Request-Outcome: unknown`): check its result before repeating it.

    Args:
        trade_platform (UUID):
        confirm (bool | Unset):  Default: False.
        x_request_timeout (float | Unset):
        body (MT5SelectedDeleteRequest | Unset): Request body removing one symbol from the
            selected list, v2 write record.
        body (MT5SelectedDeleteRequest | Unset): Request body removing one symbol from the
            selected list, v2 write record.
        body (MT5SelectedDeleteRequest | Unset): Request body removing one symbol from the
            selected list, v2 write record.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BooleanApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
body=body,
confirm=confirm,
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
    body:    MT5SelectedDeleteRequest  |     MT5SelectedDeleteRequest  |     MT5SelectedDeleteRequest  | Unset = UNSET,
    confirm: bool | Unset = False,
    x_request_timeout: float | Unset = UNSET,

) -> BooleanApiResponse | None:
    """ Remove a symbol from the selected-symbol list

     <br>
                Removes one symbol either by its name or by its position in the list; give exactly one
    of
                the two. Removing a symbol that is not in the list fails with a platform error.

    <br>
                A symbol that has open orders or open positions cannot be removed while the manager
                application receives orders or positions — such symbols stay in the list and the call
                fails with a platform error.

    <br>
                The list belongs to the connection of the whole platform, not to the caller: every REST
                caller and every streaming subscriber of the platform reads the prices of these symbols,
                so a removal empties their feeds until the list is rebuilt. The call therefore requires
                `confirm=true` and, immediately after the removal, restores the list with every symbol
                the manager account may see — the same state a reconnect builds, so a successful call
                leaves no permanent change to the list. When the list cannot be restored, the call fails
                with an internal error instead of reporting success.


    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: The operation may still be completed by the server
    (`X-Request-Outcome: unknown`): check its result before repeating it.

    Args:
        trade_platform (UUID):
        confirm (bool | Unset):  Default: False.
        x_request_timeout (float | Unset):
        body (MT5SelectedDeleteRequest | Unset): Request body removing one symbol from the
            selected list, v2 write record.
        body (MT5SelectedDeleteRequest | Unset): Request body removing one symbol from the
            selected list, v2 write record.
        body (MT5SelectedDeleteRequest | Unset): Request body removing one symbol from the
            selected list, v2 write record.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BooleanApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
client=client,
body=body,
confirm=confirm,
x_request_timeout=x_request_timeout,

    )).parsed
