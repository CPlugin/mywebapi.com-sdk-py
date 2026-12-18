from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.mt4_trade_list_api_response import MT4TradeListApiResponse
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime



def _get_kwargs(
    trade_platform: UUID,
    *,
    from_: datetime.datetime,
    to: datetime.datetime,
    logins: list[int],
    name: str | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_request_timeout, Unset):
        headers["X-Request-Timeout"] = str(x_request_timeout)


    if not isinstance(x_mt4_text_encoding, Unset):
        headers["X-MT4-Text-Encoding"] = x_mt4_text_encoding



    

    params: dict[str, Any] = {}

    json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to = to.isoformat()
    params["to"] = json_to

    json_logins = logins


    params["logins"] = json_logins

    params["name"] = name


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v2/MT4/{trade_platform}/ReportsRequest".format(trade_platform=quote(str(trade_platform), safe=""),),
        "params": params,
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | MT4TradeListApiResponse | None:
    if response.status_code == 200:
        response_200 = MT4TradeListApiResponse.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | MT4TradeListApiResponse]:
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
    from_: datetime.datetime,
    to: datetime.datetime,
    logins: list[int],
    name: str | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Response[Any | MT4TradeListApiResponse]:
    r""" Get closed-trade reports

     Closed-trade reports for a batch of account logins within a time window — the data set that drives
    broker financial reporting (PnL, commissions, taxes) and customer trade-history exports.

    (round-trip to MT4 server). Pass logins as repeated
    query parameters: `?logins=1001&logins=1002&logins=1003`.
    Server-side billing counts this as one Manager request regardless of
    batch size — prefer one batched call over a per-login loop.

    The platform returns a dictionary keyed by order ticket; the v2 envelope
    flattens it to a list. Missing logins are silently omitted (no error
    envelope). The optional name parameter selects a
    server-defined report template — leave it null/empty to use the
    default `\"RTL_report\"` template (closed trades within the window).

    The cached copy is not consulted — data reflects authoritative server
    history. Note: the platform comment warns that asking for a window
    where the manager account lacks the `Reports` permission may
    cause MT4 to drop the manager connection; this endpoint guards that
    indirectly via the API-side `ResourceAccess` check, but a broker
    that mis-configured the underlying manager rights can still observe
    transient connection bounces.

    At most 1000 `logins` per request; a longer list is refused with `Validation` — split it into
    several requests.

    `to` must be later than `from`, and both must lie between 1901-12-13 and 2038-01-19 (the platform
    stores the time in 32 bits); otherwise the call is refused with `Validation`.

    **Timeout:** 30 s by default, adjustable per request with the `X-Request-Timeout` header. When the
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
        from_ (datetime.datetime):
        to (datetime.datetime):
        logins (list[int]):
        name (str | Unset):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT4TradeListApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
from_=from_,
to=to,
logins=logins,
name=name,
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
    from_: datetime.datetime,
    to: datetime.datetime,
    logins: list[int],
    name: str | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Any | MT4TradeListApiResponse | None:
    r""" Get closed-trade reports

     Closed-trade reports for a batch of account logins within a time window — the data set that drives
    broker financial reporting (PnL, commissions, taxes) and customer trade-history exports.

    (round-trip to MT4 server). Pass logins as repeated
    query parameters: `?logins=1001&logins=1002&logins=1003`.
    Server-side billing counts this as one Manager request regardless of
    batch size — prefer one batched call over a per-login loop.

    The platform returns a dictionary keyed by order ticket; the v2 envelope
    flattens it to a list. Missing logins are silently omitted (no error
    envelope). The optional name parameter selects a
    server-defined report template — leave it null/empty to use the
    default `\"RTL_report\"` template (closed trades within the window).

    The cached copy is not consulted — data reflects authoritative server
    history. Note: the platform comment warns that asking for a window
    where the manager account lacks the `Reports` permission may
    cause MT4 to drop the manager connection; this endpoint guards that
    indirectly via the API-side `ResourceAccess` check, but a broker
    that mis-configured the underlying manager rights can still observe
    transient connection bounces.

    At most 1000 `logins` per request; a longer list is refused with `Validation` — split it into
    several requests.

    `to` must be later than `from`, and both must lie between 1901-12-13 and 2038-01-19 (the platform
    stores the time in 32 bits); otherwise the call is refused with `Validation`.

    **Timeout:** 30 s by default, adjustable per request with the `X-Request-Timeout` header. When the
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
        from_ (datetime.datetime):
        to (datetime.datetime):
        logins (list[int]):
        name (str | Unset):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT4TradeListApiResponse
     """


    return sync_detailed(
        trade_platform=trade_platform,
client=client,
from_=from_,
to=to,
logins=logins,
name=name,
x_request_timeout=x_request_timeout,
x_mt4_text_encoding=x_mt4_text_encoding,

    ).parsed

async def asyncio_detailed(
    trade_platform: UUID,
    *,
    client: AuthenticatedClient | Client,
    from_: datetime.datetime,
    to: datetime.datetime,
    logins: list[int],
    name: str | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Response[Any | MT4TradeListApiResponse]:
    r""" Get closed-trade reports

     Closed-trade reports for a batch of account logins within a time window — the data set that drives
    broker financial reporting (PnL, commissions, taxes) and customer trade-history exports.

    (round-trip to MT4 server). Pass logins as repeated
    query parameters: `?logins=1001&logins=1002&logins=1003`.
    Server-side billing counts this as one Manager request regardless of
    batch size — prefer one batched call over a per-login loop.

    The platform returns a dictionary keyed by order ticket; the v2 envelope
    flattens it to a list. Missing logins are silently omitted (no error
    envelope). The optional name parameter selects a
    server-defined report template — leave it null/empty to use the
    default `\"RTL_report\"` template (closed trades within the window).

    The cached copy is not consulted — data reflects authoritative server
    history. Note: the platform comment warns that asking for a window
    where the manager account lacks the `Reports` permission may
    cause MT4 to drop the manager connection; this endpoint guards that
    indirectly via the API-side `ResourceAccess` check, but a broker
    that mis-configured the underlying manager rights can still observe
    transient connection bounces.

    At most 1000 `logins` per request; a longer list is refused with `Validation` — split it into
    several requests.

    `to` must be later than `from`, and both must lie between 1901-12-13 and 2038-01-19 (the platform
    stores the time in 32 bits); otherwise the call is refused with `Validation`.

    **Timeout:** 30 s by default, adjustable per request with the `X-Request-Timeout` header. When the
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
        from_ (datetime.datetime):
        to (datetime.datetime):
        logins (list[int]):
        name (str | Unset):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT4TradeListApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
from_=from_,
to=to,
logins=logins,
name=name,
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
    from_: datetime.datetime,
    to: datetime.datetime,
    logins: list[int],
    name: str | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Any | MT4TradeListApiResponse | None:
    r""" Get closed-trade reports

     Closed-trade reports for a batch of account logins within a time window — the data set that drives
    broker financial reporting (PnL, commissions, taxes) and customer trade-history exports.

    (round-trip to MT4 server). Pass logins as repeated
    query parameters: `?logins=1001&logins=1002&logins=1003`.
    Server-side billing counts this as one Manager request regardless of
    batch size — prefer one batched call over a per-login loop.

    The platform returns a dictionary keyed by order ticket; the v2 envelope
    flattens it to a list. Missing logins are silently omitted (no error
    envelope). The optional name parameter selects a
    server-defined report template — leave it null/empty to use the
    default `\"RTL_report\"` template (closed trades within the window).

    The cached copy is not consulted — data reflects authoritative server
    history. Note: the platform comment warns that asking for a window
    where the manager account lacks the `Reports` permission may
    cause MT4 to drop the manager connection; this endpoint guards that
    indirectly via the API-side `ResourceAccess` check, but a broker
    that mis-configured the underlying manager rights can still observe
    transient connection bounces.

    At most 1000 `logins` per request; a longer list is refused with `Validation` — split it into
    several requests.

    `to` must be later than `from`, and both must lie between 1901-12-13 and 2038-01-19 (the platform
    stores the time in 32 bits); otherwise the call is refused with `Validation`.

    **Timeout:** 30 s by default, adjustable per request with the `X-Request-Timeout` header. When the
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
        from_ (datetime.datetime):
        to (datetime.datetime):
        logins (list[int]):
        name (str | Unset):
        x_request_timeout (float | Unset):
        x_mt4_text_encoding (str | Unset):  Example: windows-1251.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT4TradeListApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
client=client,
from_=from_,
to=to,
logins=logins,
name=name,
x_request_timeout=x_request_timeout,
x_mt4_text_encoding=x_mt4_text_encoding,

    )).parsed
