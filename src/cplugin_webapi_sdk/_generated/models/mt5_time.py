from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="MT5Time")



@_attrs_define
class MT5Time:
    """ Server time configuration (the platform's server-time settings), v2 read record.

        Attributes:
            daylight (bool | Unset): Daylight saving time mode enabled.
            daylight_state (int | Unset): Daylight saving state (0 = no DST in zone, non-zero otherwise).
            time_server (None | str | Unset): Time synchronization server address (TIME/NTP).
            time_table (list[list[int]] | None | Unset): The server's weekly time table: seven days, Monday first, each with
                twenty-four hours
                counted from midnight. A mode is `0` — the hour is disabled, or `1` — enabled.
            time_zone (int | Unset): Server time zone, minutes from GMT (0 = GMT, 60 = GMT+1).
     """

    daylight: bool | Unset = UNSET
    daylight_state: int | Unset = UNSET
    time_server: None | str | Unset = UNSET
    time_table: list[list[int]] | None | Unset = UNSET
    time_zone: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        daylight = self.daylight

        daylight_state = self.daylight_state

        time_server: None | str | Unset
        if isinstance(self.time_server, Unset):
            time_server = UNSET
        else:
            time_server = self.time_server

        time_table: list[list[int]] | None | Unset
        if isinstance(self.time_table, Unset):
            time_table = UNSET
        elif isinstance(self.time_table, list):
            time_table = []
            for time_table_type_0_item_data in self.time_table:
                time_table_type_0_item = time_table_type_0_item_data


                time_table.append(time_table_type_0_item)


        else:
            time_table = self.time_table

        time_zone = self.time_zone


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if daylight is not UNSET:
            field_dict["daylight"] = daylight
        if daylight_state is not UNSET:
            field_dict["daylightState"] = daylight_state
        if time_server is not UNSET:
            field_dict["timeServer"] = time_server
        if time_table is not UNSET:
            field_dict["timeTable"] = time_table
        if time_zone is not UNSET:
            field_dict["timeZone"] = time_zone

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        daylight = d.pop("daylight", UNSET)

        daylight_state = d.pop("daylightState", UNSET)

        def _parse_time_server(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        time_server = _parse_time_server(d.pop("timeServer", UNSET))


        def _parse_time_table(data: object) -> list[list[int]] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                time_table_type_0 = []
                _time_table_type_0 = data
                for time_table_type_0_item_data in (_time_table_type_0):
                    time_table_type_0_item = cast(list[int], time_table_type_0_item_data)

                    time_table_type_0.append(time_table_type_0_item)

                return time_table_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[list[int]] | None | Unset, data)

        time_table = _parse_time_table(d.pop("timeTable", UNSET))


        time_zone = d.pop("timeZone", UNSET)

        mt5_time = cls(
            daylight=daylight,
            daylight_state=daylight_state,
            time_server=time_server,
            time_table=time_table,
            time_zone=time_zone,
        )

        return mt5_time

