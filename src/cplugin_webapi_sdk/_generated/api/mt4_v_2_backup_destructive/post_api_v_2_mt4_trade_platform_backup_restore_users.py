from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.boolean_api_response import BooleanApiResponse
from ...models.mt4_user_restore_input import MT4UserRestoreInput
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    *,
    body: list[MT4UserRestoreInput] | Unset = UNSET,
    confirm: bool | Unset = False,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_request_timeout, Unset):
        headers["X-Request-Timeout"] = str(x_request_timeout)


    if not isinstance(x_mt4_text_encoding, Unset):
        headers["X-MT4-Text-Encoding"] = x_mt4_text_encoding



    

    params: dict[str, Any] = {}

    params["confirm"] = confirm


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v2/MT4/{trade_platform}/BackupRestoreUsers".format(trade_platform=quote(str(trade_platform), safe=""),),
        "params": params,
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = []
        for body_item_data in body:
            body_item = body_item_data.to_dict()
            _kwargs["json"].append(body_item)



    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | BooleanApiResponse | None:
    if response.status_code == 200:
        response_200 = BooleanApiResponse.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | BooleanApiResponse]:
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
    body: list[MT4UserRestoreInput] | Unset = UNSET,
    confirm: bool | Unset = False,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Response[Any | BooleanApiResponse]:
    """ Restore users from backup

     Restore user records into the live MT4 database. Destructive — requires `?confirm=true`.

    The batch is built from the record the trade server actually holds for each login. For an
    existing account that stored record is the base: the fields the body carries replace their
    stored values, and every other field keeps the value the server has. For a login that does
    not exist the platform's default record is used and the body fills it. The account record is
    read once per batch; if the answer leaves any requested login out, the full account list is
    read once to tell a new account from an existing one, and a login the list holds although the
    read did not refuses the whole batch.
    <br>
    The reserved blocks are optional and follow the same rule: `enableReserved` is exactly
    one integer, `reserved2` 16 bytes, `unused` 40 bytes and `apiData` 16 bytes
    (bytes travel as Base64). Omitted or `null`, an existing account keeps the stored value;
    a block of the exact size replaces it, including all zeros, which clears it explicitly. A
    wrong size is refused as `Validation` before anything is written. A new account has no
    stored value, so an omitted block stays zero.
    <br>
    The account's password fields are not part of the request. The trade server decides which
    fields it keeps on restore; the request no longer sends a zeroed record over an existing
    account, so it does not blank data by omission.
    <br>
    Idempotency-Key header is <b>strongly recommended</b>: a network
    blip during a multi-user restore can leave the client uncertain
    whether the write happened. Without the key, retry will double-write.
    <br>
    Batch cap: 10000 records per call. Larger restores must be split.


    **Timeout:** 60 s by default, adjustable per request with the `X-Request-Timeout` header. When the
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
        confirm (bool | Unset):  Default: False.
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.
        body (list[MT4UserRestoreInput] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | BooleanApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
body=body,
confirm=confirm,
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
    body: list[MT4UserRestoreInput] | Unset = UNSET,
    confirm: bool | Unset = False,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Any | BooleanApiResponse | None:
    """ Restore users from backup

     Restore user records into the live MT4 database. Destructive — requires `?confirm=true`.

    The batch is built from the record the trade server actually holds for each login. For an
    existing account that stored record is the base: the fields the body carries replace their
    stored values, and every other field keeps the value the server has. For a login that does
    not exist the platform's default record is used and the body fills it. The account record is
    read once per batch; if the answer leaves any requested login out, the full account list is
    read once to tell a new account from an existing one, and a login the list holds although the
    read did not refuses the whole batch.
    <br>
    The reserved blocks are optional and follow the same rule: `enableReserved` is exactly
    one integer, `reserved2` 16 bytes, `unused` 40 bytes and `apiData` 16 bytes
    (bytes travel as Base64). Omitted or `null`, an existing account keeps the stored value;
    a block of the exact size replaces it, including all zeros, which clears it explicitly. A
    wrong size is refused as `Validation` before anything is written. A new account has no
    stored value, so an omitted block stays zero.
    <br>
    The account's password fields are not part of the request. The trade server decides which
    fields it keeps on restore; the request no longer sends a zeroed record over an existing
    account, so it does not blank data by omission.
    <br>
    Idempotency-Key header is <b>strongly recommended</b>: a network
    blip during a multi-user restore can leave the client uncertain
    whether the write happened. Without the key, retry will double-write.
    <br>
    Batch cap: 10000 records per call. Larger restores must be split.


    **Timeout:** 60 s by default, adjustable per request with the `X-Request-Timeout` header. When the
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
        confirm (bool | Unset):  Default: False.
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.
        body (list[MT4UserRestoreInput] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | BooleanApiResponse
     """


    return sync_detailed(
        trade_platform=trade_platform,
client=client,
body=body,
confirm=confirm,
x_request_timeout=x_request_timeout,
x_mt4_text_encoding=x_mt4_text_encoding,

    ).parsed

async def asyncio_detailed(
    trade_platform: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: list[MT4UserRestoreInput] | Unset = UNSET,
    confirm: bool | Unset = False,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Response[Any | BooleanApiResponse]:
    """ Restore users from backup

     Restore user records into the live MT4 database. Destructive — requires `?confirm=true`.

    The batch is built from the record the trade server actually holds for each login. For an
    existing account that stored record is the base: the fields the body carries replace their
    stored values, and every other field keeps the value the server has. For a login that does
    not exist the platform's default record is used and the body fills it. The account record is
    read once per batch; if the answer leaves any requested login out, the full account list is
    read once to tell a new account from an existing one, and a login the list holds although the
    read did not refuses the whole batch.
    <br>
    The reserved blocks are optional and follow the same rule: `enableReserved` is exactly
    one integer, `reserved2` 16 bytes, `unused` 40 bytes and `apiData` 16 bytes
    (bytes travel as Base64). Omitted or `null`, an existing account keeps the stored value;
    a block of the exact size replaces it, including all zeros, which clears it explicitly. A
    wrong size is refused as `Validation` before anything is written. A new account has no
    stored value, so an omitted block stays zero.
    <br>
    The account's password fields are not part of the request. The trade server decides which
    fields it keeps on restore; the request no longer sends a zeroed record over an existing
    account, so it does not blank data by omission.
    <br>
    Idempotency-Key header is <b>strongly recommended</b>: a network
    blip during a multi-user restore can leave the client uncertain
    whether the write happened. Without the key, retry will double-write.
    <br>
    Batch cap: 10000 records per call. Larger restores must be split.


    **Timeout:** 60 s by default, adjustable per request with the `X-Request-Timeout` header. When the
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
        confirm (bool | Unset):  Default: False.
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.
        body (list[MT4UserRestoreInput] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | BooleanApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
body=body,
confirm=confirm,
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
    body: list[MT4UserRestoreInput] | Unset = UNSET,
    confirm: bool | Unset = False,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Any | BooleanApiResponse | None:
    """ Restore users from backup

     Restore user records into the live MT4 database. Destructive — requires `?confirm=true`.

    The batch is built from the record the trade server actually holds for each login. For an
    existing account that stored record is the base: the fields the body carries replace their
    stored values, and every other field keeps the value the server has. For a login that does
    not exist the platform's default record is used and the body fills it. The account record is
    read once per batch; if the answer leaves any requested login out, the full account list is
    read once to tell a new account from an existing one, and a login the list holds although the
    read did not refuses the whole batch.
    <br>
    The reserved blocks are optional and follow the same rule: `enableReserved` is exactly
    one integer, `reserved2` 16 bytes, `unused` 40 bytes and `apiData` 16 bytes
    (bytes travel as Base64). Omitted or `null`, an existing account keeps the stored value;
    a block of the exact size replaces it, including all zeros, which clears it explicitly. A
    wrong size is refused as `Validation` before anything is written. A new account has no
    stored value, so an omitted block stays zero.
    <br>
    The account's password fields are not part of the request. The trade server decides which
    fields it keeps on restore; the request no longer sends a zeroed record over an existing
    account, so it does not blank data by omission.
    <br>
    Idempotency-Key header is <b>strongly recommended</b>: a network
    blip during a multi-user restore can leave the client uncertain
    whether the write happened. Without the key, retry will double-write.
    <br>
    Batch cap: 10000 records per call. Larger restores must be split.


    **Timeout:** 60 s by default, adjustable per request with the `X-Request-Timeout` header. When the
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
        confirm (bool | Unset):  Default: False.
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.
        body (list[MT4UserRestoreInput] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | BooleanApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
client=client,
body=body,
confirm=confirm,
x_request_timeout=x_request_timeout,
x_mt4_text_encoding=x_mt4_text_encoding,

    )).parsed
