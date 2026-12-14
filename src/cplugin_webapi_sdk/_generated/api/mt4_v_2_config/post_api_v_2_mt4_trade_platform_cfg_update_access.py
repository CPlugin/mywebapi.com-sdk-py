from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.mt4_access import MT4Access
from ...models.mt4_access_api_response import MT4AccessApiResponse
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    *,
    body:    MT4Access  |     MT4Access  |     MT4Access  | Unset = UNSET,
    ip_from: int | Unset = UNSET,
    ip_to: int | Unset = UNSET,
    action: int | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_request_timeout, Unset):
        headers["X-Request-Timeout"] = str(x_request_timeout)




    

    params: dict[str, Any] = {}

    params["ipFrom"] = ip_from

    params["ipTo"] = ip_to

    params["action"] = action


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v2/MT4/{trade_platform}/CfgUpdateAccess".format(trade_platform=quote(str(trade_platform), safe=""),),
        "params": params,
    }

    if isinstance(body, MT4Access):
        
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/*+json"
    if isinstance(body, MT4Access):
        
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, MT4Access):
        
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json-patch+json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> MT4AccessApiResponse | None:
    if response.status_code == 200:
        response_200 = MT4AccessApiResponse.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[MT4AccessApiResponse]:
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
    body:    MT4Access  |     MT4Access  |     MT4Access  | Unset = UNSET,
    ip_from: int | Unset = UNSET,
    ip_to: int | Unset = UNSET,
    action: int | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[MT4AccessApiResponse]:
    r""" Update IP firewall rule

     Update an IP firewall rule, identified by the range and action it currently carries.

    Asks the trade server directly. The rule is identified by the range
    and action it currently carries: the row is located by the
    ipFrom, ipTo and
    action query values the read shows. Flow:
    <list type=\"number\"><item>Read the live rule list from the trade server.</item><item>Find the row
    whose range and action match the query — no
            match yields a NotFound envelope and nothing is written.</item><item>Apply the request over
    that row.</item><item>Write the result back.</item></list>
    If several rules share the same range and action, the first one the
    read returns is the one updated. `IpFrom`/`IpTo` in
    the body must fit in `[0, uint.MaxValue]`; out-of-range values
    are rejected with `error.code` = `Validation` before
    anything is written.

    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: The operation may still be completed by the server
    (`X-Request-Outcome: unknown`): check its result before repeating it.

    Args:
        trade_platform (UUID):
        ip_from (int | Unset):
        ip_to (int | Unset):
        action (int | Unset):
        x_request_timeout (float | Unset):
        body (MT4Access | Unset): v2 record for a single MT4 firewall (access) rule. Curated
            subset of
            the platform's ConAccess struct — drops the 17-int Reserved padding.
            IpFrom/IpTo are widened from uint to long so the JSON-serialized
            numeric value fits inside JS Number safely (no precision loss).
        body (MT4Access | Unset): v2 record for a single MT4 firewall (access) rule. Curated
            subset of
            the platform's ConAccess struct — drops the 17-int Reserved padding.
            IpFrom/IpTo are widened from uint to long so the JSON-serialized
            numeric value fits inside JS Number safely (no precision loss).
        body (MT4Access | Unset): v2 record for a single MT4 firewall (access) rule. Curated
            subset of
            the platform's ConAccess struct — drops the 17-int Reserved padding.
            IpFrom/IpTo are widened from uint to long so the JSON-serialized
            numeric value fits inside JS Number safely (no precision loss).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MT4AccessApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
body=body,
ip_from=ip_from,
ip_to=ip_to,
action=action,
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
    body:    MT4Access  |     MT4Access  |     MT4Access  | Unset = UNSET,
    ip_from: int | Unset = UNSET,
    ip_to: int | Unset = UNSET,
    action: int | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> MT4AccessApiResponse | None:
    r""" Update IP firewall rule

     Update an IP firewall rule, identified by the range and action it currently carries.

    Asks the trade server directly. The rule is identified by the range
    and action it currently carries: the row is located by the
    ipFrom, ipTo and
    action query values the read shows. Flow:
    <list type=\"number\"><item>Read the live rule list from the trade server.</item><item>Find the row
    whose range and action match the query — no
            match yields a NotFound envelope and nothing is written.</item><item>Apply the request over
    that row.</item><item>Write the result back.</item></list>
    If several rules share the same range and action, the first one the
    read returns is the one updated. `IpFrom`/`IpTo` in
    the body must fit in `[0, uint.MaxValue]`; out-of-range values
    are rejected with `error.code` = `Validation` before
    anything is written.

    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: The operation may still be completed by the server
    (`X-Request-Outcome: unknown`): check its result before repeating it.

    Args:
        trade_platform (UUID):
        ip_from (int | Unset):
        ip_to (int | Unset):
        action (int | Unset):
        x_request_timeout (float | Unset):
        body (MT4Access | Unset): v2 record for a single MT4 firewall (access) rule. Curated
            subset of
            the platform's ConAccess struct — drops the 17-int Reserved padding.
            IpFrom/IpTo are widened from uint to long so the JSON-serialized
            numeric value fits inside JS Number safely (no precision loss).
        body (MT4Access | Unset): v2 record for a single MT4 firewall (access) rule. Curated
            subset of
            the platform's ConAccess struct — drops the 17-int Reserved padding.
            IpFrom/IpTo are widened from uint to long so the JSON-serialized
            numeric value fits inside JS Number safely (no precision loss).
        body (MT4Access | Unset): v2 record for a single MT4 firewall (access) rule. Curated
            subset of
            the platform's ConAccess struct — drops the 17-int Reserved padding.
            IpFrom/IpTo are widened from uint to long so the JSON-serialized
            numeric value fits inside JS Number safely (no precision loss).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MT4AccessApiResponse
     """


    return sync_detailed(
        trade_platform=trade_platform,
client=client,
body=body,
ip_from=ip_from,
ip_to=ip_to,
action=action,
x_request_timeout=x_request_timeout,

    ).parsed

async def asyncio_detailed(
    trade_platform: UUID,
    *,
    client: AuthenticatedClient | Client,
    body:    MT4Access  |     MT4Access  |     MT4Access  | Unset = UNSET,
    ip_from: int | Unset = UNSET,
    ip_to: int | Unset = UNSET,
    action: int | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> Response[MT4AccessApiResponse]:
    r""" Update IP firewall rule

     Update an IP firewall rule, identified by the range and action it currently carries.

    Asks the trade server directly. The rule is identified by the range
    and action it currently carries: the row is located by the
    ipFrom, ipTo and
    action query values the read shows. Flow:
    <list type=\"number\"><item>Read the live rule list from the trade server.</item><item>Find the row
    whose range and action match the query — no
            match yields a NotFound envelope and nothing is written.</item><item>Apply the request over
    that row.</item><item>Write the result back.</item></list>
    If several rules share the same range and action, the first one the
    read returns is the one updated. `IpFrom`/`IpTo` in
    the body must fit in `[0, uint.MaxValue]`; out-of-range values
    are rejected with `error.code` = `Validation` before
    anything is written.

    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: The operation may still be completed by the server
    (`X-Request-Outcome: unknown`): check its result before repeating it.

    Args:
        trade_platform (UUID):
        ip_from (int | Unset):
        ip_to (int | Unset):
        action (int | Unset):
        x_request_timeout (float | Unset):
        body (MT4Access | Unset): v2 record for a single MT4 firewall (access) rule. Curated
            subset of
            the platform's ConAccess struct — drops the 17-int Reserved padding.
            IpFrom/IpTo are widened from uint to long so the JSON-serialized
            numeric value fits inside JS Number safely (no precision loss).
        body (MT4Access | Unset): v2 record for a single MT4 firewall (access) rule. Curated
            subset of
            the platform's ConAccess struct — drops the 17-int Reserved padding.
            IpFrom/IpTo are widened from uint to long so the JSON-serialized
            numeric value fits inside JS Number safely (no precision loss).
        body (MT4Access | Unset): v2 record for a single MT4 firewall (access) rule. Curated
            subset of
            the platform's ConAccess struct — drops the 17-int Reserved padding.
            IpFrom/IpTo are widened from uint to long so the JSON-serialized
            numeric value fits inside JS Number safely (no precision loss).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MT4AccessApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
body=body,
ip_from=ip_from,
ip_to=ip_to,
action=action,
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
    body:    MT4Access  |     MT4Access  |     MT4Access  | Unset = UNSET,
    ip_from: int | Unset = UNSET,
    ip_to: int | Unset = UNSET,
    action: int | Unset = UNSET,
    x_request_timeout: float | Unset = UNSET,

) -> MT4AccessApiResponse | None:
    r""" Update IP firewall rule

     Update an IP firewall rule, identified by the range and action it currently carries.

    Asks the trade server directly. The rule is identified by the range
    and action it currently carries: the row is located by the
    ipFrom, ipTo and
    action query values the read shows. Flow:
    <list type=\"number\"><item>Read the live rule list from the trade server.</item><item>Find the row
    whose range and action match the query — no
            match yields a NotFound envelope and nothing is written.</item><item>Apply the request over
    that row.</item><item>Write the result back.</item></list>
    If several rules share the same range and action, the first one the
    read returns is the one updated. `IpFrom`/`IpTo` in
    the body must fit in `[0, uint.MaxValue]`; out-of-range values
    are rejected with `error.code` = `Validation` before
    anything is written.

    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: The operation may still be completed by the server
    (`X-Request-Outcome: unknown`): check its result before repeating it.

    Args:
        trade_platform (UUID):
        ip_from (int | Unset):
        ip_to (int | Unset):
        action (int | Unset):
        x_request_timeout (float | Unset):
        body (MT4Access | Unset): v2 record for a single MT4 firewall (access) rule. Curated
            subset of
            the platform's ConAccess struct — drops the 17-int Reserved padding.
            IpFrom/IpTo are widened from uint to long so the JSON-serialized
            numeric value fits inside JS Number safely (no precision loss).
        body (MT4Access | Unset): v2 record for a single MT4 firewall (access) rule. Curated
            subset of
            the platform's ConAccess struct — drops the 17-int Reserved padding.
            IpFrom/IpTo are widened from uint to long so the JSON-serialized
            numeric value fits inside JS Number safely (no precision loss).
        body (MT4Access | Unset): v2 record for a single MT4 firewall (access) rule. Curated
            subset of
            the platform's ConAccess struct — drops the 17-int Reserved padding.
            IpFrom/IpTo are widened from uint to long so the JSON-serialized
            numeric value fits inside JS Number safely (no precision loss).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MT4AccessApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
client=client,
body=body,
ip_from=ip_from,
ip_to=ip_to,
action=action,
x_request_timeout=x_request_timeout,

    )).parsed
