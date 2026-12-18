from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.mt4_server_time import MT4ServerTime
from ...models.mt4_server_time_api_response import MT4ServerTimeApiResponse
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    *,
    body: MT4ServerTime | Unset = UNSET,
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
        "url": "/api/v2/MT4/{trade_platform}/CfgUpdateTime".format(trade_platform=quote(str(trade_platform), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | MT4ServerTimeApiResponse | None:
    if response.status_code == 200:
        response_200 = MT4ServerTimeApiResponse.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | MT4ServerTimeApiResponse]:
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
    body: MT4ServerTime | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Response[Any | MT4ServerTimeApiResponse]:
    """ Update access-hour matrix

     Update the 7×24 access-hour matrix.

    Asks the trade server directly. Reads the current `ConTime`, replaces the
    168-hour access matrix with the supplied `AccessHours`, and
    writes back. The platform's internal `DaysControl` (server
    housekeeping) and `Reserved` (forward-compat padding) fields
    are preserved across the round-trip.

    `AccessHours` must be exactly 168 entries long; index =
    `day * 24 + hour` with day 0 = Sunday. Each value is
    `0` (denied) or `1` (allowed); any other value is refused,
    because the platform would accept it and MT4 may treat it as allowed
    depending on build.

    Echoes the merged `MT4ServerTime` in the response.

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
        body (MT4ServerTime | Unset): v2 record for the MT4 server's per-hour access matrix (the
            platform's
            `ConTime.Days` field) together with the schedule control mask and the
            reserved block. 168-element flat array; each element is `0` (denied)
            or `1` (allowed) for one hour of the week. Layout:
            `index = day * 24 + hour`, day-of-week 0..6 matches MT4's native
            convention where day 0 = Sunday.
            <br>
            Example: `AccessHours[24..47]` covers Monday's 24 hours.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT4ServerTimeApiResponse]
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
    body: MT4ServerTime | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Any | MT4ServerTimeApiResponse | None:
    """ Update access-hour matrix

     Update the 7×24 access-hour matrix.

    Asks the trade server directly. Reads the current `ConTime`, replaces the
    168-hour access matrix with the supplied `AccessHours`, and
    writes back. The platform's internal `DaysControl` (server
    housekeeping) and `Reserved` (forward-compat padding) fields
    are preserved across the round-trip.

    `AccessHours` must be exactly 168 entries long; index =
    `day * 24 + hour` with day 0 = Sunday. Each value is
    `0` (denied) or `1` (allowed); any other value is refused,
    because the platform would accept it and MT4 may treat it as allowed
    depending on build.

    Echoes the merged `MT4ServerTime` in the response.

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
        body (MT4ServerTime | Unset): v2 record for the MT4 server's per-hour access matrix (the
            platform's
            `ConTime.Days` field) together with the schedule control mask and the
            reserved block. 168-element flat array; each element is `0` (denied)
            or `1` (allowed) for one hour of the week. Layout:
            `index = day * 24 + hour`, day-of-week 0..6 matches MT4's native
            convention where day 0 = Sunday.
            <br>
            Example: `AccessHours[24..47]` covers Monday's 24 hours.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT4ServerTimeApiResponse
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
    body: MT4ServerTime | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Response[Any | MT4ServerTimeApiResponse]:
    """ Update access-hour matrix

     Update the 7×24 access-hour matrix.

    Asks the trade server directly. Reads the current `ConTime`, replaces the
    168-hour access matrix with the supplied `AccessHours`, and
    writes back. The platform's internal `DaysControl` (server
    housekeeping) and `Reserved` (forward-compat padding) fields
    are preserved across the round-trip.

    `AccessHours` must be exactly 168 entries long; index =
    `day * 24 + hour` with day 0 = Sunday. Each value is
    `0` (denied) or `1` (allowed); any other value is refused,
    because the platform would accept it and MT4 may treat it as allowed
    depending on build.

    Echoes the merged `MT4ServerTime` in the response.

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
        body (MT4ServerTime | Unset): v2 record for the MT4 server's per-hour access matrix (the
            platform's
            `ConTime.Days` field) together with the schedule control mask and the
            reserved block. 168-element flat array; each element is `0` (denied)
            or `1` (allowed) for one hour of the week. Layout:
            `index = day * 24 + hour`, day-of-week 0..6 matches MT4's native
            convention where day 0 = Sunday.
            <br>
            Example: `AccessHours[24..47]` covers Monday's 24 hours.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT4ServerTimeApiResponse]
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
    body: MT4ServerTime | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Any | MT4ServerTimeApiResponse | None:
    """ Update access-hour matrix

     Update the 7×24 access-hour matrix.

    Asks the trade server directly. Reads the current `ConTime`, replaces the
    168-hour access matrix with the supplied `AccessHours`, and
    writes back. The platform's internal `DaysControl` (server
    housekeeping) and `Reserved` (forward-compat padding) fields
    are preserved across the round-trip.

    `AccessHours` must be exactly 168 entries long; index =
    `day * 24 + hour` with day 0 = Sunday. Each value is
    `0` (denied) or `1` (allowed); any other value is refused,
    because the platform would accept it and MT4 may treat it as allowed
    depending on build.

    Echoes the merged `MT4ServerTime` in the response.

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
        body (MT4ServerTime | Unset): v2 record for the MT4 server's per-hour access matrix (the
            platform's
            `ConTime.Days` field) together with the schedule control mask and the
            reserved block. 168-element flat array; each element is `0` (denied)
            or `1` (allowed) for one hour of the week. Layout:
            `index = day * 24 + hour`, day-of-week 0..6 matches MT4's native
            convention where day 0 = Sunday.
            <br>
            Example: `AccessHours[24..47]` covers Monday's 24 hours.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT4ServerTimeApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
client=client,
body=body,
x_request_timeout=x_request_timeout,
x_mt4_text_encoding=x_mt4_text_encoding,

    )).parsed
