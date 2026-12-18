from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.mt4_trade_transaction import MT4TradeTransaction
from ...models.mt4_trade_transaction_api_response import MT4TradeTransactionApiResponse
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    *,
    body: MT4TradeTransaction | Unset = UNSET,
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
        "url": "/api/v2/MT4/{trade_platform}/TradeTransaction".format(trade_platform=quote(str(trade_platform), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | MT4TradeTransactionApiResponse | None:
    if response.status_code == 200:
        response_200 = MT4TradeTransactionApiResponse.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | MT4TradeTransactionApiResponse]:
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
    body: MT4TradeTransaction | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Response[Any | MT4TradeTransactionApiResponse]:
    r""" Submit trade transaction

     Submit a trade transaction — open / modify / close / balance op.

    <br>
    POST mutator covering every platform trade operation through the single
    `TradeTransaction` entry point. The request body's
    `tradeTransactionType` + `tradeCommand` combination selects
    the actual operation — `OpenMarket`+`Buy`, `PendingOpen`+`BuyLimit`,
    `CloseMarket`+`Sell`, and the manager-side `Br*` types:
    `BrModify` (open price, SL, TP of an order), `BrDelete`,
    `BrBalance`+`Balance` or `Credit` (balance/credit operation on
    `orderBy`). The schema of the request body lists every accepted value.
    <br>
    An unknown `tradeTransactionType`, `tradeCommand` or
    `tradeRequestFlags` value is refused with error code `Validation`
    and the list of valid values; nothing is sent to the trading platform.
    Names are case-insensitive; the numeric value of a member is accepted too.
    <br>
    The numbers are checked before anything is sent, and a value outside its range is refused with
    `Validation` naming the field: `price`, `sl` and `tp` must be finite numbers;
    `volume` must be greater than 0 when a position is opened, placed as a pending order or closed,
    and is never negative; `ieDeviation` is 0 or greater; `expiration` must be the default value
    (no expiration) or a date up to 2038-01-19, because the platform stores the time in 32 bits.
    <br><b>Balance and credit operations.</b> With `tradeTransactionType``BrBalance` and trade
    command `Balance` or `Credit`, `orderBy` is the account login and `price` is the
    amount, in the currency of the account's group: a positive amount deposits, a negative one
    withdraws, 0 is refused. `comment` is the payment reference shown in the account history; it
    is limited to 31 ASCII characters and a longer one is refused instead of being cut.
    <br>
    On success the response echoes the platform's mutated structure — most
    importantly the `Order` field, which the server assigns on Open
    operations and clients use to track the ticket afterwards.
    <br><b>Idempotency-Key is essentially mandatory.</b> A retried trade
    transaction without the header can open a second position, double-
    close, or apply a balance op twice. With the header the second call
    returns the cached envelope from the first.
    <br>
    The trade server can answer \"accepted\", \"in process\" or \"timeout\"
    (`TradeAccepted`, `TradeProcess`, `TradeTimeout`), or a
    temporary condition — requote, price changed, broker busy, too many
    requests. Those are not plain failures: the request reached the server
    and the order may exist or appear later. They are reported as
    `OutcomeUnknown` with the raw code in `error.managerCode`, and
    the answer is not reused for a retry with the same idempotency key.
    Check the account's orders before repeating the trade.
    <br>
    A definite refusal (for example an invalid volume, no money or a closed
    market) is answered as `MT4Error` with the raw code in
    `error.managerCode`; nothing was executed, so the request may be
    repeated with the same idempotency key.


    **Timeout:** 5 s by default, adjustable per request with the `X-Request-Timeout` header. When the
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
        body (MT4TradeTransaction | Unset): v2 record for a trade transaction — input AND output
            of `TradeTransaction`.
            The platform's `TradeTransInfo` is in/out: the caller fills the request
            fields (operation type, command, symbol, volume, price), submits via POST,
            and the server populates the resulting `Order` id (for Open) or
            echoes the modified record (for Modify/Close).

            Enum fields (`TradeTransactionType`, `TradeCommand`,
            `TradeRequestFlags`) are plain strings. Clients submit the name
            (e.g. `"Buy"`, `"PendingOpen"`); the response echoes the names
            back. Each field lists its valid names.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT4TradeTransactionApiResponse]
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
    body: MT4TradeTransaction | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Any | MT4TradeTransactionApiResponse | None:
    r""" Submit trade transaction

     Submit a trade transaction — open / modify / close / balance op.

    <br>
    POST mutator covering every platform trade operation through the single
    `TradeTransaction` entry point. The request body's
    `tradeTransactionType` + `tradeCommand` combination selects
    the actual operation — `OpenMarket`+`Buy`, `PendingOpen`+`BuyLimit`,
    `CloseMarket`+`Sell`, and the manager-side `Br*` types:
    `BrModify` (open price, SL, TP of an order), `BrDelete`,
    `BrBalance`+`Balance` or `Credit` (balance/credit operation on
    `orderBy`). The schema of the request body lists every accepted value.
    <br>
    An unknown `tradeTransactionType`, `tradeCommand` or
    `tradeRequestFlags` value is refused with error code `Validation`
    and the list of valid values; nothing is sent to the trading platform.
    Names are case-insensitive; the numeric value of a member is accepted too.
    <br>
    The numbers are checked before anything is sent, and a value outside its range is refused with
    `Validation` naming the field: `price`, `sl` and `tp` must be finite numbers;
    `volume` must be greater than 0 when a position is opened, placed as a pending order or closed,
    and is never negative; `ieDeviation` is 0 or greater; `expiration` must be the default value
    (no expiration) or a date up to 2038-01-19, because the platform stores the time in 32 bits.
    <br><b>Balance and credit operations.</b> With `tradeTransactionType``BrBalance` and trade
    command `Balance` or `Credit`, `orderBy` is the account login and `price` is the
    amount, in the currency of the account's group: a positive amount deposits, a negative one
    withdraws, 0 is refused. `comment` is the payment reference shown in the account history; it
    is limited to 31 ASCII characters and a longer one is refused instead of being cut.
    <br>
    On success the response echoes the platform's mutated structure — most
    importantly the `Order` field, which the server assigns on Open
    operations and clients use to track the ticket afterwards.
    <br><b>Idempotency-Key is essentially mandatory.</b> A retried trade
    transaction without the header can open a second position, double-
    close, or apply a balance op twice. With the header the second call
    returns the cached envelope from the first.
    <br>
    The trade server can answer \"accepted\", \"in process\" or \"timeout\"
    (`TradeAccepted`, `TradeProcess`, `TradeTimeout`), or a
    temporary condition — requote, price changed, broker busy, too many
    requests. Those are not plain failures: the request reached the server
    and the order may exist or appear later. They are reported as
    `OutcomeUnknown` with the raw code in `error.managerCode`, and
    the answer is not reused for a retry with the same idempotency key.
    Check the account's orders before repeating the trade.
    <br>
    A definite refusal (for example an invalid volume, no money or a closed
    market) is answered as `MT4Error` with the raw code in
    `error.managerCode`; nothing was executed, so the request may be
    repeated with the same idempotency key.


    **Timeout:** 5 s by default, adjustable per request with the `X-Request-Timeout` header. When the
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
        body (MT4TradeTransaction | Unset): v2 record for a trade transaction — input AND output
            of `TradeTransaction`.
            The platform's `TradeTransInfo` is in/out: the caller fills the request
            fields (operation type, command, symbol, volume, price), submits via POST,
            and the server populates the resulting `Order` id (for Open) or
            echoes the modified record (for Modify/Close).

            Enum fields (`TradeTransactionType`, `TradeCommand`,
            `TradeRequestFlags`) are plain strings. Clients submit the name
            (e.g. `"Buy"`, `"PendingOpen"`); the response echoes the names
            back. Each field lists its valid names.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT4TradeTransactionApiResponse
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
    body: MT4TradeTransaction | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Response[Any | MT4TradeTransactionApiResponse]:
    r""" Submit trade transaction

     Submit a trade transaction — open / modify / close / balance op.

    <br>
    POST mutator covering every platform trade operation through the single
    `TradeTransaction` entry point. The request body's
    `tradeTransactionType` + `tradeCommand` combination selects
    the actual operation — `OpenMarket`+`Buy`, `PendingOpen`+`BuyLimit`,
    `CloseMarket`+`Sell`, and the manager-side `Br*` types:
    `BrModify` (open price, SL, TP of an order), `BrDelete`,
    `BrBalance`+`Balance` or `Credit` (balance/credit operation on
    `orderBy`). The schema of the request body lists every accepted value.
    <br>
    An unknown `tradeTransactionType`, `tradeCommand` or
    `tradeRequestFlags` value is refused with error code `Validation`
    and the list of valid values; nothing is sent to the trading platform.
    Names are case-insensitive; the numeric value of a member is accepted too.
    <br>
    The numbers are checked before anything is sent, and a value outside its range is refused with
    `Validation` naming the field: `price`, `sl` and `tp` must be finite numbers;
    `volume` must be greater than 0 when a position is opened, placed as a pending order or closed,
    and is never negative; `ieDeviation` is 0 or greater; `expiration` must be the default value
    (no expiration) or a date up to 2038-01-19, because the platform stores the time in 32 bits.
    <br><b>Balance and credit operations.</b> With `tradeTransactionType``BrBalance` and trade
    command `Balance` or `Credit`, `orderBy` is the account login and `price` is the
    amount, in the currency of the account's group: a positive amount deposits, a negative one
    withdraws, 0 is refused. `comment` is the payment reference shown in the account history; it
    is limited to 31 ASCII characters and a longer one is refused instead of being cut.
    <br>
    On success the response echoes the platform's mutated structure — most
    importantly the `Order` field, which the server assigns on Open
    operations and clients use to track the ticket afterwards.
    <br><b>Idempotency-Key is essentially mandatory.</b> A retried trade
    transaction without the header can open a second position, double-
    close, or apply a balance op twice. With the header the second call
    returns the cached envelope from the first.
    <br>
    The trade server can answer \"accepted\", \"in process\" or \"timeout\"
    (`TradeAccepted`, `TradeProcess`, `TradeTimeout`), or a
    temporary condition — requote, price changed, broker busy, too many
    requests. Those are not plain failures: the request reached the server
    and the order may exist or appear later. They are reported as
    `OutcomeUnknown` with the raw code in `error.managerCode`, and
    the answer is not reused for a retry with the same idempotency key.
    Check the account's orders before repeating the trade.
    <br>
    A definite refusal (for example an invalid volume, no money or a closed
    market) is answered as `MT4Error` with the raw code in
    `error.managerCode`; nothing was executed, so the request may be
    repeated with the same idempotency key.


    **Timeout:** 5 s by default, adjustable per request with the `X-Request-Timeout` header. When the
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
        body (MT4TradeTransaction | Unset): v2 record for a trade transaction — input AND output
            of `TradeTransaction`.
            The platform's `TradeTransInfo` is in/out: the caller fills the request
            fields (operation type, command, symbol, volume, price), submits via POST,
            and the server populates the resulting `Order` id (for Open) or
            echoes the modified record (for Modify/Close).

            Enum fields (`TradeTransactionType`, `TradeCommand`,
            `TradeRequestFlags`) are plain strings. Clients submit the name
            (e.g. `"Buy"`, `"PendingOpen"`); the response echoes the names
            back. Each field lists its valid names.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT4TradeTransactionApiResponse]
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
    body: MT4TradeTransaction | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Any | MT4TradeTransactionApiResponse | None:
    r""" Submit trade transaction

     Submit a trade transaction — open / modify / close / balance op.

    <br>
    POST mutator covering every platform trade operation through the single
    `TradeTransaction` entry point. The request body's
    `tradeTransactionType` + `tradeCommand` combination selects
    the actual operation — `OpenMarket`+`Buy`, `PendingOpen`+`BuyLimit`,
    `CloseMarket`+`Sell`, and the manager-side `Br*` types:
    `BrModify` (open price, SL, TP of an order), `BrDelete`,
    `BrBalance`+`Balance` or `Credit` (balance/credit operation on
    `orderBy`). The schema of the request body lists every accepted value.
    <br>
    An unknown `tradeTransactionType`, `tradeCommand` or
    `tradeRequestFlags` value is refused with error code `Validation`
    and the list of valid values; nothing is sent to the trading platform.
    Names are case-insensitive; the numeric value of a member is accepted too.
    <br>
    The numbers are checked before anything is sent, and a value outside its range is refused with
    `Validation` naming the field: `price`, `sl` and `tp` must be finite numbers;
    `volume` must be greater than 0 when a position is opened, placed as a pending order or closed,
    and is never negative; `ieDeviation` is 0 or greater; `expiration` must be the default value
    (no expiration) or a date up to 2038-01-19, because the platform stores the time in 32 bits.
    <br><b>Balance and credit operations.</b> With `tradeTransactionType``BrBalance` and trade
    command `Balance` or `Credit`, `orderBy` is the account login and `price` is the
    amount, in the currency of the account's group: a positive amount deposits, a negative one
    withdraws, 0 is refused. `comment` is the payment reference shown in the account history; it
    is limited to 31 ASCII characters and a longer one is refused instead of being cut.
    <br>
    On success the response echoes the platform's mutated structure — most
    importantly the `Order` field, which the server assigns on Open
    operations and clients use to track the ticket afterwards.
    <br><b>Idempotency-Key is essentially mandatory.</b> A retried trade
    transaction without the header can open a second position, double-
    close, or apply a balance op twice. With the header the second call
    returns the cached envelope from the first.
    <br>
    The trade server can answer \"accepted\", \"in process\" or \"timeout\"
    (`TradeAccepted`, `TradeProcess`, `TradeTimeout`), or a
    temporary condition — requote, price changed, broker busy, too many
    requests. Those are not plain failures: the request reached the server
    and the order may exist or appear later. They are reported as
    `OutcomeUnknown` with the raw code in `error.managerCode`, and
    the answer is not reused for a retry with the same idempotency key.
    Check the account's orders before repeating the trade.
    <br>
    A definite refusal (for example an invalid volume, no money or a closed
    market) is answered as `MT4Error` with the raw code in
    `error.managerCode`; nothing was executed, so the request may be
    repeated with the same idempotency key.


    **Timeout:** 5 s by default, adjustable per request with the `X-Request-Timeout` header. When the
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
        body (MT4TradeTransaction | Unset): v2 record for a trade transaction — input AND output
            of `TradeTransaction`.
            The platform's `TradeTransInfo` is in/out: the caller fills the request
            fields (operation type, command, symbol, volume, price), submits via POST,
            and the server populates the resulting `Order` id (for Open) or
            echoes the modified record (for Modify/Close).

            Enum fields (`TradeTransactionType`, `TradeCommand`,
            `TradeRequestFlags`) are plain strings. Clients submit the name
            (e.g. `"Buy"`, `"PendingOpen"`); the response echoes the names
            back. Each field lists its valid names.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT4TradeTransactionApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
client=client,
body=body,
x_request_timeout=x_request_timeout,
x_mt4_text_encoding=x_mt4_text_encoding,

    )).parsed
