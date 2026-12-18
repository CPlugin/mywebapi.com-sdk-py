from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.mt5_result_api_response import MT5ResultApiResponse
from ...models.users_passwords import UsersPasswords
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    type_: UsersPasswords,
    *,
    body: str | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_request_timeout, Unset):
        headers["X-Request-Timeout"] = str(x_request_timeout)




    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v2/MT5/{trade_platform}/PasswordChange/{type_}".format(trade_platform=quote(str(trade_platform), safe=""),type_=quote(str(type_), safe=""),),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body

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
    type_: UsersPasswords,
    *,
    client: AuthenticatedClient | Client,
    body: str | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | MT5ResultApiResponse]:
    """ Change the password of the manager account used by the connection

     Replaces the stored password of the account the API uses to connect to the trade server. The
    change is made by the account itself and applies to the password type given in the route:
    `Main`, `Investor` or `API`. Any other value is refused.

    <br>
    The stored connection settings are updated by the same call only when the changed type is
    `Main`, the password the connection is known to present: the new password is written
    to the trade platform's connection record before the call answers, so the next reconnect
    presents it. If that write fails, the call tries to change the password on the trade server
    back and answers an error. When the change back is refused, or the previous stored value is
    unknown so there is nothing to change back to, the answer says so: the trade server then
    holds the new password while the stored settings hold the old one, and the stored settings
    must be corrected before the next reconnect.
    <br>
    For `API`, and for `Investor`, only the password stored on the trade server is
    changed: the stored connection settings are left alone. Whether the manager connection can
    authenticate with an API-type password is not confirmed, so no claim is made about it and
    the connection settings are not pointed at it.


    The call changes a credential of the platform and writes an audit line.

    The new password must have at least 8 characters and all four character kinds — a lower case
    letter, an upper case letter, a digit and a special character such as `#`, `@`
    or `!` — for each of the three types, and meet the minimum length of the group of the
    account. A value without them is answered as `Validation` with the missing part named.
    Measured on build 5661 of the platform: the Manager API refuses such a value itself
    (`MT_RET_ERR_PARAMS`) before the trade server is asked, although its documentation of
    this call speaks of two of three kinds. A value equal to the current password, or to a recent
    one, is also refused with `MT5Error``MT_RET_ERR_PARAMS`: the API cannot tell this
    case from the others.

    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        type_ (UsersPasswords): Password slot of an account. The trade server has these three
            slots only: the master
            (`Main`), the investor and the API password. `Trader` is not a slot of the
            platform and is not accepted by the API.
        x_request_timeout (float | Unset):
        body (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT5ResultApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
type_=type_,
body=body,
x_request_timeout=x_request_timeout,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    trade_platform: UUID,
    type_: UsersPasswords,
    *,
    client: AuthenticatedClient | Client,
    body: str | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Any | MT5ResultApiResponse | None:
    """ Change the password of the manager account used by the connection

     Replaces the stored password of the account the API uses to connect to the trade server. The
    change is made by the account itself and applies to the password type given in the route:
    `Main`, `Investor` or `API`. Any other value is refused.

    <br>
    The stored connection settings are updated by the same call only when the changed type is
    `Main`, the password the connection is known to present: the new password is written
    to the trade platform's connection record before the call answers, so the next reconnect
    presents it. If that write fails, the call tries to change the password on the trade server
    back and answers an error. When the change back is refused, or the previous stored value is
    unknown so there is nothing to change back to, the answer says so: the trade server then
    holds the new password while the stored settings hold the old one, and the stored settings
    must be corrected before the next reconnect.
    <br>
    For `API`, and for `Investor`, only the password stored on the trade server is
    changed: the stored connection settings are left alone. Whether the manager connection can
    authenticate with an API-type password is not confirmed, so no claim is made about it and
    the connection settings are not pointed at it.


    The call changes a credential of the platform and writes an audit line.

    The new password must have at least 8 characters and all four character kinds — a lower case
    letter, an upper case letter, a digit and a special character such as `#`, `@`
    or `!` — for each of the three types, and meet the minimum length of the group of the
    account. A value without them is answered as `Validation` with the missing part named.
    Measured on build 5661 of the platform: the Manager API refuses such a value itself
    (`MT_RET_ERR_PARAMS`) before the trade server is asked, although its documentation of
    this call speaks of two of three kinds. A value equal to the current password, or to a recent
    one, is also refused with `MT5Error``MT_RET_ERR_PARAMS`: the API cannot tell this
    case from the others.

    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        type_ (UsersPasswords): Password slot of an account. The trade server has these three
            slots only: the master
            (`Main`), the investor and the API password. `Trader` is not a slot of the
            platform and is not accepted by the API.
        x_request_timeout (float | Unset):
        body (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT5ResultApiResponse
     """


    return sync_detailed(
        trade_platform=trade_platform,
type_=type_,
client=client,
body=body,
x_request_timeout=x_request_timeout,

    ).parsed

async def asyncio_detailed(
    trade_platform: UUID,
    type_: UsersPasswords,
    *,
    client: AuthenticatedClient | Client,
    body: str | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | MT5ResultApiResponse]:
    """ Change the password of the manager account used by the connection

     Replaces the stored password of the account the API uses to connect to the trade server. The
    change is made by the account itself and applies to the password type given in the route:
    `Main`, `Investor` or `API`. Any other value is refused.

    <br>
    The stored connection settings are updated by the same call only when the changed type is
    `Main`, the password the connection is known to present: the new password is written
    to the trade platform's connection record before the call answers, so the next reconnect
    presents it. If that write fails, the call tries to change the password on the trade server
    back and answers an error. When the change back is refused, or the previous stored value is
    unknown so there is nothing to change back to, the answer says so: the trade server then
    holds the new password while the stored settings hold the old one, and the stored settings
    must be corrected before the next reconnect.
    <br>
    For `API`, and for `Investor`, only the password stored on the trade server is
    changed: the stored connection settings are left alone. Whether the manager connection can
    authenticate with an API-type password is not confirmed, so no claim is made about it and
    the connection settings are not pointed at it.


    The call changes a credential of the platform and writes an audit line.

    The new password must have at least 8 characters and all four character kinds — a lower case
    letter, an upper case letter, a digit and a special character such as `#`, `@`
    or `!` — for each of the three types, and meet the minimum length of the group of the
    account. A value without them is answered as `Validation` with the missing part named.
    Measured on build 5661 of the platform: the Manager API refuses such a value itself
    (`MT_RET_ERR_PARAMS`) before the trade server is asked, although its documentation of
    this call speaks of two of three kinds. A value equal to the current password, or to a recent
    one, is also refused with `MT5Error``MT_RET_ERR_PARAMS`: the API cannot tell this
    case from the others.

    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        type_ (UsersPasswords): Password slot of an account. The trade server has these three
            slots only: the master
            (`Main`), the investor and the API password. `Trader` is not a slot of the
            platform and is not accepted by the API.
        x_request_timeout (float | Unset):
        body (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT5ResultApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
type_=type_,
body=body,
x_request_timeout=x_request_timeout,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    trade_platform: UUID,
    type_: UsersPasswords,
    *,
    client: AuthenticatedClient | Client,
    body: str | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Any | MT5ResultApiResponse | None:
    """ Change the password of the manager account used by the connection

     Replaces the stored password of the account the API uses to connect to the trade server. The
    change is made by the account itself and applies to the password type given in the route:
    `Main`, `Investor` or `API`. Any other value is refused.

    <br>
    The stored connection settings are updated by the same call only when the changed type is
    `Main`, the password the connection is known to present: the new password is written
    to the trade platform's connection record before the call answers, so the next reconnect
    presents it. If that write fails, the call tries to change the password on the trade server
    back and answers an error. When the change back is refused, or the previous stored value is
    unknown so there is nothing to change back to, the answer says so: the trade server then
    holds the new password while the stored settings hold the old one, and the stored settings
    must be corrected before the next reconnect.
    <br>
    For `API`, and for `Investor`, only the password stored on the trade server is
    changed: the stored connection settings are left alone. Whether the manager connection can
    authenticate with an API-type password is not confirmed, so no claim is made about it and
    the connection settings are not pointed at it.


    The call changes a credential of the platform and writes an audit line.

    The new password must have at least 8 characters and all four character kinds — a lower case
    letter, an upper case letter, a digit and a special character such as `#`, `@`
    or `!` — for each of the three types, and meet the minimum length of the group of the
    account. A value without them is answered as `Validation` with the missing part named.
    Measured on build 5661 of the platform: the Manager API refuses such a value itself
    (`MT_RET_ERR_PARAMS`) before the trade server is asked, although its documentation of
    this call speaks of two of three kinds. A value equal to the current password, or to a recent
    one, is also refused with `MT5Error``MT_RET_ERR_PARAMS`: the API cannot tell this
    case from the others.

    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        type_ (UsersPasswords): Password slot of an account. The trade server has these three
            slots only: the master
            (`Main`), the investor and the API password. `Trader` is not a slot of the
            platform and is not accepted by the API.
        x_request_timeout (float | Unset):
        body (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT5ResultApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
type_=type_,
client=client,
body=body,
x_request_timeout=x_request_timeout,

    )).parsed
