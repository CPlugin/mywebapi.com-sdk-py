from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.mt4_user_list_api_response import MT4UserListApiResponse
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    file: str,
    *,
    request: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_request_timeout, Unset):
        headers["X-Request-Timeout"] = str(x_request_timeout)


    if not isinstance(x_mt4_text_encoding, Unset):
        headers["X-MT4-Text-Encoding"] = x_mt4_text_encoding



    

    params: dict[str, Any] = {}

    params["request"] = request

    params["limit"] = limit


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v2/MT4/{trade_platform}/BackupRequestUsers/{file}".format(trade_platform=quote(str(trade_platform), safe=""),file=quote(str(file), safe=""),),
        "params": params,
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | MT4UserListApiResponse | None:
    if response.status_code == 200:
        response_200 = MT4UserListApiResponse.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | MT4UserListApiResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    trade_platform: UUID,
    file: str,
    *,
    client: AuthenticatedClient | Client,
    request: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Response[Any | MT4UserListApiResponse]:
    """ Read users from backup

     Read user records out of a backup file (does NOT restore — read-only).

    Server-side call to the platform's
    `BackupRequestUsers(string file, string request)`. The platform
    extracts records from the named backup file but does NOT write
    them back to the live DB — that is `BackupRestoreUsers`, a
    separate and destructive call (see MT4 v2 :: Backup (destructive)).
    <br>
    Use `BackupInfoUsers` first to discover valid
    file names. The optional `request` query
    is a server-defined filter string; empty string returns all users.
    <br><b>Heavy operation:</b> backup files can contain millions of
    records — the platform returns the full set in one shot. The
    optional `limit` query truncates the response server-side
    (default 10000, max 100000). The platform still loads the full
    file regardless of limit — limit only caps the JSON response size.


    **Timeout:** 30 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    **Text encoding (MT4 v2):** send `X-MT4-Text-Encoding` to choose how this call's 8-bit native
    strings are interpreted; without it the trade platform connection's configured codec applies. The
    choice is request-scoped and never changes another caller's answer or the connection. One answer
    decodes with one codec only: a value written by a caller under a different encoding may come back
    distorted — wrong but valid characters, or U+FFFD where its bytes are invalid in the chosen codec. A
    partial update encodes only the fields it carries and leaves every other native field byte-for-byte
    untouched.

    Args:
        trade_platform (UUID):
        file (str):
        request (str | Unset):
        limit (int | Unset):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT4UserListApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
file=file,
request=request,
limit=limit,
x_request_timeout=x_request_timeout,
x_mt4_text_encoding=x_mt4_text_encoding,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    trade_platform: UUID,
    file: str,
    *,
    client: AuthenticatedClient | Client,
    request: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Any | MT4UserListApiResponse | None:
    """ Read users from backup

     Read user records out of a backup file (does NOT restore — read-only).

    Server-side call to the platform's
    `BackupRequestUsers(string file, string request)`. The platform
    extracts records from the named backup file but does NOT write
    them back to the live DB — that is `BackupRestoreUsers`, a
    separate and destructive call (see MT4 v2 :: Backup (destructive)).
    <br>
    Use `BackupInfoUsers` first to discover valid
    file names. The optional `request` query
    is a server-defined filter string; empty string returns all users.
    <br><b>Heavy operation:</b> backup files can contain millions of
    records — the platform returns the full set in one shot. The
    optional `limit` query truncates the response server-side
    (default 10000, max 100000). The platform still loads the full
    file regardless of limit — limit only caps the JSON response size.


    **Timeout:** 30 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    **Text encoding (MT4 v2):** send `X-MT4-Text-Encoding` to choose how this call's 8-bit native
    strings are interpreted; without it the trade platform connection's configured codec applies. The
    choice is request-scoped and never changes another caller's answer or the connection. One answer
    decodes with one codec only: a value written by a caller under a different encoding may come back
    distorted — wrong but valid characters, or U+FFFD where its bytes are invalid in the chosen codec. A
    partial update encodes only the fields it carries and leaves every other native field byte-for-byte
    untouched.

    Args:
        trade_platform (UUID):
        file (str):
        request (str | Unset):
        limit (int | Unset):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT4UserListApiResponse
     """


    return sync_detailed(
        trade_platform=trade_platform,
file=file,
client=client,
request=request,
limit=limit,
x_request_timeout=x_request_timeout,
x_mt4_text_encoding=x_mt4_text_encoding,

    ).parsed

async def asyncio_detailed(
    trade_platform: UUID,
    file: str,
    *,
    client: AuthenticatedClient | Client,
    request: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Response[Any | MT4UserListApiResponse]:
    """ Read users from backup

     Read user records out of a backup file (does NOT restore — read-only).

    Server-side call to the platform's
    `BackupRequestUsers(string file, string request)`. The platform
    extracts records from the named backup file but does NOT write
    them back to the live DB — that is `BackupRestoreUsers`, a
    separate and destructive call (see MT4 v2 :: Backup (destructive)).
    <br>
    Use `BackupInfoUsers` first to discover valid
    file names. The optional `request` query
    is a server-defined filter string; empty string returns all users.
    <br><b>Heavy operation:</b> backup files can contain millions of
    records — the platform returns the full set in one shot. The
    optional `limit` query truncates the response server-side
    (default 10000, max 100000). The platform still loads the full
    file regardless of limit — limit only caps the JSON response size.


    **Timeout:** 30 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    **Text encoding (MT4 v2):** send `X-MT4-Text-Encoding` to choose how this call's 8-bit native
    strings are interpreted; without it the trade platform connection's configured codec applies. The
    choice is request-scoped and never changes another caller's answer or the connection. One answer
    decodes with one codec only: a value written by a caller under a different encoding may come back
    distorted — wrong but valid characters, or U+FFFD where its bytes are invalid in the chosen codec. A
    partial update encodes only the fields it carries and leaves every other native field byte-for-byte
    untouched.

    Args:
        trade_platform (UUID):
        file (str):
        request (str | Unset):
        limit (int | Unset):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT4UserListApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
file=file,
request=request,
limit=limit,
x_request_timeout=x_request_timeout,
x_mt4_text_encoding=x_mt4_text_encoding,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    trade_platform: UUID,
    file: str,
    *,
    client: AuthenticatedClient | Client,
    request: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Any | MT4UserListApiResponse | None:
    """ Read users from backup

     Read user records out of a backup file (does NOT restore — read-only).

    Server-side call to the platform's
    `BackupRequestUsers(string file, string request)`. The platform
    extracts records from the named backup file but does NOT write
    them back to the live DB — that is `BackupRestoreUsers`, a
    separate and destructive call (see MT4 v2 :: Backup (destructive)).
    <br>
    Use `BackupInfoUsers` first to discover valid
    file names. The optional `request` query
    is a server-defined filter string; empty string returns all users.
    <br><b>Heavy operation:</b> backup files can contain millions of
    records — the platform returns the full set in one shot. The
    optional `limit` query truncates the response server-side
    (default 10000, max 100000). The platform still loads the full
    file regardless of limit — limit only caps the JSON response size.


    **Timeout:** 30 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    **Text encoding (MT4 v2):** send `X-MT4-Text-Encoding` to choose how this call's 8-bit native
    strings are interpreted; without it the trade platform connection's configured codec applies. The
    choice is request-scoped and never changes another caller's answer or the connection. One answer
    decodes with one codec only: a value written by a caller under a different encoding may come back
    distorted — wrong but valid characters, or U+FFFD where its bytes are invalid in the chosen codec. A
    partial update encodes only the fields it carries and leaves every other native field byte-for-byte
    untouched.

    Args:
        trade_platform (UUID):
        file (str):
        request (str | Unset):
        limit (int | Unset):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT4UserListApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
file=file,
client=client,
request=request,
limit=limit,
x_request_timeout=x_request_timeout,
x_mt4_text_encoding=x_mt4_text_encoding,

    )).parsed
