from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.en_execution_mode import EnExecutionMode
from ..models.en_instant_mode import EnInstantMode
from ..models.en_market_permissions import EnMarketPermissions
from ..models.en_swap_mode import EnSwapMode
from ..models.en_trade_mode import EnTradeMode
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.mt5_group_symbol_margin_rate_initial_type_0 import MT5GroupSymbolMarginRateInitialType0
  from ..models.mt5_group_symbol_margin_rate_maintenance_type_0 import MT5GroupSymbolMarginRateMaintenanceType0





T = TypeVar("T", bound="MT5GroupSymbol")



@_attrs_define
class MT5GroupSymbol:
    r""" Symbol settings as they are redefined for one group: the whole platform record the group
    holds for a symbol.

        Attributes:
            book_depth_limit (int | Unset): Depth of the market book available to the group.
            exec_mode (EnExecutionMode | Unset):
            exec_mode_default (EnExecutionMode | Unset):
            expir_flags (str | Unset): Flags: names of the set bits joined by ", " ("GtC, Day"), "None" when none is set; a
                set bit without a name is "Bit<n>" (bit number). Bits: GtC = 0x1, Day = 0x2, Specified = 0x4, SpecifiedDay =
                0x8. Accepted on input, never written: All = GtC, Day, Specified, SpecifiedDay. Example: GtC, Day.
            expir_flags_default (str | Unset): Flags: names of the set bits joined by ", " ("GtC, Day"), "None" when none is
                set; a set bit without a name is "Bit<n>" (bit number). Bits: GtC = 0x1, Day = 0x2, Specified = 0x4,
                SpecifiedDay = 0x8. Accepted on input, never written: All = GtC, Day, Specified, SpecifiedDay. Example: GtC,
                Day.
            fill_flags (str | Unset): Flags: names of the set bits joined by ", " ("FoK, IoC"), "None" when none is set; a
                set bit without a name is "Bit<n>" (bit number). Bits: FoK = 0x1, IoC = 0x2, BoC = 0x4. Accepted on input, never
                written: All = FoK, IoC, BoC. Example: FoK, IoC.
            fill_flags_default (str | Unset): Flags: names of the set bits joined by ", " ("FoK, IoC"), "None" when none is
                set; a set bit without a name is "Bit<n>" (bit number). Bits: FoK = 0x1, IoC = 0x2, BoC = 0x4. Accepted on
                input, never written: All = FoK, IoC, BoC. Example: FoK, IoC.
            freeze_level (int | Unset): Distance to the current price at which a pending order cannot be modified, in
                points.
            freeze_level_default (int | Unset): Freeze level of the symbol without the group's override.
            ie_check_mode (EnInstantMode | Unset): This enumeration is used in the following methods:<br />
                IECheckMode IECheckMode<br />
                IECheckModeDefault
            ie_check_mode_default (EnInstantMode | Unset): This enumeration is used in the following methods:<br />
                IECheckMode IECheckMode<br />
                IECheckModeDefault
            ie_flags (int | Unset): Instant execution flags of the group.
            ie_flags_default (int | Unset): Instant execution flags without the group's override.
            ie_slip_losing (int | Unset): Allowed loss slippage in the group, in points.
            ie_slip_losing_default (int | Unset): Allowed loss slippage without the group's override.
            ie_slip_profit (int | Unset): Allowed profit slippage in the group, in points.
            ie_slip_profit_default (int | Unset): Allowed profit slippage without the group's override.
            ie_timeout (int | Unset): Instant execution timeout in the group, in milliseconds.
            ie_timeout_default (int | Unset): Instant execution timeout without the group's override.
            ie_volume_max (int | Unset): Maximal volume of an instant execution order in the group. A whole number up to
                18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is
                exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            ie_volume_max_default (int | Unset): Maximal instant execution volume without the group's override. A whole
                number up to 18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit
                floating point, is exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps
                64-bit integers.
            ie_volume_max_ext (int | Unset): Maximal volume of an instant execution order with extended accuracy in the
                group. A whole number up to 18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as
                64-bit floating point, is exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that
                keeps 64-bit integers.
            ie_volume_max_ext_default (int | Unset): Maximal instant execution volume with extended accuracy without the
                group's override. A whole number up to 18446744073709551615. A JavaScript client, or any reader that parses JSON
                numbers as 64-bit floating point, is exact only up to 9007199254740991 (2^53 - 1): read larger values with a
                parser that keeps 64-bit integers.
            margin_flags (str | Unset): Flags: names of the set bits joined by ", " ("CheckProcess, CheckSLTP"), "None" when
                none is set; a set bit without a name is "Bit<n>" (bit number). Bits: CheckProcess = 0x1, CheckSLTP = 0x2,
                HedgeLargeLeg = 0x4, ExcludePl = 0x8, RecalcRates = 0x10. Accepted on input, never written: All = CheckProcess,
                CheckSLTP, HedgeLargeLeg, ExcludePl. Example: CheckProcess, CheckSLTP.
            margin_flags_default (str | Unset): Flags: names of the set bits joined by ", " ("CheckProcess, CheckSLTP"),
                "None" when none is set; a set bit without a name is "Bit<n>" (bit number). Bits: CheckProcess = 0x1, CheckSLTP
                = 0x2, HedgeLargeLeg = 0x4, ExcludePl = 0x8, RecalcRates = 0x10. Accepted on input, never written: All =
                CheckProcess, CheckSLTP, HedgeLargeLeg, ExcludePl. Example: CheckProcess, CheckSLTP.
            margin_hedged (float | Unset): Hedged margin in the group.
            margin_hedged_default (float | Unset): Hedged margin without the group's override.
            margin_initial (float | Unset): Initial margin in the group.
            margin_initial_default (float | Unset): Initial margin without the group's override.
            margin_limit (float | Unset): Margin of a limit order in the group.
            margin_limit_default (float | Unset): Margin of a limit order without the group's override.
            margin_long (float | Unset): Long-position margin in the group.
            margin_long_default (float | Unset): Long-position margin without the group's override.
            margin_maintenance (float | Unset): Maintenance margin in the group.
            margin_maintenance_default (float | Unset): Maintenance margin without the group's override.
            margin_rate_currency (float | Unset): Conversion rate of the symbol margin currency to the deposit currency in
                the group.
            margin_rate_currency_default (float | Unset): Conversion rate without the group's override.
            margin_rate_initial (MT5GroupSymbolMarginRateInitialType0 | None | Unset): Initial margin rates by instrument
                type in the group.
            margin_rate_initial_default (float | Unset): Initial margin rate of the symbol without the group's override.
            margin_rate_liquidity (float | Unset): Liquidity margin rate in the group.
            margin_rate_liquidity_default (float | Unset): Liquidity margin rate without the group's override.
            margin_rate_maintenance (MT5GroupSymbolMarginRateMaintenanceType0 | None | Unset): Maintenance margin rates by
                instrument type in the group.
            margin_rate_maintenance_default (float | Unset): Maintenance margin rate of the symbol without the group's
                override.
            margin_short (float | Unset): Short-position margin in the group.
            margin_short_default (float | Unset): Short-position margin without the group's override.
            margin_stop (float | Unset): Margin of a stop order in the group.
            margin_stop_default (float | Unset): Margin of a stop order without the group's override.
            margin_stop_limit (float | Unset): Margin of a stop-limit order in the group.
            margin_stop_limit_default (float | Unset): Margin of a stop-limit order without the group's override.
            order_flags (str | Unset): Flags: names of the set bits joined by ", " ("Market, Limit"), "None" when none is
                set; a set bit without a name is "Bit<n>" (bit number). Bits: Market = 0x1, Limit = 0x2, Stop = 0x4, StopLimit =
                0x8, SL = 0x10, TP = 0x20, CloseBy = 0x40. Accepted on input, never written: All = Market, Limit, Stop,
                StopLimit, SL, TP, CloseBy. Example: Market, Limit.
            order_flags_default (str | Unset): Flags: names of the set bits joined by ", " ("Market, Limit"), "None" when
                none is set; a set bit without a name is "Bit<n>" (bit number). Bits: Market = 0x1, Limit = 0x2, Stop = 0x4,
                StopLimit = 0x8, SL = 0x10, TP = 0x20, CloseBy = 0x40. Accepted on input, never written: All = Market, Limit,
                Stop, StopLimit, SL, TP, CloseBy. Example: Market, Limit.
            path (None | str | Unset): Path of the symbol, including its subgroup (e.g. `Forex\EURUSD`).
            permissions_flags (EnMarketPermissions | Unset): Market permissions of the symbol.
            re_flags (str | Unset): Flags: names of the set bits joined by ", " ("Order"), "None" when none is set; a set
                bit without a name is "Bit<n>" (bit number). Bits: Order = 0x1. Example: Order.
            re_flags_default (str | Unset): Flags: names of the set bits joined by ", " ("Order"), "None" when none is set;
                a set bit without a name is "Bit<n>" (bit number). Bits: Order = 0x1. Example: Order.
            re_timeout (int | Unset): Timeout of the request execution in the group, in milliseconds.
            re_timeout_default (int | Unset): Request execution timeout without the group's override.
            spread_diff (int | Unset): Difference between the group's spread and the symbol's base spread.
            spread_diff_balance (int | Unset): Balance spread difference of the group.
            spread_diff_balance_default (int | Unset): Balance spread difference of the symbol.
            spread_diff_default (int | Unset): Base spread difference of the symbol.
            stops_level (int | Unset): Minimal distance to the current price for stop orders, in points.
            stops_level_default (int | Unset): Stop level of the symbol without the group's override.
            swap_3_day (int | Unset): Day of the week charged at triple swap rate in the group (0 = Sunday).
            swap_3_day_default (int | Unset): Triple-swap day without the group's override.
            swap_flags (int | Unset): Swap calculation flags of the group.
            swap_flags_default (int | Unset): Swap calculation flags without the group's override.
            swap_long (float | Unset): Long-position swap in the group.
            swap_long_default (float | Unset): Long-position swap without the group's override.
            swap_mode (EnSwapMode | Unset):
            swap_mode_default (EnSwapMode | Unset):
            swap_rate_friday (float | Unset): Friday swap rate in the group.
            swap_rate_friday_default (float | Unset): Friday swap rate without the group's override.
            swap_rate_monday (float | Unset): Monday swap rate in the group.
            swap_rate_monday_default (float | Unset): Monday swap rate without the group's override.
            swap_rate_saturday (float | Unset): Saturday swap rate in the group.
            swap_rate_saturday_default (float | Unset): Saturday swap rate without the group's override.
            swap_rate_sunday (float | Unset): Sunday swap rate in the group.
            swap_rate_sunday_default (float | Unset): Sunday swap rate without the group's override.
            swap_rate_thursday (float | Unset): Thursday swap rate in the group.
            swap_rate_thursday_default (float | Unset): Thursday swap rate without the group's override.
            swap_rate_tuesday (float | Unset): Tuesday swap rate in the group.
            swap_rate_tuesday_default (float | Unset): Tuesday swap rate without the group's override.
            swap_rate_wednesday (float | Unset): Wednesday swap rate in the group.
            swap_rate_wednesday_default (float | Unset): Wednesday swap rate without the group's override.
            swap_short (float | Unset): Short-position swap in the group.
            swap_short_default (float | Unset): Short-position swap without the group's override.
            swap_year_days (int | Unset): Number of days in a swap year in the group.
            swap_year_days_default (int | Unset): Number of days in a swap year without the group's override.
            trade_mode (EnTradeMode | Unset):
            trade_mode_default (EnTradeMode | Unset):
            volume_limit (int | Unset): Maximal total volume of open orders and positions in the group. A whole number up to
                18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is
                exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            volume_limit_default (int | Unset): Volume limit without the group's override. A whole number up to
                18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is
                exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            volume_limit_ext (int | Unset): Volume limit with extended accuracy in the group. A whole number up to
                18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is
                exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            volume_limit_ext_default (int | Unset): Volume limit with extended accuracy without the group's override. A
                whole number up to 18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit
                floating point, is exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps
                64-bit integers.
            volume_max (int | Unset): Maximal volume of a deal in the group. A whole number up to 18446744073709551615. A
                JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is exact only up to
                9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            volume_max_default (int | Unset): Maximal volume without the group's override. A whole number up to
                18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is
                exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            volume_max_ext (int | Unset): Maximal volume with extended accuracy in the group. A whole number up to
                18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is
                exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            volume_max_ext_default (int | Unset): Maximal volume with extended accuracy without the group's override. A
                whole number up to 18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit
                floating point, is exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps
                64-bit integers.
            volume_min (int | Unset): Minimal volume of a deal in the group, in the platform's integer units. A whole number
                up to 18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit floating
                point, is exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit
                integers.
            volume_min_default (int | Unset): Minimal volume without the group's override. A whole number up to
                18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is
                exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            volume_min_ext (int | Unset): Minimal volume with extended accuracy in the group. A whole number up to
                18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is
                exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            volume_min_ext_default (int | Unset): Minimal volume with extended accuracy without the group's override. A
                whole number up to 18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit
                floating point, is exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps
                64-bit integers.
            volume_step (int | Unset): Volume change step in the group. A whole number up to 18446744073709551615. A
                JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is exact only up to
                9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            volume_step_default (int | Unset): Volume change step without the group's override. A whole number up to
                18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is
                exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            volume_step_ext (int | Unset): Volume change step with extended accuracy in the group. A whole number up to
                18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is
                exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            volume_step_ext_default (int | Unset): Volume change step with extended accuracy without the group's override. A
                whole number up to 18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit
                floating point, is exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps
                64-bit integers.
     """

    book_depth_limit: int | Unset = UNSET
    exec_mode: EnExecutionMode | Unset = UNSET
    exec_mode_default: EnExecutionMode | Unset = UNSET
    expir_flags: str | Unset = UNSET
    expir_flags_default: str | Unset = UNSET
    fill_flags: str | Unset = UNSET
    fill_flags_default: str | Unset = UNSET
    freeze_level: int | Unset = UNSET
    freeze_level_default: int | Unset = UNSET
    ie_check_mode: EnInstantMode | Unset = UNSET
    ie_check_mode_default: EnInstantMode | Unset = UNSET
    ie_flags: int | Unset = UNSET
    ie_flags_default: int | Unset = UNSET
    ie_slip_losing: int | Unset = UNSET
    ie_slip_losing_default: int | Unset = UNSET
    ie_slip_profit: int | Unset = UNSET
    ie_slip_profit_default: int | Unset = UNSET
    ie_timeout: int | Unset = UNSET
    ie_timeout_default: int | Unset = UNSET
    ie_volume_max: int | Unset = UNSET
    ie_volume_max_default: int | Unset = UNSET
    ie_volume_max_ext: int | Unset = UNSET
    ie_volume_max_ext_default: int | Unset = UNSET
    margin_flags: str | Unset = UNSET
    margin_flags_default: str | Unset = UNSET
    margin_hedged: float | Unset = UNSET
    margin_hedged_default: float | Unset = UNSET
    margin_initial: float | Unset = UNSET
    margin_initial_default: float | Unset = UNSET
    margin_limit: float | Unset = UNSET
    margin_limit_default: float | Unset = UNSET
    margin_long: float | Unset = UNSET
    margin_long_default: float | Unset = UNSET
    margin_maintenance: float | Unset = UNSET
    margin_maintenance_default: float | Unset = UNSET
    margin_rate_currency: float | Unset = UNSET
    margin_rate_currency_default: float | Unset = UNSET
    margin_rate_initial: MT5GroupSymbolMarginRateInitialType0 | None | Unset = UNSET
    margin_rate_initial_default: float | Unset = UNSET
    margin_rate_liquidity: float | Unset = UNSET
    margin_rate_liquidity_default: float | Unset = UNSET
    margin_rate_maintenance: MT5GroupSymbolMarginRateMaintenanceType0 | None | Unset = UNSET
    margin_rate_maintenance_default: float | Unset = UNSET
    margin_short: float | Unset = UNSET
    margin_short_default: float | Unset = UNSET
    margin_stop: float | Unset = UNSET
    margin_stop_default: float | Unset = UNSET
    margin_stop_limit: float | Unset = UNSET
    margin_stop_limit_default: float | Unset = UNSET
    order_flags: str | Unset = UNSET
    order_flags_default: str | Unset = UNSET
    path: None | str | Unset = UNSET
    permissions_flags: EnMarketPermissions | Unset = UNSET
    re_flags: str | Unset = UNSET
    re_flags_default: str | Unset = UNSET
    re_timeout: int | Unset = UNSET
    re_timeout_default: int | Unset = UNSET
    spread_diff: int | Unset = UNSET
    spread_diff_balance: int | Unset = UNSET
    spread_diff_balance_default: int | Unset = UNSET
    spread_diff_default: int | Unset = UNSET
    stops_level: int | Unset = UNSET
    stops_level_default: int | Unset = UNSET
    swap_3_day: int | Unset = UNSET
    swap_3_day_default: int | Unset = UNSET
    swap_flags: int | Unset = UNSET
    swap_flags_default: int | Unset = UNSET
    swap_long: float | Unset = UNSET
    swap_long_default: float | Unset = UNSET
    swap_mode: EnSwapMode | Unset = UNSET
    swap_mode_default: EnSwapMode | Unset = UNSET
    swap_rate_friday: float | Unset = UNSET
    swap_rate_friday_default: float | Unset = UNSET
    swap_rate_monday: float | Unset = UNSET
    swap_rate_monday_default: float | Unset = UNSET
    swap_rate_saturday: float | Unset = UNSET
    swap_rate_saturday_default: float | Unset = UNSET
    swap_rate_sunday: float | Unset = UNSET
    swap_rate_sunday_default: float | Unset = UNSET
    swap_rate_thursday: float | Unset = UNSET
    swap_rate_thursday_default: float | Unset = UNSET
    swap_rate_tuesday: float | Unset = UNSET
    swap_rate_tuesday_default: float | Unset = UNSET
    swap_rate_wednesday: float | Unset = UNSET
    swap_rate_wednesday_default: float | Unset = UNSET
    swap_short: float | Unset = UNSET
    swap_short_default: float | Unset = UNSET
    swap_year_days: int | Unset = UNSET
    swap_year_days_default: int | Unset = UNSET
    trade_mode: EnTradeMode | Unset = UNSET
    trade_mode_default: EnTradeMode | Unset = UNSET
    volume_limit: int | Unset = UNSET
    volume_limit_default: int | Unset = UNSET
    volume_limit_ext: int | Unset = UNSET
    volume_limit_ext_default: int | Unset = UNSET
    volume_max: int | Unset = UNSET
    volume_max_default: int | Unset = UNSET
    volume_max_ext: int | Unset = UNSET
    volume_max_ext_default: int | Unset = UNSET
    volume_min: int | Unset = UNSET
    volume_min_default: int | Unset = UNSET
    volume_min_ext: int | Unset = UNSET
    volume_min_ext_default: int | Unset = UNSET
    volume_step: int | Unset = UNSET
    volume_step_default: int | Unset = UNSET
    volume_step_ext: int | Unset = UNSET
    volume_step_ext_default: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.mt5_group_symbol_margin_rate_initial_type_0 import MT5GroupSymbolMarginRateInitialType0
        from ..models.mt5_group_symbol_margin_rate_maintenance_type_0 import MT5GroupSymbolMarginRateMaintenanceType0
        book_depth_limit = self.book_depth_limit

        exec_mode: str | Unset = UNSET
        if not isinstance(self.exec_mode, Unset):
            exec_mode = self.exec_mode.value


        exec_mode_default: str | Unset = UNSET
        if not isinstance(self.exec_mode_default, Unset):
            exec_mode_default = self.exec_mode_default.value


        expir_flags = self.expir_flags

        expir_flags_default = self.expir_flags_default

        fill_flags = self.fill_flags

        fill_flags_default = self.fill_flags_default

        freeze_level = self.freeze_level

        freeze_level_default = self.freeze_level_default

        ie_check_mode: str | Unset = UNSET
        if not isinstance(self.ie_check_mode, Unset):
            ie_check_mode = self.ie_check_mode.value


        ie_check_mode_default: str | Unset = UNSET
        if not isinstance(self.ie_check_mode_default, Unset):
            ie_check_mode_default = self.ie_check_mode_default.value


        ie_flags = self.ie_flags

        ie_flags_default = self.ie_flags_default

        ie_slip_losing = self.ie_slip_losing

        ie_slip_losing_default = self.ie_slip_losing_default

        ie_slip_profit = self.ie_slip_profit

        ie_slip_profit_default = self.ie_slip_profit_default

        ie_timeout = self.ie_timeout

        ie_timeout_default = self.ie_timeout_default

        ie_volume_max = self.ie_volume_max

        ie_volume_max_default = self.ie_volume_max_default

        ie_volume_max_ext = self.ie_volume_max_ext

        ie_volume_max_ext_default = self.ie_volume_max_ext_default

        margin_flags = self.margin_flags

        margin_flags_default = self.margin_flags_default

        margin_hedged = self.margin_hedged

        margin_hedged_default = self.margin_hedged_default

        margin_initial = self.margin_initial

        margin_initial_default = self.margin_initial_default

        margin_limit = self.margin_limit

        margin_limit_default = self.margin_limit_default

        margin_long = self.margin_long

        margin_long_default = self.margin_long_default

        margin_maintenance = self.margin_maintenance

        margin_maintenance_default = self.margin_maintenance_default

        margin_rate_currency = self.margin_rate_currency

        margin_rate_currency_default = self.margin_rate_currency_default

        margin_rate_initial: dict[str, Any] | None | Unset
        if isinstance(self.margin_rate_initial, Unset):
            margin_rate_initial = UNSET
        elif isinstance(self.margin_rate_initial, MT5GroupSymbolMarginRateInitialType0):
            margin_rate_initial = self.margin_rate_initial.to_dict()
        else:
            margin_rate_initial = self.margin_rate_initial

        margin_rate_initial_default = self.margin_rate_initial_default

        margin_rate_liquidity = self.margin_rate_liquidity

        margin_rate_liquidity_default = self.margin_rate_liquidity_default

        margin_rate_maintenance: dict[str, Any] | None | Unset
        if isinstance(self.margin_rate_maintenance, Unset):
            margin_rate_maintenance = UNSET
        elif isinstance(self.margin_rate_maintenance, MT5GroupSymbolMarginRateMaintenanceType0):
            margin_rate_maintenance = self.margin_rate_maintenance.to_dict()
        else:
            margin_rate_maintenance = self.margin_rate_maintenance

        margin_rate_maintenance_default = self.margin_rate_maintenance_default

        margin_short = self.margin_short

        margin_short_default = self.margin_short_default

        margin_stop = self.margin_stop

        margin_stop_default = self.margin_stop_default

        margin_stop_limit = self.margin_stop_limit

        margin_stop_limit_default = self.margin_stop_limit_default

        order_flags = self.order_flags

        order_flags_default = self.order_flags_default

        path: None | str | Unset
        if isinstance(self.path, Unset):
            path = UNSET
        else:
            path = self.path

        permissions_flags: str | Unset = UNSET
        if not isinstance(self.permissions_flags, Unset):
            permissions_flags = self.permissions_flags.value


        re_flags = self.re_flags

        re_flags_default = self.re_flags_default

        re_timeout = self.re_timeout

        re_timeout_default = self.re_timeout_default

        spread_diff = self.spread_diff

        spread_diff_balance = self.spread_diff_balance

        spread_diff_balance_default = self.spread_diff_balance_default

        spread_diff_default = self.spread_diff_default

        stops_level = self.stops_level

        stops_level_default = self.stops_level_default

        swap_3_day = self.swap_3_day

        swap_3_day_default = self.swap_3_day_default

        swap_flags = self.swap_flags

        swap_flags_default = self.swap_flags_default

        swap_long = self.swap_long

        swap_long_default = self.swap_long_default

        swap_mode: str | Unset = UNSET
        if not isinstance(self.swap_mode, Unset):
            swap_mode = self.swap_mode.value


        swap_mode_default: str | Unset = UNSET
        if not isinstance(self.swap_mode_default, Unset):
            swap_mode_default = self.swap_mode_default.value


        swap_rate_friday = self.swap_rate_friday

        swap_rate_friday_default = self.swap_rate_friday_default

        swap_rate_monday = self.swap_rate_monday

        swap_rate_monday_default = self.swap_rate_monday_default

        swap_rate_saturday = self.swap_rate_saturday

        swap_rate_saturday_default = self.swap_rate_saturday_default

        swap_rate_sunday = self.swap_rate_sunday

        swap_rate_sunday_default = self.swap_rate_sunday_default

        swap_rate_thursday = self.swap_rate_thursday

        swap_rate_thursday_default = self.swap_rate_thursday_default

        swap_rate_tuesday = self.swap_rate_tuesday

        swap_rate_tuesday_default = self.swap_rate_tuesday_default

        swap_rate_wednesday = self.swap_rate_wednesday

        swap_rate_wednesday_default = self.swap_rate_wednesday_default

        swap_short = self.swap_short

        swap_short_default = self.swap_short_default

        swap_year_days = self.swap_year_days

        swap_year_days_default = self.swap_year_days_default

        trade_mode: str | Unset = UNSET
        if not isinstance(self.trade_mode, Unset):
            trade_mode = self.trade_mode.value


        trade_mode_default: str | Unset = UNSET
        if not isinstance(self.trade_mode_default, Unset):
            trade_mode_default = self.trade_mode_default.value


        volume_limit = self.volume_limit

        volume_limit_default = self.volume_limit_default

        volume_limit_ext = self.volume_limit_ext

        volume_limit_ext_default = self.volume_limit_ext_default

        volume_max = self.volume_max

        volume_max_default = self.volume_max_default

        volume_max_ext = self.volume_max_ext

        volume_max_ext_default = self.volume_max_ext_default

        volume_min = self.volume_min

        volume_min_default = self.volume_min_default

        volume_min_ext = self.volume_min_ext

        volume_min_ext_default = self.volume_min_ext_default

        volume_step = self.volume_step

        volume_step_default = self.volume_step_default

        volume_step_ext = self.volume_step_ext

        volume_step_ext_default = self.volume_step_ext_default


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if book_depth_limit is not UNSET:
            field_dict["bookDepthLimit"] = book_depth_limit
        if exec_mode is not UNSET:
            field_dict["execMode"] = exec_mode
        if exec_mode_default is not UNSET:
            field_dict["execModeDefault"] = exec_mode_default
        if expir_flags is not UNSET:
            field_dict["expirFlags"] = expir_flags
        if expir_flags_default is not UNSET:
            field_dict["expirFlagsDefault"] = expir_flags_default
        if fill_flags is not UNSET:
            field_dict["fillFlags"] = fill_flags
        if fill_flags_default is not UNSET:
            field_dict["fillFlagsDefault"] = fill_flags_default
        if freeze_level is not UNSET:
            field_dict["freezeLevel"] = freeze_level
        if freeze_level_default is not UNSET:
            field_dict["freezeLevelDefault"] = freeze_level_default
        if ie_check_mode is not UNSET:
            field_dict["ieCheckMode"] = ie_check_mode
        if ie_check_mode_default is not UNSET:
            field_dict["ieCheckModeDefault"] = ie_check_mode_default
        if ie_flags is not UNSET:
            field_dict["ieFlags"] = ie_flags
        if ie_flags_default is not UNSET:
            field_dict["ieFlagsDefault"] = ie_flags_default
        if ie_slip_losing is not UNSET:
            field_dict["ieSlipLosing"] = ie_slip_losing
        if ie_slip_losing_default is not UNSET:
            field_dict["ieSlipLosingDefault"] = ie_slip_losing_default
        if ie_slip_profit is not UNSET:
            field_dict["ieSlipProfit"] = ie_slip_profit
        if ie_slip_profit_default is not UNSET:
            field_dict["ieSlipProfitDefault"] = ie_slip_profit_default
        if ie_timeout is not UNSET:
            field_dict["ieTimeout"] = ie_timeout
        if ie_timeout_default is not UNSET:
            field_dict["ieTimeoutDefault"] = ie_timeout_default
        if ie_volume_max is not UNSET:
            field_dict["ieVolumeMax"] = ie_volume_max
        if ie_volume_max_default is not UNSET:
            field_dict["ieVolumeMaxDefault"] = ie_volume_max_default
        if ie_volume_max_ext is not UNSET:
            field_dict["ieVolumeMaxExt"] = ie_volume_max_ext
        if ie_volume_max_ext_default is not UNSET:
            field_dict["ieVolumeMaxExtDefault"] = ie_volume_max_ext_default
        if margin_flags is not UNSET:
            field_dict["marginFlags"] = margin_flags
        if margin_flags_default is not UNSET:
            field_dict["marginFlagsDefault"] = margin_flags_default
        if margin_hedged is not UNSET:
            field_dict["marginHedged"] = margin_hedged
        if margin_hedged_default is not UNSET:
            field_dict["marginHedgedDefault"] = margin_hedged_default
        if margin_initial is not UNSET:
            field_dict["marginInitial"] = margin_initial
        if margin_initial_default is not UNSET:
            field_dict["marginInitialDefault"] = margin_initial_default
        if margin_limit is not UNSET:
            field_dict["marginLimit"] = margin_limit
        if margin_limit_default is not UNSET:
            field_dict["marginLimitDefault"] = margin_limit_default
        if margin_long is not UNSET:
            field_dict["marginLong"] = margin_long
        if margin_long_default is not UNSET:
            field_dict["marginLongDefault"] = margin_long_default
        if margin_maintenance is not UNSET:
            field_dict["marginMaintenance"] = margin_maintenance
        if margin_maintenance_default is not UNSET:
            field_dict["marginMaintenanceDefault"] = margin_maintenance_default
        if margin_rate_currency is not UNSET:
            field_dict["marginRateCurrency"] = margin_rate_currency
        if margin_rate_currency_default is not UNSET:
            field_dict["marginRateCurrencyDefault"] = margin_rate_currency_default
        if margin_rate_initial is not UNSET:
            field_dict["marginRateInitial"] = margin_rate_initial
        if margin_rate_initial_default is not UNSET:
            field_dict["marginRateInitialDefault"] = margin_rate_initial_default
        if margin_rate_liquidity is not UNSET:
            field_dict["marginRateLiquidity"] = margin_rate_liquidity
        if margin_rate_liquidity_default is not UNSET:
            field_dict["marginRateLiquidityDefault"] = margin_rate_liquidity_default
        if margin_rate_maintenance is not UNSET:
            field_dict["marginRateMaintenance"] = margin_rate_maintenance
        if margin_rate_maintenance_default is not UNSET:
            field_dict["marginRateMaintenanceDefault"] = margin_rate_maintenance_default
        if margin_short is not UNSET:
            field_dict["marginShort"] = margin_short
        if margin_short_default is not UNSET:
            field_dict["marginShortDefault"] = margin_short_default
        if margin_stop is not UNSET:
            field_dict["marginStop"] = margin_stop
        if margin_stop_default is not UNSET:
            field_dict["marginStopDefault"] = margin_stop_default
        if margin_stop_limit is not UNSET:
            field_dict["marginStopLimit"] = margin_stop_limit
        if margin_stop_limit_default is not UNSET:
            field_dict["marginStopLimitDefault"] = margin_stop_limit_default
        if order_flags is not UNSET:
            field_dict["orderFlags"] = order_flags
        if order_flags_default is not UNSET:
            field_dict["orderFlagsDefault"] = order_flags_default
        if path is not UNSET:
            field_dict["path"] = path
        if permissions_flags is not UNSET:
            field_dict["permissionsFlags"] = permissions_flags
        if re_flags is not UNSET:
            field_dict["reFlags"] = re_flags
        if re_flags_default is not UNSET:
            field_dict["reFlagsDefault"] = re_flags_default
        if re_timeout is not UNSET:
            field_dict["reTimeout"] = re_timeout
        if re_timeout_default is not UNSET:
            field_dict["reTimeoutDefault"] = re_timeout_default
        if spread_diff is not UNSET:
            field_dict["spreadDiff"] = spread_diff
        if spread_diff_balance is not UNSET:
            field_dict["spreadDiffBalance"] = spread_diff_balance
        if spread_diff_balance_default is not UNSET:
            field_dict["spreadDiffBalanceDefault"] = spread_diff_balance_default
        if spread_diff_default is not UNSET:
            field_dict["spreadDiffDefault"] = spread_diff_default
        if stops_level is not UNSET:
            field_dict["stopsLevel"] = stops_level
        if stops_level_default is not UNSET:
            field_dict["stopsLevelDefault"] = stops_level_default
        if swap_3_day is not UNSET:
            field_dict["swap3Day"] = swap_3_day
        if swap_3_day_default is not UNSET:
            field_dict["swap3DayDefault"] = swap_3_day_default
        if swap_flags is not UNSET:
            field_dict["swapFlags"] = swap_flags
        if swap_flags_default is not UNSET:
            field_dict["swapFlagsDefault"] = swap_flags_default
        if swap_long is not UNSET:
            field_dict["swapLong"] = swap_long
        if swap_long_default is not UNSET:
            field_dict["swapLongDefault"] = swap_long_default
        if swap_mode is not UNSET:
            field_dict["swapMode"] = swap_mode
        if swap_mode_default is not UNSET:
            field_dict["swapModeDefault"] = swap_mode_default
        if swap_rate_friday is not UNSET:
            field_dict["swapRateFriday"] = swap_rate_friday
        if swap_rate_friday_default is not UNSET:
            field_dict["swapRateFridayDefault"] = swap_rate_friday_default
        if swap_rate_monday is not UNSET:
            field_dict["swapRateMonday"] = swap_rate_monday
        if swap_rate_monday_default is not UNSET:
            field_dict["swapRateMondayDefault"] = swap_rate_monday_default
        if swap_rate_saturday is not UNSET:
            field_dict["swapRateSaturday"] = swap_rate_saturday
        if swap_rate_saturday_default is not UNSET:
            field_dict["swapRateSaturdayDefault"] = swap_rate_saturday_default
        if swap_rate_sunday is not UNSET:
            field_dict["swapRateSunday"] = swap_rate_sunday
        if swap_rate_sunday_default is not UNSET:
            field_dict["swapRateSundayDefault"] = swap_rate_sunday_default
        if swap_rate_thursday is not UNSET:
            field_dict["swapRateThursday"] = swap_rate_thursday
        if swap_rate_thursday_default is not UNSET:
            field_dict["swapRateThursdayDefault"] = swap_rate_thursday_default
        if swap_rate_tuesday is not UNSET:
            field_dict["swapRateTuesday"] = swap_rate_tuesday
        if swap_rate_tuesday_default is not UNSET:
            field_dict["swapRateTuesdayDefault"] = swap_rate_tuesday_default
        if swap_rate_wednesday is not UNSET:
            field_dict["swapRateWednesday"] = swap_rate_wednesday
        if swap_rate_wednesday_default is not UNSET:
            field_dict["swapRateWednesdayDefault"] = swap_rate_wednesday_default
        if swap_short is not UNSET:
            field_dict["swapShort"] = swap_short
        if swap_short_default is not UNSET:
            field_dict["swapShortDefault"] = swap_short_default
        if swap_year_days is not UNSET:
            field_dict["swapYearDays"] = swap_year_days
        if swap_year_days_default is not UNSET:
            field_dict["swapYearDaysDefault"] = swap_year_days_default
        if trade_mode is not UNSET:
            field_dict["tradeMode"] = trade_mode
        if trade_mode_default is not UNSET:
            field_dict["tradeModeDefault"] = trade_mode_default
        if volume_limit is not UNSET:
            field_dict["volumeLimit"] = volume_limit
        if volume_limit_default is not UNSET:
            field_dict["volumeLimitDefault"] = volume_limit_default
        if volume_limit_ext is not UNSET:
            field_dict["volumeLimitExt"] = volume_limit_ext
        if volume_limit_ext_default is not UNSET:
            field_dict["volumeLimitExtDefault"] = volume_limit_ext_default
        if volume_max is not UNSET:
            field_dict["volumeMax"] = volume_max
        if volume_max_default is not UNSET:
            field_dict["volumeMaxDefault"] = volume_max_default
        if volume_max_ext is not UNSET:
            field_dict["volumeMaxExt"] = volume_max_ext
        if volume_max_ext_default is not UNSET:
            field_dict["volumeMaxExtDefault"] = volume_max_ext_default
        if volume_min is not UNSET:
            field_dict["volumeMin"] = volume_min
        if volume_min_default is not UNSET:
            field_dict["volumeMinDefault"] = volume_min_default
        if volume_min_ext is not UNSET:
            field_dict["volumeMinExt"] = volume_min_ext
        if volume_min_ext_default is not UNSET:
            field_dict["volumeMinExtDefault"] = volume_min_ext_default
        if volume_step is not UNSET:
            field_dict["volumeStep"] = volume_step
        if volume_step_default is not UNSET:
            field_dict["volumeStepDefault"] = volume_step_default
        if volume_step_ext is not UNSET:
            field_dict["volumeStepExt"] = volume_step_ext
        if volume_step_ext_default is not UNSET:
            field_dict["volumeStepExtDefault"] = volume_step_ext_default

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.mt5_group_symbol_margin_rate_initial_type_0 import MT5GroupSymbolMarginRateInitialType0
        from ..models.mt5_group_symbol_margin_rate_maintenance_type_0 import MT5GroupSymbolMarginRateMaintenanceType0
        d = dict(src_dict)
        book_depth_limit = d.pop("bookDepthLimit", UNSET)

        _exec_mode = d.pop("execMode", UNSET)
        exec_mode: EnExecutionMode | Unset
        if isinstance(_exec_mode,  Unset):
            exec_mode = UNSET
        else:
            exec_mode = EnExecutionMode(_exec_mode)




        _exec_mode_default = d.pop("execModeDefault", UNSET)
        exec_mode_default: EnExecutionMode | Unset
        if isinstance(_exec_mode_default,  Unset):
            exec_mode_default = UNSET
        else:
            exec_mode_default = EnExecutionMode(_exec_mode_default)




        expir_flags = d.pop("expirFlags", UNSET)

        expir_flags_default = d.pop("expirFlagsDefault", UNSET)

        fill_flags = d.pop("fillFlags", UNSET)

        fill_flags_default = d.pop("fillFlagsDefault", UNSET)

        freeze_level = d.pop("freezeLevel", UNSET)

        freeze_level_default = d.pop("freezeLevelDefault", UNSET)

        _ie_check_mode = d.pop("ieCheckMode", UNSET)
        ie_check_mode: EnInstantMode | Unset
        if isinstance(_ie_check_mode,  Unset):
            ie_check_mode = UNSET
        else:
            ie_check_mode = EnInstantMode(_ie_check_mode)




        _ie_check_mode_default = d.pop("ieCheckModeDefault", UNSET)
        ie_check_mode_default: EnInstantMode | Unset
        if isinstance(_ie_check_mode_default,  Unset):
            ie_check_mode_default = UNSET
        else:
            ie_check_mode_default = EnInstantMode(_ie_check_mode_default)




        ie_flags = d.pop("ieFlags", UNSET)

        ie_flags_default = d.pop("ieFlagsDefault", UNSET)

        ie_slip_losing = d.pop("ieSlipLosing", UNSET)

        ie_slip_losing_default = d.pop("ieSlipLosingDefault", UNSET)

        ie_slip_profit = d.pop("ieSlipProfit", UNSET)

        ie_slip_profit_default = d.pop("ieSlipProfitDefault", UNSET)

        ie_timeout = d.pop("ieTimeout", UNSET)

        ie_timeout_default = d.pop("ieTimeoutDefault", UNSET)

        ie_volume_max = d.pop("ieVolumeMax", UNSET)

        ie_volume_max_default = d.pop("ieVolumeMaxDefault", UNSET)

        ie_volume_max_ext = d.pop("ieVolumeMaxExt", UNSET)

        ie_volume_max_ext_default = d.pop("ieVolumeMaxExtDefault", UNSET)

        margin_flags = d.pop("marginFlags", UNSET)

        margin_flags_default = d.pop("marginFlagsDefault", UNSET)

        margin_hedged = d.pop("marginHedged", UNSET)

        margin_hedged_default = d.pop("marginHedgedDefault", UNSET)

        margin_initial = d.pop("marginInitial", UNSET)

        margin_initial_default = d.pop("marginInitialDefault", UNSET)

        margin_limit = d.pop("marginLimit", UNSET)

        margin_limit_default = d.pop("marginLimitDefault", UNSET)

        margin_long = d.pop("marginLong", UNSET)

        margin_long_default = d.pop("marginLongDefault", UNSET)

        margin_maintenance = d.pop("marginMaintenance", UNSET)

        margin_maintenance_default = d.pop("marginMaintenanceDefault", UNSET)

        margin_rate_currency = d.pop("marginRateCurrency", UNSET)

        margin_rate_currency_default = d.pop("marginRateCurrencyDefault", UNSET)

        def _parse_margin_rate_initial(data: object) -> MT5GroupSymbolMarginRateInitialType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                margin_rate_initial_type_0 = MT5GroupSymbolMarginRateInitialType0.from_dict(data)



                return margin_rate_initial_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MT5GroupSymbolMarginRateInitialType0 | None | Unset, data)

        margin_rate_initial = _parse_margin_rate_initial(d.pop("marginRateInitial", UNSET))


        margin_rate_initial_default = d.pop("marginRateInitialDefault", UNSET)

        margin_rate_liquidity = d.pop("marginRateLiquidity", UNSET)

        margin_rate_liquidity_default = d.pop("marginRateLiquidityDefault", UNSET)

        def _parse_margin_rate_maintenance(data: object) -> MT5GroupSymbolMarginRateMaintenanceType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                margin_rate_maintenance_type_0 = MT5GroupSymbolMarginRateMaintenanceType0.from_dict(data)



                return margin_rate_maintenance_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MT5GroupSymbolMarginRateMaintenanceType0 | None | Unset, data)

        margin_rate_maintenance = _parse_margin_rate_maintenance(d.pop("marginRateMaintenance", UNSET))


        margin_rate_maintenance_default = d.pop("marginRateMaintenanceDefault", UNSET)

        margin_short = d.pop("marginShort", UNSET)

        margin_short_default = d.pop("marginShortDefault", UNSET)

        margin_stop = d.pop("marginStop", UNSET)

        margin_stop_default = d.pop("marginStopDefault", UNSET)

        margin_stop_limit = d.pop("marginStopLimit", UNSET)

        margin_stop_limit_default = d.pop("marginStopLimitDefault", UNSET)

        order_flags = d.pop("orderFlags", UNSET)

        order_flags_default = d.pop("orderFlagsDefault", UNSET)

        def _parse_path(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        path = _parse_path(d.pop("path", UNSET))


        _permissions_flags = d.pop("permissionsFlags", UNSET)
        permissions_flags: EnMarketPermissions | Unset
        if isinstance(_permissions_flags,  Unset):
            permissions_flags = UNSET
        else:
            permissions_flags = EnMarketPermissions(_permissions_flags)




        re_flags = d.pop("reFlags", UNSET)

        re_flags_default = d.pop("reFlagsDefault", UNSET)

        re_timeout = d.pop("reTimeout", UNSET)

        re_timeout_default = d.pop("reTimeoutDefault", UNSET)

        spread_diff = d.pop("spreadDiff", UNSET)

        spread_diff_balance = d.pop("spreadDiffBalance", UNSET)

        spread_diff_balance_default = d.pop("spreadDiffBalanceDefault", UNSET)

        spread_diff_default = d.pop("spreadDiffDefault", UNSET)

        stops_level = d.pop("stopsLevel", UNSET)

        stops_level_default = d.pop("stopsLevelDefault", UNSET)

        swap_3_day = d.pop("swap3Day", UNSET)

        swap_3_day_default = d.pop("swap3DayDefault", UNSET)

        swap_flags = d.pop("swapFlags", UNSET)

        swap_flags_default = d.pop("swapFlagsDefault", UNSET)

        swap_long = d.pop("swapLong", UNSET)

        swap_long_default = d.pop("swapLongDefault", UNSET)

        _swap_mode = d.pop("swapMode", UNSET)
        swap_mode: EnSwapMode | Unset
        if isinstance(_swap_mode,  Unset):
            swap_mode = UNSET
        else:
            swap_mode = EnSwapMode(_swap_mode)




        _swap_mode_default = d.pop("swapModeDefault", UNSET)
        swap_mode_default: EnSwapMode | Unset
        if isinstance(_swap_mode_default,  Unset):
            swap_mode_default = UNSET
        else:
            swap_mode_default = EnSwapMode(_swap_mode_default)




        swap_rate_friday = d.pop("swapRateFriday", UNSET)

        swap_rate_friday_default = d.pop("swapRateFridayDefault", UNSET)

        swap_rate_monday = d.pop("swapRateMonday", UNSET)

        swap_rate_monday_default = d.pop("swapRateMondayDefault", UNSET)

        swap_rate_saturday = d.pop("swapRateSaturday", UNSET)

        swap_rate_saturday_default = d.pop("swapRateSaturdayDefault", UNSET)

        swap_rate_sunday = d.pop("swapRateSunday", UNSET)

        swap_rate_sunday_default = d.pop("swapRateSundayDefault", UNSET)

        swap_rate_thursday = d.pop("swapRateThursday", UNSET)

        swap_rate_thursday_default = d.pop("swapRateThursdayDefault", UNSET)

        swap_rate_tuesday = d.pop("swapRateTuesday", UNSET)

        swap_rate_tuesday_default = d.pop("swapRateTuesdayDefault", UNSET)

        swap_rate_wednesday = d.pop("swapRateWednesday", UNSET)

        swap_rate_wednesday_default = d.pop("swapRateWednesdayDefault", UNSET)

        swap_short = d.pop("swapShort", UNSET)

        swap_short_default = d.pop("swapShortDefault", UNSET)

        swap_year_days = d.pop("swapYearDays", UNSET)

        swap_year_days_default = d.pop("swapYearDaysDefault", UNSET)

        _trade_mode = d.pop("tradeMode", UNSET)
        trade_mode: EnTradeMode | Unset
        if isinstance(_trade_mode,  Unset):
            trade_mode = UNSET
        else:
            trade_mode = EnTradeMode(_trade_mode)




        _trade_mode_default = d.pop("tradeModeDefault", UNSET)
        trade_mode_default: EnTradeMode | Unset
        if isinstance(_trade_mode_default,  Unset):
            trade_mode_default = UNSET
        else:
            trade_mode_default = EnTradeMode(_trade_mode_default)




        volume_limit = d.pop("volumeLimit", UNSET)

        volume_limit_default = d.pop("volumeLimitDefault", UNSET)

        volume_limit_ext = d.pop("volumeLimitExt", UNSET)

        volume_limit_ext_default = d.pop("volumeLimitExtDefault", UNSET)

        volume_max = d.pop("volumeMax", UNSET)

        volume_max_default = d.pop("volumeMaxDefault", UNSET)

        volume_max_ext = d.pop("volumeMaxExt", UNSET)

        volume_max_ext_default = d.pop("volumeMaxExtDefault", UNSET)

        volume_min = d.pop("volumeMin", UNSET)

        volume_min_default = d.pop("volumeMinDefault", UNSET)

        volume_min_ext = d.pop("volumeMinExt", UNSET)

        volume_min_ext_default = d.pop("volumeMinExtDefault", UNSET)

        volume_step = d.pop("volumeStep", UNSET)

        volume_step_default = d.pop("volumeStepDefault", UNSET)

        volume_step_ext = d.pop("volumeStepExt", UNSET)

        volume_step_ext_default = d.pop("volumeStepExtDefault", UNSET)

        mt5_group_symbol = cls(
            book_depth_limit=book_depth_limit,
            exec_mode=exec_mode,
            exec_mode_default=exec_mode_default,
            expir_flags=expir_flags,
            expir_flags_default=expir_flags_default,
            fill_flags=fill_flags,
            fill_flags_default=fill_flags_default,
            freeze_level=freeze_level,
            freeze_level_default=freeze_level_default,
            ie_check_mode=ie_check_mode,
            ie_check_mode_default=ie_check_mode_default,
            ie_flags=ie_flags,
            ie_flags_default=ie_flags_default,
            ie_slip_losing=ie_slip_losing,
            ie_slip_losing_default=ie_slip_losing_default,
            ie_slip_profit=ie_slip_profit,
            ie_slip_profit_default=ie_slip_profit_default,
            ie_timeout=ie_timeout,
            ie_timeout_default=ie_timeout_default,
            ie_volume_max=ie_volume_max,
            ie_volume_max_default=ie_volume_max_default,
            ie_volume_max_ext=ie_volume_max_ext,
            ie_volume_max_ext_default=ie_volume_max_ext_default,
            margin_flags=margin_flags,
            margin_flags_default=margin_flags_default,
            margin_hedged=margin_hedged,
            margin_hedged_default=margin_hedged_default,
            margin_initial=margin_initial,
            margin_initial_default=margin_initial_default,
            margin_limit=margin_limit,
            margin_limit_default=margin_limit_default,
            margin_long=margin_long,
            margin_long_default=margin_long_default,
            margin_maintenance=margin_maintenance,
            margin_maintenance_default=margin_maintenance_default,
            margin_rate_currency=margin_rate_currency,
            margin_rate_currency_default=margin_rate_currency_default,
            margin_rate_initial=margin_rate_initial,
            margin_rate_initial_default=margin_rate_initial_default,
            margin_rate_liquidity=margin_rate_liquidity,
            margin_rate_liquidity_default=margin_rate_liquidity_default,
            margin_rate_maintenance=margin_rate_maintenance,
            margin_rate_maintenance_default=margin_rate_maintenance_default,
            margin_short=margin_short,
            margin_short_default=margin_short_default,
            margin_stop=margin_stop,
            margin_stop_default=margin_stop_default,
            margin_stop_limit=margin_stop_limit,
            margin_stop_limit_default=margin_stop_limit_default,
            order_flags=order_flags,
            order_flags_default=order_flags_default,
            path=path,
            permissions_flags=permissions_flags,
            re_flags=re_flags,
            re_flags_default=re_flags_default,
            re_timeout=re_timeout,
            re_timeout_default=re_timeout_default,
            spread_diff=spread_diff,
            spread_diff_balance=spread_diff_balance,
            spread_diff_balance_default=spread_diff_balance_default,
            spread_diff_default=spread_diff_default,
            stops_level=stops_level,
            stops_level_default=stops_level_default,
            swap_3_day=swap_3_day,
            swap_3_day_default=swap_3_day_default,
            swap_flags=swap_flags,
            swap_flags_default=swap_flags_default,
            swap_long=swap_long,
            swap_long_default=swap_long_default,
            swap_mode=swap_mode,
            swap_mode_default=swap_mode_default,
            swap_rate_friday=swap_rate_friday,
            swap_rate_friday_default=swap_rate_friday_default,
            swap_rate_monday=swap_rate_monday,
            swap_rate_monday_default=swap_rate_monday_default,
            swap_rate_saturday=swap_rate_saturday,
            swap_rate_saturday_default=swap_rate_saturday_default,
            swap_rate_sunday=swap_rate_sunday,
            swap_rate_sunday_default=swap_rate_sunday_default,
            swap_rate_thursday=swap_rate_thursday,
            swap_rate_thursday_default=swap_rate_thursday_default,
            swap_rate_tuesday=swap_rate_tuesday,
            swap_rate_tuesday_default=swap_rate_tuesday_default,
            swap_rate_wednesday=swap_rate_wednesday,
            swap_rate_wednesday_default=swap_rate_wednesday_default,
            swap_short=swap_short,
            swap_short_default=swap_short_default,
            swap_year_days=swap_year_days,
            swap_year_days_default=swap_year_days_default,
            trade_mode=trade_mode,
            trade_mode_default=trade_mode_default,
            volume_limit=volume_limit,
            volume_limit_default=volume_limit_default,
            volume_limit_ext=volume_limit_ext,
            volume_limit_ext_default=volume_limit_ext_default,
            volume_max=volume_max,
            volume_max_default=volume_max_default,
            volume_max_ext=volume_max_ext,
            volume_max_ext_default=volume_max_ext_default,
            volume_min=volume_min,
            volume_min_default=volume_min_default,
            volume_min_ext=volume_min_ext,
            volume_min_ext_default=volume_min_ext_default,
            volume_step=volume_step,
            volume_step_default=volume_step_default,
            volume_step_ext=volume_step_ext,
            volume_step_ext_default=volume_step_ext_default,
        )

        return mt5_group_symbol

