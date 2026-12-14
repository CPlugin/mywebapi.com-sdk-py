from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="MT4ChartBar")



@_attrs_define
class MT4ChartBar:
    """ v2 record for one OHLC chart bar. Curated from the platform's `RateInfoEx`;
    drops the internal `SymbolMultiply`/`Digits` scaling helpers
    (callers don't need them — the platform's `buildRI` already
    normalised Open/High/Low/Close from raw int prices into floating point).

        Attributes:
            close (float | Unset): Close price
            high (float | Unset): High price during the bar
            low (float | Unset): Low price during the bar
            open_ (float | Unset): Open price
            time (datetime.datetime | Unset): Bar timestamp (UTC, start of the bar's period)
            volume (float | Unset): Trading volume during the bar (lots × 100 in MT4 convention)
     """

    close: float | Unset = UNSET
    high: float | Unset = UNSET
    low: float | Unset = UNSET
    open_: float | Unset = UNSET
    time: datetime.datetime | Unset = UNSET
    volume: float | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        close = self.close

        high = self.high

        low = self.low

        open_ = self.open_

        time: str | Unset = UNSET
        if not isinstance(self.time, Unset):
            time = self.time.isoformat()

        volume = self.volume


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if close is not UNSET:
            field_dict["close"] = close
        if high is not UNSET:
            field_dict["high"] = high
        if low is not UNSET:
            field_dict["low"] = low
        if open_ is not UNSET:
            field_dict["open"] = open_
        if time is not UNSET:
            field_dict["time"] = time
        if volume is not UNSET:
            field_dict["volume"] = volume

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        close = d.pop("close", UNSET)

        high = d.pop("high", UNSET)

        low = d.pop("low", UNSET)

        open_ = d.pop("open", UNSET)

        _time = d.pop("time", UNSET)
        time: datetime.datetime | Unset
        if isinstance(_time,  Unset):
            time = UNSET
        else:
            time = datetime.datetime.fromisoformat(_time)




        volume = d.pop("volume", UNSET)

        mt4_chart_bar = cls(
            close=close,
            high=high,
            low=low,
            open_=open_,
            time=time,
            volume=volume,
        )

        return mt4_chart_bar

