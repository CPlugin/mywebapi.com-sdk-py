from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="MT5Exposure")



@_attrs_define
class MT5Exposure:
    """ Exposure of the company on one asset, v2 read record.

        Attributes:
            currency (None | str | Unset): Currency the net total of the record is expressed in.
            digits (int | Unset): Number of decimal places in the price of the asset.
            price_rate (float | Unset): Rate of conversion of the net total to the summary currency.
            symbol (None | str | Unset): Name of the asset; empty in the net total record.
            volume_clients (float | Unset): Volume of client positions on the asset.
            volume_coverage (float | Unset): Volume of positions on the hedging account for the asset.
            volume_net (float | Unset): Difference between the client volume and the hedged volume.
     """

    currency: None | str | Unset = UNSET
    digits: int | Unset = UNSET
    price_rate: float | Unset = UNSET
    symbol: None | str | Unset = UNSET
    volume_clients: float | Unset = UNSET
    volume_coverage: float | Unset = UNSET
    volume_net: float | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        currency: None | str | Unset
        if isinstance(self.currency, Unset):
            currency = UNSET
        else:
            currency = self.currency

        digits = self.digits

        price_rate = self.price_rate

        symbol: None | str | Unset
        if isinstance(self.symbol, Unset):
            symbol = UNSET
        else:
            symbol = self.symbol

        volume_clients = self.volume_clients

        volume_coverage = self.volume_coverage

        volume_net = self.volume_net


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if currency is not UNSET:
            field_dict["currency"] = currency
        if digits is not UNSET:
            field_dict["digits"] = digits
        if price_rate is not UNSET:
            field_dict["priceRate"] = price_rate
        if symbol is not UNSET:
            field_dict["symbol"] = symbol
        if volume_clients is not UNSET:
            field_dict["volumeClients"] = volume_clients
        if volume_coverage is not UNSET:
            field_dict["volumeCoverage"] = volume_coverage
        if volume_net is not UNSET:
            field_dict["volumeNet"] = volume_net

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_currency(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency = _parse_currency(d.pop("currency", UNSET))


        digits = d.pop("digits", UNSET)

        price_rate = d.pop("priceRate", UNSET)

        def _parse_symbol(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        symbol = _parse_symbol(d.pop("symbol", UNSET))


        volume_clients = d.pop("volumeClients", UNSET)

        volume_coverage = d.pop("volumeCoverage", UNSET)

        volume_net = d.pop("volumeNet", UNSET)

        mt5_exposure = cls(
            currency=currency,
            digits=digits,
            price_rate=price_rate,
            symbol=symbol,
            volume_clients=volume_clients,
            volume_coverage=volume_coverage,
            volume_net=volume_net,
        )

        return mt5_exposure

