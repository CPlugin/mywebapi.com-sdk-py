from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="MT4TickRecord")



@_attrs_define
class MT4TickRecord:
    """ v2 record for one historical tick from `TicksRequest`. Same fields as the
    the platform's `TickRecord`; `Ctm` is renamed to `Time` at the API
    boundary (consistent with MT4TickInfo). The tick flags are
    returned as their names.

        Attributes:
            ask (float | Unset): Ask price
            bid (float | Unset): Bid price
            data_feed (int | Unset): Index of the data feed source
            flags (None | str | Unset): Tick flags as string — combination of `Raw`, `Normal`, `All`.
            time (datetime.datetime | Unset): Server-side tick timestamp (UTC)
     """

    ask: float | Unset = UNSET
    bid: float | Unset = UNSET
    data_feed: int | Unset = UNSET
    flags: None | str | Unset = UNSET
    time: datetime.datetime | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        ask = self.ask

        bid = self.bid

        data_feed = self.data_feed

        flags: None | str | Unset
        if isinstance(self.flags, Unset):
            flags = UNSET
        else:
            flags = self.flags

        time: str | Unset = UNSET
        if not isinstance(self.time, Unset):
            time = self.time.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if ask is not UNSET:
            field_dict["ask"] = ask
        if bid is not UNSET:
            field_dict["bid"] = bid
        if data_feed is not UNSET:
            field_dict["dataFeed"] = data_feed
        if flags is not UNSET:
            field_dict["flags"] = flags
        if time is not UNSET:
            field_dict["time"] = time

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ask = d.pop("ask", UNSET)

        bid = d.pop("bid", UNSET)

        data_feed = d.pop("dataFeed", UNSET)

        def _parse_flags(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        flags = _parse_flags(d.pop("flags", UNSET))


        _time = d.pop("time", UNSET)
        time: datetime.datetime | Unset
        if isinstance(_time,  Unset):
            time = UNSET
        else:
            time = datetime.datetime.fromisoformat(_time)




        mt4_tick_record = cls(
            ask=ask,
            bid=bid,
            data_feed=data_feed,
            flags=flags,
            time=time,
        )

        return mt4_tick_record

