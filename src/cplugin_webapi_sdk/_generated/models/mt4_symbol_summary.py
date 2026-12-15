from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="MT4SymbolSummary")



@_attrs_define
class MT4SymbolSummary:
    """ Aggregated position of all client and coverage orders in one symbol —
    the platform's `SymbolSummary` record.
    <br>
    The values are calculated by the trade server over the orders it holds
    at the moment of the call, not over the trade history: a summary of a
    symbol with no open orders carries zero volumes and zero profit.

        Attributes:
            buy_lots (int | Unset): Client buy volume in lots ×100 (e.g. 150 means 1.50 lots)
            buy_price (float | Unset): Average client buy price
            count (int | Unset): Symbol counter — the position of the symbol in the server's symbol list
            cov_buy_lots (int | Unset): Coverage buy volume in lots ×100
            cov_buy_price (float | Unset): Average coverage buy price
            cov_orders (int | Unset): Number of coverage (broker-side) orders in the symbol
            cov_profit (float | Unset): Coverage profit at the moment of the call
            cov_sell_lots (int | Unset): Coverage sell volume in lots ×100
            cov_sell_price (float | Unset): Average coverage sell price
            digits (int | Unset): Symbol precision (number of digits after the decimal point)
            orders (int | Unset): Number of client orders in the symbol
            profit (float | Unset): Client profit in the account currency at the moment of the call
            sell_lots (int | Unset): Client sell volume in lots ×100
            sell_price (float | Unset): Average client sell price
            symbol (None | str | Unset): Symbol name (e.g. EURUSD)
            type_ (int | Unset): Symbol group index the symbol belongs to
     """

    buy_lots: int | Unset = UNSET
    buy_price: float | Unset = UNSET
    count: int | Unset = UNSET
    cov_buy_lots: int | Unset = UNSET
    cov_buy_price: float | Unset = UNSET
    cov_orders: int | Unset = UNSET
    cov_profit: float | Unset = UNSET
    cov_sell_lots: int | Unset = UNSET
    cov_sell_price: float | Unset = UNSET
    digits: int | Unset = UNSET
    orders: int | Unset = UNSET
    profit: float | Unset = UNSET
    sell_lots: int | Unset = UNSET
    sell_price: float | Unset = UNSET
    symbol: None | str | Unset = UNSET
    type_: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        buy_lots = self.buy_lots

        buy_price = self.buy_price

        count = self.count

        cov_buy_lots = self.cov_buy_lots

        cov_buy_price = self.cov_buy_price

        cov_orders = self.cov_orders

        cov_profit = self.cov_profit

        cov_sell_lots = self.cov_sell_lots

        cov_sell_price = self.cov_sell_price

        digits = self.digits

        orders = self.orders

        profit = self.profit

        sell_lots = self.sell_lots

        sell_price = self.sell_price

        symbol: None | str | Unset
        if isinstance(self.symbol, Unset):
            symbol = UNSET
        else:
            symbol = self.symbol

        type_ = self.type_


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if buy_lots is not UNSET:
            field_dict["buyLots"] = buy_lots
        if buy_price is not UNSET:
            field_dict["buyPrice"] = buy_price
        if count is not UNSET:
            field_dict["count"] = count
        if cov_buy_lots is not UNSET:
            field_dict["covBuyLots"] = cov_buy_lots
        if cov_buy_price is not UNSET:
            field_dict["covBuyPrice"] = cov_buy_price
        if cov_orders is not UNSET:
            field_dict["covOrders"] = cov_orders
        if cov_profit is not UNSET:
            field_dict["covProfit"] = cov_profit
        if cov_sell_lots is not UNSET:
            field_dict["covSellLots"] = cov_sell_lots
        if cov_sell_price is not UNSET:
            field_dict["covSellPrice"] = cov_sell_price
        if digits is not UNSET:
            field_dict["digits"] = digits
        if orders is not UNSET:
            field_dict["orders"] = orders
        if profit is not UNSET:
            field_dict["profit"] = profit
        if sell_lots is not UNSET:
            field_dict["sellLots"] = sell_lots
        if sell_price is not UNSET:
            field_dict["sellPrice"] = sell_price
        if symbol is not UNSET:
            field_dict["symbol"] = symbol
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        buy_lots = d.pop("buyLots", UNSET)

        buy_price = d.pop("buyPrice", UNSET)

        count = d.pop("count", UNSET)

        cov_buy_lots = d.pop("covBuyLots", UNSET)

        cov_buy_price = d.pop("covBuyPrice", UNSET)

        cov_orders = d.pop("covOrders", UNSET)

        cov_profit = d.pop("covProfit", UNSET)

        cov_sell_lots = d.pop("covSellLots", UNSET)

        cov_sell_price = d.pop("covSellPrice", UNSET)

        digits = d.pop("digits", UNSET)

        orders = d.pop("orders", UNSET)

        profit = d.pop("profit", UNSET)

        sell_lots = d.pop("sellLots", UNSET)

        sell_price = d.pop("sellPrice", UNSET)

        def _parse_symbol(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        symbol = _parse_symbol(d.pop("symbol", UNSET))


        type_ = d.pop("type", UNSET)

        mt4_symbol_summary = cls(
            buy_lots=buy_lots,
            buy_price=buy_price,
            count=count,
            cov_buy_lots=cov_buy_lots,
            cov_buy_price=cov_buy_price,
            cov_orders=cov_orders,
            cov_profit=cov_profit,
            cov_sell_lots=cov_sell_lots,
            cov_sell_price=cov_sell_price,
            digits=digits,
            orders=orders,
            profit=profit,
            sell_lots=sell_lots,
            sell_price=sell_price,
            symbol=symbol,
            type_=type_,
        )

        return mt4_symbol_summary

