from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.mt4_user_api_response import MT4UserApiResponse
from ...models.mt4_user_create import MT4UserCreate
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    *,
    body: MT4UserCreate | Unset = UNSET,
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
        "url": "/api/v2/MT4/{trade_platform}/UserRecordNew".format(trade_platform=quote(str(trade_platform), safe=""),),
    }

    
    if not isinstance(body, Unset):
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
    *,
    client: AuthenticatedClient | Client,
    body: MT4UserCreate | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Response[Any | MT4UserApiResponse]:
    """ Create account

     Create a new account.

    Pass the full `MT4UserCreate` record. Set
    `Login = 0` to let MT4 server assign the next free id, or
    request a specific id by setting `Login > 0` (the server
    rejects collisions with an MT4 error envelope).

    The platform accepts the account with empty password bytes; clients
    MUST follow up with `POST UserPasswordSet/{login}` before the
    account is usable.

    The record is validated before it reaches the server: `Group` is
    required and, like every string field, must fit its fixed platform
    buffer and contain only ASCII characters; `Leverage` must be
    positive; `Login` is 0 (server-assigned) or positive; `MQID`
    is in the unsigned 32-bit range. A value that does not fit is refused
    with the field name instead of being cut.

    Idempotency-Key strongly recommended — a retried create without it
    can land twice when the original response was lost on the wire,
    burning a second login id from the broker's sequence.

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
        body (MT4UserCreate | Unset): input — full create shape for `UserRecordNew`.
            Same writable fields as MT4UserUpdate minus the explicit
            `Balance`/`Credit` (those should come through dedicated balance
            operations after the account exists). The platform allocates the next free
            login id when `Login = 0`; clients may also request a specific id by
            setting `Login > 0` (the server rejects collisions).

            Password / OTP / API-data fields are NOT on this record. After successful
            creation, set the initial password via a separate
            `POST UserPasswordSet/{login}` call. The platform accepts the new
            account with empty password bytes; the password endpoint lifts it to
            usable credentials.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT4UserApiResponse]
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
    body: MT4UserCreate | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Any | MT4UserApiResponse | None:
    """ Create account

     Create a new account.

    Pass the full `MT4UserCreate` record. Set
    `Login = 0` to let MT4 server assign the next free id, or
    request a specific id by setting `Login > 0` (the server
    rejects collisions with an MT4 error envelope).

    The platform accepts the account with empty password bytes; clients
    MUST follow up with `POST UserPasswordSet/{login}` before the
    account is usable.

    The record is validated before it reaches the server: `Group` is
    required and, like every string field, must fit its fixed platform
    buffer and contain only ASCII characters; `Leverage` must be
    positive; `Login` is 0 (server-assigned) or positive; `MQID`
    is in the unsigned 32-bit range. A value that does not fit is refused
    with the field name instead of being cut.

    Idempotency-Key strongly recommended — a retried create without it
    can land twice when the original response was lost on the wire,
    burning a second login id from the broker's sequence.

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
        body (MT4UserCreate | Unset): input — full create shape for `UserRecordNew`.
            Same writable fields as MT4UserUpdate minus the explicit
            `Balance`/`Credit` (those should come through dedicated balance
            operations after the account exists). The platform allocates the next free
            login id when `Login = 0`; clients may also request a specific id by
            setting `Login > 0` (the server rejects collisions).

            Password / OTP / API-data fields are NOT on this record. After successful
            creation, set the initial password via a separate
            `POST UserPasswordSet/{login}` call. The platform accepts the new
            account with empty password bytes; the password endpoint lifts it to
            usable credentials.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT4UserApiResponse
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
    body: MT4UserCreate | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Response[Any | MT4UserApiResponse]:
    """ Create account

     Create a new account.

    Pass the full `MT4UserCreate` record. Set
    `Login = 0` to let MT4 server assign the next free id, or
    request a specific id by setting `Login > 0` (the server
    rejects collisions with an MT4 error envelope).

    The platform accepts the account with empty password bytes; clients
    MUST follow up with `POST UserPasswordSet/{login}` before the
    account is usable.

    The record is validated before it reaches the server: `Group` is
    required and, like every string field, must fit its fixed platform
    buffer and contain only ASCII characters; `Leverage` must be
    positive; `Login` is 0 (server-assigned) or positive; `MQID`
    is in the unsigned 32-bit range. A value that does not fit is refused
    with the field name instead of being cut.

    Idempotency-Key strongly recommended — a retried create without it
    can land twice when the original response was lost on the wire,
    burning a second login id from the broker's sequence.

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
        body (MT4UserCreate | Unset): input — full create shape for `UserRecordNew`.
            Same writable fields as MT4UserUpdate minus the explicit
            `Balance`/`Credit` (those should come through dedicated balance
            operations after the account exists). The platform allocates the next free
            login id when `Login = 0`; clients may also request a specific id by
            setting `Login > 0` (the server rejects collisions).

            Password / OTP / API-data fields are NOT on this record. After successful
            creation, set the initial password via a separate
            `POST UserPasswordSet/{login}` call. The platform accepts the new
            account with empty password bytes; the password endpoint lifts it to
            usable credentials.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT4UserApiResponse]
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
    body: MT4UserCreate | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Any | MT4UserApiResponse | None:
    """ Create account

     Create a new account.

    Pass the full `MT4UserCreate` record. Set
    `Login = 0` to let MT4 server assign the next free id, or
    request a specific id by setting `Login > 0` (the server
    rejects collisions with an MT4 error envelope).

    The platform accepts the account with empty password bytes; clients
    MUST follow up with `POST UserPasswordSet/{login}` before the
    account is usable.

    The record is validated before it reaches the server: `Group` is
    required and, like every string field, must fit its fixed platform
    buffer and contain only ASCII characters; `Leverage` must be
    positive; `Login` is 0 (server-assigned) or positive; `MQID`
    is in the unsigned 32-bit range. A value that does not fit is refused
    with the field name instead of being cut.

    Idempotency-Key strongly recommended — a retried create without it
    can land twice when the original response was lost on the wire,
    burning a second login id from the broker's sequence.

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
        body (MT4UserCreate | Unset): input — full create shape for `UserRecordNew`.
            Same writable fields as MT4UserUpdate minus the explicit
            `Balance`/`Credit` (those should come through dedicated balance
            operations after the account exists). The platform allocates the next free
            login id when `Login = 0`; clients may also request a specific id by
            setting `Login > 0` (the server rejects collisions).

            Password / OTP / API-data fields are NOT on this record. After successful
            creation, set the initial password via a separate
            `POST UserPasswordSet/{login}` call. The platform accepts the new
            account with empty password bytes; the password endpoint lifts it to
            usable credentials.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT4UserApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
client=client,
body=body,
x_request_timeout=x_request_timeout,
x_mt4_text_encoding=x_mt4_text_encoding,

    )).parsed
