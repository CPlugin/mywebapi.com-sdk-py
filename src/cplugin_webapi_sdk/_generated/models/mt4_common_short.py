from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.demo_account_type import DemoAccountType
from ..models.live_update_mode import LiveUpdateMode
from ..models.monthly_statement_mode import MonthlyStatementMode
from ..models.rollover_mode import RolloverMode
from ..models.server_stop_reason import ServerStopReason
from ..models.statement_mode import StatementMode
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="MT4CommonShort")



@_attrs_define
class MT4CommonShort:
    """ Server-wide common settings without the administrative part: the
    storage paths, the bind and web address lists, the adapters list and
    the reserved block are not included.

        Attributes:
            account_url (None | str | Unset): Account allocation URL
            anti_flood (int | Unset): Anti-flood control enabled flag
            daylight_correction (int | Unset): Daylight-correction setting
            demo_account_type (DemoAccountType | Unset):
            end_hour (int | Unset): End-of-day time: hour
            end_minute (int | Unset): End-of-day time: minute
            feeder_timeout (int | Unset): Data-feed switch timeout, seconds
            flood_control (int | Unset): Maximum anti-flood connections
            keep_emails (int | Unset): Internal mail keep period
            keep_ticks (int | Unset): Tick history keep period, days
            last_activate (datetime.datetime | Unset): Last activation date and time
            last_login (int | Unset): Last assigned account login (read only)
            last_order (int | Unset): Last assigned order ticket (read only)
            live_update_mode (LiveUpdateMode | Unset):
            lost_login (int | Unset): Lost-commission account login (read only)
            min_api (int | Unset): Minimal authorized API version
            min_client (int | Unset): Minimal authorized client version
            monthly_statement_mode (MonthlyStatementMode | Unset):
            name (None | str | Unset): Trade server name
            optimization_counter (int | Unset): Optimization run counter
            optimization_last_time (int | Unset): Optimization last run time
            optimization_time (int | Unset): Optimization start time, minutes
            optimization_unused (list[int] | None | Unset): Reserved for future use
            overmonth_last_month (int | Unset): Month of the last generated report
            overnight_last_day (int | Unset): Day of the last overnight
            overnight_last_time (int | Unset): Time of the last overnight
            overnight_prev_time (int | Unset): Time of the overnight before the last one
            rollover_mode (RolloverMode | Unset):
            server_build (int | Unset): Server build number
            server_version (int | Unset): Server version
            statement_mode (StatementMode | Unset):
            statement_weekend (int | Unset): Generate statements at weekends
            stop_delay (int | Unset): Last stop delay
            stop_last (datetime.datetime | Unset): Last stop date and time
            stop_reason (ServerStopReason | Unset):
            time_of_demo (int | Unset): Demo-account lifetime, days
            time_zone (int | Unset): Server time zone offset from UTC, in hours
            time_zone_real (int | Unset): Server time zone offset from UTC, in hours (DST-adjusted)
            timeout (int | Unset): Socket timeout, seconds
     """

    account_url: None | str | Unset = UNSET
    anti_flood: int | Unset = UNSET
    daylight_correction: int | Unset = UNSET
    demo_account_type: DemoAccountType | Unset = UNSET
    end_hour: int | Unset = UNSET
    end_minute: int | Unset = UNSET
    feeder_timeout: int | Unset = UNSET
    flood_control: int | Unset = UNSET
    keep_emails: int | Unset = UNSET
    keep_ticks: int | Unset = UNSET
    last_activate: datetime.datetime | Unset = UNSET
    last_login: int | Unset = UNSET
    last_order: int | Unset = UNSET
    live_update_mode: LiveUpdateMode | Unset = UNSET
    lost_login: int | Unset = UNSET
    min_api: int | Unset = UNSET
    min_client: int | Unset = UNSET
    monthly_statement_mode: MonthlyStatementMode | Unset = UNSET
    name: None | str | Unset = UNSET
    optimization_counter: int | Unset = UNSET
    optimization_last_time: int | Unset = UNSET
    optimization_time: int | Unset = UNSET
    optimization_unused: list[int] | None | Unset = UNSET
    overmonth_last_month: int | Unset = UNSET
    overnight_last_day: int | Unset = UNSET
    overnight_last_time: int | Unset = UNSET
    overnight_prev_time: int | Unset = UNSET
    rollover_mode: RolloverMode | Unset = UNSET
    server_build: int | Unset = UNSET
    server_version: int | Unset = UNSET
    statement_mode: StatementMode | Unset = UNSET
    statement_weekend: int | Unset = UNSET
    stop_delay: int | Unset = UNSET
    stop_last: datetime.datetime | Unset = UNSET
    stop_reason: ServerStopReason | Unset = UNSET
    time_of_demo: int | Unset = UNSET
    time_zone: int | Unset = UNSET
    time_zone_real: int | Unset = UNSET
    timeout: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        account_url: None | str | Unset
        if isinstance(self.account_url, Unset):
            account_url = UNSET
        else:
            account_url = self.account_url

        anti_flood = self.anti_flood

        daylight_correction = self.daylight_correction

        demo_account_type: str | Unset = UNSET
        if not isinstance(self.demo_account_type, Unset):
            demo_account_type = self.demo_account_type.value


        end_hour = self.end_hour

        end_minute = self.end_minute

        feeder_timeout = self.feeder_timeout

        flood_control = self.flood_control

        keep_emails = self.keep_emails

        keep_ticks = self.keep_ticks

        last_activate: str | Unset = UNSET
        if not isinstance(self.last_activate, Unset):
            last_activate = self.last_activate.isoformat()

        last_login = self.last_login

        last_order = self.last_order

        live_update_mode: str | Unset = UNSET
        if not isinstance(self.live_update_mode, Unset):
            live_update_mode = self.live_update_mode.value


        lost_login = self.lost_login

        min_api = self.min_api

        min_client = self.min_client

        monthly_statement_mode: str | Unset = UNSET
        if not isinstance(self.monthly_statement_mode, Unset):
            monthly_statement_mode = self.monthly_statement_mode.value


        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        optimization_counter = self.optimization_counter

        optimization_last_time = self.optimization_last_time

        optimization_time = self.optimization_time

        optimization_unused: list[int] | None | Unset
        if isinstance(self.optimization_unused, Unset):
            optimization_unused = UNSET
        elif isinstance(self.optimization_unused, list):
            optimization_unused = self.optimization_unused


        else:
            optimization_unused = self.optimization_unused

        overmonth_last_month = self.overmonth_last_month

        overnight_last_day = self.overnight_last_day

        overnight_last_time = self.overnight_last_time

        overnight_prev_time = self.overnight_prev_time

        rollover_mode: str | Unset = UNSET
        if not isinstance(self.rollover_mode, Unset):
            rollover_mode = self.rollover_mode.value


        server_build = self.server_build

        server_version = self.server_version

        statement_mode: str | Unset = UNSET
        if not isinstance(self.statement_mode, Unset):
            statement_mode = self.statement_mode.value


        statement_weekend = self.statement_weekend

        stop_delay = self.stop_delay

        stop_last: str | Unset = UNSET
        if not isinstance(self.stop_last, Unset):
            stop_last = self.stop_last.isoformat()

        stop_reason: str | Unset = UNSET
        if not isinstance(self.stop_reason, Unset):
            stop_reason = self.stop_reason.value


        time_of_demo = self.time_of_demo

        time_zone = self.time_zone

        time_zone_real = self.time_zone_real

        timeout = self.timeout


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if account_url is not UNSET:
            field_dict["accountUrl"] = account_url
        if anti_flood is not UNSET:
            field_dict["antiFlood"] = anti_flood
        if daylight_correction is not UNSET:
            field_dict["daylightCorrection"] = daylight_correction
        if demo_account_type is not UNSET:
            field_dict["demoAccountType"] = demo_account_type
        if end_hour is not UNSET:
            field_dict["endHour"] = end_hour
        if end_minute is not UNSET:
            field_dict["endMinute"] = end_minute
        if feeder_timeout is not UNSET:
            field_dict["feederTimeout"] = feeder_timeout
        if flood_control is not UNSET:
            field_dict["floodControl"] = flood_control
        if keep_emails is not UNSET:
            field_dict["keepEmails"] = keep_emails
        if keep_ticks is not UNSET:
            field_dict["keepTicks"] = keep_ticks
        if last_activate is not UNSET:
            field_dict["lastActivate"] = last_activate
        if last_login is not UNSET:
            field_dict["lastLogin"] = last_login
        if last_order is not UNSET:
            field_dict["lastOrder"] = last_order
        if live_update_mode is not UNSET:
            field_dict["liveUpdateMode"] = live_update_mode
        if lost_login is not UNSET:
            field_dict["lostLogin"] = lost_login
        if min_api is not UNSET:
            field_dict["minApi"] = min_api
        if min_client is not UNSET:
            field_dict["minClient"] = min_client
        if monthly_statement_mode is not UNSET:
            field_dict["monthlyStatementMode"] = monthly_statement_mode
        if name is not UNSET:
            field_dict["name"] = name
        if optimization_counter is not UNSET:
            field_dict["optimizationCounter"] = optimization_counter
        if optimization_last_time is not UNSET:
            field_dict["optimizationLastTime"] = optimization_last_time
        if optimization_time is not UNSET:
            field_dict["optimizationTime"] = optimization_time
        if optimization_unused is not UNSET:
            field_dict["optimizationUnused"] = optimization_unused
        if overmonth_last_month is not UNSET:
            field_dict["overmonthLastMonth"] = overmonth_last_month
        if overnight_last_day is not UNSET:
            field_dict["overnightLastDay"] = overnight_last_day
        if overnight_last_time is not UNSET:
            field_dict["overnightLastTime"] = overnight_last_time
        if overnight_prev_time is not UNSET:
            field_dict["overnightPrevTime"] = overnight_prev_time
        if rollover_mode is not UNSET:
            field_dict["rolloverMode"] = rollover_mode
        if server_build is not UNSET:
            field_dict["serverBuild"] = server_build
        if server_version is not UNSET:
            field_dict["serverVersion"] = server_version
        if statement_mode is not UNSET:
            field_dict["statementMode"] = statement_mode
        if statement_weekend is not UNSET:
            field_dict["statementWeekend"] = statement_weekend
        if stop_delay is not UNSET:
            field_dict["stopDelay"] = stop_delay
        if stop_last is not UNSET:
            field_dict["stopLast"] = stop_last
        if stop_reason is not UNSET:
            field_dict["stopReason"] = stop_reason
        if time_of_demo is not UNSET:
            field_dict["timeOfDemo"] = time_of_demo
        if time_zone is not UNSET:
            field_dict["timeZone"] = time_zone
        if time_zone_real is not UNSET:
            field_dict["timeZoneReal"] = time_zone_real
        if timeout is not UNSET:
            field_dict["timeout"] = timeout

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_account_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        account_url = _parse_account_url(d.pop("accountUrl", UNSET))


        anti_flood = d.pop("antiFlood", UNSET)

        daylight_correction = d.pop("daylightCorrection", UNSET)

        _demo_account_type = d.pop("demoAccountType", UNSET)
        demo_account_type: DemoAccountType | Unset
        if isinstance(_demo_account_type,  Unset):
            demo_account_type = UNSET
        else:
            demo_account_type = DemoAccountType(_demo_account_type)




        end_hour = d.pop("endHour", UNSET)

        end_minute = d.pop("endMinute", UNSET)

        feeder_timeout = d.pop("feederTimeout", UNSET)

        flood_control = d.pop("floodControl", UNSET)

        keep_emails = d.pop("keepEmails", UNSET)

        keep_ticks = d.pop("keepTicks", UNSET)

        _last_activate = d.pop("lastActivate", UNSET)
        last_activate: datetime.datetime | Unset
        if isinstance(_last_activate,  Unset):
            last_activate = UNSET
        else:
            last_activate = datetime.datetime.fromisoformat(_last_activate)




        last_login = d.pop("lastLogin", UNSET)

        last_order = d.pop("lastOrder", UNSET)

        _live_update_mode = d.pop("liveUpdateMode", UNSET)
        live_update_mode: LiveUpdateMode | Unset
        if isinstance(_live_update_mode,  Unset):
            live_update_mode = UNSET
        else:
            live_update_mode = LiveUpdateMode(_live_update_mode)




        lost_login = d.pop("lostLogin", UNSET)

        min_api = d.pop("minApi", UNSET)

        min_client = d.pop("minClient", UNSET)

        _monthly_statement_mode = d.pop("monthlyStatementMode", UNSET)
        monthly_statement_mode: MonthlyStatementMode | Unset
        if isinstance(_monthly_statement_mode,  Unset):
            monthly_statement_mode = UNSET
        else:
            monthly_statement_mode = MonthlyStatementMode(_monthly_statement_mode)




        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        optimization_counter = d.pop("optimizationCounter", UNSET)

        optimization_last_time = d.pop("optimizationLastTime", UNSET)

        optimization_time = d.pop("optimizationTime", UNSET)

        def _parse_optimization_unused(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                optimization_unused_type_0 = cast(list[int], data)

                return optimization_unused_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        optimization_unused = _parse_optimization_unused(d.pop("optimizationUnused", UNSET))


        overmonth_last_month = d.pop("overmonthLastMonth", UNSET)

        overnight_last_day = d.pop("overnightLastDay", UNSET)

        overnight_last_time = d.pop("overnightLastTime", UNSET)

        overnight_prev_time = d.pop("overnightPrevTime", UNSET)

        _rollover_mode = d.pop("rolloverMode", UNSET)
        rollover_mode: RolloverMode | Unset
        if isinstance(_rollover_mode,  Unset):
            rollover_mode = UNSET
        else:
            rollover_mode = RolloverMode(_rollover_mode)




        server_build = d.pop("serverBuild", UNSET)

        server_version = d.pop("serverVersion", UNSET)

        _statement_mode = d.pop("statementMode", UNSET)
        statement_mode: StatementMode | Unset
        if isinstance(_statement_mode,  Unset):
            statement_mode = UNSET
        else:
            statement_mode = StatementMode(_statement_mode)




        statement_weekend = d.pop("statementWeekend", UNSET)

        stop_delay = d.pop("stopDelay", UNSET)

        _stop_last = d.pop("stopLast", UNSET)
        stop_last: datetime.datetime | Unset
        if isinstance(_stop_last,  Unset):
            stop_last = UNSET
        else:
            stop_last = datetime.datetime.fromisoformat(_stop_last)




        _stop_reason = d.pop("stopReason", UNSET)
        stop_reason: ServerStopReason | Unset
        if isinstance(_stop_reason,  Unset):
            stop_reason = UNSET
        else:
            stop_reason = ServerStopReason(_stop_reason)




        time_of_demo = d.pop("timeOfDemo", UNSET)

        time_zone = d.pop("timeZone", UNSET)

        time_zone_real = d.pop("timeZoneReal", UNSET)

        timeout = d.pop("timeout", UNSET)

        mt4_common_short = cls(
            account_url=account_url,
            anti_flood=anti_flood,
            daylight_correction=daylight_correction,
            demo_account_type=demo_account_type,
            end_hour=end_hour,
            end_minute=end_minute,
            feeder_timeout=feeder_timeout,
            flood_control=flood_control,
            keep_emails=keep_emails,
            keep_ticks=keep_ticks,
            last_activate=last_activate,
            last_login=last_login,
            last_order=last_order,
            live_update_mode=live_update_mode,
            lost_login=lost_login,
            min_api=min_api,
            min_client=min_client,
            monthly_statement_mode=monthly_statement_mode,
            name=name,
            optimization_counter=optimization_counter,
            optimization_last_time=optimization_last_time,
            optimization_time=optimization_time,
            optimization_unused=optimization_unused,
            overmonth_last_month=overmonth_last_month,
            overnight_last_day=overnight_last_day,
            overnight_last_time=overnight_last_time,
            overnight_prev_time=overnight_prev_time,
            rollover_mode=rollover_mode,
            server_build=server_build,
            server_version=server_version,
            statement_mode=statement_mode,
            statement_weekend=statement_weekend,
            stop_delay=stop_delay,
            stop_last=stop_last,
            stop_reason=stop_reason,
            time_of_demo=time_of_demo,
            time_zone=time_zone,
            time_zone_real=time_zone_real,
            timeout=timeout,
        )

        return mt4_common_short

