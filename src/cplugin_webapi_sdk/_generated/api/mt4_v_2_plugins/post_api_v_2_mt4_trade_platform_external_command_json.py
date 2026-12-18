from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.json_node_api_response import JsonNodeApiResponse
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    *,
    body: Any,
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
        "url": "/api/v2/MT4/{trade_platform}/ExternalCommandJSON".format(trade_platform=quote(str(trade_platform), safe=""),),
    }

    _kwargs["json"] = body

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | JsonNodeApiResponse | None:
    if response.status_code == 200:
        response_200 = JsonNodeApiResponse.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | JsonNodeApiResponse]:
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
    body: Any,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Response[Any | JsonNodeApiResponse]:
    """ Send plugin command (JSON)

     Plugin custom-command channel with JSON payload in both directions.

    Server-side call wrapping `ExternalCommandJSON`. The MT4
    server forwards the body to whichever installed plugin claims the
    command first; the first plugin returning `RET_OK` wins and its
    response becomes the v2 payload. The request body is sent verbatim
    (no field renaming, no schema enforcement) so the plugin author
    owns the over-the-wire contract on both ends.

    The platform trio (`ExternalCommand<TIn,TOut>` for binary
    marshal, `ExternalCommandCustom<T>` for caller-supplied
    serializer) is intentionally not exposed in v2 — those variants
    require compile-time struct layouts shared between client and
    plugin, which a REST surface cannot guarantee. Plugin developers
    who need binary transport should keep using the platform directly
    from the WebAPI process or build a dedicated binary endpoint.

    Idempotency-Key is strongly recommended — plugins may have side
    effects, and the channel itself gives no read-modify-write
    semantics.

    **Timeout:** 60 s by default, adjustable per request with the `X-Request-Timeout` header. When the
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
        body (Any): Any JSON value.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | JsonNodeApiResponse]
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
    body: Any,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Any | JsonNodeApiResponse | None:
    """ Send plugin command (JSON)

     Plugin custom-command channel with JSON payload in both directions.

    Server-side call wrapping `ExternalCommandJSON`. The MT4
    server forwards the body to whichever installed plugin claims the
    command first; the first plugin returning `RET_OK` wins and its
    response becomes the v2 payload. The request body is sent verbatim
    (no field renaming, no schema enforcement) so the plugin author
    owns the over-the-wire contract on both ends.

    The platform trio (`ExternalCommand<TIn,TOut>` for binary
    marshal, `ExternalCommandCustom<T>` for caller-supplied
    serializer) is intentionally not exposed in v2 — those variants
    require compile-time struct layouts shared between client and
    plugin, which a REST surface cannot guarantee. Plugin developers
    who need binary transport should keep using the platform directly
    from the WebAPI process or build a dedicated binary endpoint.

    Idempotency-Key is strongly recommended — plugins may have side
    effects, and the channel itself gives no read-modify-write
    semantics.

    **Timeout:** 60 s by default, adjustable per request with the `X-Request-Timeout` header. When the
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
        body (Any): Any JSON value.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | JsonNodeApiResponse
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
    body: Any,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Response[Any | JsonNodeApiResponse]:
    """ Send plugin command (JSON)

     Plugin custom-command channel with JSON payload in both directions.

    Server-side call wrapping `ExternalCommandJSON`. The MT4
    server forwards the body to whichever installed plugin claims the
    command first; the first plugin returning `RET_OK` wins and its
    response becomes the v2 payload. The request body is sent verbatim
    (no field renaming, no schema enforcement) so the plugin author
    owns the over-the-wire contract on both ends.

    The platform trio (`ExternalCommand<TIn,TOut>` for binary
    marshal, `ExternalCommandCustom<T>` for caller-supplied
    serializer) is intentionally not exposed in v2 — those variants
    require compile-time struct layouts shared between client and
    plugin, which a REST surface cannot guarantee. Plugin developers
    who need binary transport should keep using the platform directly
    from the WebAPI process or build a dedicated binary endpoint.

    Idempotency-Key is strongly recommended — plugins may have side
    effects, and the channel itself gives no read-modify-write
    semantics.

    **Timeout:** 60 s by default, adjustable per request with the `X-Request-Timeout` header. When the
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
        body (Any): Any JSON value.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | JsonNodeApiResponse]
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
    body: Any,
    x_request_timeout: float | Unset = UNSET,
    x_mt4_text_encoding: str | Unset = UNSET,

) -> Any | JsonNodeApiResponse | None:
    """ Send plugin command (JSON)

     Plugin custom-command channel with JSON payload in both directions.

    Server-side call wrapping `ExternalCommandJSON`. The MT4
    server forwards the body to whichever installed plugin claims the
    command first; the first plugin returning `RET_OK` wins and its
    response becomes the v2 payload. The request body is sent verbatim
    (no field renaming, no schema enforcement) so the plugin author
    owns the over-the-wire contract on both ends.

    The platform trio (`ExternalCommand<TIn,TOut>` for binary
    marshal, `ExternalCommandCustom<T>` for caller-supplied
    serializer) is intentionally not exposed in v2 — those variants
    require compile-time struct layouts shared between client and
    plugin, which a REST surface cannot guarantee. Plugin developers
    who need binary transport should keep using the platform directly
    from the WebAPI process or build a dedicated binary endpoint.

    Idempotency-Key is strongly recommended — plugins may have side
    effects, and the channel itself gives no read-modify-write
    semantics.

    **Timeout:** 60 s by default, adjustable per request with the `X-Request-Timeout` header. When the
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
        body (Any): Any JSON value.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | JsonNodeApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
client=client,
body=body,
x_request_timeout=x_request_timeout,
x_mt4_text_encoding=x_mt4_text_encoding,

    )).parsed
