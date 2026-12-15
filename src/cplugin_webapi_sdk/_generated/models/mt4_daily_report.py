from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="MT4DailyReport")



@_attrs_define
class MT4DailyReport:
    """ v2 record mirroring the platform's `DailyReport`: one end-of-day
    balance/equity/PnL snapshot for a single account. Used by the broker
    daily-report family (per-login query, bulk pull, incremental sync).
    The native reserved block is included; the raw unix-time backing field is
    not repeated (it holds the same instant as `Ctm`), and the `Next`
    member is a linked-list pointer to the following report, not caller data.
    Note: `Ctm` is reported by the MT4 server in its local time zone,
    not UTC — clients should treat it as "broker day boundary" and convert
    as appropriate.

        Attributes:
            balance (float | Unset): Balance at the end of the reporting day
            balance_prev (float | Unset): Balance at the start of the reporting day
            bank (None | str | Unset): Free-form bank/payment identifier recorded with the day's deposits
            credit (float | Unset): Credit balance at end-of-day
            ctm (datetime.datetime | Unset): Day boundary timestamp (platform internal: __time32_t, server-local time)
            deposit (float | Unset): Net deposits credited within the day (positive = inflow)
            equity (float | Unset): Equity at end-of-day (Balance + Credit + Profit)
            group (None | str | Unset): Trading group the account was in on that day
            login (int | Unset): Account login the report belongs to
            margin (float | Unset): Used margin at end-of-day
            margin_free (float | Unset): Free margin at end-of-day (Equity - Margin)
            profit (float | Unset): Floating (open-position) profit/loss at end-of-day
            profit_closed (float | Unset): Closed-position profit/loss realised within the day
            reserved (list[int] | None | Unset): Platform reserved block (3 ints)
     """

    balance: float | Unset = UNSET
    balance_prev: float | Unset = UNSET
    bank: None | str | Unset = UNSET
    credit: float | Unset = UNSET
    ctm: datetime.datetime | Unset = UNSET
    deposit: float | Unset = UNSET
    equity: float | Unset = UNSET
    group: None | str | Unset = UNSET
    login: int | Unset = UNSET
    margin: float | Unset = UNSET
    margin_free: float | Unset = UNSET
    profit: float | Unset = UNSET
    profit_closed: float | Unset = UNSET
    reserved: list[int] | None | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        balance = self.balance

        balance_prev = self.balance_prev

        bank: None | str | Unset
        if isinstance(self.bank, Unset):
            bank = UNSET
        else:
            bank = self.bank

        credit = self.credit

        ctm: str | Unset = UNSET
        if not isinstance(self.ctm, Unset):
            ctm = self.ctm.isoformat()

        deposit = self.deposit

        equity = self.equity

        group: None | str | Unset
        if isinstance(self.group, Unset):
            group = UNSET
        else:
            group = self.group

        login = self.login

        margin = self.margin

        margin_free = self.margin_free

        profit = self.profit

        profit_closed = self.profit_closed

        reserved: list[int] | None | Unset
        if isinstance(self.reserved, Unset):
            reserved = UNSET
        elif isinstance(self.reserved, list):
            reserved = self.reserved


        else:
            reserved = self.reserved


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if balance is not UNSET:
            field_dict["balance"] = balance
        if balance_prev is not UNSET:
            field_dict["balancePrev"] = balance_prev
        if bank is not UNSET:
            field_dict["bank"] = bank
        if credit is not UNSET:
            field_dict["credit"] = credit
        if ctm is not UNSET:
            field_dict["ctm"] = ctm
        if deposit is not UNSET:
            field_dict["deposit"] = deposit
        if equity is not UNSET:
            field_dict["equity"] = equity
        if group is not UNSET:
            field_dict["group"] = group
        if login is not UNSET:
            field_dict["login"] = login
        if margin is not UNSET:
            field_dict["margin"] = margin
        if margin_free is not UNSET:
            field_dict["marginFree"] = margin_free
        if profit is not UNSET:
            field_dict["profit"] = profit
        if profit_closed is not UNSET:
            field_dict["profitClosed"] = profit_closed
        if reserved is not UNSET:
            field_dict["reserved"] = reserved

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        balance = d.pop("balance", UNSET)

        balance_prev = d.pop("balancePrev", UNSET)

        def _parse_bank(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bank = _parse_bank(d.pop("bank", UNSET))


        credit = d.pop("credit", UNSET)

        _ctm = d.pop("ctm", UNSET)
        ctm: datetime.datetime | Unset
        if isinstance(_ctm,  Unset):
            ctm = UNSET
        else:
            ctm = datetime.datetime.fromisoformat(_ctm)




        deposit = d.pop("deposit", UNSET)

        equity = d.pop("equity", UNSET)

        def _parse_group(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        group = _parse_group(d.pop("group", UNSET))


        login = d.pop("login", UNSET)

        margin = d.pop("margin", UNSET)

        margin_free = d.pop("marginFree", UNSET)

        profit = d.pop("profit", UNSET)

        profit_closed = d.pop("profitClosed", UNSET)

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


        mt4_daily_report = cls(
            balance=balance,
            balance_prev=balance_prev,
            bank=bank,
            credit=credit,
            ctm=ctm,
            deposit=deposit,
            equity=equity,
            group=group,
            login=login,
            margin=margin,
            margin_free=margin_free,
            profit=profit,
            profit_closed=profit_closed,
            reserved=reserved,
        )

        return mt4_daily_report

