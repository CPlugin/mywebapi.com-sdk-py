from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.mt5_mail_send_request import MT5MailSendRequest
from ...models.mt5_result_api_response import MT5ResultApiResponse
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    *,
    body: MT5MailSendRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_request_timeout, Unset):
        headers["X-Request-Timeout"] = str(x_request_timeout)




    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v2/MT5/{trade_platform}/MailSend".format(trade_platform=quote(str(trade_platform), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | MT5ResultApiResponse | None:
    if response.status_code == 200:
        response_200 = MT5ResultApiResponse.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | MT5ResultApiResponse]:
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
    body: MT5MailSendRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | MT5ResultApiResponse]:
    """ Send a message through the internal mail

     Sends a message to the account with the given login through the internal mail system of the
    trade server. The sender is filled by the server with the account the API uses to connect,
    so it is not part of the request; the subject and the recipient are required, and a request
    without either is refused as invalid before the server is asked.

    The body and the attachments travel whole and are stored as sent. The body is limited to
    1 MB, a message carries at most 10 files, and their contents together are limited to 10 MB; a
    larger message is refused as invalid before the server is asked. The platform substitutes
    the account macros (login, name, currency, balance, credit, equity, margin, free margin,
    margin level, leverage) with the data of the recipient when the message is shown.
    Every call sends a new message: a repeated request after a timeout may deliver a second copy.

    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        body (MT5MailSendRequest | Unset): Message to send through the internal mail system of the
            trade server.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT5ResultApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
body=body,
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
    body: MT5MailSendRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Any | MT5ResultApiResponse | None:
    """ Send a message through the internal mail

     Sends a message to the account with the given login through the internal mail system of the
    trade server. The sender is filled by the server with the account the API uses to connect,
    so it is not part of the request; the subject and the recipient are required, and a request
    without either is refused as invalid before the server is asked.

    The body and the attachments travel whole and are stored as sent. The body is limited to
    1 MB, a message carries at most 10 files, and their contents together are limited to 10 MB; a
    larger message is refused as invalid before the server is asked. The platform substitutes
    the account macros (login, name, currency, balance, credit, equity, margin, free margin,
    margin level, leverage) with the data of the recipient when the message is shown.
    Every call sends a new message: a repeated request after a timeout may deliver a second copy.

    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        body (MT5MailSendRequest | Unset): Message to send through the internal mail system of the
            trade server.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT5ResultApiResponse
     """


    return sync_detailed(
        trade_platform=trade_platform,
client=client,
body=body,
x_request_timeout=x_request_timeout,

    ).parsed

async def asyncio_detailed(
    trade_platform: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: MT5MailSendRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | MT5ResultApiResponse]:
    """ Send a message through the internal mail

     Sends a message to the account with the given login through the internal mail system of the
    trade server. The sender is filled by the server with the account the API uses to connect,
    so it is not part of the request; the subject and the recipient are required, and a request
    without either is refused as invalid before the server is asked.

    The body and the attachments travel whole and are stored as sent. The body is limited to
    1 MB, a message carries at most 10 files, and their contents together are limited to 10 MB; a
    larger message is refused as invalid before the server is asked. The platform substitutes
    the account macros (login, name, currency, balance, credit, equity, margin, free margin,
    margin level, leverage) with the data of the recipient when the message is shown.
    Every call sends a new message: a repeated request after a timeout may deliver a second copy.

    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        body (MT5MailSendRequest | Unset): Message to send through the internal mail system of the
            trade server.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT5ResultApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
body=body,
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
    body: MT5MailSendRequest | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Any | MT5ResultApiResponse | None:
    """ Send a message through the internal mail

     Sends a message to the account with the given login through the internal mail system of the
    trade server. The sender is filled by the server with the account the API uses to connect,
    so it is not part of the request; the subject and the recipient are required, and a request
    without either is refused as invalid before the server is asked.

    The body and the attachments travel whole and are stored as sent. The body is limited to
    1 MB, a message carries at most 10 files, and their contents together are limited to 10 MB; a
    larger message is refused as invalid before the server is asked. The platform substitutes
    the account macros (login, name, currency, balance, credit, equity, margin, free margin,
    margin level, leverage) with the data of the recipient when the message is shown.
    Every call sends a new message: a repeated request after a timeout may deliver a second copy.

    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        x_request_timeout (float | Unset):
        body (MT5MailSendRequest | Unset): Message to send through the internal mail system of the
            trade server.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT5ResultApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
client=client,
body=body,
x_request_timeout=x_request_timeout,

    )).parsed
