from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.boolean_api_response import BooleanApiResponse
from ...models.mt4_symbol_change_request import MT4SymbolChangeRequest
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    *,
    body: MT4SymbolChangeRequest | Unset = UNSET,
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
        "url": "/api/v2/MT4/{trade_platform}/SymbolChange".format(trade_platform=quote(str(trade_platform), safe=""),),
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
    body: MT4SymbolChangeRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Response[Any | BooleanApiResponse]:
    """ Change symbol attributes

      Adjusts the per-symbol trading attributes that dealers manage from the MT4 Manager UI — spread,
    stops-level, smoothing, quote color, execution mode.

     Maps 1:1 to the platform's `SymbolChange`
     call which marshals an entire `SymbolProperties` struct down
     to the platform server. Only the seven editable fields are exposed
     on the v2 contract; the reserved fields are sent as zeros.

     Every attribute except `symbol` is optional: the current symbol
     configuration is read from the trade server first and an attribute the
     body leaves out keeps its current value. A body with only `symbol`
     changes nothing and is refused with a validation error.

     This is intentionally separate from the heavier `CfgUpdateSymbol`
    : `SymbolChange` is the dealer-tier adjustment
     path; `CfgUpdateSymbol` changes structural symbol configuration
     (currency, calc mode, margin, swap) that requires admin privileges
     and broker-side coordination.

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
        body (MT4SymbolChangeRequest | Unset): POST body for the `SymbolChange` endpoint, which
            asks the trade server directly. Maps 1:1 to the
            the platform's `SymbolProperties` struct (the public properties, not the
            underscore-prefixed backing fields). The struct's 8-int `Reserved`
            padding is dropped from the v2 contract.

            <br>
            Every attribute except `Symbol` is optional: an attribute left out of the body keeps the
            value the trade server currently holds for the symbol. Only the attributes that are
            present
            are applied.
            <br>Use cases: dealers and exchange operators adjusting per-symbol spread,
            stops level, smoothing, or quote-color metadata without touching the broader
            symbol configuration. Heavier write operations (currency, calc mode,
            margin, swap) live on the separate `CfgUpdateSymbol`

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
    body: MT4SymbolChangeRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Any | BooleanApiResponse | None:
    """ Change symbol attributes

      Adjusts the per-symbol trading attributes that dealers manage from the MT4 Manager UI — spread,
    stops-level, smoothing, quote color, execution mode.

     Maps 1:1 to the platform's `SymbolChange`
     call which marshals an entire `SymbolProperties` struct down
     to the platform server. Only the seven editable fields are exposed
     on the v2 contract; the reserved fields are sent as zeros.

     Every attribute except `symbol` is optional: the current symbol
     configuration is read from the trade server first and an attribute the
     body leaves out keeps its current value. A body with only `symbol`
     changes nothing and is refused with a validation error.

     This is intentionally separate from the heavier `CfgUpdateSymbol`
    : `SymbolChange` is the dealer-tier adjustment
     path; `CfgUpdateSymbol` changes structural symbol configuration
     (currency, calc mode, margin, swap) that requires admin privileges
     and broker-side coordination.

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
        body (MT4SymbolChangeRequest | Unset): POST body for the `SymbolChange` endpoint, which
            asks the trade server directly. Maps 1:1 to the
            the platform's `SymbolProperties` struct (the public properties, not the
            underscore-prefixed backing fields). The struct's 8-int `Reserved`
            padding is dropped from the v2 contract.

            <br>
            Every attribute except `Symbol` is optional: an attribute left out of the body keeps the
            value the trade server currently holds for the symbol. Only the attributes that are
            present
            are applied.
            <br>Use cases: dealers and exchange operators adjusting per-symbol spread,
            stops level, smoothing, or quote-color metadata without touching the broader
            symbol configuration. Heavier write operations (currency, calc mode,
            margin, swap) live on the separate `CfgUpdateSymbol`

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
    body: MT4SymbolChangeRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Response[Any | BooleanApiResponse]:
    """ Change symbol attributes

      Adjusts the per-symbol trading attributes that dealers manage from the MT4 Manager UI — spread,
    stops-level, smoothing, quote color, execution mode.

     Maps 1:1 to the platform's `SymbolChange`
     call which marshals an entire `SymbolProperties` struct down
     to the platform server. Only the seven editable fields are exposed
     on the v2 contract; the reserved fields are sent as zeros.

     Every attribute except `symbol` is optional: the current symbol
     configuration is read from the trade server first and an attribute the
     body leaves out keeps its current value. A body with only `symbol`
     changes nothing and is refused with a validation error.

     This is intentionally separate from the heavier `CfgUpdateSymbol`
    : `SymbolChange` is the dealer-tier adjustment
     path; `CfgUpdateSymbol` changes structural symbol configuration
     (currency, calc mode, margin, swap) that requires admin privileges
     and broker-side coordination.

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
        body (MT4SymbolChangeRequest | Unset): POST body for the `SymbolChange` endpoint, which
            asks the trade server directly. Maps 1:1 to the
            the platform's `SymbolProperties` struct (the public properties, not the
            underscore-prefixed backing fields). The struct's 8-int `Reserved`
            padding is dropped from the v2 contract.

            <br>
            Every attribute except `Symbol` is optional: an attribute left out of the body keeps the
            value the trade server currently holds for the symbol. Only the attributes that are
            present
            are applied.
            <br>Use cases: dealers and exchange operators adjusting per-symbol spread,
            stops level, smoothing, or quote-color metadata without touching the broader
            symbol configuration. Heavier write operations (currency, calc mode,
            margin, swap) live on the separate `CfgUpdateSymbol`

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
    body: MT4SymbolChangeRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Any | BooleanApiResponse | None:
    """ Change symbol attributes

      Adjusts the per-symbol trading attributes that dealers manage from the MT4 Manager UI — spread,
    stops-level, smoothing, quote color, execution mode.

     Maps 1:1 to the platform's `SymbolChange`
     call which marshals an entire `SymbolProperties` struct down
     to the platform server. Only the seven editable fields are exposed
     on the v2 contract; the reserved fields are sent as zeros.

     Every attribute except `symbol` is optional: the current symbol
     configuration is read from the trade server first and an attribute the
     body leaves out keeps its current value. A body with only `symbol`
     changes nothing and is refused with a validation error.

     This is intentionally separate from the heavier `CfgUpdateSymbol`
    : `SymbolChange` is the dealer-tier adjustment
     path; `CfgUpdateSymbol` changes structural symbol configuration
     (currency, calc mode, margin, swap) that requires admin privileges
     and broker-side coordination.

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
        body (MT4SymbolChangeRequest | Unset): POST body for the `SymbolChange` endpoint, which
            asks the trade server directly. Maps 1:1 to the
            the platform's `SymbolProperties` struct (the public properties, not the
            underscore-prefixed backing fields). The struct's 8-int `Reserved`
            padding is dropped from the v2 contract.

            <br>
            Every attribute except `Symbol` is optional: an attribute left out of the body keeps the
            value the trade server currently holds for the symbol. Only the attributes that are
            present
            are applied.
            <br>Use cases: dealers and exchange operators adjusting per-symbol spread,
            stops level, smoothing, or quote-color metadata without touching the broader
            symbol configuration. Heavier write operations (currency, calc mode,
            margin, swap) live on the separate `CfgUpdateSymbol`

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
