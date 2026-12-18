from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.mt5_user_api_response import MT5UserApiResponse
from ...models.mt5_user_update import MT5UserUpdate
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    *,
    body: MT5UserUpdate | Unset = UNSET,
    login: int | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_request_timeout, Unset):
        headers["X-Request-Timeout"] = str(x_request_timeout)




    

    params: dict[str, Any] = {}

    params["login"] = login


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v2/MT5/{trade_platform}/UserUpdate".format(trade_platform=quote(str(trade_platform), safe=""),),
        "params": params,
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | MT5UserApiResponse | None:
    if response.status_code == 200:
        response_200 = MT5UserApiResponse.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | MT5UserApiResponse]:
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
    body: MT5UserUpdate | Unset = UNSET,
    login: int | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | MT5UserApiResponse]:
    r""" Update a user record

     <br>
                Changes the account named by the `login` query parameter. Only the fields present in
                the body are written: the record is read from the trade server, the body is applied over
                it, and the merged record is written back. A field left out keeps its server value; for
                the string fields, omitting the key keeps the value while sending `\"\"` clears it. A
                body without any field is rejected. The body must be the user update object — a full
    user
                record is not accepted.

    <br>
                The login identifies the record and is not part of the body; it is never changed by
                this call. An unknown login is answered with the trade server's error code. An unknown
                value of an enum field is answered as a validation error. The response is the updated
                record.


    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        login (int | Unset): A whole number up to 18446744073709551615. A JavaScript client, or
            any reader that parses JSON numbers as 64-bit floating point, is exact only up to
            9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
        x_request_timeout (float | Unset):
        body (MT5UserUpdate | Unset): MT5 user update record: the editable field set of an
            account, every field optional.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT5UserApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
body=body,
login=login,
x_request_timeout=x_request_timeout,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    trade_platform: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: MT5UserUpdate | Unset = UNSET,
    login: int | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Any | MT5UserApiResponse | None:
    r""" Update a user record

     <br>
                Changes the account named by the `login` query parameter. Only the fields present in
                the body are written: the record is read from the trade server, the body is applied over
                it, and the merged record is written back. A field left out keeps its server value; for
                the string fields, omitting the key keeps the value while sending `\"\"` clears it. A
                body without any field is rejected. The body must be the user update object — a full
    user
                record is not accepted.

    <br>
                The login identifies the record and is not part of the body; it is never changed by
                this call. An unknown login is answered with the trade server's error code. An unknown
                value of an enum field is answered as a validation error. The response is the updated
                record.


    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        login (int | Unset): A whole number up to 18446744073709551615. A JavaScript client, or
            any reader that parses JSON numbers as 64-bit floating point, is exact only up to
            9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
        x_request_timeout (float | Unset):
        body (MT5UserUpdate | Unset): MT5 user update record: the editable field set of an
            account, every field optional.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT5UserApiResponse
     """


    return sync_detailed(
        trade_platform=trade_platform,
client=client,
body=body,
login=login,
x_request_timeout=x_request_timeout,

    ).parsed

async def asyncio_detailed(
    trade_platform: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: MT5UserUpdate | Unset = UNSET,
    login: int | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | MT5UserApiResponse]:
    r""" Update a user record

     <br>
                Changes the account named by the `login` query parameter. Only the fields present in
                the body are written: the record is read from the trade server, the body is applied over
                it, and the merged record is written back. A field left out keeps its server value; for
                the string fields, omitting the key keeps the value while sending `\"\"` clears it. A
                body without any field is rejected. The body must be the user update object — a full
    user
                record is not accepted.

    <br>
                The login identifies the record and is not part of the body; it is never changed by
                this call. An unknown login is answered with the trade server's error code. An unknown
                value of an enum field is answered as a validation error. The response is the updated
                record.


    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        login (int | Unset): A whole number up to 18446744073709551615. A JavaScript client, or
            any reader that parses JSON numbers as 64-bit floating point, is exact only up to
            9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
        x_request_timeout (float | Unset):
        body (MT5UserUpdate | Unset): MT5 user update record: the editable field set of an
            account, every field optional.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT5UserApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
body=body,
login=login,
x_request_timeout=x_request_timeout,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    trade_platform: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: MT5UserUpdate | Unset = UNSET,
    login: int | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Any | MT5UserApiResponse | None:
    r""" Update a user record

     <br>
                Changes the account named by the `login` query parameter. Only the fields present in
                the body are written: the record is read from the trade server, the body is applied over
                it, and the merged record is written back. A field left out keeps its server value; for
                the string fields, omitting the key keeps the value while sending `\"\"` clears it. A
                body without any field is rejected. The body must be the user update object — a full
    user
                record is not accepted.

    <br>
                The login identifies the record and is not part of the body; it is never changed by
                this call. An unknown login is answered with the trade server's error code. An unknown
                value of an enum field is answered as a validation error. The response is the updated
                record.


    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        login (int | Unset): A whole number up to 18446744073709551615. A JavaScript client, or
            any reader that parses JSON numbers as 64-bit floating point, is exact only up to
            9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
        x_request_timeout (float | Unset):
        body (MT5UserUpdate | Unset): MT5 user update record: the editable field set of an
            account, every field optional.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT5UserApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
client=client,
body=body,
login=login,
x_request_timeout=x_request_timeout,

    )).parsed
