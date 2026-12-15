from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.activation_type import ActivationType
from ..models.trade_command import TradeCommand
from ..models.trade_record_reason import TradeRecordReason
from ..models.trade_record_state import TradeRecordState
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="MT4Trade")



@_attrs_define
class MT4Trade:
    """ v2 record mirroring the platform's TradeRecord. The set of fields is curated
    for typical client use-cases — order monitoring, P&L reporting, trade
    history reconciliation. Internal padding/reserved/gateway-internal/raw
    underscore-prefixed fields are intentionally excluded, as are the raw
    conversion-rate and API data blocks (ConvRates, ConvReserv, APIData).
    Enum members (TradeCommand, TradeRecordState, TradeRecordReason,
    ActivationType) are returned as their names — e.g. "Buy" rather than 0.

        Attributes:
            activation_type (ActivationType | Unset):
            close_price (float | Unset): Price at which the order was closed
            close_time (datetime.datetime | Unset): Order close timestamp (default for still-open orders)
            comment (None | str | Unset): Free-form order comment
            commission (float | Unset): Broker commission
            commission_agent (float | Unset): Agent (IB) commission
            digits (int | Unset): Symbol precision (number of digits after the decimal point)
            expiration (datetime.datetime | Unset): Expiration timestamp for pending orders
            login (int | Unset): Owner account login
            magic (int | Unset): Expert advisor magic number — client-supplied tag
            margin_rate (float | Unset): Margin conversion rate (margin currency → deposit currency)
            open_price (float | Unset): Price at which the order was opened
            open_time (datetime.datetime | Unset): Order open timestamp
            order (int | Unset): Order ticket number
            profit (float | Unset): Realised / floating profit
            sl (float | Unset): Stop-loss price (0 if unset)
            storage (float | Unset): Accumulated swap / rollover charges
            symbol (None | str | Unset): Symbol traded (e.g. EURUSD)
            taxes (float | Unset): Taxes withheld
            time_stamp (datetime.datetime | Unset): Last modification timestamp of the trade record
            tp (float | Unset): Take-profit price (0 if unset)
            trade_command (TradeCommand | Unset):
            trade_record_reason (TradeRecordReason | Unset):
            trade_record_state (TradeRecordState | Unset):
            volume (int | Unset): Volume stored ×100 (e.g. 15 means 0.15 lots — see VolumeLots)
            volume_lots (float | Unset): Volume expressed in lots, for human consumption (Volume / 100)
     """

    activation_type: ActivationType | Unset = UNSET
    close_price: float | Unset = UNSET
    close_time: datetime.datetime | Unset = UNSET
    comment: None | str | Unset = UNSET
    commission: float | Unset = UNSET
    commission_agent: float | Unset = UNSET
    digits: int | Unset = UNSET
    expiration: datetime.datetime | Unset = UNSET
    login: int | Unset = UNSET
    magic: int | Unset = UNSET
    margin_rate: float | Unset = UNSET
    open_price: float | Unset = UNSET
    open_time: datetime.datetime | Unset = UNSET
    order: int | Unset = UNSET
    profit: float | Unset = UNSET
    sl: float | Unset = UNSET
    storage: float | Unset = UNSET
    symbol: None | str | Unset = UNSET
    taxes: float | Unset = UNSET
    time_stamp: datetime.datetime | Unset = UNSET
    tp: float | Unset = UNSET
    trade_command: TradeCommand | Unset = UNSET
    trade_record_reason: TradeRecordReason | Unset = UNSET
    trade_record_state: TradeRecordState | Unset = UNSET
    volume: int | Unset = UNSET
    volume_lots: float | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        activation_type: str | Unset = UNSET
        if not isinstance(self.activation_type, Unset):
            activation_type = self.activation_type.value


        close_price = self.close_price

        close_time: str | Unset = UNSET
        if not isinstance(self.close_time, Unset):
            close_time = self.close_time.isoformat()

        comment: None | str | Unset
        if isinstance(self.comment, Unset):
            comment = UNSET
        else:
            comment = self.comment

        commission = self.commission

        commission_agent = self.commission_agent

        digits = self.digits

        expiration: str | Unset = UNSET
        if not isinstance(self.expiration, Unset):
            expiration = self.expiration.isoformat()

        login = self.login

        magic = self.magic

        margin_rate = self.margin_rate

        open_price = self.open_price

        open_time: str | Unset = UNSET
        if not isinstance(self.open_time, Unset):
            open_time = self.open_time.isoformat()

        order = self.order

        profit = self.profit

        sl = self.sl

        storage = self.storage

        symbol: None | str | Unset
        if isinstance(self.symbol, Unset):
            symbol = UNSET
        else:
            symbol = self.symbol

        taxes = self.taxes

        time_stamp: str | Unset = UNSET
        if not isinstance(self.time_stamp, Unset):
            time_stamp = self.time_stamp.isoformat()

        tp = self.tp

        trade_command: str | Unset = UNSET
        if not isinstance(self.trade_command, Unset):
            trade_command = self.trade_command.value


        trade_record_reason: str | Unset = UNSET
        if not isinstance(self.trade_record_reason, Unset):
            trade_record_reason = self.trade_record_reason.value


        trade_record_state: str | Unset = UNSET
        if not isinstance(self.trade_record_state, Unset):
            trade_record_state = self.trade_record_state.value


        volume = self.volume

        volume_lots = self.volume_lots


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if activation_type is not UNSET:
            field_dict["activationType"] = activation_type
        if close_price is not UNSET:
            field_dict["closePrice"] = close_price
        if close_time is not UNSET:
            field_dict["closeTime"] = close_time
        if comment is not UNSET:
            field_dict["comment"] = comment
        if commission is not UNSET:
            field_dict["commission"] = commission
        if commission_agent is not UNSET:
            field_dict["commissionAgent"] = commission_agent
        if digits is not UNSET:
            field_dict["digits"] = digits
        if expiration is not UNSET:
            field_dict["expiration"] = expiration
        if login is not UNSET:
            field_dict["login"] = login
        if magic is not UNSET:
            field_dict["magic"] = magic
        if margin_rate is not UNSET:
            field_dict["marginRate"] = margin_rate
        if open_price is not UNSET:
            field_dict["openPrice"] = open_price
        if open_time is not UNSET:
            field_dict["openTime"] = open_time
        if order is not UNSET:
            field_dict["order"] = order
        if profit is not UNSET:
            field_dict["profit"] = profit
        if sl is not UNSET:
            field_dict["sl"] = sl
        if storage is not UNSET:
            field_dict["storage"] = storage
        if symbol is not UNSET:
            field_dict["symbol"] = symbol
        if taxes is not UNSET:
            field_dict["taxes"] = taxes
        if time_stamp is not UNSET:
            field_dict["timeStamp"] = time_stamp
        if tp is not UNSET:
            field_dict["tp"] = tp
        if trade_command is not UNSET:
            field_dict["tradeCommand"] = trade_command
        if trade_record_reason is not UNSET:
            field_dict["tradeRecordReason"] = trade_record_reason
        if trade_record_state is not UNSET:
            field_dict["tradeRecordState"] = trade_record_state
        if volume is not UNSET:
            field_dict["volume"] = volume
        if volume_lots is not UNSET:
            field_dict["volumeLots"] = volume_lots

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _activation_type = d.pop("activationType", UNSET)
        activation_type: ActivationType | Unset
        if isinstance(_activation_type,  Unset):
            activation_type = UNSET
        else:
            activation_type = ActivationType(_activation_type)




        close_price = d.pop("closePrice", UNSET)

        _close_time = d.pop("closeTime", UNSET)
        close_time: datetime.datetime | Unset
        if isinstance(_close_time,  Unset):
            close_time = UNSET
        else:
            close_time = datetime.datetime.fromisoformat(_close_time)




        def _parse_comment(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        comment = _parse_comment(d.pop("comment", UNSET))


        commission = d.pop("commission", UNSET)

        commission_agent = d.pop("commissionAgent", UNSET)

        digits = d.pop("digits", UNSET)

        _expiration = d.pop("expiration", UNSET)
        expiration: datetime.datetime | Unset
        if isinstance(_expiration,  Unset):
            expiration = UNSET
        else:
            expiration = datetime.datetime.fromisoformat(_expiration)




        login = d.pop("login", UNSET)

        magic = d.pop("magic", UNSET)

        margin_rate = d.pop("marginRate", UNSET)

        open_price = d.pop("openPrice", UNSET)

        _open_time = d.pop("openTime", UNSET)
        open_time: datetime.datetime | Unset
        if isinstance(_open_time,  Unset):
            open_time = UNSET
        else:
            open_time = datetime.datetime.fromisoformat(_open_time)




        order = d.pop("order", UNSET)

        profit = d.pop("profit", UNSET)

        sl = d.pop("sl", UNSET)

        storage = d.pop("storage", UNSET)

        def _parse_symbol(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        symbol = _parse_symbol(d.pop("symbol", UNSET))


        taxes = d.pop("taxes", UNSET)

        _time_stamp = d.pop("timeStamp", UNSET)
        time_stamp: datetime.datetime | Unset
        if isinstance(_time_stamp,  Unset):
            time_stamp = UNSET
        else:
            time_stamp = datetime.datetime.fromisoformat(_time_stamp)




        tp = d.pop("tp", UNSET)

        _trade_command = d.pop("tradeCommand", UNSET)
        trade_command: TradeCommand | Unset
        if isinstance(_trade_command,  Unset):
            trade_command = UNSET
        else:
            trade_command = TradeCommand(_trade_command)




        _trade_record_reason = d.pop("tradeRecordReason", UNSET)
        trade_record_reason: TradeRecordReason | Unset
        if isinstance(_trade_record_reason,  Unset):
            trade_record_reason = UNSET
        else:
            trade_record_reason = TradeRecordReason(_trade_record_reason)




        _trade_record_state = d.pop("tradeRecordState", UNSET)
        trade_record_state: TradeRecordState | Unset
        if isinstance(_trade_record_state,  Unset):
            trade_record_state = UNSET
        else:
            trade_record_state = TradeRecordState(_trade_record_state)




        volume = d.pop("volume", UNSET)

        volume_lots = d.pop("volumeLots", UNSET)

        mt4_trade = cls(
            activation_type=activation_type,
            close_price=close_price,
            close_time=close_time,
            comment=comment,
            commission=commission,
            commission_agent=commission_agent,
            digits=digits,
            expiration=expiration,
            login=login,
            magic=magic,
            margin_rate=margin_rate,
            open_price=open_price,
            open_time=open_time,
            order=order,
            profit=profit,
            sl=sl,
            storage=storage,
            symbol=symbol,
            taxes=taxes,
            time_stamp=time_stamp,
            tp=tp,
            trade_command=trade_command,
            trade_record_reason=trade_record_reason,
            trade_record_state=trade_record_state,
            volume=volume,
            volume_lots=volume_lots,
        )

        return mt4_trade

