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
    change_investor: bool | Unset = False,
    clean_pubkey: bool | Unset = False,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_request_timeout, Unset):
        headers["X-Request-Timeout"] = str(x_request_timeout)


    if not isinstance(x_mt4_text_encoding, Unset):
        headers["X-MT4-Text-Encoding"] = x_mt4_text_encoding



    

    params: dict[str, Any] = {}

    params["changeInvestor"] = change_investor

    params["cleanPubkey"] = clean_pubkey


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v2/MT4/{trade_platform}/UserPasswordSet/{login}".format(trade_platform=quote(str(trade_platform), safe=""),login=quote(str(login), safe=""),),
        "params": params,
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
    change_investor: bool | Unset = False,
    clean_pubkey: bool | Unset = False,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Response[Any | BooleanApiResponse]:
    """ Set account password

     Sets the account password; the new value replaces the stored one.

    POST body: the new password as a JSON string. Optional query params:
    `changeInvestor=true` sets the read-only investor password instead
    of the primary one; `cleanPubkey=true` resets the public key alongside
    the password (caller's RSA-protected secondary auth).

    The password may be at most 15 bytes in the platform's code page — the
    native buffer is 16 bytes including the terminator, so a multi-byte code
    page fits fewer characters. A value that does not fit is refused instead
    of being cut, which would leave the client unable to log in with the
    value it set.

    <br>
    Idempotency-Key is strongly recommended. A retried password change without
    the header risks setting it twice (the second call returns success even
    though the password is the same), which is harmless but generates audit
    noise. With the header, the second call short-circuits to the cached
    response.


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
        change_investor (bool | Unset):  Default: False.
        clean_pubkey (bool | Unset):  Default: False.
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
change_investor=change_investor,
clean_pubkey=clean_pubkey,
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
    change_investor: bool | Unset = False,
    clean_pubkey: bool | Unset = False,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Any | BooleanApiResponse | None:
    """ Set account password

     Sets the account password; the new value replaces the stored one.

    POST body: the new password as a JSON string. Optional query params:
    `changeInvestor=true` sets the read-only investor password instead
    of the primary one; `cleanPubkey=true` resets the public key alongside
    the password (caller's RSA-protected secondary auth).

    The password may be at most 15 bytes in the platform's code page — the
    native buffer is 16 bytes including the terminator, so a multi-byte code
    page fits fewer characters. A value that does not fit is refused instead
    of being cut, which would leave the client unable to log in with the
    value it set.

    <br>
    Idempotency-Key is strongly recommended. A retried password change without
    the header risks setting it twice (the second call returns success even
    though the password is the same), which is harmless but generates audit
    noise. With the header, the second call short-circuits to the cached
    response.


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
        change_investor (bool | Unset):  Default: False.
        clean_pubkey (bool | Unset):  Default: False.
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
change_investor=change_investor,
clean_pubkey=clean_pubkey,
x_request_timeout=x_request_timeout,
x_mt4_text_encoding=x_mt4_text_encoding,

    ).parsed

async def asyncio_detailed(
    trade_platform: UUID,
    login: int,
    *,
    client: AuthenticatedClient | Client,
    body: str | Unset = UNSET,
    change_investor: bool | Unset = False,
    clean_pubkey: bool | Unset = False,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Response[Any | BooleanApiResponse]:
    """ Set account password

     Sets the account password; the new value replaces the stored one.

    POST body: the new password as a JSON string. Optional query params:
    `changeInvestor=true` sets the read-only investor password instead
    of the primary one; `cleanPubkey=true` resets the public key alongside
    the password (caller's RSA-protected secondary auth).

    The password may be at most 15 bytes in the platform's code page — the
    native buffer is 16 bytes including the terminator, so a multi-byte code
    page fits fewer characters. A value that does not fit is refused instead
    of being cut, which would leave the client unable to log in with the
    value it set.

    <br>
    Idempotency-Key is strongly recommended. A retried password change without
    the header risks setting it twice (the second call returns success even
    though the password is the same), which is harmless but generates audit
    noise. With the header, the second call short-circuits to the cached
    response.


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
        change_investor (bool | Unset):  Default: False.
        clean_pubkey (bool | Unset):  Default: False.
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
change_investor=change_investor,
clean_pubkey=clean_pubkey,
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
    change_investor: bool | Unset = False,
    clean_pubkey: bool | Unset = False,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Any | BooleanApiResponse | None:
    """ Set account password

     Sets the account password; the new value replaces the stored one.

    POST body: the new password as a JSON string. Optional query params:
    `changeInvestor=true` sets the read-only investor password instead
    of the primary one; `cleanPubkey=true` resets the public key alongside
    the password (caller's RSA-protected secondary auth).

    The password may be at most 15 bytes in the platform's code page — the
    native buffer is 16 bytes including the terminator, so a multi-byte code
    page fits fewer characters. A value that does not fit is refused instead
    of being cut, which would leave the client unable to log in with the
    value it set.

    <br>
    Idempotency-Key is strongly recommended. A retried password change without
    the header risks setting it twice (the second call returns success even
    though the password is the same), which is harmless but generates audit
    noise. With the header, the second call short-circuits to the cached
    response.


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
        change_investor (bool | Unset):  Default: False.
        clean_pubkey (bool | Unset):  Default: False.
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
change_investor=change_investor,
clean_pubkey=clean_pubkey,
x_request_timeout=x_request_timeout,
x_mt4_text_encoding=x_mt4_text_encoding,

    )).parsed
