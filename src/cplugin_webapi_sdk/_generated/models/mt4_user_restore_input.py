from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="MT4UserRestoreInput")



@_attrs_define
class MT4UserRestoreInput:
    """ v2 narrow request for `BackupRestoreUsers`. Carries the
    account identity + persistent metadata + money/leverage state that a
    disaster-recovery flow needs to recreate.

        Attributes:
            balance (float | Unset): Account balance (broker base currency)
            country (None | str | Unset): Country
            credit (float | Unset): Account credit (e.g. promotional bonus)
            email (None | str | Unset): Email address
            enable (int | Unset): Account enabled flag (0 = disabled, 1 = enabled — raw platform int)
            enable_read_only (int | Unset): Read-only flag (1 = cannot open positions)
            group (None | str | Unset): Group name
            leverage (int | Unset): Trading leverage (e.g. 100 for 1:100)
            login (int | Unset): Account login (record key)
            name (None | str | Unset): Account holder display name
     """

    balance: float | Unset = UNSET
    country: None | str | Unset = UNSET
    credit: float | Unset = UNSET
    email: None | str | Unset = UNSET
    enable: int | Unset = UNSET
    enable_read_only: int | Unset = UNSET
    group: None | str | Unset = UNSET
    leverage: int | Unset = UNSET
    login: int | Unset = UNSET
    name: None | str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        balance = self.balance

        country: None | str | Unset
        if isinstance(self.country, Unset):
            country = UNSET
        else:
            country = self.country

        credit = self.credit

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        enable = self.enable

        enable_read_only = self.enable_read_only

        group: None | str | Unset
        if isinstance(self.group, Unset):
            group = UNSET
        else:
            group = self.group

        leverage = self.leverage

        login = self.login

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if balance is not UNSET:
            field_dict["balance"] = balance
        if country is not UNSET:
            field_dict["country"] = country
        if credit is not UNSET:
            field_dict["credit"] = credit
        if email is not UNSET:
            field_dict["email"] = email
        if enable is not UNSET:
            field_dict["enable"] = enable
        if enable_read_only is not UNSET:
            field_dict["enableReadOnly"] = enable_read_only
        if group is not UNSET:
            field_dict["group"] = group
        if leverage is not UNSET:
            field_dict["leverage"] = leverage
        if login is not UNSET:
            field_dict["login"] = login
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        balance = d.pop("balance", UNSET)

        def _parse_country(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        country = _parse_country(d.pop("country", UNSET))


        credit = d.pop("credit", UNSET)

        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("email", UNSET))


        enable = d.pop("enable", UNSET)

        enable_read_only = d.pop("enableReadOnly", UNSET)

        def _parse_group(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        group = _parse_group(d.pop("group", UNSET))


        leverage = d.pop("leverage", UNSET)

        login = d.pop("login", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        mt4_user_restore_input = cls(
            balance=balance,
            country=country,
            credit=credit,
            email=email,
            enable=enable,
            enable_read_only=enable_read_only,
            group=group,
            leverage=leverage,
            login=login,
            name=name,
        )

        return mt4_user_restore_input

