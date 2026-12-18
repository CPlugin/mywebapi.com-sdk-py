from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.boolean_api_response import BooleanApiResponse
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    login: int,
    *,
    body: str | Unset = UNSET,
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
        "url": "/api/v2/MT4/{trade_platform}/UserPasswordCheck/{login}".format(trade_platform=quote(str(trade_platform), safe=""),login=quote(str(login), safe=""),),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body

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
    login: int,
    *,
    client: AuthenticatedClient | Client,
    body: str | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Response[Any | BooleanApiResponse]:
    r""" Verify account password

     Verify an account password against the MT4 server.

    POST body: the candidate password as a JSON string (e.g. `\"secret123\"`).
    Returns envelope with bool payload — `true` if MT4 server accepts
    the password, `false` when the trade server answers
    InvalidLoginOrPassword (then `error.code` is MT4Error and
    `error.managerCode` carries the result code).

    Requires the account-change right (the same right as
    `UserPasswordSet`), not the read-only account-listing right: the
    check is a password oracle and must not be available to a token that
    may only read. Attempts are limited to five per minute for each
    account; the next call within the window answers a `Busy` error
    without reaching the trade server. The candidate may be at most 15
    bytes in the platform's code page — the native buffer is 16 bytes
    including the terminator, so a multi-byte code page fits fewer
    characters. A value that does not fit is refused with a
    `Validation` error instead of being cut.

    Read-only operation: no state changes. Idempotency-Key on this endpoint
    is supported but rarely useful — pin if your retry policy expects the
    same answer across attempts.

    **Timeout:** 10 s by default, adjustable per request with the `X-Request-Timeout` header. When the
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
        login (int):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.
        body (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | BooleanApiResponse]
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
    body: str | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Any | BooleanApiResponse | None:
    r""" Verify account password

     Verify an account password against the MT4 server.

    POST body: the candidate password as a JSON string (e.g. `\"secret123\"`).
    Returns envelope with bool payload — `true` if MT4 server accepts
    the password, `false` when the trade server answers
    InvalidLoginOrPassword (then `error.code` is MT4Error and
    `error.managerCode` carries the result code).

    Requires the account-change right (the same right as
    `UserPasswordSet`), not the read-only account-listing right: the
    check is a password oracle and must not be available to a token that
    may only read. Attempts are limited to five per minute for each
    account; the next call within the window answers a `Busy` error
    without reaching the trade server. The candidate may be at most 15
    bytes in the platform's code page — the native buffer is 16 bytes
    including the terminator, so a multi-byte code page fits fewer
    characters. A value that does not fit is refused with a
    `Validation` error instead of being cut.

    Read-only operation: no state changes. Idempotency-Key on this endpoint
    is supported but rarely useful — pin if your retry policy expects the
    same answer across attempts.

    **Timeout:** 10 s by default, adjustable per request with the `X-Request-Timeout` header. When the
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
        login (int):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.
        body (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | BooleanApiResponse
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
    body: str | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Response[Any | BooleanApiResponse]:
    r""" Verify account password

     Verify an account password against the MT4 server.

    POST body: the candidate password as a JSON string (e.g. `\"secret123\"`).
    Returns envelope with bool payload — `true` if MT4 server accepts
    the password, `false` when the trade server answers
    InvalidLoginOrPassword (then `error.code` is MT4Error and
    `error.managerCode` carries the result code).

    Requires the account-change right (the same right as
    `UserPasswordSet`), not the read-only account-listing right: the
    check is a password oracle and must not be available to a token that
    may only read. Attempts are limited to five per minute for each
    account; the next call within the window answers a `Busy` error
    without reaching the trade server. The candidate may be at most 15
    bytes in the platform's code page — the native buffer is 16 bytes
    including the terminator, so a multi-byte code page fits fewer
    characters. A value that does not fit is refused with a
    `Validation` error instead of being cut.

    Read-only operation: no state changes. Idempotency-Key on this endpoint
    is supported but rarely useful — pin if your retry policy expects the
    same answer across attempts.

    **Timeout:** 10 s by default, adjustable per request with the `X-Request-Timeout` header. When the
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
        login (int):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.
        body (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | BooleanApiResponse]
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
    body: str | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Any | BooleanApiResponse | None:
    r""" Verify account password

     Verify an account password against the MT4 server.

    POST body: the candidate password as a JSON string (e.g. `\"secret123\"`).
    Returns envelope with bool payload — `true` if MT4 server accepts
    the password, `false` when the trade server answers
    InvalidLoginOrPassword (then `error.code` is MT4Error and
    `error.managerCode` carries the result code).

    Requires the account-change right (the same right as
    `UserPasswordSet`), not the read-only account-listing right: the
    check is a password oracle and must not be available to a token that
    may only read. Attempts are limited to five per minute for each
    account; the next call within the window answers a `Busy` error
    without reaching the trade server. The candidate may be at most 15
    bytes in the platform's code page — the native buffer is 16 bytes
    including the terminator, so a multi-byte code page fits fewer
    characters. A value that does not fit is refused with a
    `Validation` error instead of being cut.

    Read-only operation: no state changes. Idempotency-Key on this endpoint
    is supported but rarely useful — pin if your retry policy expects the
    same answer across attempts.

    **Timeout:** 10 s by default, adjustable per request with the `X-Request-Timeout` header. When the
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
        login (int):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.
        body (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | BooleanApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
login=login,
client=client,
body=body,
x_request_timeout=x_request_timeout,
x_mt4_text_encoding=x_mt4_text_encoding,

    )).parsed
