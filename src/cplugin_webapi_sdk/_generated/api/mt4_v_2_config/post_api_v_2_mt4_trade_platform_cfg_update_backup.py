from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.mt4_backup import MT4Backup
from ...models.mt4_backup_api_response import MT4BackupApiResponse
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    *,
    body: MT4Backup | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_request_timeout, Unset):
        headers["X-Request-Timeout"] = str(x_request_timeout)


    if not isinstance(x_mt4_text_encoding, Unset):
        headers["X-MT4-Text-Encoding"] = x_mt4_text_encoding



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v2/MT4/{trade_platform}/CfgUpdateBackup".format(trade_platform=quote(str(trade_platform), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | MT4BackupApiResponse | None:
    if response.status_code == 200:
        response_200 = MT4BackupApiResponse.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | MT4BackupApiResponse]:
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
    body: MT4Backup | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Response[Any | MT4BackupApiResponse]:
    r""" Update backup config

     Update server backup configuration.

    Asks the trade server directly. Reads the current `ConBackup`, overlays
    the fields in `MT4Backup` onto it, and writes back via
    `CfgUpdateBackup`. Two classes of preserved fields:
    <list type=\"bullet\"><item><b>Slave-server credential</b> — `WatchPassword` stays
            whatever the platform read live. The body may carry the field, but this call
            never writes it; send a new value by changing the configuration on the trade
            server itself.</item><item><b>Last-completion timestamps</b> — `FullBackupLastTime`,
            `ArchiveLastTime`, `ExportLastTime`, `WatchTimestamp`.
            Server-derived runtime state that clients must not overwrite.</item></list>
    Echoes the merged `MT4Backup` in the response.

    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    **Text encoding (MT4 v2):** send `X-MT4-Text-Encoding` to choose how this call's 8-bit native
    strings are interpreted; without it the trade platform connection's configured codec applies. The
    choice is request-scoped and never changes another caller's answer or the connection. One answer
    decodes with one codec only: a value written by a caller under a different encoding may come back
    distorted — wrong but valid characters, or U+FFFD where its bytes are invalid in the chosen codec. A
    partial update encodes only the fields it carries and leaves every other native field byte-for-byte
    untouched.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.
        body (MT4Backup | Unset): Backup configuration of the MT4 server: every member of the
            platform's
            `ConBackup`, including the slave-server password. Enumerations are
            returned as their names.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT4BackupApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
body=body,
x_request_timeout=x_request_timeout,
x_mt4_text_encoding=x_mt4_text_encoding,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    trade_platform: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: MT4Backup | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Any | MT4BackupApiResponse | None:
    r""" Update backup config

     Update server backup configuration.

    Asks the trade server directly. Reads the current `ConBackup`, overlays
    the fields in `MT4Backup` onto it, and writes back via
    `CfgUpdateBackup`. Two classes of preserved fields:
    <list type=\"bullet\"><item><b>Slave-server credential</b> — `WatchPassword` stays
            whatever the platform read live. The body may carry the field, but this call
            never writes it; send a new value by changing the configuration on the trade
            server itself.</item><item><b>Last-completion timestamps</b> — `FullBackupLastTime`,
            `ArchiveLastTime`, `ExportLastTime`, `WatchTimestamp`.
            Server-derived runtime state that clients must not overwrite.</item></list>
    Echoes the merged `MT4Backup` in the response.

    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    **Text encoding (MT4 v2):** send `X-MT4-Text-Encoding` to choose how this call's 8-bit native
    strings are interpreted; without it the trade platform connection's configured codec applies. The
    choice is request-scoped and never changes another caller's answer or the connection. One answer
    decodes with one codec only: a value written by a caller under a different encoding may come back
    distorted — wrong but valid characters, or U+FFFD where its bytes are invalid in the chosen codec. A
    partial update encodes only the fields it carries and leaves every other native field byte-for-byte
    untouched.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.
        body (MT4Backup | Unset): Backup configuration of the MT4 server: every member of the
            platform's
            `ConBackup`, including the slave-server password. Enumerations are
            returned as their names.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT4BackupApiResponse
     """


    return sync_detailed(
        trade_platform=trade_platform,
client=client,
body=body,
x_request_timeout=x_request_timeout,
x_mt4_text_encoding=x_mt4_text_encoding,

    ).parsed

async def asyncio_detailed(
    trade_platform: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: MT4Backup | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Response[Any | MT4BackupApiResponse]:
    r""" Update backup config

     Update server backup configuration.

    Asks the trade server directly. Reads the current `ConBackup`, overlays
    the fields in `MT4Backup` onto it, and writes back via
    `CfgUpdateBackup`. Two classes of preserved fields:
    <list type=\"bullet\"><item><b>Slave-server credential</b> — `WatchPassword` stays
            whatever the platform read live. The body may carry the field, but this call
            never writes it; send a new value by changing the configuration on the trade
            server itself.</item><item><b>Last-completion timestamps</b> — `FullBackupLastTime`,
            `ArchiveLastTime`, `ExportLastTime`, `WatchTimestamp`.
            Server-derived runtime state that clients must not overwrite.</item></list>
    Echoes the merged `MT4Backup` in the response.

    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    **Text encoding (MT4 v2):** send `X-MT4-Text-Encoding` to choose how this call's 8-bit native
    strings are interpreted; without it the trade platform connection's configured codec applies. The
    choice is request-scoped and never changes another caller's answer or the connection. One answer
    decodes with one codec only: a value written by a caller under a different encoding may come back
    distorted — wrong but valid characters, or U+FFFD where its bytes are invalid in the chosen codec. A
    partial update encodes only the fields it carries and leaves every other native field byte-for-byte
    untouched.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.
        body (MT4Backup | Unset): Backup configuration of the MT4 server: every member of the
            platform's
            `ConBackup`, including the slave-server password. Enumerations are
            returned as their names.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT4BackupApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
body=body,
x_request_timeout=x_request_timeout,
x_mt4_text_encoding=x_mt4_text_encoding,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    trade_platform: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: MT4Backup | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Any | MT4BackupApiResponse | None:
    r""" Update backup config

     Update server backup configuration.

    Asks the trade server directly. Reads the current `ConBackup`, overlays
    the fields in `MT4Backup` onto it, and writes back via
    `CfgUpdateBackup`. Two classes of preserved fields:
    <list type=\"bullet\"><item><b>Slave-server credential</b> — `WatchPassword` stays
            whatever the platform read live. The body may carry the field, but this call
            never writes it; send a new value by changing the configuration on the trade
            server itself.</item><item><b>Last-completion timestamps</b> — `FullBackupLastTime`,
            `ArchiveLastTime`, `ExportLastTime`, `WatchTimestamp`.
            Server-derived runtime state that clients must not overwrite.</item></list>
    Echoes the merged `MT4Backup` in the response.

    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    **Text encoding (MT4 v2):** send `X-MT4-Text-Encoding` to choose how this call's 8-bit native
    strings are interpreted; without it the trade platform connection's configured codec applies. The
    choice is request-scoped and never changes another caller's answer or the connection. One answer
    decodes with one codec only: a value written by a caller under a different encoding may come back
    distorted — wrong but valid characters, or U+FFFD where its bytes are invalid in the chosen codec. A
    partial update encodes only the fields it carries and leaves every other native field byte-for-byte
    untouched.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.
        body (MT4Backup | Unset): Backup configuration of the MT4 server: every member of the
            platform's
            `ConBackup`, including the slave-server password. Enumerations are
            returned as their names.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT4BackupApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
client=client,
body=body,
x_request_timeout=x_request_timeout,
x_mt4_text_encoding=x_mt4_text_encoding,

    )).parsed
