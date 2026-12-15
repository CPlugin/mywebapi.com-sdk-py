from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="MT5ExternalAccount")



@_attrs_define
class MT5ExternalAccount:
    """ One trading account the user holds in an external system, and the gateway that links it to the platform.

        Attributes:
            account (None | str | Unset): The user's account number in that external system, exactly as the trade server
                stores it.
                The platform limits one account to 32 characters; it is an opaque identifier, not a login
                on this platform.
            gateway_id (None | str | Unset): Identifier of the gateway through which the platform interacts with the
                external system, as
                an unsigned 64-bit decimal string, for example `"18446744073709551615"`.
     """

    account: None | str | Unset = UNSET
    gateway_id: None | str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        account: None | str | Unset
        if isinstance(self.account, Unset):
            account = UNSET
        else:
            account = self.account

        gateway_id: None | str | Unset
        if isinstance(self.gateway_id, Unset):
            gateway_id = UNSET
        else:
            gateway_id = self.gateway_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if account is not UNSET:
            field_dict["account"] = account
        if gateway_id is not UNSET:
            field_dict["gatewayId"] = gateway_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_account(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        account = _parse_account(d.pop("account", UNSET))


        def _parse_gateway_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gateway_id = _parse_gateway_id(d.pop("gatewayId", UNSET))


        mt5_external_account = cls(
            account=account,
            gateway_id=gateway_id,
        )

        return mt5_external_account

