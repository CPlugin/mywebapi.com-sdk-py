from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="MT4Holiday")



@_attrs_define
class MT4Holiday:
    """ v2 record for a single MT4 holiday-calendar entry. Curated subset of the
    the platform's ConHoliday struct — exposes the broker-facing fields and
    drops the internal Reserved/Next pointer block. Date is split into
    Year/Month/Day ints (wire-compatible with the platform, no DateTime
    conversion to avoid timezone ambiguity for date-only entries).

        Attributes:
            day (int | Unset): Day-of-month, 1..31
            description (None | str | Unset): Free-form description of the holiday
            enable (bool | Unset): Whether the holiday entry is active
            from_ (int | Unset): Work-day start time, in minutes from midnight (0 if closed all day)
            month (int | Unset): Calendar month, 1..12
            reserved (list[int] | None | Unset): Platform reserved block (13 ints)
            symbol (None | str | Unset): Symbol name, symbol group name, or "All" for global holiday
            to (int | Unset): Work-day end time, in minutes from midnight
            year (int | Unset): Calendar year of the holiday (e.g. 2026)
     """

    day: int | Unset = UNSET
    description: None | str | Unset = UNSET
    enable: bool | Unset = UNSET
    from_: int | Unset = UNSET
    month: int | Unset = UNSET
    reserved: list[int] | None | Unset = UNSET
    symbol: None | str | Unset = UNSET
    to: int | Unset = UNSET
    year: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        day = self.day

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        enable = self.enable

        from_ = self.from_

        month = self.month

        reserved: list[int] | None | Unset
        if isinstance(self.reserved, Unset):
            reserved = UNSET
        elif isinstance(self.reserved, list):
            reserved = self.reserved


        else:
            reserved = self.reserved

        symbol: None | str | Unset
        if isinstance(self.symbol, Unset):
            symbol = UNSET
        else:
            symbol = self.symbol

        to = self.to

        year = self.year


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if day is not UNSET:
            field_dict["day"] = day
        if description is not UNSET:
            field_dict["description"] = description
        if enable is not UNSET:
            field_dict["enable"] = enable
        if from_ is not UNSET:
            field_dict["from"] = from_
        if month is not UNSET:
            field_dict["month"] = month
        if reserved is not UNSET:
            field_dict["reserved"] = reserved
        if symbol is not UNSET:
            field_dict["symbol"] = symbol
        if to is not UNSET:
            field_dict["to"] = to
        if year is not UNSET:
            field_dict["year"] = year

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        day = d.pop("day", UNSET)

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        enable = d.pop("enable", UNSET)

        from_ = d.pop("from", UNSET)

        month = d.pop("month", UNSET)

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


        def _parse_symbol(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        symbol = _parse_symbol(d.pop("symbol", UNSET))


        to = d.pop("to", UNSET)

        year = d.pop("year", UNSET)

        mt4_holiday = cls(
            day=day,
            description=description,
            enable=enable,
            from_=from_,
            month=month,
            reserved=reserved,
            symbol=symbol,
            to=to,
            year=year,
        )

        return mt4_holiday

