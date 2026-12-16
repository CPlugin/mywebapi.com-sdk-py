from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="MT4ServerTime")



@_attrs_define
class MT4ServerTime:
    """ v2 record for the MT4 server's per-hour access matrix (the platform's
    `ConTime.Days` field) together with the schedule control mask and the
    reserved block. 168-element flat array; each element is `0` (denied)
    or `1` (allowed) for one hour of the week. Layout:
    `index = day * 24 + hour`, day-of-week 0..6 matches MT4's native
    convention where day 0 = Sunday.
    <br>
    Example: `AccessHours[24..47]` covers Monday's 24 hours.

        Attributes:
            access_hours (list[int] | None | Unset): 7×24 = 168 hourly access flags. Index = day*24 + hour;
                day 0 = Sunday (MT4 convention). 0 = denied, 1 = allowed.
            days_control (int | Unset): Platform access-schedule control mask
            reserved (list[int] | None | Unset): Platform reserved block (3 ints)
     """

    access_hours: list[int] | None | Unset = UNSET
    days_control: int | Unset = UNSET
    reserved: list[int] | None | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        access_hours: list[int] | None | Unset
        if isinstance(self.access_hours, Unset):
            access_hours = UNSET
        elif isinstance(self.access_hours, list):
            access_hours = self.access_hours


        else:
            access_hours = self.access_hours

        days_control = self.days_control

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
        if access_hours is not UNSET:
            field_dict["accessHours"] = access_hours
        if days_control is not UNSET:
            field_dict["daysControl"] = days_control
        if reserved is not UNSET:
            field_dict["reserved"] = reserved

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_access_hours(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                access_hours_type_0 = cast(list[int], data)

                return access_hours_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        access_hours = _parse_access_hours(d.pop("accessHours", UNSET))


        days_control = d.pop("daysControl", UNSET)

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


        mt4_server_time = cls(
            access_hours=access_hours,
            days_control=days_control,
            reserved=reserved,
        )

        return mt4_server_time

