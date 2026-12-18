from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.activation_modes import ActivationModes
from ..models.position_actions import PositionActions
from ..models.position_reasons import PositionReasons
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.mt5_api_data_entry import MT5ApiDataEntry





T = TypeVar("T", bound="MT5Position")



@_attrs_define
class MT5Position:
    """ Position, v2 read record: the whole v1 position record plus the per-application ApiData store.

        Attributes:
            action (None | PositionActions | Unset): PositionAction
            action_gateway (int | None | Unset): action performed on the gateway side
            activation_flags (None | str | Unset):
            activation_mode (ActivationModes | None | Unset): order activation state, time and price
            activation_price (float | None | Unset):
            activation_time (datetime.datetime | None | Unset):
            api_data (list[MT5ApiDataEntry] | None | Unset): Parameters the applications stored on the position, in table
                order; `null` when the
                store is empty. The platform provides at most eight slots for a position.
            comment (None | str | Unset):
            contract_size (float | None | Unset): symbol contract size
            dealer (int | None | Unset): The login of a dealer, who has processed the order that opened the position. 0
                means that the order was processed automatically by the server A whole number up to 18446744073709551615. A
                JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is exact only up to
                9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            digits (int | None | Unset): price digits
            digits_currency (int | None | Unset): currency digits
            expert_id (int | None | Unset): expert id (filled by expert advisor) A whole number up to 18446744073709551615.
                A JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is exact only up to
                9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            expert_position_id (int | None | Unset): expert position id A whole number up to 18446744073709551615. A
                JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is exact only up to
                9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            external_id (None | str | Unset): The ticket of a position in an external trading system
            login (int | None | Unset): Gets the login of the client, to whom the trade position belongs A whole number up
                to 18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit floating point,
                is exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            modification_flags (None | str | Unset): modification flags
            obsolete_value (float | None | Unset): obsolete value kept by the platform for compatibility
            position (int | None | Unset): position ticket A whole number up to 18446744073709551615. A JavaScript client,
                or any reader that parses JSON numbers as 64-bit floating point, is exact only up to 9007199254740991 (2^53 -
                1): read larger values with a parser that keeps 64-bit integers.
            price_current (float | None | Unset): position current price
            price_gateway (float | None | Unset): position price on gateway
            price_open (float | None | Unset): position weighted average open price
            price_sl (float | None | Unset): position SL price
            price_tp (float | None | Unset): position TP price
            profit (float | None | Unset): position floating profit
            rate_margin (float | None | Unset): margin conversion rate (from symbol margin currency to deposit currency)
            rate_profit (float | None | Unset): profit conversion rate (from symbol profit currency to deposit currency)
            reason (None | PositionReasons | Unset): position reason - PositionReason
            storage (float | None | Unset): position accumulated swaps
            symbol (None | str | Unset): position symbol
            time_create (datetime.datetime | None | Unset): position create time
            time_create_msc (datetime.datetime | None | Unset): position create time in msc since 1970.01.01
                <br /><strong>If the value of this field is specified, the TimeCreate value will be filled in
                automatically.</strong>
            time_update (datetime.datetime | None | Unset): position last update time
            time_update_msc (datetime.datetime | None | Unset): position last update time in msc since 1970.01.01
                <br /><strong>If the value of this field is specified, the TimeUpdate value will be filled in
                automatically.</strong>
            volume (int | None | Unset): position volume in units of 1/10,000 lot A whole number up to 18446744073709551615.
                A JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is exact only up to
                9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            volume_ext (int | None | Unset): position volume in units of 1/100,000,000 lot A whole number up to
                18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is
                exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            volume_gateway_ext (int | None | Unset): volume on gateway with extended accuracy (1/100000000 lot) A whole
                number up to 18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit
                floating point, is exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps
                64-bit integers.
     """

    action: None | PositionActions | Unset = UNSET
    action_gateway: int | None | Unset = UNSET
    activation_flags: None | str | Unset = UNSET
    activation_mode: ActivationModes | None | Unset = UNSET
    activation_price: float | None | Unset = UNSET
    activation_time: datetime.datetime | None | Unset = UNSET
    api_data: list[MT5ApiDataEntry] | None | Unset = UNSET
    comment: None | str | Unset = UNSET
    contract_size: float | None | Unset = UNSET
    dealer: int | None | Unset = UNSET
    digits: int | None | Unset = UNSET
    digits_currency: int | None | Unset = UNSET
    expert_id: int | None | Unset = UNSET
    expert_position_id: int | None | Unset = UNSET
    external_id: None | str | Unset = UNSET
    login: int | None | Unset = UNSET
    modification_flags: None | str | Unset = UNSET
    obsolete_value: float | None | Unset = UNSET
    position: int | None | Unset = UNSET
    price_current: float | None | Unset = UNSET
    price_gateway: float | None | Unset = UNSET
    price_open: float | None | Unset = UNSET
    price_sl: float | None | Unset = UNSET
    price_tp: float | None | Unset = UNSET
    profit: float | None | Unset = UNSET
    rate_margin: float | None | Unset = UNSET
    rate_profit: float | None | Unset = UNSET
    reason: None | PositionReasons | Unset = UNSET
    storage: float | None | Unset = UNSET
    symbol: None | str | Unset = UNSET
    time_create: datetime.datetime | None | Unset = UNSET
    time_create_msc: datetime.datetime | None | Unset = UNSET
    time_update: datetime.datetime | None | Unset = UNSET
    time_update_msc: datetime.datetime | None | Unset = UNSET
    volume: int | None | Unset = UNSET
    volume_ext: int | None | Unset = UNSET
    volume_gateway_ext: int | None | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.mt5_api_data_entry import MT5ApiDataEntry
        action: None | str | Unset
        if isinstance(self.action, Unset):
            action = UNSET
        elif isinstance(self.action, PositionActions):
            action = self.action.value
        else:
            action = self.action

        action_gateway: int | None | Unset
        if isinstance(self.action_gateway, Unset):
            action_gateway = UNSET
        else:
            action_gateway = self.action_gateway

        activation_flags: None | str | Unset
        if isinstance(self.activation_flags, Unset):
            activation_flags = UNSET
        else:
            activation_flags = self.activation_flags

        activation_mode: None | str | Unset
        if isinstance(self.activation_mode, Unset):
            activation_mode = UNSET
        elif isinstance(self.activation_mode, ActivationModes):
            activation_mode = self.activation_mode.value
        else:
            activation_mode = self.activation_mode

        activation_price: float | None | Unset
        if isinstance(self.activation_price, Unset):
            activation_price = UNSET
        else:
            activation_price = self.activation_price

        activation_time: None | str | Unset
        if isinstance(self.activation_time, Unset):
            activation_time = UNSET
        elif isinstance(self.activation_time, datetime.datetime):
            activation_time = self.activation_time.isoformat()
        else:
            activation_time = self.activation_time

        api_data: list[dict[str, Any]] | None | Unset
        if isinstance(self.api_data, Unset):
            api_data = UNSET
        elif isinstance(self.api_data, list):
            api_data = []
            for api_data_type_0_item_data in self.api_data:
                api_data_type_0_item = api_data_type_0_item_data.to_dict()
                api_data.append(api_data_type_0_item)


        else:
            api_data = self.api_data

        comment: None | str | Unset
        if isinstance(self.comment, Unset):
            comment = UNSET
        else:
            comment = self.comment

        contract_size: float | None | Unset
        if isinstance(self.contract_size, Unset):
            contract_size = UNSET
        else:
            contract_size = self.contract_size

        dealer: int | None | Unset
        if isinstance(self.dealer, Unset):
            dealer = UNSET
        else:
            dealer = self.dealer

        digits: int | None | Unset
        if isinstance(self.digits, Unset):
            digits = UNSET
        else:
            digits = self.digits

        digits_currency: int | None | Unset
        if isinstance(self.digits_currency, Unset):
            digits_currency = UNSET
        else:
            digits_currency = self.digits_currency

        expert_id: int | None | Unset
        if isinstance(self.expert_id, Unset):
            expert_id = UNSET
        else:
            expert_id = self.expert_id

        expert_position_id: int | None | Unset
        if isinstance(self.expert_position_id, Unset):
            expert_position_id = UNSET
        else:
            expert_position_id = self.expert_position_id

        external_id: None | str | Unset
        if isinstance(self.external_id, Unset):
            external_id = UNSET
        else:
            external_id = self.external_id

        login: int | None | Unset
        if isinstance(self.login, Unset):
            login = UNSET
        else:
            login = self.login

        modification_flags: None | str | Unset
        if isinstance(self.modification_flags, Unset):
            modification_flags = UNSET
        else:
            modification_flags = self.modification_flags

        obsolete_value: float | None | Unset
        if isinstance(self.obsolete_value, Unset):
            obsolete_value = UNSET
        else:
            obsolete_value = self.obsolete_value

        position: int | None | Unset
        if isinstance(self.position, Unset):
            position = UNSET
        else:
            position = self.position

        price_current: float | None | Unset
        if isinstance(self.price_current, Unset):
            price_current = UNSET
        else:
            price_current = self.price_current

        price_gateway: float | None | Unset
        if isinstance(self.price_gateway, Unset):
            price_gateway = UNSET
        else:
            price_gateway = self.price_gateway

        price_open: float | None | Unset
        if isinstance(self.price_open, Unset):
            price_open = UNSET
        else:
            price_open = self.price_open

        price_sl: float | None | Unset
        if isinstance(self.price_sl, Unset):
            price_sl = UNSET
        else:
            price_sl = self.price_sl

        price_tp: float | None | Unset
        if isinstance(self.price_tp, Unset):
            price_tp = UNSET
        else:
            price_tp = self.price_tp

        profit: float | None | Unset
        if isinstance(self.profit, Unset):
            profit = UNSET
        else:
            profit = self.profit

        rate_margin: float | None | Unset
        if isinstance(self.rate_margin, Unset):
            rate_margin = UNSET
        else:
            rate_margin = self.rate_margin

        rate_profit: float | None | Unset
        if isinstance(self.rate_profit, Unset):
            rate_profit = UNSET
        else:
            rate_profit = self.rate_profit

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        elif isinstance(self.reason, PositionReasons):
            reason = self.reason.value
        else:
            reason = self.reason

        storage: float | None | Unset
        if isinstance(self.storage, Unset):
            storage = UNSET
        else:
            storage = self.storage

        symbol: None | str | Unset
        if isinstance(self.symbol, Unset):
            symbol = UNSET
        else:
            symbol = self.symbol

        time_create: None | str | Unset
        if isinstance(self.time_create, Unset):
            time_create = UNSET
        elif isinstance(self.time_create, datetime.datetime):
            time_create = self.time_create.isoformat()
        else:
            time_create = self.time_create

        time_create_msc: None | str | Unset
        if isinstance(self.time_create_msc, Unset):
            time_create_msc = UNSET
        elif isinstance(self.time_create_msc, datetime.datetime):
            time_create_msc = self.time_create_msc.isoformat()
        else:
            time_create_msc = self.time_create_msc

        time_update: None | str | Unset
        if isinstance(self.time_update, Unset):
            time_update = UNSET
        elif isinstance(self.time_update, datetime.datetime):
            time_update = self.time_update.isoformat()
        else:
            time_update = self.time_update

        time_update_msc: None | str | Unset
        if isinstance(self.time_update_msc, Unset):
            time_update_msc = UNSET
        elif isinstance(self.time_update_msc, datetime.datetime):
            time_update_msc = self.time_update_msc.isoformat()
        else:
            time_update_msc = self.time_update_msc

        volume: int | None | Unset
        if isinstance(self.volume, Unset):
            volume = UNSET
        else:
            volume = self.volume

        volume_ext: int | None | Unset
        if isinstance(self.volume_ext, Unset):
            volume_ext = UNSET
        else:
            volume_ext = self.volume_ext

        volume_gateway_ext: int | None | Unset
        if isinstance(self.volume_gateway_ext, Unset):
            volume_gateway_ext = UNSET
        else:
            volume_gateway_ext = self.volume_gateway_ext


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if action is not UNSET:
            field_dict["action"] = action
        if action_gateway is not UNSET:
            field_dict["actionGateway"] = action_gateway
        if activation_flags is not UNSET:
            field_dict["activationFlags"] = activation_flags
        if activation_mode is not UNSET:
            field_dict["activationMode"] = activation_mode
        if activation_price is not UNSET:
            field_dict["activationPrice"] = activation_price
        if activation_time is not UNSET:
            field_dict["activationTime"] = activation_time
        if api_data is not UNSET:
            field_dict["apiData"] = api_data
        if comment is not UNSET:
            field_dict["comment"] = comment
        if contract_size is not UNSET:
            field_dict["contractSize"] = contract_size
        if dealer is not UNSET:
            field_dict["dealer"] = dealer
        if digits is not UNSET:
            field_dict["digits"] = digits
        if digits_currency is not UNSET:
            field_dict["digitsCurrency"] = digits_currency
        if expert_id is not UNSET:
            field_dict["expertId"] = expert_id
        if expert_position_id is not UNSET:
            field_dict["expertPositionId"] = expert_position_id
        if external_id is not UNSET:
            field_dict["externalId"] = external_id
        if login is not UNSET:
            field_dict["login"] = login
        if modification_flags is not UNSET:
            field_dict["modificationFlags"] = modification_flags
        if obsolete_value is not UNSET:
            field_dict["obsoleteValue"] = obsolete_value
        if position is not UNSET:
            field_dict["position"] = position
        if price_current is not UNSET:
            field_dict["priceCurrent"] = price_current
        if price_gateway is not UNSET:
            field_dict["priceGateway"] = price_gateway
        if price_open is not UNSET:
            field_dict["priceOpen"] = price_open
        if price_sl is not UNSET:
            field_dict["priceSL"] = price_sl
        if price_tp is not UNSET:
            field_dict["priceTP"] = price_tp
        if profit is not UNSET:
            field_dict["profit"] = profit
        if rate_margin is not UNSET:
            field_dict["rateMargin"] = rate_margin
        if rate_profit is not UNSET:
            field_dict["rateProfit"] = rate_profit
        if reason is not UNSET:
            field_dict["reason"] = reason
        if storage is not UNSET:
            field_dict["storage"] = storage
        if symbol is not UNSET:
            field_dict["symbol"] = symbol
        if time_create is not UNSET:
            field_dict["timeCreate"] = time_create
        if time_create_msc is not UNSET:
            field_dict["timeCreateMsc"] = time_create_msc
        if time_update is not UNSET:
            field_dict["timeUpdate"] = time_update
        if time_update_msc is not UNSET:
            field_dict["timeUpdateMsc"] = time_update_msc
        if volume is not UNSET:
            field_dict["volume"] = volume
        if volume_ext is not UNSET:
            field_dict["volumeExt"] = volume_ext
        if volume_gateway_ext is not UNSET:
            field_dict["volumeGatewayExt"] = volume_gateway_ext

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.mt5_api_data_entry import MT5ApiDataEntry
        d = dict(src_dict)
        def _parse_action(data: object) -> None | PositionActions | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                action_type_1 = PositionActions(data)



                return action_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PositionActions | Unset, data)

        action = _parse_action(d.pop("action", UNSET))


        def _parse_action_gateway(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        action_gateway = _parse_action_gateway(d.pop("actionGateway", UNSET))


        def _parse_activation_flags(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        activation_flags = _parse_activation_flags(d.pop("activationFlags", UNSET))


        def _parse_activation_mode(data: object) -> ActivationModes | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                activation_mode_type_1 = ActivationModes(data)



                return activation_mode_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ActivationModes | None | Unset, data)

        activation_mode = _parse_activation_mode(d.pop("activationMode", UNSET))


        def _parse_activation_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        activation_price = _parse_activation_price(d.pop("activationPrice", UNSET))


        def _parse_activation_time(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                activation_time_type_0 = datetime.datetime.fromisoformat(data)



                return activation_time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        activation_time = _parse_activation_time(d.pop("activationTime", UNSET))


        def _parse_api_data(data: object) -> list[MT5ApiDataEntry] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                api_data_type_0 = []
                _api_data_type_0 = data
                for api_data_type_0_item_data in (_api_data_type_0):
                    api_data_type_0_item = MT5ApiDataEntry.from_dict(api_data_type_0_item_data)



                    api_data_type_0.append(api_data_type_0_item)

                return api_data_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MT5ApiDataEntry] | None | Unset, data)

        api_data = _parse_api_data(d.pop("apiData", UNSET))


        def _parse_comment(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        comment = _parse_comment(d.pop("comment", UNSET))


        def _parse_contract_size(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        contract_size = _parse_contract_size(d.pop("contractSize", UNSET))


        def _parse_dealer(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        dealer = _parse_dealer(d.pop("dealer", UNSET))


        def _parse_digits(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        digits = _parse_digits(d.pop("digits", UNSET))


        def _parse_digits_currency(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        digits_currency = _parse_digits_currency(d.pop("digitsCurrency", UNSET))


        def _parse_expert_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        expert_id = _parse_expert_id(d.pop("expertId", UNSET))


        def _parse_expert_position_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        expert_position_id = _parse_expert_position_id(d.pop("expertPositionId", UNSET))


        def _parse_external_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_id = _parse_external_id(d.pop("externalId", UNSET))


        def _parse_login(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        login = _parse_login(d.pop("login", UNSET))


        def _parse_modification_flags(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        modification_flags = _parse_modification_flags(d.pop("modificationFlags", UNSET))


        def _parse_obsolete_value(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        obsolete_value = _parse_obsolete_value(d.pop("obsoleteValue", UNSET))


        def _parse_position(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        position = _parse_position(d.pop("position", UNSET))


        def _parse_price_current(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_current = _parse_price_current(d.pop("priceCurrent", UNSET))


        def _parse_price_gateway(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_gateway = _parse_price_gateway(d.pop("priceGateway", UNSET))


        def _parse_price_open(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_open = _parse_price_open(d.pop("priceOpen", UNSET))


        def _parse_price_sl(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_sl = _parse_price_sl(d.pop("priceSL", UNSET))


        def _parse_price_tp(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_tp = _parse_price_tp(d.pop("priceTP", UNSET))


        def _parse_profit(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        profit = _parse_profit(d.pop("profit", UNSET))


        def _parse_rate_margin(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        rate_margin = _parse_rate_margin(d.pop("rateMargin", UNSET))


        def _parse_rate_profit(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        rate_profit = _parse_rate_profit(d.pop("rateProfit", UNSET))


        def _parse_reason(data: object) -> None | PositionReasons | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reason_type_1 = PositionReasons(data)



                return reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PositionReasons | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


        def _parse_storage(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        storage = _parse_storage(d.pop("storage", UNSET))


        def _parse_symbol(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        symbol = _parse_symbol(d.pop("symbol", UNSET))


        def _parse_time_create(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                time_create_type_0 = datetime.datetime.fromisoformat(data)



                return time_create_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        time_create = _parse_time_create(d.pop("timeCreate", UNSET))


        def _parse_time_create_msc(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                time_create_msc_type_0 = datetime.datetime.fromisoformat(data)



                return time_create_msc_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        time_create_msc = _parse_time_create_msc(d.pop("timeCreateMsc", UNSET))


        def _parse_time_update(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                time_update_type_0 = datetime.datetime.fromisoformat(data)



                return time_update_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        time_update = _parse_time_update(d.pop("timeUpdate", UNSET))


        def _parse_time_update_msc(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                time_update_msc_type_0 = datetime.datetime.fromisoformat(data)



                return time_update_msc_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        time_update_msc = _parse_time_update_msc(d.pop("timeUpdateMsc", UNSET))


        def _parse_volume(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        volume = _parse_volume(d.pop("volume", UNSET))


        def _parse_volume_ext(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        volume_ext = _parse_volume_ext(d.pop("volumeExt", UNSET))


        def _parse_volume_gateway_ext(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        volume_gateway_ext = _parse_volume_gateway_ext(d.pop("volumeGatewayExt", UNSET))


        mt5_position = cls(
            action=action,
            action_gateway=action_gateway,
            activation_flags=activation_flags,
            activation_mode=activation_mode,
            activation_price=activation_price,
            activation_time=activation_time,
            api_data=api_data,
            comment=comment,
            contract_size=contract_size,
            dealer=dealer,
            digits=digits,
            digits_currency=digits_currency,
            expert_id=expert_id,
            expert_position_id=expert_position_id,
            external_id=external_id,
            login=login,
            modification_flags=modification_flags,
            obsolete_value=obsolete_value,
            position=position,
            price_current=price_current,
            price_gateway=price_gateway,
            price_open=price_open,
            price_sl=price_sl,
            price_tp=price_tp,
            profit=profit,
            rate_margin=rate_margin,
            rate_profit=rate_profit,
            reason=reason,
            storage=storage,
            symbol=symbol,
            time_create=time_create,
            time_create_msc=time_create_msc,
            time_update=time_update,
            time_update_msc=time_update_msc,
            volume=volume,
            volume_ext=volume_ext,
            volume_gateway_ext=volume_gateway_ext,
        )

        return mt5_position

