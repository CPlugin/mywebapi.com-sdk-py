from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.boolean_api_response import BooleanApiResponse
from ...models.mt4_users_group_op import MT4UsersGroupOp
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    *,
    body: MT4UsersGroupOp | Unset = UNSET,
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
        "url": "/api/v2/MT4/{trade_platform}/UsersGroupOp".format(trade_platform=quote(str(trade_platform), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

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
    body: MT4UsersGroupOp | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Response[Any | BooleanApiResponse]:
    """ Bulk account operation

     Bulk operation on a list of account logins — change group, leverage, enable/disable, or delete in
    one call.

    Asks the trade server directly. Changes the group, leverage or state of the listed accounts in one
    call, or deletes them.
    The body specifies the command and its parameter (NewGroup for
    SetGroup, Leverage for Leverage; both ignored for Delete/Enable/
    Disable) plus the list of target logins. The platform auto-fills
    the internal `Len` field from the logins array — clients do
    not set it.

    A request names at most 1000 logins (split a longer list into several
    requests), and the `Leverage` command needs a leverage greater than 0;
    a request outside these limits is refused with `Validation` before anything is changed.

    Requires Manager or Administrator access rights on the manager
    account; the platform enforces this server-side. Idempotency-Key
    strongly recommended — bulk Delete / SetGroup operations are
    destructive on customer-visible state.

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
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.
        body (MT4UsersGroupOp | Unset): v2 request body for `UsersGroupOp` — bulk group-membership
            / leverage /
            enable-disable / delete operation across a list of account logins.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | BooleanApiResponse]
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
    body: MT4UsersGroupOp | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Any | BooleanApiResponse | None:
    """ Bulk account operation

     Bulk operation on a list of account logins — change group, leverage, enable/disable, or delete in
    one call.

    Asks the trade server directly. Changes the group, leverage or state of the listed accounts in one
    call, or deletes them.
    The body specifies the command and its parameter (NewGroup for
    SetGroup, Leverage for Leverage; both ignored for Delete/Enable/
    Disable) plus the list of target logins. The platform auto-fills
    the internal `Len` field from the logins array — clients do
    not set it.

    A request names at most 1000 logins (split a longer list into several
    requests), and the `Leverage` command needs a leverage greater than 0;
    a request outside these limits is refused with `Validation` before anything is changed.

    Requires Manager or Administrator access rights on the manager
    account; the platform enforces this server-side. Idempotency-Key
    strongly recommended — bulk Delete / SetGroup operations are
    destructive on customer-visible state.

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
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.
        body (MT4UsersGroupOp | Unset): v2 request body for `UsersGroupOp` — bulk group-membership
            / leverage /
            enable-disable / delete operation across a list of account logins.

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
x_request_timeout=x_request_timeout,
x_mt4_text_encoding=x_mt4_text_encoding,

    ).parsed

async def asyncio_detailed(
    trade_platform: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: MT4UsersGroupOp | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Response[Any | BooleanApiResponse]:
    """ Bulk account operation

     Bulk operation on a list of account logins — change group, leverage, enable/disable, or delete in
    one call.

    Asks the trade server directly. Changes the group, leverage or state of the listed accounts in one
    call, or deletes them.
    The body specifies the command and its parameter (NewGroup for
    SetGroup, Leverage for Leverage; both ignored for Delete/Enable/
    Disable) plus the list of target logins. The platform auto-fills
    the internal `Len` field from the logins array — clients do
    not set it.

    A request names at most 1000 logins (split a longer list into several
    requests), and the `Leverage` command needs a leverage greater than 0;
    a request outside these limits is refused with `Validation` before anything is changed.

    Requires Manager or Administrator access rights on the manager
    account; the platform enforces this server-side. Idempotency-Key
    strongly recommended — bulk Delete / SetGroup operations are
    destructive on customer-visible state.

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
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.
        body (MT4UsersGroupOp | Unset): v2 request body for `UsersGroupOp` — bulk group-membership
            / leverage /
            enable-disable / delete operation across a list of account logins.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | BooleanApiResponse]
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
    body: MT4UsersGroupOp | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Any | BooleanApiResponse | None:
    """ Bulk account operation

     Bulk operation on a list of account logins — change group, leverage, enable/disable, or delete in
    one call.

    Asks the trade server directly. Changes the group, leverage or state of the listed accounts in one
    call, or deletes them.
    The body specifies the command and its parameter (NewGroup for
    SetGroup, Leverage for Leverage; both ignored for Delete/Enable/
    Disable) plus the list of target logins. The platform auto-fills
    the internal `Len` field from the logins array — clients do
    not set it.

    A request names at most 1000 logins (split a longer list into several
    requests), and the `Leverage` command needs a leverage greater than 0;
    a request outside these limits is refused with `Validation` before anything is changed.

    Requires Manager or Administrator access rights on the manager
    account; the platform enforces this server-side. Idempotency-Key
    strongly recommended — bulk Delete / SetGroup operations are
    destructive on customer-visible state.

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
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.
        body (MT4UsersGroupOp | Unset): v2 request body for `UsersGroupOp` — bulk group-membership
            / leverage /
            enable-disable / delete operation across a list of account logins.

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
x_request_timeout=x_request_timeout,
x_mt4_text_encoding=x_mt4_text_encoding,

    )).parsed
