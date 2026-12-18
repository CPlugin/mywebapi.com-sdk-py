from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="MT5MailRange")



@_attrs_define
class MT5MailRange:
    """ Range of logins a message of the internal mail system is addressed to.

        Attributes:
            first_login (int | Unset): First login of the range. A whole number up to 18446744073709551615. A JavaScript
                client, or any reader that parses JSON numbers as 64-bit floating point, is exact only up to 9007199254740991
                (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            last_login (int | Unset): Last login of the range. A whole number up to 18446744073709551615. A JavaScript
                client, or any reader that parses JSON numbers as 64-bit floating point, is exact only up to 9007199254740991
                (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            reserved (list[int] | None | Unset): Reserved words of the range record, returned exactly as the trade server
                holds them.
                Always 4 elements; empty when the record was not read from the platform.
     """

    first_login: int | Unset = UNSET
    last_login: int | Unset = UNSET
    reserved: list[int] | None | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        first_login = self.first_login

        last_login = self.last_login

        reserved: list[int] | None | Unset
        if isinstance(self.reserved, Unset):
            reserved = UNSET
        elif isinstance(self.reserved, list):
            reserved = self.reserved


        else:
            reserved = self.reserved


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if first_login is not UNSET:
            field_dict["firstLogin"] = first_login
        if last_login is not UNSET:
            field_dict["lastLogin"] = last_login
        if reserved is not UNSET:
            field_dict["reserved"] = reserved

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        first_login = d.pop("firstLogin", UNSET)

        last_login = d.pop("lastLogin", UNSET)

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


        mt5_mail_range = cls(
            first_login=first_login,
            last_login=last_login,
            reserved=reserved,
        )

        return mt5_mail_range

