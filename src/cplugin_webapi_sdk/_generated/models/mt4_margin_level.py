from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.margin_controlling_type import MarginControllingType
from ..models.margin_level_type import MarginLevelType
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="MT4MarginLevel")



@_attrs_define
class MT4MarginLevel:
    """ v2 record mirroring the platform's MarginLevel record. All fields are kept
    because clients monitoring margin call / stop-out conditions need the
    complete state. ControllingType and LevelType are returned as their names
    (e.g. "Percent" rather than 0).

        Attributes:
            balance (float | Unset): Account balance (deposit minus losses)
            controlling_type (MarginControllingType | Unset):
            equity (float | Unset): Equity (balance + floating P&L)
            free (float | Unset): Free margin (equity − margin)
            group (None | str | Unset): Group the account belongs to
            level (float | Unset): Margin level in % (equity / margin × 100)
            level_type (MarginLevelType | Unset):
            leverage (int | Unset): Account leverage (e.g. 100 means 1:100)
            login (int | Unset): Trading account number
            margin (float | Unset): Used margin
            updated (int | Unset): Last update timestamp (MT4 unix-time int)
            volume (int | Unset): Open volume across all positions
     """

    balance: float | Unset = UNSET
    controlling_type: MarginControllingType | Unset = UNSET
    equity: float | Unset = UNSET
    free: float | Unset = UNSET
    group: None | str | Unset = UNSET
    level: float | Unset = UNSET
    level_type: MarginLevelType | Unset = UNSET
    leverage: int | Unset = UNSET
    login: int | Unset = UNSET
    margin: float | Unset = UNSET
    updated: int | Unset = UNSET
    volume: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        balance = self.balance

        controlling_type: str | Unset = UNSET
        if not isinstance(self.controlling_type, Unset):
            controlling_type = self.controlling_type.value


        equity = self.equity

        free = self.free

        group: None | str | Unset
        if isinstance(self.group, Unset):
            group = UNSET
        else:
            group = self.group

        level = self.level

        level_type: str | Unset = UNSET
        if not isinstance(self.level_type, Unset):
            level_type = self.level_type.value


        leverage = self.leverage

        login = self.login

        margin = self.margin

        updated = self.updated

        volume = self.volume


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if balance is not UNSET:
            field_dict["balance"] = balance
        if controlling_type is not UNSET:
            field_dict["controllingType"] = controlling_type
        if equity is not UNSET:
            field_dict["equity"] = equity
        if free is not UNSET:
            field_dict["free"] = free
        if group is not UNSET:
            field_dict["group"] = group
        if level is not UNSET:
            field_dict["level"] = level
        if level_type is not UNSET:
            field_dict["levelType"] = level_type
        if leverage is not UNSET:
            field_dict["leverage"] = leverage
        if login is not UNSET:
            field_dict["login"] = login
        if margin is not UNSET:
            field_dict["margin"] = margin
        if updated is not UNSET:
            field_dict["updated"] = updated
        if volume is not UNSET:
            field_dict["volume"] = volume

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        balance = d.pop("balance", UNSET)

        _controlling_type = d.pop("controllingType", UNSET)
        controlling_type: MarginControllingType | Unset
        if isinstance(_controlling_type,  Unset):
            controlling_type = UNSET
        else:
            controlling_type = MarginControllingType(_controlling_type)




        equity = d.pop("equity", UNSET)

        free = d.pop("free", UNSET)

        def _parse_group(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        group = _parse_group(d.pop("group", UNSET))


        level = d.pop("level", UNSET)

        _level_type = d.pop("levelType", UNSET)
        level_type: MarginLevelType | Unset
        if isinstance(_level_type,  Unset):
            level_type = UNSET
        else:
            level_type = MarginLevelType(_level_type)




        leverage = d.pop("leverage", UNSET)

        login = d.pop("login", UNSET)

        margin = d.pop("margin", UNSET)

        updated = d.pop("updated", UNSET)

        volume = d.pop("volume", UNSET)

        mt4_margin_level = cls(
            balance=balance,
            controlling_type=controlling_type,
            equity=equity,
            free=free,
            group=group,
            level=level,
            level_type=level_type,
            leverage=leverage,
            login=login,
            margin=margin,
            updated=updated,
            volume=volume,
        )

        return mt4_margin_level

