from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.mt5_con_group_api_response import MT5ConGroupApiResponse
from ...models.patch_api_v2mt5_trade_platform_group_record_group_json_body import PatchApiV2MT5TradePlatformGroupRecordGroupJsonBody
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    trade_platform: UUID,
    group: str,
    *,
    body: PatchApiV2MT5TradePlatformGroupRecordGroupJsonBody,
    x_request_timeout: float | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_request_timeout, Unset):
        headers["X-Request-Timeout"] = str(x_request_timeout)




    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/api/v2/MT5/{trade_platform}/GroupRecord/{group}".format(trade_platform=quote(str(trade_platform), safe=""),group=quote(str(group), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | MT5ConGroupApiResponse | None:
    if response.status_code == 200:
        response_200 = MT5ConGroupApiResponse.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | MT5ConGroupApiResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    trade_platform: UUID,
    group: str,
    *,
    client: AuthenticatedClient | Client,
    body: PatchApiV2MT5TradePlatformGroupRecordGroupJsonBody,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | MT5ConGroupApiResponse]:
    """ Partially update a group

     Send only the fields you want to change; omitted fields keep their current values and are
    not written back. An object with no fields, a field that is not part of the update record,
    an explicit `null` and a value of the wrong type are refused as validation errors —
    a mistyped key never becomes a silent no-op. Returns the updated record.
    <br>
    If the change was written but the record cannot be read back, the answer is
    `OutcomeUnknown` rather than an error: the update is in place and only the
    echo is missing, so read the group before repeating the change.

    The answer carries the whole updated record, including the SMTP credentials of the mail
    reports server (`ReportsSMTPLogin`, `ReportsSMTPPass`).

    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        group (str):
        x_request_timeout (float | Unset):
        body (PatchApiV2MT5TradePlatformGroupRecordGroupJsonBody): Only the fields to change; the
            rest of the record stays as it is.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT5ConGroupApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
group=group,
body=body,
x_request_timeout=x_request_timeout,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    trade_platform: UUID,
    group: str,
    *,
    client: AuthenticatedClient | Client,
    body: PatchApiV2MT5TradePlatformGroupRecordGroupJsonBody,
    x_request_timeout: float | Unset = UNSET,

) -> Any | MT5ConGroupApiResponse | None:
    """ Partially update a group

     Send only the fields you want to change; omitted fields keep their current values and are
    not written back. An object with no fields, a field that is not part of the update record,
    an explicit `null` and a value of the wrong type are refused as validation errors —
    a mistyped key never becomes a silent no-op. Returns the updated record.
    <br>
    If the change was written but the record cannot be read back, the answer is
    `OutcomeUnknown` rather than an error: the update is in place and only the
    echo is missing, so read the group before repeating the change.

    The answer carries the whole updated record, including the SMTP credentials of the mail
    reports server (`ReportsSMTPLogin`, `ReportsSMTPPass`).

    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        group (str):
        x_request_timeout (float | Unset):
        body (PatchApiV2MT5TradePlatformGroupRecordGroupJsonBody): Only the fields to change; the
            rest of the record stays as it is.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT5ConGroupApiResponse
     """


    return sync_detailed(
        trade_platform=trade_platform,
group=group,
client=client,
body=body,
x_request_timeout=x_request_timeout,

    ).parsed

async def asyncio_detailed(
    trade_platform: UUID,
    group: str,
    *,
    client: AuthenticatedClient | Client,
    body: PatchApiV2MT5TradePlatformGroupRecordGroupJsonBody,
    x_request_timeout: float | Unset = UNSET,

) -> Response[Any | MT5ConGroupApiResponse]:
    """ Partially update a group

     Send only the fields you want to change; omitted fields keep their current values and are
    not written back. An object with no fields, a field that is not part of the update record,
    an explicit `null` and a value of the wrong type are refused as validation errors —
    a mistyped key never becomes a silent no-op. Returns the updated record.
    <br>
    If the change was written but the record cannot be read back, the answer is
    `OutcomeUnknown` rather than an error: the update is in place and only the
    echo is missing, so read the group before repeating the change.

    The answer carries the whole updated record, including the SMTP credentials of the mail
    reports server (`ReportsSMTPLogin`, `ReportsSMTPPass`).

    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        group (str):
        x_request_timeout (float | Unset):
        body (PatchApiV2MT5TradePlatformGroupRecordGroupJsonBody): Only the fields to change; the
            rest of the record stays as it is.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | MT5ConGroupApiResponse]
     """


    kwargs = _get_kwargs(
        trade_platform=trade_platform,
group=group,
body=body,
x_request_timeout=x_request_timeout,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    trade_platform: UUID,
    group: str,
    *,
    client: AuthenticatedClient | Client,
    body: PatchApiV2MT5TradePlatformGroupRecordGroupJsonBody,
    x_request_timeout: float | Unset = UNSET,

) -> Any | MT5ConGroupApiResponse | None:
    """ Partially update a group

     Send only the fields you want to change; omitted fields keep their current values and are
    not written back. An object with no fields, a field that is not part of the update record,
    an explicit `null` and a value of the wrong type are refused as validation errors —
    a mistyped key never becomes a silent no-op. Returns the updated record.
    <br>
    If the change was written but the record cannot be read back, the answer is
    `OutcomeUnknown` rather than an error: the update is in place and only the
    echo is missing, so read the group before repeating the change.

    The answer carries the whole updated record, including the SMTP credentials of the mail
    reports server (`ReportsSMTPLogin`, `ReportsSMTPPass`).

    **Timeout:** 15 s by default, adjustable per request with the `X-Request-Timeout` header. When the
    trade server does not answer in time: `X-Request-Outcome: not-started` means the call never reached
    the trade server: nothing was changed and the request is safe to repeat. `X-Request-Outcome:
    unknown` means it had already started: the trade server may still complete it, or it may have
    consumed what it read. Check the result before repeating the request: a blind retry can apply it
    twice or lose what was read.

    Args:
        trade_platform (UUID):
        group (str):
        x_request_timeout (float | Unset):
        body (PatchApiV2MT5TradePlatformGroupRecordGroupJsonBody): Only the fields to change; the
            rest of the record stays as it is.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | MT5ConGroupApiResponse
     """


    return (await asyncio_detailed(
        trade_platform=trade_platform,
group=group,
client=client,
body=body,
x_request_timeout=x_request_timeout,

    )).parsed
