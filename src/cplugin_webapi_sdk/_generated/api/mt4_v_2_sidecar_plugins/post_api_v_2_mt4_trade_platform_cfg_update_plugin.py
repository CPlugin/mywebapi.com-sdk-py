from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.boolean_api_response import BooleanApiResponse
from ...models.mt4_plugin_param import MT4PluginParam
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    *,
    body: MT4PluginParam | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_request_timeout, Unset):
        headers["X-Request-Timeout"] = str(x_request_timeout)




    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v2/MT4/{trade_platform}/CfgUpdatePlugin".format(trade_platform=quote(str(trade_platform), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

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
    body: MT4PluginParam | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[BooleanApiResponse]:
    """ Update plugin config

     Update the plugin configuration on the trade server.

    Server-side call to the platform's
    `CfgUpdatePlugin(ConPlugin cp, PluginCfg[] cfgs)`. Body is
    `MT4PluginParam` — the plugin metadata plus its parameter
    array. `Plugin.Reserved` and `Plugin.InfoReserved` may be omitted or null only when
    the manager account may read the plugin configuration; otherwise the update is refused with
    the `Validation` error (HTTP 200, the normal v2 envelope, no manager code) before
    anything is written, because it would overwrite the current blocks. That includes a manager that may
    configure plugins but not read them: the
    request must then send both blocks. Any array must carry exactly 62 and 32 integers
    respectively (an empty array is rejected). Returns a bare-bool envelope.

    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        body (MT4PluginParam | Unset): v2 record for an MT4 plugin together with its parameter set
            (sidecar-only).
            Mirrors the platform's `ConPluginParam`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BooleanApiResponse]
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
    body: MT4PluginParam | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> BooleanApiResponse | None:
    """ Update plugin config

     Update the plugin configuration on the trade server.

    Server-side call to the platform's
    `CfgUpdatePlugin(ConPlugin cp, PluginCfg[] cfgs)`. Body is
    `MT4PluginParam` — the plugin metadata plus its parameter
    array. `Plugin.Reserved` and `Plugin.InfoReserved` may be omitted or null only when
    the manager account may read the plugin configuration; otherwise the update is refused with
    the `Validation` error (HTTP 200, the normal v2 envelope, no manager code) before
    anything is written, because it would overwrite the current blocks. That includes a manager that may
    configure plugins but not read them: the
    request must then send both blocks. Any array must carry exactly 62 and 32 integers
    respectively (an empty array is rejected). Returns a bare-bool envelope.

    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        body (MT4PluginParam | Unset): v2 record for an MT4 plugin together with its parameter set
            (sidecar-only).
            Mirrors the platform's `ConPluginParam`.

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
x_request_timeout=x_request_timeout,

    ).parsed

async def asyncio_detailed(
    trade_platform: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: MT4PluginParam | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[BooleanApiResponse]:
    """ Update plugin config

     Update the plugin configuration on the trade server.

    Server-side call to the platform's
    `CfgUpdatePlugin(ConPlugin cp, PluginCfg[] cfgs)`. Body is
    `MT4PluginParam` — the plugin metadata plus its parameter
    array. `Plugin.Reserved` and `Plugin.InfoReserved` may be omitted or null only when
    the manager account may read the plugin configuration; otherwise the update is refused with
    the `Validation` error (HTTP 200, the normal v2 envelope, no manager code) before
    anything is written, because it would overwrite the current blocks. That includes a manager that may
    configure plugins but not read them: the
    request must then send both blocks. Any array must carry exactly 62 and 32 integers
    respectively (an empty array is rejected). Returns a bare-bool envelope.

    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        body (MT4PluginParam | Unset): v2 record for an MT4 plugin together with its parameter set
            (sidecar-only).
            Mirrors the platform's `ConPluginParam`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BooleanApiResponse]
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
    body: MT4PluginParam | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> BooleanApiResponse | None:
    """ Update plugin config

     Update the plugin configuration on the trade server.

    Server-side call to the platform's
    `CfgUpdatePlugin(ConPlugin cp, PluginCfg[] cfgs)`. Body is
    `MT4PluginParam` — the plugin metadata plus its parameter
    array. `Plugin.Reserved` and `Plugin.InfoReserved` may be omitted or null only when
    the manager account may read the plugin configuration; otherwise the update is refused with
    the `Validation` error (HTTP 200, the normal v2 envelope, no manager code) before
    anything is written, because it would overwrite the current blocks. That includes a manager that may
    configure plugins but not read them: the
    request must then send both blocks. Any array must carry exactly 62 and 32 integers
    respectively (an empty array is rejected). Returns a bare-bool envelope.

    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        body (MT4PluginParam | Unset): v2 record for an MT4 plugin together with its parameter set
            (sidecar-only).
            Mirrors the platform's `ConPluginParam`.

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
x_request_timeout=x_request_timeout,

    )).parsed
