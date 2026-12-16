from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="MT4GatewayRule")



@_attrs_define
class MT4GatewayRule:
    """ v2 record for a single MT4 gateway-rule entry (STP execution routing
    policy): every member of the platform's `ConGatewayRule`, including
    the request and execution reserved blocks.
    <br>
    Each rule selects orders by RequestSymbol and RequestGroup (each can
    be an exact name, a wildcard mask, or a group identifier), then
    routes them to ExeAccount (named externally), with execution limits
    expressed in pips and lots.

        Attributes:
            enable (bool | Unset): Whether the rule is active
            exe_account_id (int | Unset): Execution gateway-account internal id
            exe_account_name (None | str | Unset): Execution gateway-account name
            exe_account_pos (int | Unset): Current open position on the execution account
            exe_flags (int | Unset): Execution flags bitmap (raw platform int)
            exe_max_deviation (int | Unset): Maximum allowed deviation (pips) between requested and executed price
            exe_max_losing_slippage (int | Unset): Maximum slippage in pips on losing-side execution
            exe_max_losing_slippage_lots (int | Unset): Maximum slippage volume in lots on losing-side execution
            exe_max_profit_slippage (int | Unset): Maximum slippage in pips on profit-side execution
            exe_max_profit_slippage_lots (int | Unset): Maximum slippage volume in lots on profit-side execution
            exe_reserved (list[int] | None | Unset): Platform reserved block of the execution side (25 ints)
            exe_volume_percent (int | Unset): Coverage percentage (volume routed externally vs. internal book)
            name (None | str | Unset): Public name of the rule (assumed unique within the rules table — used as cursor key)
            request_group (None | str | Unset): Order-matching account group name or group mask
            request_reserved (list[int] | None | Unset): Platform reserved block of the request side (32 ints)
            request_symbol (None | str | Unset): Order-matching symbol name, mask, or symbol-group identifier
     """

    enable: bool | Unset = UNSET
    exe_account_id: int | Unset = UNSET
    exe_account_name: None | str | Unset = UNSET
    exe_account_pos: int | Unset = UNSET
    exe_flags: int | Unset = UNSET
    exe_max_deviation: int | Unset = UNSET
    exe_max_losing_slippage: int | Unset = UNSET
    exe_max_losing_slippage_lots: int | Unset = UNSET
    exe_max_profit_slippage: int | Unset = UNSET
    exe_max_profit_slippage_lots: int | Unset = UNSET
    exe_reserved: list[int] | None | Unset = UNSET
    exe_volume_percent: int | Unset = UNSET
    name: None | str | Unset = UNSET
    request_group: None | str | Unset = UNSET
    request_reserved: list[int] | None | Unset = UNSET
    request_symbol: None | str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        enable = self.enable

        exe_account_id = self.exe_account_id

        exe_account_name: None | str | Unset
        if isinstance(self.exe_account_name, Unset):
            exe_account_name = UNSET
        else:
            exe_account_name = self.exe_account_name

        exe_account_pos = self.exe_account_pos

        exe_flags = self.exe_flags

        exe_max_deviation = self.exe_max_deviation

        exe_max_losing_slippage = self.exe_max_losing_slippage

        exe_max_losing_slippage_lots = self.exe_max_losing_slippage_lots

        exe_max_profit_slippage = self.exe_max_profit_slippage

        exe_max_profit_slippage_lots = self.exe_max_profit_slippage_lots

        exe_reserved: list[int] | None | Unset
        if isinstance(self.exe_reserved, Unset):
            exe_reserved = UNSET
        elif isinstance(self.exe_reserved, list):
            exe_reserved = self.exe_reserved


        else:
            exe_reserved = self.exe_reserved

        exe_volume_percent = self.exe_volume_percent

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        request_group: None | str | Unset
        if isinstance(self.request_group, Unset):
            request_group = UNSET
        else:
            request_group = self.request_group

        request_reserved: list[int] | None | Unset
        if isinstance(self.request_reserved, Unset):
            request_reserved = UNSET
        elif isinstance(self.request_reserved, list):
            request_reserved = self.request_reserved


        else:
            request_reserved = self.request_reserved

        request_symbol: None | str | Unset
        if isinstance(self.request_symbol, Unset):
            request_symbol = UNSET
        else:
            request_symbol = self.request_symbol


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if enable is not UNSET:
            field_dict["enable"] = enable
        if exe_account_id is not UNSET:
            field_dict["exeAccountId"] = exe_account_id
        if exe_account_name is not UNSET:
            field_dict["exeAccountName"] = exe_account_name
        if exe_account_pos is not UNSET:
            field_dict["exeAccountPos"] = exe_account_pos
        if exe_flags is not UNSET:
            field_dict["exeFlags"] = exe_flags
        if exe_max_deviation is not UNSET:
            field_dict["exeMaxDeviation"] = exe_max_deviation
        if exe_max_losing_slippage is not UNSET:
            field_dict["exeMaxLosingSlippage"] = exe_max_losing_slippage
        if exe_max_losing_slippage_lots is not UNSET:
            field_dict["exeMaxLosingSlippageLots"] = exe_max_losing_slippage_lots
        if exe_max_profit_slippage is not UNSET:
            field_dict["exeMaxProfitSlippage"] = exe_max_profit_slippage
        if exe_max_profit_slippage_lots is not UNSET:
            field_dict["exeMaxProfitSlippageLots"] = exe_max_profit_slippage_lots
        if exe_reserved is not UNSET:
            field_dict["exeReserved"] = exe_reserved
        if exe_volume_percent is not UNSET:
            field_dict["exeVolumePercent"] = exe_volume_percent
        if name is not UNSET:
            field_dict["name"] = name
        if request_group is not UNSET:
            field_dict["requestGroup"] = request_group
        if request_reserved is not UNSET:
            field_dict["requestReserved"] = request_reserved
        if request_symbol is not UNSET:
            field_dict["requestSymbol"] = request_symbol

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enable = d.pop("enable", UNSET)

        exe_account_id = d.pop("exeAccountId", UNSET)

        def _parse_exe_account_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        exe_account_name = _parse_exe_account_name(d.pop("exeAccountName", UNSET))


        exe_account_pos = d.pop("exeAccountPos", UNSET)

        exe_flags = d.pop("exeFlags", UNSET)

        exe_max_deviation = d.pop("exeMaxDeviation", UNSET)

        exe_max_losing_slippage = d.pop("exeMaxLosingSlippage", UNSET)

        exe_max_losing_slippage_lots = d.pop("exeMaxLosingSlippageLots", UNSET)

        exe_max_profit_slippage = d.pop("exeMaxProfitSlippage", UNSET)

        exe_max_profit_slippage_lots = d.pop("exeMaxProfitSlippageLots", UNSET)

        def _parse_exe_reserved(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                exe_reserved_type_0 = cast(list[int], data)

                return exe_reserved_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        exe_reserved = _parse_exe_reserved(d.pop("exeReserved", UNSET))


        exe_volume_percent = d.pop("exeVolumePercent", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_request_group(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        request_group = _parse_request_group(d.pop("requestGroup", UNSET))


        def _parse_request_reserved(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                request_reserved_type_0 = cast(list[int], data)

                return request_reserved_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        request_reserved = _parse_request_reserved(d.pop("requestReserved", UNSET))


        def _parse_request_symbol(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        request_symbol = _parse_request_symbol(d.pop("requestSymbol", UNSET))


        mt4_gateway_rule = cls(
            enable=enable,
            exe_account_id=exe_account_id,
            exe_account_name=exe_account_name,
            exe_account_pos=exe_account_pos,
            exe_flags=exe_flags,
            exe_max_deviation=exe_max_deviation,
            exe_max_losing_slippage=exe_max_losing_slippage,
            exe_max_losing_slippage_lots=exe_max_losing_slippage_lots,
            exe_max_profit_slippage=exe_max_profit_slippage,
            exe_max_profit_slippage_lots=exe_max_profit_slippage_lots,
            exe_reserved=exe_reserved,
            exe_volume_percent=exe_volume_percent,
            name=name,
            request_group=request_group,
            request_reserved=request_reserved,
            request_symbol=request_symbol,
        )

        return mt4_gateway_rule

