from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.gtc_mode import GTCMode
from ..models.margin_calculation_mode import MarginCalculationMode
from ..models.profit_calculation_mode import ProfitCalculationMode
from ..models.swap_type import SwapType
from ..models.symbol_exec_mode import SymbolExecMode
from ..models.trade_mode import TradeMode
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="MT4SymbolConfigUpdate")



@_attrs_define
class MT4SymbolConfigUpdate:
    """ input for `CfgUpdateSymbol`. Same field set as the read
    record MT4SymbolConfig minus:
      * `Symbol` (path parameter, immutable identity);
      * `Count`, `CountOriginal`, `FilterCounter` — server-side
        counters, derived;
      * Enum fields are submitted as their names.

    <br>
    Every member is optional: a member left out of the body is not written, so the value
    read from the trade server survives. Only the members that are present are applied
    (see M:MT4SymbolConfigUpdateMapper.ApplyTo(MT4SymbolConfigUpdate,ConSymbol)). At least one member
    must be present, an empty body is refused. An undeclared enum value is refused instead of
    being written, and a string that does not fit the platform's fixed buffer is refused with
    its field name instead of being cut.


    Fields preserved by the server-side read step (NOT on this record):
      * `Symbol` identity.
      * `Sessions` nested array (own endpoint planned).
      * `Unused`, `ExternalUnused`, `ProfitReserved`,
        `FilterReserved` reserved arrays.
      * `Count`, `CountOriginal`, `FilterCounter`,
        `BidTickValue`, `AskTickValue`, `Point`, `Multiply`
        — server-derived from other fields, writing them is a no-op or
        overwrite-with-stale.

        Attributes:
            background_color (int | None | Unset):
            contract_size (float | None | Unset):
            currency (None | str | Unset):
            description (None | str | Unset):
            digits (int | None | Unset):
            expiration (datetime.datetime | None | Unset):
            filter_ (int | None | Unset):
            filter_limit (float | None | Unset):
            filter_smoothing (int | None | Unset):
            freeze_level (int | None | Unset):
            gtc_mode (GTCMode | None | Unset):
            instant_max_volume (int | None | Unset):
            logging (int | None | Unset):
            long_only (int | None | Unset):
            margin_calculation_mode (MarginCalculationMode | None | Unset):
            margin_currency (None | str | Unset):
            margin_divider (float | None | Unset):
            margin_hedged (float | None | Unset):
            margin_hedged_strong (int | None | Unset):
            margin_initial (float | None | Unset):
            margin_maintenance (float | None | Unset):
            percentage (float | None | Unset):
            profit_calculation_mode (None | ProfitCalculationMode | Unset):
            quotes_delay (int | None | Unset):
            realtime (int | None | Unset):
            source (None | str | Unset):
            spread (int | None | Unset):
            spread_balance (int | None | Unset):
            starting (datetime.datetime | None | Unset):
            stops_level (int | None | Unset):
            swap_enable (int | None | Unset):
            swap_long (float | None | Unset):
            swap_open_price (int | None | Unset):
            swap_rollover_3_days (int | None | Unset):
            swap_short (float | None | Unset):
            swap_type (None | SwapType | Unset):
            swap_variation_margin (int | None | Unset):
            symbol_exec_mode (None | SymbolExecMode | Unset):
            tick_size (float | None | Unset):
            tick_value (float | None | Unset):
            trade_mode (None | TradeMode | Unset):
            type_ (int | None | Unset):
            value_date (datetime.datetime | None | Unset):
     """

    background_color: int | None | Unset = UNSET
    contract_size: float | None | Unset = UNSET
    currency: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    digits: int | None | Unset = UNSET
    expiration: datetime.datetime | None | Unset = UNSET
    filter_: int | None | Unset = UNSET
    filter_limit: float | None | Unset = UNSET
    filter_smoothing: int | None | Unset = UNSET
    freeze_level: int | None | Unset = UNSET
    gtc_mode: GTCMode | None | Unset = UNSET
    instant_max_volume: int | None | Unset = UNSET
    logging: int | None | Unset = UNSET
    long_only: int | None | Unset = UNSET
    margin_calculation_mode: MarginCalculationMode | None | Unset = UNSET
    margin_currency: None | str | Unset = UNSET
    margin_divider: float | None | Unset = UNSET
    margin_hedged: float | None | Unset = UNSET
    margin_hedged_strong: int | None | Unset = UNSET
    margin_initial: float | None | Unset = UNSET
    margin_maintenance: float | None | Unset = UNSET
    percentage: float | None | Unset = UNSET
    profit_calculation_mode: None | ProfitCalculationMode | Unset = UNSET
    quotes_delay: int | None | Unset = UNSET
    realtime: int | None | Unset = UNSET
    source: None | str | Unset = UNSET
    spread: int | None | Unset = UNSET
    spread_balance: int | None | Unset = UNSET
    starting: datetime.datetime | None | Unset = UNSET
    stops_level: int | None | Unset = UNSET
    swap_enable: int | None | Unset = UNSET
    swap_long: float | None | Unset = UNSET
    swap_open_price: int | None | Unset = UNSET
    swap_rollover_3_days: int | None | Unset = UNSET
    swap_short: float | None | Unset = UNSET
    swap_type: None | SwapType | Unset = UNSET
    swap_variation_margin: int | None | Unset = UNSET
    symbol_exec_mode: None | SymbolExecMode | Unset = UNSET
    tick_size: float | None | Unset = UNSET
    tick_value: float | None | Unset = UNSET
    trade_mode: None | TradeMode | Unset = UNSET
    type_: int | None | Unset = UNSET
    value_date: datetime.datetime | None | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        background_color: int | None | Unset
        if isinstance(self.background_color, Unset):
            background_color = UNSET
        else:
            background_color = self.background_color

        contract_size: float | None | Unset
        if isinstance(self.contract_size, Unset):
            contract_size = UNSET
        else:
            contract_size = self.contract_size

        currency: None | str | Unset
        if isinstance(self.currency, Unset):
            currency = UNSET
        else:
            currency = self.currency

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        digits: int | None | Unset
        if isinstance(self.digits, Unset):
            digits = UNSET
        else:
            digits = self.digits

        expiration: None | str | Unset
        if isinstance(self.expiration, Unset):
            expiration = UNSET
        elif isinstance(self.expiration, datetime.datetime):
            expiration = self.expiration.isoformat()
        else:
            expiration = self.expiration

        filter_: int | None | Unset
        if isinstance(self.filter_, Unset):
            filter_ = UNSET
        else:
            filter_ = self.filter_

        filter_limit: float | None | Unset
        if isinstance(self.filter_limit, Unset):
            filter_limit = UNSET
        else:
            filter_limit = self.filter_limit

        filter_smoothing: int | None | Unset
        if isinstance(self.filter_smoothing, Unset):
            filter_smoothing = UNSET
        else:
            filter_smoothing = self.filter_smoothing

        freeze_level: int | None | Unset
        if isinstance(self.freeze_level, Unset):
            freeze_level = UNSET
        else:
            freeze_level = self.freeze_level

        gtc_mode: None | str | Unset
        if isinstance(self.gtc_mode, Unset):
            gtc_mode = UNSET
        elif isinstance(self.gtc_mode, GTCMode):
            gtc_mode = self.gtc_mode.value
        else:
            gtc_mode = self.gtc_mode

        instant_max_volume: int | None | Unset
        if isinstance(self.instant_max_volume, Unset):
            instant_max_volume = UNSET
        else:
            instant_max_volume = self.instant_max_volume

        logging: int | None | Unset
        if isinstance(self.logging, Unset):
            logging = UNSET
        else:
            logging = self.logging

        long_only: int | None | Unset
        if isinstance(self.long_only, Unset):
            long_only = UNSET
        else:
            long_only = self.long_only

        margin_calculation_mode: None | str | Unset
        if isinstance(self.margin_calculation_mode, Unset):
            margin_calculation_mode = UNSET
        elif isinstance(self.margin_calculation_mode, MarginCalculationMode):
            margin_calculation_mode = self.margin_calculation_mode.value
        else:
            margin_calculation_mode = self.margin_calculation_mode

        margin_currency: None | str | Unset
        if isinstance(self.margin_currency, Unset):
            margin_currency = UNSET
        else:
            margin_currency = self.margin_currency

        margin_divider: float | None | Unset
        if isinstance(self.margin_divider, Unset):
            margin_divider = UNSET
        else:
            margin_divider = self.margin_divider

        margin_hedged: float | None | Unset
        if isinstance(self.margin_hedged, Unset):
            margin_hedged = UNSET
        else:
            margin_hedged = self.margin_hedged

        margin_hedged_strong: int | None | Unset
        if isinstance(self.margin_hedged_strong, Unset):
            margin_hedged_strong = UNSET
        else:
            margin_hedged_strong = self.margin_hedged_strong

        margin_initial: float | None | Unset
        if isinstance(self.margin_initial, Unset):
            margin_initial = UNSET
        else:
            margin_initial = self.margin_initial

        margin_maintenance: float | None | Unset
        if isinstance(self.margin_maintenance, Unset):
            margin_maintenance = UNSET
        else:
            margin_maintenance = self.margin_maintenance

        percentage: float | None | Unset
        if isinstance(self.percentage, Unset):
            percentage = UNSET
        else:
            percentage = self.percentage

        profit_calculation_mode: None | str | Unset
        if isinstance(self.profit_calculation_mode, Unset):
            profit_calculation_mode = UNSET
        elif isinstance(self.profit_calculation_mode, ProfitCalculationMode):
            profit_calculation_mode = self.profit_calculation_mode.value
        else:
            profit_calculation_mode = self.profit_calculation_mode

        quotes_delay: int | None | Unset
        if isinstance(self.quotes_delay, Unset):
            quotes_delay = UNSET
        else:
            quotes_delay = self.quotes_delay

        realtime: int | None | Unset
        if isinstance(self.realtime, Unset):
            realtime = UNSET
        else:
            realtime = self.realtime

        source: None | str | Unset
        if isinstance(self.source, Unset):
            source = UNSET
        else:
            source = self.source

        spread: int | None | Unset
        if isinstance(self.spread, Unset):
            spread = UNSET
        else:
            spread = self.spread

        spread_balance: int | None | Unset
        if isinstance(self.spread_balance, Unset):
            spread_balance = UNSET
        else:
            spread_balance = self.spread_balance

        starting: None | str | Unset
        if isinstance(self.starting, Unset):
            starting = UNSET
        elif isinstance(self.starting, datetime.datetime):
            starting = self.starting.isoformat()
        else:
            starting = self.starting

        stops_level: int | None | Unset
        if isinstance(self.stops_level, Unset):
            stops_level = UNSET
        else:
            stops_level = self.stops_level

        swap_enable: int | None | Unset
        if isinstance(self.swap_enable, Unset):
            swap_enable = UNSET
        else:
            swap_enable = self.swap_enable

        swap_long: float | None | Unset
        if isinstance(self.swap_long, Unset):
            swap_long = UNSET
        else:
            swap_long = self.swap_long

        swap_open_price: int | None | Unset
        if isinstance(self.swap_open_price, Unset):
            swap_open_price = UNSET
        else:
            swap_open_price = self.swap_open_price

        swap_rollover_3_days: int | None | Unset
        if isinstance(self.swap_rollover_3_days, Unset):
            swap_rollover_3_days = UNSET
        else:
            swap_rollover_3_days = self.swap_rollover_3_days

        swap_short: float | None | Unset
        if isinstance(self.swap_short, Unset):
            swap_short = UNSET
        else:
            swap_short = self.swap_short

        swap_type: None | str | Unset
        if isinstance(self.swap_type, Unset):
            swap_type = UNSET
        elif isinstance(self.swap_type, SwapType):
            swap_type = self.swap_type.value
        else:
            swap_type = self.swap_type

        swap_variation_margin: int | None | Unset
        if isinstance(self.swap_variation_margin, Unset):
            swap_variation_margin = UNSET
        else:
            swap_variation_margin = self.swap_variation_margin

        symbol_exec_mode: None | str | Unset
        if isinstance(self.symbol_exec_mode, Unset):
            symbol_exec_mode = UNSET
        elif isinstance(self.symbol_exec_mode, SymbolExecMode):
            symbol_exec_mode = self.symbol_exec_mode.value
        else:
            symbol_exec_mode = self.symbol_exec_mode

        tick_size: float | None | Unset
        if isinstance(self.tick_size, Unset):
            tick_size = UNSET
        else:
            tick_size = self.tick_size

        tick_value: float | None | Unset
        if isinstance(self.tick_value, Unset):
            tick_value = UNSET
        else:
            tick_value = self.tick_value

        trade_mode: None | str | Unset
        if isinstance(self.trade_mode, Unset):
            trade_mode = UNSET
        elif isinstance(self.trade_mode, TradeMode):
            trade_mode = self.trade_mode.value
        else:
            trade_mode = self.trade_mode

        type_: int | None | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        value_date: None | str | Unset
        if isinstance(self.value_date, Unset):
            value_date = UNSET
        elif isinstance(self.value_date, datetime.datetime):
            value_date = self.value_date.isoformat()
        else:
            value_date = self.value_date


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if background_color is not UNSET:
            field_dict["backgroundColor"] = background_color
        if contract_size is not UNSET:
            field_dict["contractSize"] = contract_size
        if currency is not UNSET:
            field_dict["currency"] = currency
        if description is not UNSET:
            field_dict["description"] = description
        if digits is not UNSET:
            field_dict["digits"] = digits
        if expiration is not UNSET:
            field_dict["expiration"] = expiration
        if filter_ is not UNSET:
            field_dict["filter"] = filter_
        if filter_limit is not UNSET:
            field_dict["filterLimit"] = filter_limit
        if filter_smoothing is not UNSET:
            field_dict["filterSmoothing"] = filter_smoothing
        if freeze_level is not UNSET:
            field_dict["freezeLevel"] = freeze_level
        if gtc_mode is not UNSET:
            field_dict["gtcMode"] = gtc_mode
        if instant_max_volume is not UNSET:
            field_dict["instantMaxVolume"] = instant_max_volume
        if logging is not UNSET:
            field_dict["logging"] = logging
        if long_only is not UNSET:
            field_dict["longOnly"] = long_only
        if margin_calculation_mode is not UNSET:
            field_dict["marginCalculationMode"] = margin_calculation_mode
        if margin_currency is not UNSET:
            field_dict["marginCurrency"] = margin_currency
        if margin_divider is not UNSET:
            field_dict["marginDivider"] = margin_divider
        if margin_hedged is not UNSET:
            field_dict["marginHedged"] = margin_hedged
        if margin_hedged_strong is not UNSET:
            field_dict["marginHedgedStrong"] = margin_hedged_strong
        if margin_initial is not UNSET:
            field_dict["marginInitial"] = margin_initial
        if margin_maintenance is not UNSET:
            field_dict["marginMaintenance"] = margin_maintenance
        if percentage is not UNSET:
            field_dict["percentage"] = percentage
        if profit_calculation_mode is not UNSET:
            field_dict["profitCalculationMode"] = profit_calculation_mode
        if quotes_delay is not UNSET:
            field_dict["quotesDelay"] = quotes_delay
        if realtime is not UNSET:
            field_dict["realtime"] = realtime
        if source is not UNSET:
            field_dict["source"] = source
        if spread is not UNSET:
            field_dict["spread"] = spread
        if spread_balance is not UNSET:
            field_dict["spreadBalance"] = spread_balance
        if starting is not UNSET:
            field_dict["starting"] = starting
        if stops_level is not UNSET:
            field_dict["stopsLevel"] = stops_level
        if swap_enable is not UNSET:
            field_dict["swapEnable"] = swap_enable
        if swap_long is not UNSET:
            field_dict["swapLong"] = swap_long
        if swap_open_price is not UNSET:
            field_dict["swapOpenPrice"] = swap_open_price
        if swap_rollover_3_days is not UNSET:
            field_dict["swapRollover3Days"] = swap_rollover_3_days
        if swap_short is not UNSET:
            field_dict["swapShort"] = swap_short
        if swap_type is not UNSET:
            field_dict["swapType"] = swap_type
        if swap_variation_margin is not UNSET:
            field_dict["swapVariationMargin"] = swap_variation_margin
        if symbol_exec_mode is not UNSET:
            field_dict["symbolExecMode"] = symbol_exec_mode
        if tick_size is not UNSET:
            field_dict["tickSize"] = tick_size
        if tick_value is not UNSET:
            field_dict["tickValue"] = tick_value
        if trade_mode is not UNSET:
            field_dict["tradeMode"] = trade_mode
        if type_ is not UNSET:
            field_dict["type"] = type_
        if value_date is not UNSET:
            field_dict["valueDate"] = value_date

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_background_color(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        background_color = _parse_background_color(d.pop("backgroundColor", UNSET))


        def _parse_contract_size(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        contract_size = _parse_contract_size(d.pop("contractSize", UNSET))


        def _parse_currency(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency = _parse_currency(d.pop("currency", UNSET))


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        def _parse_digits(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        digits = _parse_digits(d.pop("digits", UNSET))


        def _parse_expiration(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expiration_type_0 = datetime.datetime.fromisoformat(data)



                return expiration_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expiration = _parse_expiration(d.pop("expiration", UNSET))


        def _parse_filter_(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        filter_ = _parse_filter_(d.pop("filter", UNSET))


        def _parse_filter_limit(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        filter_limit = _parse_filter_limit(d.pop("filterLimit", UNSET))


        def _parse_filter_smoothing(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        filter_smoothing = _parse_filter_smoothing(d.pop("filterSmoothing", UNSET))


        def _parse_freeze_level(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        freeze_level = _parse_freeze_level(d.pop("freezeLevel", UNSET))


        def _parse_gtc_mode(data: object) -> GTCMode | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                gtc_mode_type_1 = GTCMode(data)



                return gtc_mode_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GTCMode | None | Unset, data)

        gtc_mode = _parse_gtc_mode(d.pop("gtcMode", UNSET))


        def _parse_instant_max_volume(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        instant_max_volume = _parse_instant_max_volume(d.pop("instantMaxVolume", UNSET))


        def _parse_logging(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        logging = _parse_logging(d.pop("logging", UNSET))


        def _parse_long_only(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        long_only = _parse_long_only(d.pop("longOnly", UNSET))


        def _parse_margin_calculation_mode(data: object) -> MarginCalculationMode | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                margin_calculation_mode_type_1 = MarginCalculationMode(data)



                return margin_calculation_mode_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MarginCalculationMode | None | Unset, data)

        margin_calculation_mode = _parse_margin_calculation_mode(d.pop("marginCalculationMode", UNSET))


        def _parse_margin_currency(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        margin_currency = _parse_margin_currency(d.pop("marginCurrency", UNSET))


        def _parse_margin_divider(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        margin_divider = _parse_margin_divider(d.pop("marginDivider", UNSET))


        def _parse_margin_hedged(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        margin_hedged = _parse_margin_hedged(d.pop("marginHedged", UNSET))


        def _parse_margin_hedged_strong(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        margin_hedged_strong = _parse_margin_hedged_strong(d.pop("marginHedgedStrong", UNSET))


        def _parse_margin_initial(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        margin_initial = _parse_margin_initial(d.pop("marginInitial", UNSET))


        def _parse_margin_maintenance(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        margin_maintenance = _parse_margin_maintenance(d.pop("marginMaintenance", UNSET))


        def _parse_percentage(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        percentage = _parse_percentage(d.pop("percentage", UNSET))


        def _parse_profit_calculation_mode(data: object) -> None | ProfitCalculationMode | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                profit_calculation_mode_type_1 = ProfitCalculationMode(data)



                return profit_calculation_mode_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ProfitCalculationMode | Unset, data)

        profit_calculation_mode = _parse_profit_calculation_mode(d.pop("profitCalculationMode", UNSET))


        def _parse_quotes_delay(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        quotes_delay = _parse_quotes_delay(d.pop("quotesDelay", UNSET))


        def _parse_realtime(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        realtime = _parse_realtime(d.pop("realtime", UNSET))


        def _parse_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source = _parse_source(d.pop("source", UNSET))


        def _parse_spread(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        spread = _parse_spread(d.pop("spread", UNSET))


        def _parse_spread_balance(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        spread_balance = _parse_spread_balance(d.pop("spreadBalance", UNSET))


        def _parse_starting(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                starting_type_0 = datetime.datetime.fromisoformat(data)



                return starting_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        starting = _parse_starting(d.pop("starting", UNSET))


        def _parse_stops_level(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        stops_level = _parse_stops_level(d.pop("stopsLevel", UNSET))


        def _parse_swap_enable(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        swap_enable = _parse_swap_enable(d.pop("swapEnable", UNSET))


        def _parse_swap_long(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        swap_long = _parse_swap_long(d.pop("swapLong", UNSET))


        def _parse_swap_open_price(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        swap_open_price = _parse_swap_open_price(d.pop("swapOpenPrice", UNSET))


        def _parse_swap_rollover_3_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        swap_rollover_3_days = _parse_swap_rollover_3_days(d.pop("swapRollover3Days", UNSET))


        def _parse_swap_short(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        swap_short = _parse_swap_short(d.pop("swapShort", UNSET))


        def _parse_swap_type(data: object) -> None | SwapType | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                swap_type_type_1 = SwapType(data)



                return swap_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SwapType | Unset, data)

        swap_type = _parse_swap_type(d.pop("swapType", UNSET))


        def _parse_swap_variation_margin(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        swap_variation_margin = _parse_swap_variation_margin(d.pop("swapVariationMargin", UNSET))


        def _parse_symbol_exec_mode(data: object) -> None | SymbolExecMode | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                symbol_exec_mode_type_1 = SymbolExecMode(data)



                return symbol_exec_mode_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SymbolExecMode | Unset, data)

        symbol_exec_mode = _parse_symbol_exec_mode(d.pop("symbolExecMode", UNSET))


        def _parse_tick_size(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        tick_size = _parse_tick_size(d.pop("tickSize", UNSET))


        def _parse_tick_value(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        tick_value = _parse_tick_value(d.pop("tickValue", UNSET))


        def _parse_trade_mode(data: object) -> None | TradeMode | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                trade_mode_type_1 = TradeMode(data)



                return trade_mode_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TradeMode | Unset, data)

        trade_mode = _parse_trade_mode(d.pop("tradeMode", UNSET))


        def _parse_type_(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))


        def _parse_value_date(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                value_date_type_0 = datetime.datetime.fromisoformat(data)



                return value_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        value_date = _parse_value_date(d.pop("valueDate", UNSET))


        mt4_symbol_config_update = cls(
            background_color=background_color,
            contract_size=contract_size,
            currency=currency,
            description=description,
            digits=digits,
            expiration=expiration,
            filter_=filter_,
            filter_limit=filter_limit,
            filter_smoothing=filter_smoothing,
            freeze_level=freeze_level,
            gtc_mode=gtc_mode,
            instant_max_volume=instant_max_volume,
            logging=logging,
            long_only=long_only,
            margin_calculation_mode=margin_calculation_mode,
            margin_currency=margin_currency,
            margin_divider=margin_divider,
            margin_hedged=margin_hedged,
            margin_hedged_strong=margin_hedged_strong,
            margin_initial=margin_initial,
            margin_maintenance=margin_maintenance,
            percentage=percentage,
            profit_calculation_mode=profit_calculation_mode,
            quotes_delay=quotes_delay,
            realtime=realtime,
            source=source,
            spread=spread,
            spread_balance=spread_balance,
            starting=starting,
            stops_level=stops_level,
            swap_enable=swap_enable,
            swap_long=swap_long,
            swap_open_price=swap_open_price,
            swap_rollover_3_days=swap_rollover_3_days,
            swap_short=swap_short,
            swap_type=swap_type,
            swap_variation_margin=swap_variation_margin,
            symbol_exec_mode=symbol_exec_mode,
            tick_size=tick_size,
            tick_value=tick_value,
            trade_mode=trade_mode,
            type_=type_,
            value_date=value_date,
        )

        return mt4_symbol_config_update

