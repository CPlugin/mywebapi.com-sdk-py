from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="MT4Online")



@_attrs_define
class MT4Online:
    """ v2 record describing an online user session: the full platform
    `OnlineRecord`. MT4Online.IP is the client address as the server
    recorded it — personal data, and not always meaningful behind NAT or a
    proxy; it is published because the record carries it, and the caller is
    responsible for handling it as personal data.

        Attributes:
            counter (int | Unset): Platform counter of the session record
            group (None | str | Unset): Group name the account belongs to
            ip (int | Unset): Client IP address (platform int; may read as negative for high-bit addresses)
            login (int | Unset): Trading account number (login)
            reserved (int | Unset): Platform reserved value of the session record
     """

    counter: int | Unset = UNSET
    group: None | str | Unset = UNSET
    ip: int | Unset = UNSET
    login: int | Unset = UNSET
    reserved: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        counter = self.counter

        group: None | str | Unset
        if isinstance(self.group, Unset):
            group = UNSET
        else:
            group = self.group

        ip = self.ip

        login = self.login

        reserved = self.reserved


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if counter is not UNSET:
            field_dict["counter"] = counter
        if group is not UNSET:
            field_dict["group"] = group
        if ip is not UNSET:
            field_dict["ip"] = ip
        if login is not UNSET:
            field_dict["login"] = login
        if reserved is not UNSET:
            field_dict["reserved"] = reserved

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        counter = d.pop("counter", UNSET)

        def _parse_group(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        group = _parse_group(d.pop("group", UNSET))


        ip = d.pop("ip", UNSET)

        login = d.pop("login", UNSET)

        reserved = d.pop("reserved", UNSET)

        mt4_online = cls(
            counter=counter,
            group=group,
            ip=ip,
            login=login,
            reserved=reserved,
        )

        return mt4_online

