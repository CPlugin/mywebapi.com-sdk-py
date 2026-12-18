from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.boolean_api_response import BooleanApiResponse
from ...models.users_passwords import UsersPasswords
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    login: int,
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
        "url": "/api/v2/MT5/{trade_platform}/UserPasswordCheck/{login}/{type_}".format(trade_platform=quote(str(trade_platform), safe=""),login=quote(str(login), safe=""),type_=quote(str(type_), safe=""),),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body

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
    login: int,
    type_: UsersPasswords,
    *,
    client: AuthenticatedClient | Client,
    body: str | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | BooleanApiResponse]:
    """ Check a user password

     Verifies the submitted value against the stored password of the given slot —
    `Main`, `Investor` or `API`. `Trader` is not a slot of the platform
    and is refused. The call only compares values and changes nothing. It answers `true`
    when the password matches and `false` when it does not, so a wrong password is not an
    error.
    <br>
    Because the answer tells whether a guessed password is right, the call is protected
    against being used as a password oracle: it requires the right to change user records
    (not a read-only key), and after five wrong values for the same platform and account
    within fifteen minutes further checks are refused with the `Busy` error until the
    window passes.


    **Timeout:** 10 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    Args:
        trade_platform (UUID):
        login (int): A whole number up to 18446744073709551615. A JavaScript client, or any reader
            that parses JSON numbers as 64-bit floating point, is exact only up to 9007199254740991
            (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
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
        Response[Any | BooleanApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
login=login,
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
    login: int,
    type_: UsersPasswords,
    *,
    client: AuthenticatedClient | Client,
    body: str | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Any | BooleanApiResponse | None:
    """ Check a user password

     Verifies the submitted value against the stored password of the given slot —
    `Main`, `Investor` or `API`. `Trader` is not a slot of the platform
    and is refused. The call only compares values and changes nothing. It answers `true`
    when the password matches and `false` when it does not, so a wrong password is not an
    error.
    <br>
    Because the answer tells whether a guessed password is right, the call is protected
    against being used as a password oracle: it requires the right to change user records
    (not a read-only key), and after five wrong values for the same platform and account
    within fifteen minutes further checks are refused with the `Busy` error until the
    window passes.


    **Timeout:** 10 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    Args:
        trade_platform (UUID):
        login (int): A whole number up to 18446744073709551615. A JavaScript client, or any reader
            that parses JSON numbers as 64-bit floating point, is exact only up to 9007199254740991
            (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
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
        Any | BooleanApiResponse
     """


    return sync_detailed(
        trade_platform=trade_platform,
login=login,
type_=type_,
client=client,
body=body,
x_request_timeout=x_request_timeout,

    ).parsed

async def asyncio_detailed(
    trade_platform: UUID,
    login: int,
    type_: UsersPasswords,
    *,
    client: AuthenticatedClient | Client,
    body: str | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | BooleanApiResponse]:
    """ Check a user password

     Verifies the submitted value against the stored password of the given slot —
    `Main`, `Investor` or `API`. `Trader` is not a slot of the platform
    and is refused. The call only compares values and changes nothing. It answers `true`
    when the password matches and `false` when it does not, so a wrong password is not an
    error.
    <br>
    Because the answer tells whether a guessed password is right, the call is protected
    against being used as a password oracle: it requires the right to change user records
    (not a read-only key), and after five wrong values for the same platform and account
    within fifteen minutes further checks are refused with the `Busy` error until the
    window passes.


    **Timeout:** 10 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    Args:
        trade_platform (UUID):
        login (int): A whole number up to 18446744073709551615. A JavaScript client, or any reader
            that parses JSON numbers as 64-bit floating point, is exact only up to 9007199254740991
            (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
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
        Response[Any | BooleanApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
login=login,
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
    login: int,
    type_: UsersPasswords,
    *,
    client: AuthenticatedClient | Client,
    body: str | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Any | BooleanApiResponse | None:
    """ Check a user password

     Verifies the submitted value against the stored password of the given slot —
    `Main`, `Investor` or `API`. `Trader` is not a slot of the platform
    and is refused. The call only compares values and changes nothing. It answers `true`
    when the password matches and `false` when it does not, so a wrong password is not an
    error.
    <br>
    Because the answer tells whether a guessed password is right, the call is protected
    against being used as a password oracle: it requires the right to change user records
    (not a read-only key), and after five wrong values for the same platform and account
    within fifteen minutes further checks are refused with the `Busy` error until the
    window passes.


    **Timeout:** 10 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: Nothing was changed; the request is safe to repeat.

    Args:
        trade_platform (UUID):
        login (int): A whole number up to 18446744073709551615. A JavaScript client, or any reader
            that parses JSON numbers as 64-bit floating point, is exact only up to 9007199254740991
            (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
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
        Any | BooleanApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
login=login,
type_=type_,
client=client,
body=body,
x_request_timeout=x_request_timeout,

    )).parsed
