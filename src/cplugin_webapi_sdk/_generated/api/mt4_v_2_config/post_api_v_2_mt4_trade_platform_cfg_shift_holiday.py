from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.boolean_api_response import BooleanApiResponse
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    *,
    year: int | Unset = UNSET,
    month: int | Unset = UNSET,
    day: int | Unset = UNSET,
    from_: int | Unset = UNSET,
    symbol: str | Unset = UNSET,
    shift: int | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_request_timeout, Unset):
        headers["X-Request-Timeout"] = str(x_request_timeout)




    

    params: dict[str, Any] = {}

    params["year"] = year

    params["month"] = month

    params["day"] = day

    params["from"] = from_

    params["symbol"] = symbol

    params["shift"] = shift


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v2/MT4/{trade_platform}/CfgShiftHoliday".format(trade_platform=quote(str(trade_platform), safe=""),),
        "params": params,
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> BooleanApiResponse | None:
    if response.status_code == 200:
        response_200 = BooleanApiResponse.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[BooleanApiResponse]:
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
    year: int | Unset = UNSET,
    month: int | Unset = UNSET,
    day: int | Unset = UNSET,
    from_: int | Unset = UNSET,
    symbol: str | Unset = UNSET,
    shift: int | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[BooleanApiResponse]:
    """ Reorder holiday entry

     Reorders an entry in the holiday-calendar table by relative displacement, identified by its date,
    trading-window start and symbol.
    <br>
    Only the calls made through this process are serialised with each other.
    Another MT4 session can still change the table concurrently: the SDK
    offers no compare-and-set and no row lock, so such an external change
    remains a risk.


    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        year (int | Unset):
        month (int | Unset):
        day (int | Unset):
        from_ (int | Unset):
        symbol (str | Unset):
        shift (int | Unset):
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BooleanApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
year=year,
month=month,
day=day,
from_=from_,
symbol=symbol,
shift=shift,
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
    year: int | Unset = UNSET,
    month: int | Unset = UNSET,
    day: int | Unset = UNSET,
    from_: int | Unset = UNSET,
    symbol: str | Unset = UNSET,
    shift: int | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> BooleanApiResponse | None:
    """ Reorder holiday entry

     Reorders an entry in the holiday-calendar table by relative displacement, identified by its date,
    trading-window start and symbol.
    <br>
    Only the calls made through this process are serialised with each other.
    Another MT4 session can still change the table concurrently: the SDK
    offers no compare-and-set and no row lock, so such an external change
    remains a risk.


    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        year (int | Unset):
        month (int | Unset):
        day (int | Unset):
        from_ (int | Unset):
        symbol (str | Unset):
        shift (int | Unset):
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BooleanApiResponse
     """


    return sync_detailed(
        trade_platform=trade_platform,
client=client,
year=year,
month=month,
day=day,
from_=from_,
symbol=symbol,
shift=shift,
x_request_timeout=x_request_timeout,

    ).parsed

async def asyncio_detailed(
    trade_platform: UUID,
    *,
    client: AuthenticatedClient | Client,
    year: int | Unset = UNSET,
    month: int | Unset = UNSET,
    day: int | Unset = UNSET,
    from_: int | Unset = UNSET,
    symbol: str | Unset = UNSET,
    shift: int | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[BooleanApiResponse]:
    """ Reorder holiday entry

     Reorders an entry in the holiday-calendar table by relative displacement, identified by its date,
    trading-window start and symbol.
    <br>
    Only the calls made through this process are serialised with each other.
    Another MT4 session can still change the table concurrently: the SDK
    offers no compare-and-set and no row lock, so such an external change
    remains a risk.


    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        year (int | Unset):
        month (int | Unset):
        day (int | Unset):
        from_ (int | Unset):
        symbol (str | Unset):
        shift (int | Unset):
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BooleanApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
year=year,
month=month,
day=day,
from_=from_,
symbol=symbol,
shift=shift,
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
    year: int | Unset = UNSET,
    month: int | Unset = UNSET,
    day: int | Unset = UNSET,
    from_: int | Unset = UNSET,
    symbol: str | Unset = UNSET,
    shift: int | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> BooleanApiResponse | None:
    """ Reorder holiday entry

     Reorders an entry in the holiday-calendar table by relative displacement, identified by its date,
    trading-window start and symbol.
    <br>
    Only the calls made through this process are serialised with each other.
    Another MT4 session can still change the table concurrently: the SDK
    offers no compare-and-set and no row lock, so such an external change
    remains a risk.


    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        year (int | Unset):
        month (int | Unset):
        day (int | Unset):
        from_ (int | Unset):
        symbol (str | Unset):
        shift (int | Unset):
        x_request_timeout (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BooleanApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
client=client,
year=year,
month=month,
day=day,
from_=from_,
symbol=symbol,
shift=shift,
x_request_timeout=x_request_timeout,

    )).parsed
