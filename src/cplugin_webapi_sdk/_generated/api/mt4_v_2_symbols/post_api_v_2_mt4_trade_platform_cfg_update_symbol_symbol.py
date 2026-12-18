from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.mt4_symbol_config_api_response import MT4SymbolConfigApiResponse
from ...models.mt4_symbol_config_update import MT4SymbolConfigUpdate
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    symbol: str,
    *,
    body: MT4SymbolConfigUpdate | Unset = UNSET,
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
        "url": "/api/v2/MT4/{trade_platform}/CfgUpdateSymbol/{symbol}".format(trade_platform=quote(str(trade_platform), safe=""),symbol=quote(str(symbol), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | MT4SymbolConfigApiResponse | None:
    if response.status_code == 200:
        response_200 = MT4SymbolConfigApiResponse.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | MT4SymbolConfigApiResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    trade_platform: UUID,
    symbol: str,
    *,
    client: AuthenticatedClient | Client,
    body: MT4SymbolConfigUpdate | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Response[Any | MT4SymbolConfigApiResponse]:
    """ Update symbol config

     Update a symbol's full configuration — with secret-preservation read.

    The symbol counterpart of the account and group patches. Same flow as
    `UserRecordUpdate` and `CfgUpdateGroup`: read the existing
    `ConSymbol` from MT4 server, overlay the
    `MT4SymbolConfigUpdate` request over it, write the merged structure
    back. Preserves the `Sessions` nested array, reserved/unused
    padding, and server-derived fields (`Count`, `CountOriginal`,
    `FilterCounter`, `Point`, `Multiply`, tick-value pair)
    Those are not changed by this call.

    Idempotency-Key strongly recommended.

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
        symbol (str):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.
        body (MT4SymbolConfigUpdate | Unset): input for `CfgUpdateSymbol`. Same field set as the
            read
            record MT4SymbolConfig minus:
              * `Symbol` (path parameter, immutable identity);
              * `Count`, `CountOriginal`, `FilterCounter` — server-side
                counters, derived;
              * Enum fields are submitted as their names.

            <br>
            Every member is optional: a member left out of the body is not written, so the value
            read from the trade server survives. Only the members that are present are applied
            (see M:MT4SymbolConfigUpdateMapper.ApplyTo(MT4SymbolConfigUpdate,ConSymbol)). At least one
            member
            must be present, an empty body is refused. An undeclared enum value is refused instead of
            being written, and a string that does not fit the platform's fixed buffer is refused with
            its field name instead of being cut.


            Fields preserved by the server-side read step (NOT on this record):
              * `Symbol` identity.
              * `Sessions` nested array (own endpoint planned).
              * `Unused`, `ExternalUnused`, `ProfitReserved`,
                `FilterReserved` reserved arrays.
              * `Count`, `CountOriginal`, `FilterCounter`,
                `BidTickValue`, `AskTickValue`, `Point`, `Multiply`
                — server-derived from other fields, writing them is a no-op or
                overwrite-with-stale.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT4SymbolConfigApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
symbol=symbol,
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
    symbol: str,
    *,
    client: AuthenticatedClient | Client,
    body: MT4SymbolConfigUpdate | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Any | MT4SymbolConfigApiResponse | None:
    """ Update symbol config

     Update a symbol's full configuration — with secret-preservation read.

    The symbol counterpart of the account and group patches. Same flow as
    `UserRecordUpdate` and `CfgUpdateGroup`: read the existing
    `ConSymbol` from MT4 server, overlay the
    `MT4SymbolConfigUpdate` request over it, write the merged structure
    back. Preserves the `Sessions` nested array, reserved/unused
    padding, and server-derived fields (`Count`, `CountOriginal`,
    `FilterCounter`, `Point`, `Multiply`, tick-value pair)
    Those are not changed by this call.

    Idempotency-Key strongly recommended.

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
        symbol (str):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.
        body (MT4SymbolConfigUpdate | Unset): input for `CfgUpdateSymbol`. Same field set as the
            read
            record MT4SymbolConfig minus:
              * `Symbol` (path parameter, immutable identity);
              * `Count`, `CountOriginal`, `FilterCounter` — server-side
                counters, derived;
              * Enum fields are submitted as their names.

            <br>
            Every member is optional: a member left out of the body is not written, so the value
            read from the trade server survives. Only the members that are present are applied
            (see M:MT4SymbolConfigUpdateMapper.ApplyTo(MT4SymbolConfigUpdate,ConSymbol)). At least one
            member
            must be present, an empty body is refused. An undeclared enum value is refused instead of
            being written, and a string that does not fit the platform's fixed buffer is refused with
            its field name instead of being cut.


            Fields preserved by the server-side read step (NOT on this record):
              * `Symbol` identity.
              * `Sessions` nested array (own endpoint planned).
              * `Unused`, `ExternalUnused`, `ProfitReserved`,
                `FilterReserved` reserved arrays.
              * `Count`, `CountOriginal`, `FilterCounter`,
                `BidTickValue`, `AskTickValue`, `Point`, `Multiply`
                — server-derived from other fields, writing them is a no-op or
                overwrite-with-stale.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT4SymbolConfigApiResponse
     """


    return sync_detailed(
        trade_platform=trade_platform,
symbol=symbol,
client=client,
body=body,
x_request_timeout=x_request_timeout,
x_mt4_text_encoding=x_mt4_text_encoding,

    ).parsed

async def asyncio_detailed(
    trade_platform: UUID,
    symbol: str,
    *,
    client: AuthenticatedClient | Client,
    body: MT4SymbolConfigUpdate | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Response[Any | MT4SymbolConfigApiResponse]:
    """ Update symbol config

     Update a symbol's full configuration — with secret-preservation read.

    The symbol counterpart of the account and group patches. Same flow as
    `UserRecordUpdate` and `CfgUpdateGroup`: read the existing
    `ConSymbol` from MT4 server, overlay the
    `MT4SymbolConfigUpdate` request over it, write the merged structure
    back. Preserves the `Sessions` nested array, reserved/unused
    padding, and server-derived fields (`Count`, `CountOriginal`,
    `FilterCounter`, `Point`, `Multiply`, tick-value pair)
    Those are not changed by this call.

    Idempotency-Key strongly recommended.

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
        symbol (str):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.
        body (MT4SymbolConfigUpdate | Unset): input for `CfgUpdateSymbol`. Same field set as the
            read
            record MT4SymbolConfig minus:
              * `Symbol` (path parameter, immutable identity);
              * `Count`, `CountOriginal`, `FilterCounter` — server-side
                counters, derived;
              * Enum fields are submitted as their names.

            <br>
            Every member is optional: a member left out of the body is not written, so the value
            read from the trade server survives. Only the members that are present are applied
            (see M:MT4SymbolConfigUpdateMapper.ApplyTo(MT4SymbolConfigUpdate,ConSymbol)). At least one
            member
            must be present, an empty body is refused. An undeclared enum value is refused instead of
            being written, and a string that does not fit the platform's fixed buffer is refused with
            its field name instead of being cut.


            Fields preserved by the server-side read step (NOT on this record):
              * `Symbol` identity.
              * `Sessions` nested array (own endpoint planned).
              * `Unused`, `ExternalUnused`, `ProfitReserved`,
                `FilterReserved` reserved arrays.
              * `Count`, `CountOriginal`, `FilterCounter`,
                `BidTickValue`, `AskTickValue`, `Point`, `Multiply`
                — server-derived from other fields, writing them is a no-op or
                overwrite-with-stale.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT4SymbolConfigApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
symbol=symbol,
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
    symbol: str,
    *,
    client: AuthenticatedClient | Client,
    body: MT4SymbolConfigUpdate | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Any | MT4SymbolConfigApiResponse | None:
    """ Update symbol config

     Update a symbol's full configuration — with secret-preservation read.

    The symbol counterpart of the account and group patches. Same flow as
    `UserRecordUpdate` and `CfgUpdateGroup`: read the existing
    `ConSymbol` from MT4 server, overlay the
    `MT4SymbolConfigUpdate` request over it, write the merged structure
    back. Preserves the `Sessions` nested array, reserved/unused
    padding, and server-derived fields (`Count`, `CountOriginal`,
    `FilterCounter`, `Point`, `Multiply`, tick-value pair)
    Those are not changed by this call.

    Idempotency-Key strongly recommended.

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
        symbol (str):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.
        body (MT4SymbolConfigUpdate | Unset): input for `CfgUpdateSymbol`. Same field set as the
            read
            record MT4SymbolConfig minus:
              * `Symbol` (path parameter, immutable identity);
              * `Count`, `CountOriginal`, `FilterCounter` — server-side
                counters, derived;
              * Enum fields are submitted as their names.

            <br>
            Every member is optional: a member left out of the body is not written, so the value
            read from the trade server survives. Only the members that are present are applied
            (see M:MT4SymbolConfigUpdateMapper.ApplyTo(MT4SymbolConfigUpdate,ConSymbol)). At least one
            member
            must be present, an empty body is refused. An undeclared enum value is refused instead of
            being written, and a string that does not fit the platform's fixed buffer is refused with
            its field name instead of being cut.


            Fields preserved by the server-side read step (NOT on this record):
              * `Symbol` identity.
              * `Sessions` nested array (own endpoint planned).
              * `Unused`, `ExternalUnused`, `ProfitReserved`,
                `FilterReserved` reserved arrays.
              * `Count`, `CountOriginal`, `FilterCounter`,
                `BidTickValue`, `AskTickValue`, `Point`, `Multiply`
                — server-derived from other fields, writing them is a no-op or
                overwrite-with-stale.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT4SymbolConfigApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
symbol=symbol,
client=client,
body=body,
x_request_timeout=x_request_timeout,
x_mt4_text_encoding=x_mt4_text_encoding,

    )).parsed
