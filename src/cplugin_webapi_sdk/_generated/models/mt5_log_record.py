from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="MT5LogRecord")



@_attrs_define
class MT5LogRecord:
    """ Entry of the journal of a trade server.

        Attributes:
            code (int | Unset): Platform code of the event.
            flags (int | Unset): Entry flags as a bit mask.
            message (None | str | Unset): Text of the entry.
            reserved (list[int] | None | Unset): Reserved words of the journal record, returned exactly as the trade server
                holds them.
                Always 2 elements; empty when the record was not read from the platform.
            source (None | str | Unset): Source of the entry: the component of the trade server that recorded it.
            time (datetime.datetime | None | Unset): Time of the entry, in UTC.
            time_msc (datetime.datetime | None | Unset): Time of the entry with millisecond precision, in UTC.
            type_ (int | Unset): Platform type of the event.
     """

    code: int | Unset = UNSET
    flags: int | Unset = UNSET
    message: None | str | Unset = UNSET
    reserved: list[int] | None | Unset = UNSET
    source: None | str | Unset = UNSET
    time: datetime.datetime | None | Unset = UNSET
    time_msc: datetime.datetime | None | Unset = UNSET
    type_: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        code = self.code

        flags = self.flags

        message: None | str | Unset
        if isinstance(self.message, Unset):
            message = UNSET
        else:
            message = self.message

        reserved: list[int] | None | Unset
        if isinstance(self.reserved, Unset):
            reserved = UNSET
        elif isinstance(self.reserved, list):
            reserved = self.reserved


        else:
            reserved = self.reserved

        source: None | str | Unset
        if isinstance(self.source, Unset):
            source = UNSET
        else:
            source = self.source

        time: None | str | Unset
        if isinstance(self.time, Unset):
            time = UNSET
        elif isinstance(self.time, datetime.datetime):
            time = self.time.isoformat()
        else:
            time = self.time

        time_msc: None | str | Unset
        if isinstance(self.time_msc, Unset):
            time_msc = UNSET
        elif isinstance(self.time_msc, datetime.datetime):
            time_msc = self.time_msc.isoformat()
        else:
            time_msc = self.time_msc

        type_ = self.type_


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if code is not UNSET:
            field_dict["code"] = code
        if flags is not UNSET:
            field_dict["flags"] = flags
        if message is not UNSET:
            field_dict["message"] = message
        if reserved is not UNSET:
            field_dict["reserved"] = reserved
        if source is not UNSET:
            field_dict["source"] = source
        if time is not UNSET:
            field_dict["time"] = time
        if time_msc is not UNSET:
            field_dict["timeMsc"] = time_msc
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = d.pop("code", UNSET)

        flags = d.pop("flags", UNSET)

        def _parse_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        message = _parse_message(d.pop("message", UNSET))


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


        def _parse_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source = _parse_source(d.pop("source", UNSET))


        def _parse_time(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                time_type_0 = datetime.datetime.fromisoformat(data)



                return time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        time = _parse_time(d.pop("time", UNSET))


        def _parse_time_msc(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                time_msc_type_0 = datetime.datetime.fromisoformat(data)



                return time_msc_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        time_msc = _parse_time_msc(d.pop("timeMsc", UNSET))


        type_ = d.pop("type", UNSET)

        mt5_log_record = cls(
            code=code,
            flags=flags,
            message=message,
            reserved=reserved,
            source=source,
            time=time,
            time_msc=time_msc,
            type_=type_,
        )

        return mt5_log_record

