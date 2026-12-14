from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="MT4TradeUpdate")



@_attrs_define
class MT4TradeUpdate:
    """ input for the admin direct-edit endpoint
    `AdmTradeRecordModify`. Only the fields a back-office tool would
    legitimately need to adjust are exposed; everything else (order id,
    login, symbol, volume, open/close times, gateway internals, conversion
    rates, API data blobs) is preserved from the server-side read.

    <br>
    Every member is optional: only the members present in the body are written, so an
    accounting correction of one field does not wipe the others. At least one member must be
    present, an empty body is refused.
    <br>
    For typical stop-loss / take-profit edits prefer
    `POST TradeTransaction` with `tradeTransactionType=BrModify`
    — that goes through the platform's audited path. This endpoint is the
    low-level admin override for back-office corrections.

        Attributes:
            comment (None | str | Unset): Comment (broker-visible)
            commission (float | None | Unset): Manual commission override
            commission_agent (float | None | Unset): Manual agent-commission override
            magic (int | None | Unset): Magic number / EA tag
            order (int | Unset): Order ticket to edit (path parameter is the source of truth)
            profit (float | None | Unset): Profit override (back-office correction only)
            sl (float | None | Unset): New stop-loss price (0 = remove SL)
            storage (float | None | Unset): Swap / storage override
            taxes (float | None | Unset): Taxes override
            tp (float | None | Unset): New take-profit price (0 = remove TP)
     """

    comment: None | str | Unset = UNSET
    commission: float | None | Unset = UNSET
    commission_agent: float | None | Unset = UNSET
    magic: int | None | Unset = UNSET
    order: int | Unset = UNSET
    profit: float | None | Unset = UNSET
    sl: float | None | Unset = UNSET
    storage: float | None | Unset = UNSET
    taxes: float | None | Unset = UNSET
    tp: float | None | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        comment: None | str | Unset
        if isinstance(self.comment, Unset):
            comment = UNSET
        else:
            comment = self.comment

        commission: float | None | Unset
        if isinstance(self.commission, Unset):
            commission = UNSET
        else:
            commission = self.commission

        commission_agent: float | None | Unset
        if isinstance(self.commission_agent, Unset):
            commission_agent = UNSET
        else:
            commission_agent = self.commission_agent

        magic: int | None | Unset
        if isinstance(self.magic, Unset):
            magic = UNSET
        else:
            magic = self.magic

        order = self.order

        profit: float | None | Unset
        if isinstance(self.profit, Unset):
            profit = UNSET
        else:
            profit = self.profit

        sl: float | None | Unset
        if isinstance(self.sl, Unset):
            sl = UNSET
        else:
            sl = self.sl

        storage: float | None | Unset
        if isinstance(self.storage, Unset):
            storage = UNSET
        else:
            storage = self.storage

        taxes: float | None | Unset
        if isinstance(self.taxes, Unset):
            taxes = UNSET
        else:
            taxes = self.taxes

        tp: float | None | Unset
        if isinstance(self.tp, Unset):
            tp = UNSET
        else:
            tp = self.tp


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if comment is not UNSET:
            field_dict["comment"] = comment
        if commission is not UNSET:
            field_dict["commission"] = commission
        if commission_agent is not UNSET:
            field_dict["commissionAgent"] = commission_agent
        if magic is not UNSET:
            field_dict["magic"] = magic
        if order is not UNSET:
            field_dict["order"] = order
        if profit is not UNSET:
            field_dict["profit"] = profit
        if sl is not UNSET:
            field_dict["sl"] = sl
        if storage is not UNSET:
            field_dict["storage"] = storage
        if taxes is not UNSET:
            field_dict["taxes"] = taxes
        if tp is not UNSET:
            field_dict["tp"] = tp

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_comment(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        comment = _parse_comment(d.pop("comment", UNSET))


        def _parse_commission(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        commission = _parse_commission(d.pop("commission", UNSET))


        def _parse_commission_agent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        commission_agent = _parse_commission_agent(d.pop("commissionAgent", UNSET))


        def _parse_magic(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        magic = _parse_magic(d.pop("magic", UNSET))


        order = d.pop("order", UNSET)

        def _parse_profit(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        profit = _parse_profit(d.pop("profit", UNSET))


        def _parse_sl(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        sl = _parse_sl(d.pop("sl", UNSET))


        def _parse_storage(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        storage = _parse_storage(d.pop("storage", UNSET))


        def _parse_taxes(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        taxes = _parse_taxes(d.pop("taxes", UNSET))


        def _parse_tp(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        tp = _parse_tp(d.pop("tp", UNSET))


        mt4_trade_update = cls(
            comment=comment,
            commission=commission,
            commission_agent=commission_agent,
            magic=magic,
            order=order,
            profit=profit,
            sl=sl,
            storage=storage,
            taxes=taxes,
            tp=tp,
        )

        return mt4_trade_update

