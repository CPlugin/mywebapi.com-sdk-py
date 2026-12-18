from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.mt4_holiday import MT4Holiday
from ...models.mt4_holiday_api_response import MT4HolidayApiResponse
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    *,
    body: MT4Holiday | Unset = UNSET,
    year: int | Unset = UNSET,
    month: int | Unset = UNSET,
    day: int | Unset = UNSET,
    from_: int | Unset = UNSET,
    symbol: str | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_request_timeout, Unset):
        headers["X-Request-Timeout"] = str(x_request_timeout)


    if not isinstance(x_mt4_text_encoding, Unset):
        headers["X-MT4-Text-Encoding"] = x_mt4_text_encoding



    

    params: dict[str, Any] = {}

    params["year"] = year

    params["month"] = month

    params["day"] = day

    params["from"] = from_

    params["symbol"] = symbol


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v2/MT4/{trade_platform}/CfgUpdateHoliday".format(trade_platform=quote(str(trade_platform), safe=""),),
        "params": params,
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | MT4HolidayApiResponse | None:
    if response.status_code == 200:
        response_200 = MT4HolidayApiResponse.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | MT4HolidayApiResponse]:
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
    body: MT4Holiday | Unset = UNSET,
    year: int | Unset = UNSET,
    month: int | Unset = UNSET,
    day: int | Unset = UNSET,
    from_: int | Unset = UNSET,
    symbol: str | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Response[Any | MT4HolidayApiResponse]:
    """ Update holiday entry

     Update a holiday-calendar entry, identified by its date, trading-window start and symbol.

    The read endpoint re-sorts the table (date first), so the platform
    position is not a stable identity: the row is located by
    year, month, day,
    from and symbol as the read
    shows them, and the platform call is issued at the index the server
    reports for that row. The platform stores `Enable` as `int`
    (0/1); here it is a `bool`. The 13-int `Reserved` padding
    and `Next` pointer are preserved.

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
        year (int | Unset):
        month (int | Unset):
        day (int | Unset):
        from_ (int | Unset):
        symbol (str | Unset):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.
        body (MT4Holiday | Unset): v2 record for a single MT4 holiday-calendar entry. Curated
            subset of the
            the platform's ConHoliday struct — exposes the broker-facing fields and
            drops the internal Reserved/Next pointer block. Date is split into
            Year/Month/Day ints (wire-compatible with the platform, no DateTime
            conversion to avoid timezone ambiguity for date-only entries).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT4HolidayApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
body=body,
year=year,
month=month,
day=day,
from_=from_,
symbol=symbol,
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
    body: MT4Holiday | Unset = UNSET,
    year: int | Unset = UNSET,
    month: int | Unset = UNSET,
    day: int | Unset = UNSET,
    from_: int | Unset = UNSET,
    symbol: str | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Any | MT4HolidayApiResponse | None:
    """ Update holiday entry

     Update a holiday-calendar entry, identified by its date, trading-window start and symbol.

    The read endpoint re-sorts the table (date first), so the platform
    position is not a stable identity: the row is located by
    year, month, day,
    from and symbol as the read
    shows them, and the platform call is issued at the index the server
    reports for that row. The platform stores `Enable` as `int`
    (0/1); here it is a `bool`. The 13-int `Reserved` padding
    and `Next` pointer are preserved.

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
        year (int | Unset):
        month (int | Unset):
        day (int | Unset):
        from_ (int | Unset):
        symbol (str | Unset):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.
        body (MT4Holiday | Unset): v2 record for a single MT4 holiday-calendar entry. Curated
            subset of the
            the platform's ConHoliday struct — exposes the broker-facing fields and
            drops the internal Reserved/Next pointer block. Date is split into
            Year/Month/Day ints (wire-compatible with the platform, no DateTime
            conversion to avoid timezone ambiguity for date-only entries).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT4HolidayApiResponse
     """


    return sync_detailed(
        trade_platform=trade_platform,
client=client,
body=body,
year=year,
month=month,
day=day,
from_=from_,
symbol=symbol,
x_request_timeout=x_request_timeout,
x_mt4_text_encoding=x_mt4_text_encoding,

    ).parsed

async def asyncio_detailed(
    trade_platform: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: MT4Holiday | Unset = UNSET,
    year: int | Unset = UNSET,
    month: int | Unset = UNSET,
    day: int | Unset = UNSET,
    from_: int | Unset = UNSET,
    symbol: str | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Response[Any | MT4HolidayApiResponse]:
    """ Update holiday entry

     Update a holiday-calendar entry, identified by its date, trading-window start and symbol.

    The read endpoint re-sorts the table (date first), so the platform
    position is not a stable identity: the row is located by
    year, month, day,
    from and symbol as the read
    shows them, and the platform call is issued at the index the server
    reports for that row. The platform stores `Enable` as `int`
    (0/1); here it is a `bool`. The 13-int `Reserved` padding
    and `Next` pointer are preserved.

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
        year (int | Unset):
        month (int | Unset):
        day (int | Unset):
        from_ (int | Unset):
        symbol (str | Unset):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.
        body (MT4Holiday | Unset): v2 record for a single MT4 holiday-calendar entry. Curated
            subset of the
            the platform's ConHoliday struct — exposes the broker-facing fields and
            drops the internal Reserved/Next pointer block. Date is split into
            Year/Month/Day ints (wire-compatible with the platform, no DateTime
            conversion to avoid timezone ambiguity for date-only entries).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT4HolidayApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
body=body,
year=year,
month=month,
day=day,
from_=from_,
symbol=symbol,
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
    body: MT4Holiday | Unset = UNSET,
    year: int | Unset = UNSET,
    month: int | Unset = UNSET,
    day: int | Unset = UNSET,
    from_: int | Unset = UNSET,
    symbol: str | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Any | MT4HolidayApiResponse | None:
    """ Update holiday entry

     Update a holiday-calendar entry, identified by its date, trading-window start and symbol.

    The read endpoint re-sorts the table (date first), so the platform
    position is not a stable identity: the row is located by
    year, month, day,
    from and symbol as the read
    shows them, and the platform call is issued at the index the server
    reports for that row. The platform stores `Enable` as `int`
    (0/1); here it is a `bool`. The 13-int `Reserved` padding
    and `Next` pointer are preserved.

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
        year (int | Unset):
        month (int | Unset):
        day (int | Unset):
        from_ (int | Unset):
        symbol (str | Unset):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.
        body (MT4Holiday | Unset): v2 record for a single MT4 holiday-calendar entry. Curated
            subset of the
            the platform's ConHoliday struct — exposes the broker-facing fields and
            drops the internal Reserved/Next pointer block. Date is split into
            Year/Month/Day ints (wire-compatible with the platform, no DateTime
            conversion to avoid timezone ambiguity for date-only entries).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT4HolidayApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
client=client,
body=body,
year=year,
month=month,
day=day,
from_=from_,
symbol=symbol,
x_request_timeout=x_request_timeout,
x_mt4_text_encoding=x_mt4_text_encoding,

    )).parsed
