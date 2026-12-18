from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="MT5MarketTickStat")



@_attrs_define
class MT5MarketTickStat:
    """ Statistical information about the quotes of a symbol.

        Attributes:
            ask_high (float | Unset): Highest ask of the session.
            ask_low (float | Unset): Lowest ask of the session.
            bid_high (float | Unset): Highest bid of the session.
            bid_low (float | Unset): Lowest bid of the session.
            date_time (datetime.datetime | Unset): The same time as a date-time without offset, for direct reading.
            last_high (float | Unset): Highest last deal price of the session.
            last_low (float | Unset): Lowest last deal price of the session.
            price_aw (float | Unset): Average weighted price of the session.
            price_close (float | Unset): Closing price of the session.
            price_greeks_delta (float | Unset): Option delta — sensitivity of the theoretical price to the underlying price.
            price_greeks_gamma (float | Unset): Option gamma — sensitivity of delta to the underlying price.
            price_greeks_omega (float | Unset): Option omega — elasticity of the theoretical price to the underlying price.
            price_greeks_rho (float | Unset): Option rho — sensitivity of the theoretical price to the interest rate.
            price_greeks_theta (float | Unset): Option theta — sensitivity of the theoretical price to the time to expiry.
            price_greeks_vega (float | Unset): Option vega — sensitivity of the theoretical price to volatility.
            price_obsolete (float | Unset): Deprecated session price, returned as stored. The trade server no longer accepts
                a value
                            for this field, so a value sent with statistics is ignored by the platform.
            price_open (float | Unset): Opening price of the session.
            price_reserved (list[int] | None | Unset): Reserved words of the price part of the record, returned exactly as
                the trade server holds
                them. Always 14 elements when read from the platform; null when the record is built by the
                caller and the block is left out.
            price_sensitivity (float | Unset): Sensitivity of the theoretical price used by the pricing model of the server.
            price_theoretical (float | Unset): Theoretical option price.
            price_volatility (float | Unset): Price volatility of the session.
            symbol (None | str | Unset): Name of the trading instrument the statistics belong to.
            time (int | Unset): Time the statistics refer to — seconds since 01.01.1970 in the trading time of the trade
                server.
            time_msc (int | Unset): The same time in milliseconds since 01.01.1970.
            trade_buy_orders (int | Unset): Number of buy orders received during the session. A whole number up to
                18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is
                exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            trade_buy_volume (int | Unset): Volume of buy orders received during the session. A whole number up to
                18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is
                exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            trade_buy_volume_ext (int | Unset): Volume of buy orders of the session with extended accuracy. A whole number
                up to 18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit floating
                point, is exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit
                integers.
            trade_deals (int | Unset): Number of deals of the session. A whole number up to 18446744073709551615. A
                JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is exact only up to
                9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            trade_interest (int | Unset): Volume of the effective contracts of the session. A whole number up to
                18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is
                exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            trade_reserved (list[int] | None | Unset): Reserved words of the trade part of the record, returned exactly as
                the trade server holds
                them. Always 20 elements when read from the platform; null when the record is built by the
                caller and the block is left out.
            trade_sell_orders (int | Unset): Number of sell orders received during the session. A whole number up to
                18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is
                exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            trade_sell_volume (int | Unset): Volume of sell orders received during the session. A whole number up to
                18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is
                exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            trade_sell_volume_ext (int | Unset): Volume of sell orders of the session with extended accuracy. A whole number
                up to 18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit floating
                point, is exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit
                integers.
            trade_turnover (int | Unset): Turnover of the session. A whole number up to 18446744073709551615. A JavaScript
                client, or any reader that parses JSON numbers as 64-bit floating point, is exact only up to 9007199254740991
                (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            trade_volume (int | Unset): Volume of the deals of the session. A whole number up to 18446744073709551615. A
                JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is exact only up to
                9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            trade_volume_ext (int | Unset): Volume of the deals of the session with extended accuracy. A whole number up to
                18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is
                exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            volume_high (int | Unset): Highest deal volume of the session. A whole number up to 18446744073709551615. A
                JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is exact only up to
                9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            volume_high_ext (int | Unset): Highest deal volume of the session with extended accuracy. A whole number up to
                18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is
                exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            volume_low (int | Unset): Lowest deal volume of the session. A whole number up to 18446744073709551615. A
                JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is exact only up to
                9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            volume_low_ext (int | Unset): Lowest deal volume of the session with extended accuracy. A whole number up to
                18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is
                exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
     """

    ask_high: float | Unset = UNSET
    ask_low: float | Unset = UNSET
    bid_high: float | Unset = UNSET
    bid_low: float | Unset = UNSET
    date_time: datetime.datetime | Unset = UNSET
    last_high: float | Unset = UNSET
    last_low: float | Unset = UNSET
    price_aw: float | Unset = UNSET
    price_close: float | Unset = UNSET
    price_greeks_delta: float | Unset = UNSET
    price_greeks_gamma: float | Unset = UNSET
    price_greeks_omega: float | Unset = UNSET
    price_greeks_rho: float | Unset = UNSET
    price_greeks_theta: float | Unset = UNSET
    price_greeks_vega: float | Unset = UNSET
    price_obsolete: float | Unset = UNSET
    price_open: float | Unset = UNSET
    price_reserved: list[int] | None | Unset = UNSET
    price_sensitivity: float | Unset = UNSET
    price_theoretical: float | Unset = UNSET
    price_volatility: float | Unset = UNSET
    symbol: None | str | Unset = UNSET
    time: int | Unset = UNSET
    time_msc: int | Unset = UNSET
    trade_buy_orders: int | Unset = UNSET
    trade_buy_volume: int | Unset = UNSET
    trade_buy_volume_ext: int | Unset = UNSET
    trade_deals: int | Unset = UNSET
    trade_interest: int | Unset = UNSET
    trade_reserved: list[int] | None | Unset = UNSET
    trade_sell_orders: int | Unset = UNSET
    trade_sell_volume: int | Unset = UNSET
    trade_sell_volume_ext: int | Unset = UNSET
    trade_turnover: int | Unset = UNSET
    trade_volume: int | Unset = UNSET
    trade_volume_ext: int | Unset = UNSET
    volume_high: int | Unset = UNSET
    volume_high_ext: int | Unset = UNSET
    volume_low: int | Unset = UNSET
    volume_low_ext: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        ask_high = self.ask_high

        ask_low = self.ask_low

        bid_high = self.bid_high

        bid_low = self.bid_low

        date_time: str | Unset = UNSET
        if not isinstance(self.date_time, Unset):
            date_time = self.date_time.isoformat()

        last_high = self.last_high

        last_low = self.last_low

        price_aw = self.price_aw

        price_close = self.price_close

        price_greeks_delta = self.price_greeks_delta

        price_greeks_gamma = self.price_greeks_gamma

        price_greeks_omega = self.price_greeks_omega

        price_greeks_rho = self.price_greeks_rho

        price_greeks_theta = self.price_greeks_theta

        price_greeks_vega = self.price_greeks_vega

        price_obsolete = self.price_obsolete

        price_open = self.price_open

        price_reserved: list[int] | None | Unset
        if isinstance(self.price_reserved, Unset):
            price_reserved = UNSET
        elif isinstance(self.price_reserved, list):
            price_reserved = self.price_reserved


        else:
            price_reserved = self.price_reserved

        price_sensitivity = self.price_sensitivity

        price_theoretical = self.price_theoretical

        price_volatility = self.price_volatility

        symbol: None | str | Unset
        if isinstance(self.symbol, Unset):
            symbol = UNSET
        else:
            symbol = self.symbol

        time = self.time

        time_msc = self.time_msc

        trade_buy_orders = self.trade_buy_orders

        trade_buy_volume = self.trade_buy_volume

        trade_buy_volume_ext = self.trade_buy_volume_ext

        trade_deals = self.trade_deals

        trade_interest = self.trade_interest

        trade_reserved: list[int] | None | Unset
        if isinstance(self.trade_reserved, Unset):
            trade_reserved = UNSET
        elif isinstance(self.trade_reserved, list):
            trade_reserved = self.trade_reserved


        else:
            trade_reserved = self.trade_reserved

        trade_sell_orders = self.trade_sell_orders

        trade_sell_volume = self.trade_sell_volume

        trade_sell_volume_ext = self.trade_sell_volume_ext

        trade_turnover = self.trade_turnover

        trade_volume = self.trade_volume

        trade_volume_ext = self.trade_volume_ext

        volume_high = self.volume_high

        volume_high_ext = self.volume_high_ext

        volume_low = self.volume_low

        volume_low_ext = self.volume_low_ext


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if ask_high is not UNSET:
            field_dict["askHigh"] = ask_high
        if ask_low is not UNSET:
            field_dict["askLow"] = ask_low
        if bid_high is not UNSET:
            field_dict["bidHigh"] = bid_high
        if bid_low is not UNSET:
            field_dict["bidLow"] = bid_low
        if date_time is not UNSET:
            field_dict["dateTime"] = date_time
        if last_high is not UNSET:
            field_dict["lastHigh"] = last_high
        if last_low is not UNSET:
            field_dict["lastLow"] = last_low
        if price_aw is not UNSET:
            field_dict["priceAw"] = price_aw
        if price_close is not UNSET:
            field_dict["priceClose"] = price_close
        if price_greeks_delta is not UNSET:
            field_dict["priceGreeksDelta"] = price_greeks_delta
        if price_greeks_gamma is not UNSET:
            field_dict["priceGreeksGamma"] = price_greeks_gamma
        if price_greeks_omega is not UNSET:
            field_dict["priceGreeksOmega"] = price_greeks_omega
        if price_greeks_rho is not UNSET:
            field_dict["priceGreeksRho"] = price_greeks_rho
        if price_greeks_theta is not UNSET:
            field_dict["priceGreeksTheta"] = price_greeks_theta
        if price_greeks_vega is not UNSET:
            field_dict["priceGreeksVega"] = price_greeks_vega
        if price_obsolete is not UNSET:
            field_dict["priceObsolete"] = price_obsolete
        if price_open is not UNSET:
            field_dict["priceOpen"] = price_open
        if price_reserved is not UNSET:
            field_dict["priceReserved"] = price_reserved
        if price_sensitivity is not UNSET:
            field_dict["priceSensitivity"] = price_sensitivity
        if price_theoretical is not UNSET:
            field_dict["priceTheoretical"] = price_theoretical
        if price_volatility is not UNSET:
            field_dict["priceVolatility"] = price_volatility
        if symbol is not UNSET:
            field_dict["symbol"] = symbol
        if time is not UNSET:
            field_dict["time"] = time
        if time_msc is not UNSET:
            field_dict["timeMsc"] = time_msc
        if trade_buy_orders is not UNSET:
            field_dict["tradeBuyOrders"] = trade_buy_orders
        if trade_buy_volume is not UNSET:
            field_dict["tradeBuyVolume"] = trade_buy_volume
        if trade_buy_volume_ext is not UNSET:
            field_dict["tradeBuyVolumeExt"] = trade_buy_volume_ext
        if trade_deals is not UNSET:
            field_dict["tradeDeals"] = trade_deals
        if trade_interest is not UNSET:
            field_dict["tradeInterest"] = trade_interest
        if trade_reserved is not UNSET:
            field_dict["tradeReserved"] = trade_reserved
        if trade_sell_orders is not UNSET:
            field_dict["tradeSellOrders"] = trade_sell_orders
        if trade_sell_volume is not UNSET:
            field_dict["tradeSellVolume"] = trade_sell_volume
        if trade_sell_volume_ext is not UNSET:
            field_dict["tradeSellVolumeExt"] = trade_sell_volume_ext
        if trade_turnover is not UNSET:
            field_dict["tradeTurnover"] = trade_turnover
        if trade_volume is not UNSET:
            field_dict["tradeVolume"] = trade_volume
        if trade_volume_ext is not UNSET:
            field_dict["tradeVolumeExt"] = trade_volume_ext
        if volume_high is not UNSET:
            field_dict["volumeHigh"] = volume_high
        if volume_high_ext is not UNSET:
            field_dict["volumeHighExt"] = volume_high_ext
        if volume_low is not UNSET:
            field_dict["volumeLow"] = volume_low
        if volume_low_ext is not UNSET:
            field_dict["volumeLowExt"] = volume_low_ext

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ask_high = d.pop("askHigh", UNSET)

        ask_low = d.pop("askLow", UNSET)

        bid_high = d.pop("bidHigh", UNSET)

        bid_low = d.pop("bidLow", UNSET)

        _date_time = d.pop("dateTime", UNSET)
        date_time: datetime.datetime | Unset
        if isinstance(_date_time,  Unset):
            date_time = UNSET
        else:
            date_time = datetime.datetime.fromisoformat(_date_time)




        last_high = d.pop("lastHigh", UNSET)

        last_low = d.pop("lastLow", UNSET)

        price_aw = d.pop("priceAw", UNSET)

        price_close = d.pop("priceClose", UNSET)

        price_greeks_delta = d.pop("priceGreeksDelta", UNSET)

        price_greeks_gamma = d.pop("priceGreeksGamma", UNSET)

        price_greeks_omega = d.pop("priceGreeksOmega", UNSET)

        price_greeks_rho = d.pop("priceGreeksRho", UNSET)

        price_greeks_theta = d.pop("priceGreeksTheta", UNSET)

        price_greeks_vega = d.pop("priceGreeksVega", UNSET)

        price_obsolete = d.pop("priceObsolete", UNSET)

        price_open = d.pop("priceOpen", UNSET)

        def _parse_price_reserved(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                price_reserved_type_0 = cast(list[int], data)

                return price_reserved_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        price_reserved = _parse_price_reserved(d.pop("priceReserved", UNSET))


        price_sensitivity = d.pop("priceSensitivity", UNSET)

        price_theoretical = d.pop("priceTheoretical", UNSET)

        price_volatility = d.pop("priceVolatility", UNSET)

        def _parse_symbol(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        symbol = _parse_symbol(d.pop("symbol", UNSET))


        time = d.pop("time", UNSET)

        time_msc = d.pop("timeMsc", UNSET)

        trade_buy_orders = d.pop("tradeBuyOrders", UNSET)

        trade_buy_volume = d.pop("tradeBuyVolume", UNSET)

        trade_buy_volume_ext = d.pop("tradeBuyVolumeExt", UNSET)

        trade_deals = d.pop("tradeDeals", UNSET)

        trade_interest = d.pop("tradeInterest", UNSET)

        def _parse_trade_reserved(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                trade_reserved_type_0 = cast(list[int], data)

                return trade_reserved_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        trade_reserved = _parse_trade_reserved(d.pop("tradeReserved", UNSET))


        trade_sell_orders = d.pop("tradeSellOrders", UNSET)

        trade_sell_volume = d.pop("tradeSellVolume", UNSET)

        trade_sell_volume_ext = d.pop("tradeSellVolumeExt", UNSET)

        trade_turnover = d.pop("tradeTurnover", UNSET)

        trade_volume = d.pop("tradeVolume", UNSET)

        trade_volume_ext = d.pop("tradeVolumeExt", UNSET)

        volume_high = d.pop("volumeHigh", UNSET)

        volume_high_ext = d.pop("volumeHighExt", UNSET)

        volume_low = d.pop("volumeLow", UNSET)

        volume_low_ext = d.pop("volumeLowExt", UNSET)

        mt5_market_tick_stat = cls(
            ask_high=ask_high,
            ask_low=ask_low,
            bid_high=bid_high,
            bid_low=bid_low,
            date_time=date_time,
            last_high=last_high,
            last_low=last_low,
            price_aw=price_aw,
            price_close=price_close,
            price_greeks_delta=price_greeks_delta,
            price_greeks_gamma=price_greeks_gamma,
            price_greeks_omega=price_greeks_omega,
            price_greeks_rho=price_greeks_rho,
            price_greeks_theta=price_greeks_theta,
            price_greeks_vega=price_greeks_vega,
            price_obsolete=price_obsolete,
            price_open=price_open,
            price_reserved=price_reserved,
            price_sensitivity=price_sensitivity,
            price_theoretical=price_theoretical,
            price_volatility=price_volatility,
            symbol=symbol,
            time=time,
            time_msc=time_msc,
            trade_buy_orders=trade_buy_orders,
            trade_buy_volume=trade_buy_volume,
            trade_buy_volume_ext=trade_buy_volume_ext,
            trade_deals=trade_deals,
            trade_interest=trade_interest,
            trade_reserved=trade_reserved,
            trade_sell_orders=trade_sell_orders,
            trade_sell_volume=trade_sell_volume,
            trade_sell_volume_ext=trade_sell_volume_ext,
            trade_turnover=trade_turnover,
            trade_volume=trade_volume,
            trade_volume_ext=trade_volume_ext,
            volume_high=volume_high,
            volume_high_ext=volume_high_ext,
            volume_low=volume_low,
            volume_low_ext=volume_low_ext,
        )

        return mt5_market_tick_stat

