from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.mt4_trade_api_response import MT4TradeApiResponse
from ...models.mt4_trade_update import MT4TradeUpdate
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    ticket: int,
    *,
    body: MT4TradeUpdate | Unset = UNSET,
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
        "url": "/api/v2/MT4/{trade_platform}/AdmTradeRecordModify/{ticket}".format(trade_platform=quote(str(trade_platform), safe=""),ticket=quote(str(ticket), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | MT4TradeApiResponse | None:
    if response.status_code == 200:
        response_200 = MT4TradeApiResponse.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | MT4TradeApiResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    trade_platform: UUID,
    ticket: int,
    *,
    client: AuthenticatedClient | Client,
    body: MT4TradeUpdate | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Response[Any | MT4TradeApiResponse]:
    """ Modify trade record (admin)

     Admin direct edit of a single trade record: the record is read first, changed, and written back.

    <br>
    Low-level back-office override that writes directly to the trade
    record. For SL/TP edits prefer
    `POST TradeTransaction` with `tradeTransactionType=BrModify`
    — that route goes through the platform's audited path. Use this
    endpoint for manual accounting corrections (commission/storage/taxes/
    profit, comment, magic) that the standard TradeTransaction path
    does not cover.
    <br>
    Only the fields present in the body are written: `sl`, `tp`, `magic`, `comment`,
    `commission`, `commissionAgent`, `storage`, `profit` and `taxes`. A field
    left out keeps the value the record has on the trade server, so a correction of one field does
    not touch the others. A body with none of them, and a non-finite number, are refused.
    Order, login, symbol, volume, prices, times and gateway fields are never taken from the body.
    <br>
    Idempotency-Key strongly recommended. A retried edit without it can
    land twice — usually harmless, but generates audit log noise.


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
        ticket (int):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.
        body (MT4TradeUpdate | Unset): input for the admin direct-edit endpoint
            `AdmTradeRecordModify`. Only the fields a back-office tool would
            legitimately need to adjust are exposed; everything else (order id,
            login, symbol, volume, open/close times, gateway internals, conversion
            rates, API data blobs) is preserved from the server-side read.

            <br>
            Every member is optional: only the members present in the body are written, so an
            accounting correction of one field does not wipe the others. At least one member must be
            present, an empty body is refused.
            <br>
            For typical stop-loss / take-profit edits prefer
            `POST TradeTransaction` with `tradeTransactionType=BrModify`
            — that goes through the platform's audited path. This endpoint is the
            low-level admin override for back-office corrections.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT4TradeApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
ticket=ticket,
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
    ticket: int,
    *,
    client: AuthenticatedClient | Client,
    body: MT4TradeUpdate | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Any | MT4TradeApiResponse | None:
    """ Modify trade record (admin)

     Admin direct edit of a single trade record: the record is read first, changed, and written back.

    <br>
    Low-level back-office override that writes directly to the trade
    record. For SL/TP edits prefer
    `POST TradeTransaction` with `tradeTransactionType=BrModify`
    — that route goes through the platform's audited path. Use this
    endpoint for manual accounting corrections (commission/storage/taxes/
    profit, comment, magic) that the standard TradeTransaction path
    does not cover.
    <br>
    Only the fields present in the body are written: `sl`, `tp`, `magic`, `comment`,
    `commission`, `commissionAgent`, `storage`, `profit` and `taxes`. A field
    left out keeps the value the record has on the trade server, so a correction of one field does
    not touch the others. A body with none of them, and a non-finite number, are refused.
    Order, login, symbol, volume, prices, times and gateway fields are never taken from the body.
    <br>
    Idempotency-Key strongly recommended. A retried edit without it can
    land twice — usually harmless, but generates audit log noise.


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
        ticket (int):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.
        body (MT4TradeUpdate | Unset): input for the admin direct-edit endpoint
            `AdmTradeRecordModify`. Only the fields a back-office tool would
            legitimately need to adjust are exposed; everything else (order id,
            login, symbol, volume, open/close times, gateway internals, conversion
            rates, API data blobs) is preserved from the server-side read.

            <br>
            Every member is optional: only the members present in the body are written, so an
            accounting correction of one field does not wipe the others. At least one member must be
            present, an empty body is refused.
            <br>
            For typical stop-loss / take-profit edits prefer
            `POST TradeTransaction` with `tradeTransactionType=BrModify`
            — that goes through the platform's audited path. This endpoint is the
            low-level admin override for back-office corrections.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT4TradeApiResponse
     """


    return sync_detailed(
        trade_platform=trade_platform,
ticket=ticket,
client=client,
body=body,
x_request_timeout=x_request_timeout,
x_mt4_text_encoding=x_mt4_text_encoding,

    ).parsed

async def asyncio_detailed(
    trade_platform: UUID,
    ticket: int,
    *,
    client: AuthenticatedClient | Client,
    body: MT4TradeUpdate | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Response[Any | MT4TradeApiResponse]:
    """ Modify trade record (admin)

     Admin direct edit of a single trade record: the record is read first, changed, and written back.

    <br>
    Low-level back-office override that writes directly to the trade
    record. For SL/TP edits prefer
    `POST TradeTransaction` with `tradeTransactionType=BrModify`
    — that route goes through the platform's audited path. Use this
    endpoint for manual accounting corrections (commission/storage/taxes/
    profit, comment, magic) that the standard TradeTransaction path
    does not cover.
    <br>
    Only the fields present in the body are written: `sl`, `tp`, `magic`, `comment`,
    `commission`, `commissionAgent`, `storage`, `profit` and `taxes`. A field
    left out keeps the value the record has on the trade server, so a correction of one field does
    not touch the others. A body with none of them, and a non-finite number, are refused.
    Order, login, symbol, volume, prices, times and gateway fields are never taken from the body.
    <br>
    Idempotency-Key strongly recommended. A retried edit without it can
    land twice — usually harmless, but generates audit log noise.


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
        ticket (int):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.
        body (MT4TradeUpdate | Unset): input for the admin direct-edit endpoint
            `AdmTradeRecordModify`. Only the fields a back-office tool would
            legitimately need to adjust are exposed; everything else (order id,
            login, symbol, volume, open/close times, gateway internals, conversion
            rates, API data blobs) is preserved from the server-side read.

            <br>
            Every member is optional: only the members present in the body are written, so an
            accounting correction of one field does not wipe the others. At least one member must be
            present, an empty body is refused.
            <br>
            For typical stop-loss / take-profit edits prefer
            `POST TradeTransaction` with `tradeTransactionType=BrModify`
            — that goes through the platform's audited path. This endpoint is the
            low-level admin override for back-office corrections.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT4TradeApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
ticket=ticket,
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
    ticket: int,
    *,
    client: AuthenticatedClient | Client,
    body: MT4TradeUpdate | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Any | MT4TradeApiResponse | None:
    """ Modify trade record (admin)

     Admin direct edit of a single trade record: the record is read first, changed, and written back.

    <br>
    Low-level back-office override that writes directly to the trade
    record. For SL/TP edits prefer
    `POST TradeTransaction` with `tradeTransactionType=BrModify`
    — that route goes through the platform's audited path. Use this
    endpoint for manual accounting corrections (commission/storage/taxes/
    profit, comment, magic) that the standard TradeTransaction path
    does not cover.
    <br>
    Only the fields present in the body are written: `sl`, `tp`, `magic`, `comment`,
    `commission`, `commissionAgent`, `storage`, `profit` and `taxes`. A field
    left out keeps the value the record has on the trade server, so a correction of one field does
    not touch the others. A body with none of them, and a non-finite number, are refused.
    Order, login, symbol, volume, prices, times and gateway fields are never taken from the body.
    <br>
    Idempotency-Key strongly recommended. A retried edit without it can
    land twice — usually harmless, but generates audit log noise.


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
        ticket (int):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.
        body (MT4TradeUpdate | Unset): input for the admin direct-edit endpoint
            `AdmTradeRecordModify`. Only the fields a back-office tool would
            legitimately need to adjust are exposed; everything else (order id,
            login, symbol, volume, open/close times, gateway internals, conversion
            rates, API data blobs) is preserved from the server-side read.

            <br>
            Every member is optional: only the members present in the body are written, so an
            accounting correction of one field does not wipe the others. At least one member must be
            present, an empty body is refused.
            <br>
            For typical stop-loss / take-profit edits prefer
            `POST TradeTransaction` with `tradeTransactionType=BrModify`
            — that goes through the platform's audited path. This endpoint is the
            low-level admin override for back-office corrections.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT4TradeApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
ticket=ticket,
client=client,
body=body,
x_request_timeout=x_request_timeout,
x_mt4_text_encoding=x_mt4_text_encoding,

    )).parsed
