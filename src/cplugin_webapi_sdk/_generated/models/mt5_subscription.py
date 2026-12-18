from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.mt5_subscription_status import MT5SubscriptionStatus
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="MT5Subscription")



@_attrs_define
class MT5Subscription:
    """ A subscription of a trading account, as stored by the trade server.

        Attributes:
            flags (None | str | Unset): Additional subscription property flags.
            id (int | None | Unset): Identifier of the subscription record. Required when an existing record is updated. A
                whole number up to 18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit
                floating point, is exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps
                64-bit integers.
            login (int | None | Unset): Login of the account the subscription belongs to. A whole number up to
                18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is
                exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            status (MT5SubscriptionStatus | None | Unset): Subscription state.<br/>One of: Active, Suspended, Canceled.
                Case-insensitive; the numeric value is accepted too. Any other value is refused with error code Validation.
            subscription (int | None | Unset): Identifier of the subscription configuration the account is subscribed to. A
                whole number up to 18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit
                floating point, is exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps
                64-bit integers.
            time_expire (int | None | Unset): End of the subscription, in seconds since 1970-01-01.
            time_renewal (int | None | Unset): Time of the last subscription renewal, in seconds since 1970-01-01.
            time_subscribe (int | None | Unset): Start of the subscription, in seconds since 1970-01-01.
     """

    flags: None | str | Unset = UNSET
    id: int | None | Unset = UNSET
    login: int | None | Unset = UNSET
    status: MT5SubscriptionStatus | None | Unset = UNSET
    subscription: int | None | Unset = UNSET
    time_expire: int | None | Unset = UNSET
    time_renewal: int | None | Unset = UNSET
    time_subscribe: int | None | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        flags: None | str | Unset
        if isinstance(self.flags, Unset):
            flags = UNSET
        else:
            flags = self.flags

        id: int | None | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        login: int | None | Unset
        if isinstance(self.login, Unset):
            login = UNSET
        else:
            login = self.login

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        elif isinstance(self.status, MT5SubscriptionStatus):
            status = self.status.value
        else:
            status = self.status

        subscription: int | None | Unset
        if isinstance(self.subscription, Unset):
            subscription = UNSET
        else:
            subscription = self.subscription

        time_expire: int | None | Unset
        if isinstance(self.time_expire, Unset):
            time_expire = UNSET
        else:
            time_expire = self.time_expire

        time_renewal: int | None | Unset
        if isinstance(self.time_renewal, Unset):
            time_renewal = UNSET
        else:
            time_renewal = self.time_renewal

        time_subscribe: int | None | Unset
        if isinstance(self.time_subscribe, Unset):
            time_subscribe = UNSET
        else:
            time_subscribe = self.time_subscribe


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if flags is not UNSET:
            field_dict["flags"] = flags
        if id is not UNSET:
            field_dict["id"] = id
        if login is not UNSET:
            field_dict["login"] = login
        if status is not UNSET:
            field_dict["status"] = status
        if subscription is not UNSET:
            field_dict["subscription"] = subscription
        if time_expire is not UNSET:
            field_dict["timeExpire"] = time_expire
        if time_renewal is not UNSET:
            field_dict["timeRenewal"] = time_renewal
        if time_subscribe is not UNSET:
            field_dict["timeSubscribe"] = time_subscribe

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_flags(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        flags = _parse_flags(d.pop("flags", UNSET))


        def _parse_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        id = _parse_id(d.pop("id", UNSET))


        def _parse_login(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        login = _parse_login(d.pop("login", UNSET))


        def _parse_status(data: object) -> MT5SubscriptionStatus | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_type_1 = MT5SubscriptionStatus(data)



                return status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MT5SubscriptionStatus | None | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_subscription(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        subscription = _parse_subscription(d.pop("subscription", UNSET))


        def _parse_time_expire(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        time_expire = _parse_time_expire(d.pop("timeExpire", UNSET))


        def _parse_time_renewal(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        time_renewal = _parse_time_renewal(d.pop("timeRenewal", UNSET))


        def _parse_time_subscribe(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        time_subscribe = _parse_time_subscribe(d.pop("timeSubscribe", UNSET))


        mt5_subscription = cls(
            flags=flags,
            id=id,
            login=login,
            status=status,
            subscription=subscription,
            time_expire=time_expire,
            time_renewal=time_renewal,
            time_subscribe=time_subscribe,
        )

        return mt5_subscription

