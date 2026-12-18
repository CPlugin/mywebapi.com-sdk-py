from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="MT5MarketTickShort")



@_attrs_define
class MT5MarketTickShort:
    """ A summary quote record of a symbol.

        Attributes:
            ask (float | Unset): Ask price.
            bid (float | Unset): Bid price.
            date_time (datetime.datetime | Unset): The same quote time as a date-time without offset, for direct reading.
            flags (None | str | Unset): Kind of the tick as the names of the set flags, for example `"Bid, Volume"`.
            last (float | Unset): Price of the last committed deal.
            reserved (list[int] | None | Unset): Reserved words of the tick record, returned exactly as the trade server
                holds them: the
                platform sets the block aside for future use, and a broker build may put its own data in it.
                Always 26 elements when read from the platform; null when the record is built by the caller
                and the block is left out.
            time (int | Unset): Quote time — seconds since 01.01.1970 in the trading time of the trade server.
            time_msc (int | Unset): Quote time — milliseconds since 01.01.1970 in the trading time of the trade server.
            volume (int | Unset): Volume of the last deal, as the data provider passed it. A whole number up to
                18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is
                exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            volume_ext (int | Unset): Volume of the last deal with extended accuracy. A whole number up to
                18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is
                exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
     """

    ask: float | Unset = UNSET
    bid: float | Unset = UNSET
    date_time: datetime.datetime | Unset = UNSET
    flags: None | str | Unset = UNSET
    last: float | Unset = UNSET
    reserved: list[int] | None | Unset = UNSET
    time: int | Unset = UNSET
    time_msc: int | Unset = UNSET
    volume: int | Unset = UNSET
    volume_ext: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        ask = self.ask

        bid = self.bid

        date_time: str | Unset = UNSET
        if not isinstance(self.date_time, Unset):
            date_time = self.date_time.isoformat()

        flags: None | str | Unset
        if isinstance(self.flags, Unset):
            flags = UNSET
        else:
            flags = self.flags

        last = self.last

        reserved: list[int] | None | Unset
        if isinstance(self.reserved, Unset):
            reserved = UNSET
        elif isinstance(self.reserved, list):
            reserved = self.reserved


        else:
            reserved = self.reserved

        time = self.time

        time_msc = self.time_msc

        volume = self.volume

        volume_ext = self.volume_ext


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if ask is not UNSET:
            field_dict["ask"] = ask
        if bid is not UNSET:
            field_dict["bid"] = bid
        if date_time is not UNSET:
            field_dict["dateTime"] = date_time
        if flags is not UNSET:
            field_dict["flags"] = flags
        if last is not UNSET:
            field_dict["last"] = last
        if reserved is not UNSET:
            field_dict["reserved"] = reserved
        if time is not UNSET:
            field_dict["time"] = time
        if time_msc is not UNSET:
            field_dict["timeMsc"] = time_msc
        if volume is not UNSET:
            field_dict["volume"] = volume
        if volume_ext is not UNSET:
            field_dict["volumeExt"] = volume_ext

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ask = d.pop("ask", UNSET)

        bid = d.pop("bid", UNSET)

        _date_time = d.pop("dateTime", UNSET)
        date_time: datetime.datetime | Unset
        if isinstance(_date_time,  Unset):
            date_time = UNSET
        else:
            date_time = datetime.datetime.fromisoformat(_date_time)




        def _parse_flags(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        flags = _parse_flags(d.pop("flags", UNSET))


        last = d.pop("last", UNSET)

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


        time = d.pop("time", UNSET)

        time_msc = d.pop("timeMsc", UNSET)

        volume = d.pop("volume", UNSET)

        volume_ext = d.pop("volumeExt", UNSET)

        mt5_market_tick_short = cls(
            ask=ask,
            bid=bid,
            date_time=date_time,
            flags=flags,
            last=last,
            reserved=reserved,
            time=time,
            time_msc=time_msc,
            volume=volume,
            volume_ext=volume_ext,
        )

        return mt5_market_tick_short

