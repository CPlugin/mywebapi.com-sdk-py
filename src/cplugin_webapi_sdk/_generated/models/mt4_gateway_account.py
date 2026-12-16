from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.en_gateway_account_flags import EnGatewayAccountFlags
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="MT4GatewayAccount")



@_attrs_define
class MT4GatewayAccount:
    """ v2 record for a single MT4 STP gateway-account configuration entry: every
    member of the platform's `ConGatewayAccount`, including the STP password
    and the reserved block. NotifyLogins is preserved as int[8] because the
    platform exposes a fixed-size 8-slot array.

        Attributes:
            address (None | str | Unset): External MT4 server address (host:port string)
            enable (bool | Unset): Whether the gateway-account entry is active
            flags (EnGatewayAccountFlags | Unset):
            id (int | Unset): Internal id (stable identifier)
            login (int | Unset): STP MT4 login (account number on the external server)
            name (None | str | Unset): Public name of the gateway account
            notify_logins (list[int] | None | Unset): Logins of broker managers receiving internal-email gateway
                notifications (fixed-size 8 slots)
            password (None | str | Unset): STP password on the external server
            reserved (list[int] | None | Unset): Platform reserved block (23 ints)
            type_ (int | Unset): Gateway type (obsolete in modern MT4 builds — preserved for API completeness)
     """

    address: None | str | Unset = UNSET
    enable: bool | Unset = UNSET
    flags: EnGatewayAccountFlags | Unset = UNSET
    id: int | Unset = UNSET
    login: int | Unset = UNSET
    name: None | str | Unset = UNSET
    notify_logins: list[int] | None | Unset = UNSET
    password: None | str | Unset = UNSET
    reserved: list[int] | None | Unset = UNSET
    type_: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        address: None | str | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

        enable = self.enable

        flags: str | Unset = UNSET
        if not isinstance(self.flags, Unset):
            flags = self.flags.value


        id = self.id

        login = self.login

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        notify_logins: list[int] | None | Unset
        if isinstance(self.notify_logins, Unset):
            notify_logins = UNSET
        elif isinstance(self.notify_logins, list):
            notify_logins = self.notify_logins


        else:
            notify_logins = self.notify_logins

        password: None | str | Unset
        if isinstance(self.password, Unset):
            password = UNSET
        else:
            password = self.password

        reserved: list[int] | None | Unset
        if isinstance(self.reserved, Unset):
            reserved = UNSET
        elif isinstance(self.reserved, list):
            reserved = self.reserved


        else:
            reserved = self.reserved

        type_ = self.type_


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if address is not UNSET:
            field_dict["address"] = address
        if enable is not UNSET:
            field_dict["enable"] = enable
        if flags is not UNSET:
            field_dict["flags"] = flags
        if id is not UNSET:
            field_dict["id"] = id
        if login is not UNSET:
            field_dict["login"] = login
        if name is not UNSET:
            field_dict["name"] = name
        if notify_logins is not UNSET:
            field_dict["notifyLogins"] = notify_logins
        if password is not UNSET:
            field_dict["password"] = password
        if reserved is not UNSET:
            field_dict["reserved"] = reserved
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address = _parse_address(d.pop("address", UNSET))


        enable = d.pop("enable", UNSET)

        _flags = d.pop("flags", UNSET)
        flags: EnGatewayAccountFlags | Unset
        if isinstance(_flags,  Unset):
            flags = UNSET
        else:
            flags = EnGatewayAccountFlags(_flags)




        id = d.pop("id", UNSET)

        login = d.pop("login", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_notify_logins(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                notify_logins_type_0 = cast(list[int], data)

                return notify_logins_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        notify_logins = _parse_notify_logins(d.pop("notifyLogins", UNSET))


        def _parse_password(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        password = _parse_password(d.pop("password", UNSET))


        def _parse_reserved(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                reserved_type_0 = cast(list[int], data)

                return reserved_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        reserved = _parse_reserved(d.pop("reserved", UNSET))


        type_ = d.pop("type", UNSET)

        mt4_gateway_account = cls(
            address=address,
            enable=enable,
            flags=flags,
            id=id,
            login=login,
            name=name,
            notify_logins=notify_logins,
            password=password,
            reserved=reserved,
            type_=type_,
        )

        return mt4_gateway_account

