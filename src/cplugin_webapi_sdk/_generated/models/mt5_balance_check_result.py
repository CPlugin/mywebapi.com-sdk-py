from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="MT5BalanceCheckResult")



@_attrs_define
class MT5BalanceCheckResult:
    """ Result of comparing the stored balance and credit of one account with its deals history.

        Attributes:
            balance_history (float | Unset): Balance the deals history adds up to.
            balance_user (float | Unset): Balance stored in the account record at the time of the check.
            credit_history (float | Unset): Credit the deals history adds up to.
            credit_user (float | Unset): Credit stored in the account record at the time of the check.
            login (int | Unset): Account login the result belongs to. A whole number up to 18446744073709551615. A
                JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is exact only up to
                9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            mismatch (bool | Unset): Whether the stored balance or credit differs from the history.
     """

    balance_history: float | Unset = UNSET
    balance_user: float | Unset = UNSET
    credit_history: float | Unset = UNSET
    credit_user: float | Unset = UNSET
    login: int | Unset = UNSET
    mismatch: bool | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        balance_history = self.balance_history

        balance_user = self.balance_user

        credit_history = self.credit_history

        credit_user = self.credit_user

        login = self.login

        mismatch = self.mismatch


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if balance_history is not UNSET:
            field_dict["balanceHistory"] = balance_history
        if balance_user is not UNSET:
            field_dict["balanceUser"] = balance_user
        if credit_history is not UNSET:
            field_dict["creditHistory"] = credit_history
        if credit_user is not UNSET:
            field_dict["creditUser"] = credit_user
        if login is not UNSET:
            field_dict["login"] = login
        if mismatch is not UNSET:
            field_dict["mismatch"] = mismatch

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        balance_history = d.pop("balanceHistory", UNSET)

        balance_user = d.pop("balanceUser", UNSET)

        credit_history = d.pop("creditHistory", UNSET)

        credit_user = d.pop("creditUser", UNSET)

        login = d.pop("login", UNSET)

        mismatch = d.pop("mismatch", UNSET)

        mt5_balance_check_result = cls(
            balance_history=balance_history,
            balance_user=balance_user,
            credit_history=credit_history,
            credit_user=credit_user,
            login=login,
            mismatch=mismatch,
        )

        return mt5_balance_check_result

