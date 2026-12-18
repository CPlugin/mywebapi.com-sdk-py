from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.mt5_result import MT5Result
from ..types import UNSET, Unset






T = TypeVar("T", bound="MT5UserBatchResult")



@_attrs_define
class MT5UserBatchResult:
    """ Outcome of a batch operation for one account.

        Attributes:
            code (MT5Result | Unset):
            login (int | Unset): Login of the account the result belongs to. A whole number up to 18446744073709551615. A
                JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is exact only up to
                9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
     """

    code: MT5Result | Unset = UNSET
    login: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        code: str | Unset = UNSET
        if not isinstance(self.code, Unset):
            code = self.code.value


        login = self.login


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if code is not UNSET:
            field_dict["code"] = code
        if login is not UNSET:
            field_dict["login"] = login

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _code = d.pop("code", UNSET)
        code: MT5Result | Unset
        if isinstance(_code,  Unset):
            code = UNSET
        else:
            code = MT5Result(_code)




        login = d.pop("login", UNSET)

        mt5_user_batch_result = cls(
            code=code,
            login=login,
        )

        return mt5_user_batch_result

