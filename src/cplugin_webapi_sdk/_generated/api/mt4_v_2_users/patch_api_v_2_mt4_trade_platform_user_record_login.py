from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.mt4_user_api_response import MT4UserApiResponse
from ...models.patch_api_v2mt4_trade_platform_user_record_login_json_body import PatchApiV2MT4TradePlatformUserRecordLoginJsonBody
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    login: int,
    *,
    body: PatchApiV2MT4TradePlatformUserRecordLoginJsonBody,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_request_timeout, Unset):
        headers["X-Request-Timeout"] = str(x_request_timeout)


    if not isinstance(x_mt4_text_encoding, Unset):
        headers["X-MT4-Text-Encoding"] = x_mt4_text_encoding



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v2/MT4/{trade_platform}/UserRecord/{login}".format(trade_platform=quote(str(trade_platform), safe=""),login=quote(str(login), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | MT4UserApiResponse | None:
    if response.status_code == 200:
        response_200 = MT4UserApiResponse.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | MT4UserApiResponse]:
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
    body: PatchApiV2MT4TradePlatformUserRecordLoginJsonBody,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Response[Any | MT4UserApiResponse]:
    """ Patch account

     Partial update of an account: the body carries only the fields to change, the current record is read
    from the trade server, the patch is applied and the merged record is written back and returned.

    A patch must carry at least one known field. An unknown key is a
    `Validation` error that names every unknown field, and a value of
    the wrong type is also a `Validation` error — neither is dropped
    silently. An explicit `null` clears a string field; on any other
    field it is refused (omit the key to keep the server value). String
    values are checked against the platform's fixed buffers: a value that
    does not fit would be cut, so it is refused with the field name.
    Passwords, secrets and fields the server derives are never taken from
    the body — they keep their stored values.

    The account is read again right before the write. If its balance, its credit or the account
    record itself changed on the trade server since the patch was prepared (a deposit, a closed
    trade, an edit by another administrator), nothing is written and the answer is the `Conflict`
    error: read the account again and repeat the patch.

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
        login (int):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.
        body (PatchApiV2MT4TradePlatformUserRecordLoginJsonBody): Only the fields to change; the
            rest of the record stays as it is.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT4UserApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
login=login,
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
    login: int,
    *,
    client: AuthenticatedClient | Client,
    body: PatchApiV2MT4TradePlatformUserRecordLoginJsonBody,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Any | MT4UserApiResponse | None:
    """ Patch account

     Partial update of an account: the body carries only the fields to change, the current record is read
    from the trade server, the patch is applied and the merged record is written back and returned.

    A patch must carry at least one known field. An unknown key is a
    `Validation` error that names every unknown field, and a value of
    the wrong type is also a `Validation` error — neither is dropped
    silently. An explicit `null` clears a string field; on any other
    field it is refused (omit the key to keep the server value). String
    values are checked against the platform's fixed buffers: a value that
    does not fit would be cut, so it is refused with the field name.
    Passwords, secrets and fields the server derives are never taken from
    the body — they keep their stored values.

    The account is read again right before the write. If its balance, its credit or the account
    record itself changed on the trade server since the patch was prepared (a deposit, a closed
    trade, an edit by another administrator), nothing is written and the answer is the `Conflict`
    error: read the account again and repeat the patch.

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
        login (int):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.
        body (PatchApiV2MT4TradePlatformUserRecordLoginJsonBody): Only the fields to change; the
            rest of the record stays as it is.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT4UserApiResponse
     """


    return sync_detailed(
        trade_platform=trade_platform,
login=login,
client=client,
body=body,
x_request_timeout=x_request_timeout,
x_mt4_text_encoding=x_mt4_text_encoding,

    ).parsed

async def asyncio_detailed(
    trade_platform: UUID,
    login: int,
    *,
    client: AuthenticatedClient | Client,
    body: PatchApiV2MT4TradePlatformUserRecordLoginJsonBody,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Response[Any | MT4UserApiResponse]:
    """ Patch account

     Partial update of an account: the body carries only the fields to change, the current record is read
    from the trade server, the patch is applied and the merged record is written back and returned.

    A patch must carry at least one known field. An unknown key is a
    `Validation` error that names every unknown field, and a value of
    the wrong type is also a `Validation` error — neither is dropped
    silently. An explicit `null` clears a string field; on any other
    field it is refused (omit the key to keep the server value). String
    values are checked against the platform's fixed buffers: a value that
    does not fit would be cut, so it is refused with the field name.
    Passwords, secrets and fields the server derives are never taken from
    the body — they keep their stored values.

    The account is read again right before the write. If its balance, its credit or the account
    record itself changed on the trade server since the patch was prepared (a deposit, a closed
    trade, an edit by another administrator), nothing is written and the answer is the `Conflict`
    error: read the account again and repeat the patch.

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
        login (int):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.
        body (PatchApiV2MT4TradePlatformUserRecordLoginJsonBody): Only the fields to change; the
            rest of the record stays as it is.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT4UserApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
login=login,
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
    login: int,
    *,
    client: AuthenticatedClient | Client,
    body: PatchApiV2MT4TradePlatformUserRecordLoginJsonBody,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Any | MT4UserApiResponse | None:
    """ Patch account

     Partial update of an account: the body carries only the fields to change, the current record is read
    from the trade server, the patch is applied and the merged record is written back and returned.

    A patch must carry at least one known field. An unknown key is a
    `Validation` error that names every unknown field, and a value of
    the wrong type is also a `Validation` error — neither is dropped
    silently. An explicit `null` clears a string field; on any other
    field it is refused (omit the key to keep the server value). String
    values are checked against the platform's fixed buffers: a value that
    does not fit would be cut, so it is refused with the field name.
    Passwords, secrets and fields the server derives are never taken from
    the body — they keep their stored values.

    The account is read again right before the write. If its balance, its credit or the account
    record itself changed on the trade server since the patch was prepared (a deposit, a closed
    trade, an edit by another administrator), nothing is written and the answer is the `Conflict`
    error: read the account again and repeat the patch.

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
        login (int):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.
        body (PatchApiV2MT4TradePlatformUserRecordLoginJsonBody): Only the fields to change; the
            rest of the record stays as it is.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT4UserApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
login=login,
client=client,
body=body,
x_request_timeout=x_request_timeout,
x_mt4_text_encoding=x_mt4_text_encoding,

    )).parsed
