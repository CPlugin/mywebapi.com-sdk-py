from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.mt5_subscription_control_mode import MT5SubscriptionControlMode
from ..models.mt5_subscription_free_period import MT5SubscriptionFreePeriod
from ..models.mt5_subscription_period import MT5SubscriptionPeriod
from ..models.mt5_subscription_type import MT5SubscriptionType
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.mt5_con_subscription_symbol import MT5ConSubscriptionSymbol





T = TypeVar("T", bound="MT5ConSubscription")



@_attrs_define
class MT5ConSubscription:
    """ A subscription configuration of the trade server.

        Attributes:
            control_mode (MT5SubscriptionControlMode | None | Unset): Actions the client terminals are allowed to perform
                with the subscription.<br/>One of: Full, Unsubscribe, View, Hidden. Case-insensitive; the numeric value is
                accepted too. Any other value is refused with error code Validation.
            countries (list[str] | None | Unset): Countries the subscription is available in.
            depends_id (int | None | Unset): Identifier of the configuration this one depends on; zero means no dependency.
                A whole number up to 18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit
                floating point, is exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps
                64-bit integers.
            description (None | str | Unset): Description of the subscription.
            flags (None | str | Unset): Additional subscription property flags.
            groups (list[str] | None | Unset): Account groups the subscription is available in.
            id (int | None | Unset): Unique configuration identifier assigned by the server. A whole number up to
                18446744073709551615. A JavaScript client, or any reader that parses JSON numbers as 64-bit floating point, is
                exact only up to 9007199254740991 (2^53 - 1): read larger values with a parser that keeps 64-bit integers.
            image (int | None | Unset): Logo shown for the subscription.
            name (None | str | Unset): Configuration name.
            parent_id (int | None | Unset): Identifier of the directory the configuration is placed in; zero means the root
                directory. A whole number up to 18446744073709551615. A JavaScript client, or any reader that parses JSON
                numbers as 64-bit floating point, is exact only up to 9007199254740991 (2^53 - 1): read larger values with a
                parser that keeps 64-bit integers.
            period_custom (int | None | Unset): Custom subscription period in days, used when `periodMode` selects a custom
                period.
            period_free_custom (int | None | Unset): Custom trial period value, used when `periodFreeMode` selects a custom
                trial period.
            period_free_mode (MT5SubscriptionFreePeriod | None | Unset): Trial (free) period.<br/>One of: None, Day, Week,
                Month, Quarter, Year, Custom. Case-insensitive; the numeric value is accepted too. Any other value is refused
                with error code Validation.
            period_mode (MT5SubscriptionPeriod | None | Unset): Subscription period.<br/>One of: Once, Daily, Weekly,
                Monthly, Quarterly, Annual, Custom. Case-insensitive; the numeric value is accepted too. Any other value is
                refused with error code Validation.
            price (float | None | Unset): Subscription price for non-professional traders.
            price_cost (float | None | Unset): Real cost of the subscription, the amount the client is actually charged.
            price_currency (None | str | Unset): Currency of the subscription price.
            price_pro (float | None | Unset): Subscription price for professional traders.
            symbols (list[MT5ConSubscriptionSymbol] | None | Unset): Trading instruments the subscription covers.
            type_ (MT5SubscriptionType | None | Unset): Subscription type.<br/>One of: Subscription, Folder. Case-
                insensitive; the numeric value is accepted too. Any other value is refused with error code Validation.
            url_agreement (None | str | Unset): Link to the subscription agreement.
            url_description (None | str | Unset): Link to an additional description of the subscription.
     """

    control_mode: MT5SubscriptionControlMode | None | Unset = UNSET
    countries: list[str] | None | Unset = UNSET
    depends_id: int | None | Unset = UNSET
    description: None | str | Unset = UNSET
    flags: None | str | Unset = UNSET
    groups: list[str] | None | Unset = UNSET
    id: int | None | Unset = UNSET
    image: int | None | Unset = UNSET
    name: None | str | Unset = UNSET
    parent_id: int | None | Unset = UNSET
    period_custom: int | None | Unset = UNSET
    period_free_custom: int | None | Unset = UNSET
    period_free_mode: MT5SubscriptionFreePeriod | None | Unset = UNSET
    period_mode: MT5SubscriptionPeriod | None | Unset = UNSET
    price: float | None | Unset = UNSET
    price_cost: float | None | Unset = UNSET
    price_currency: None | str | Unset = UNSET
    price_pro: float | None | Unset = UNSET
    symbols: list[MT5ConSubscriptionSymbol] | None | Unset = UNSET
    type_: MT5SubscriptionType | None | Unset = UNSET
    url_agreement: None | str | Unset = UNSET
    url_description: None | str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.mt5_con_subscription_symbol import MT5ConSubscriptionSymbol
        control_mode: None | str | Unset
        if isinstance(self.control_mode, Unset):
            control_mode = UNSET
        elif isinstance(self.control_mode, MT5SubscriptionControlMode):
            control_mode = self.control_mode.value
        else:
            control_mode = self.control_mode

        countries: list[str] | None | Unset
        if isinstance(self.countries, Unset):
            countries = UNSET
        elif isinstance(self.countries, list):
            countries = self.countries


        else:
            countries = self.countries

        depends_id: int | None | Unset
        if isinstance(self.depends_id, Unset):
            depends_id = UNSET
        else:
            depends_id = self.depends_id

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        flags: None | str | Unset
        if isinstance(self.flags, Unset):
            flags = UNSET
        else:
            flags = self.flags

        groups: list[str] | None | Unset
        if isinstance(self.groups, Unset):
            groups = UNSET
        elif isinstance(self.groups, list):
            groups = self.groups


        else:
            groups = self.groups

        id: int | None | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        image: int | None | Unset
        if isinstance(self.image, Unset):
            image = UNSET
        else:
            image = self.image

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        parent_id: int | None | Unset
        if isinstance(self.parent_id, Unset):
            parent_id = UNSET
        else:
            parent_id = self.parent_id

        period_custom: int | None | Unset
        if isinstance(self.period_custom, Unset):
            period_custom = UNSET
        else:
            period_custom = self.period_custom

        period_free_custom: int | None | Unset
        if isinstance(self.period_free_custom, Unset):
            period_free_custom = UNSET
        else:
            period_free_custom = self.period_free_custom

        period_free_mode: None | str | Unset
        if isinstance(self.period_free_mode, Unset):
            period_free_mode = UNSET
        elif isinstance(self.period_free_mode, MT5SubscriptionFreePeriod):
            period_free_mode = self.period_free_mode.value
        else:
            period_free_mode = self.period_free_mode

        period_mode: None | str | Unset
        if isinstance(self.period_mode, Unset):
            period_mode = UNSET
        elif isinstance(self.period_mode, MT5SubscriptionPeriod):
            period_mode = self.period_mode.value
        else:
            period_mode = self.period_mode

        price: float | None | Unset
        if isinstance(self.price, Unset):
            price = UNSET
        else:
            price = self.price

        price_cost: float | None | Unset
        if isinstance(self.price_cost, Unset):
            price_cost = UNSET
        else:
            price_cost = self.price_cost

        price_currency: None | str | Unset
        if isinstance(self.price_currency, Unset):
            price_currency = UNSET
        else:
            price_currency = self.price_currency

        price_pro: float | None | Unset
        if isinstance(self.price_pro, Unset):
            price_pro = UNSET
        else:
            price_pro = self.price_pro

        symbols: list[dict[str, Any]] | None | Unset
        if isinstance(self.symbols, Unset):
            symbols = UNSET
        elif isinstance(self.symbols, list):
            symbols = []
            for symbols_type_0_item_data in self.symbols:
                symbols_type_0_item = symbols_type_0_item_data.to_dict()
                symbols.append(symbols_type_0_item)


        else:
            symbols = self.symbols

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        elif isinstance(self.type_, MT5SubscriptionType):
            type_ = self.type_.value
        else:
            type_ = self.type_

        url_agreement: None | str | Unset
        if isinstance(self.url_agreement, Unset):
            url_agreement = UNSET
        else:
            url_agreement = self.url_agreement

        url_description: None | str | Unset
        if isinstance(self.url_description, Unset):
            url_description = UNSET
        else:
            url_description = self.url_description


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if control_mode is not UNSET:
            field_dict["controlMode"] = control_mode
        if countries is not UNSET:
            field_dict["countries"] = countries
        if depends_id is not UNSET:
            field_dict["dependsId"] = depends_id
        if description is not UNSET:
            field_dict["description"] = description
        if flags is not UNSET:
            field_dict["flags"] = flags
        if groups is not UNSET:
            field_dict["groups"] = groups
        if id is not UNSET:
            field_dict["id"] = id
        if image is not UNSET:
            field_dict["image"] = image
        if name is not UNSET:
            field_dict["name"] = name
        if parent_id is not UNSET:
            field_dict["parentId"] = parent_id
        if period_custom is not UNSET:
            field_dict["periodCustom"] = period_custom
        if period_free_custom is not UNSET:
            field_dict["periodFreeCustom"] = period_free_custom
        if period_free_mode is not UNSET:
            field_dict["periodFreeMode"] = period_free_mode
        if period_mode is not UNSET:
            field_dict["periodMode"] = period_mode
        if price is not UNSET:
            field_dict["price"] = price
        if price_cost is not UNSET:
            field_dict["priceCost"] = price_cost
        if price_currency is not UNSET:
            field_dict["priceCurrency"] = price_currency
        if price_pro is not UNSET:
            field_dict["pricePro"] = price_pro
        if symbols is not UNSET:
            field_dict["symbols"] = symbols
        if type_ is not UNSET:
            field_dict["type"] = type_
        if url_agreement is not UNSET:
            field_dict["urlAgreement"] = url_agreement
        if url_description is not UNSET:
            field_dict["urlDescription"] = url_description

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.mt5_con_subscription_symbol import MT5ConSubscriptionSymbol
        d = dict(src_dict)
        def _parse_control_mode(data: object) -> MT5SubscriptionControlMode | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                control_mode_type_1 = MT5SubscriptionControlMode(data)



                return control_mode_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MT5SubscriptionControlMode | None | Unset, data)

        control_mode = _parse_control_mode(d.pop("controlMode", UNSET))


        def _parse_countries(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                countries_type_0 = cast(list[str], data)

                return countries_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        countries = _parse_countries(d.pop("countries", UNSET))


        def _parse_depends_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        depends_id = _parse_depends_id(d.pop("dependsId", UNSET))


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        def _parse_flags(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        flags = _parse_flags(d.pop("flags", UNSET))


        def _parse_groups(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                groups_type_0 = cast(list[str], data)

                return groups_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        groups = _parse_groups(d.pop("groups", UNSET))


        def _parse_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        id = _parse_id(d.pop("id", UNSET))


        def _parse_image(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        image = _parse_image(d.pop("image", UNSET))


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_parent_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        parent_id = _parse_parent_id(d.pop("parentId", UNSET))


        def _parse_period_custom(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        period_custom = _parse_period_custom(d.pop("periodCustom", UNSET))


        def _parse_period_free_custom(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        period_free_custom = _parse_period_free_custom(d.pop("periodFreeCustom", UNSET))


        def _parse_period_free_mode(data: object) -> MT5SubscriptionFreePeriod | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                period_free_mode_type_1 = MT5SubscriptionFreePeriod(data)



                return period_free_mode_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MT5SubscriptionFreePeriod | None | Unset, data)

        period_free_mode = _parse_period_free_mode(d.pop("periodFreeMode", UNSET))


        def _parse_period_mode(data: object) -> MT5SubscriptionPeriod | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                period_mode_type_1 = MT5SubscriptionPeriod(data)



                return period_mode_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MT5SubscriptionPeriod | None | Unset, data)

        period_mode = _parse_period_mode(d.pop("periodMode", UNSET))


        def _parse_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price = _parse_price(d.pop("price", UNSET))


        def _parse_price_cost(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_cost = _parse_price_cost(d.pop("priceCost", UNSET))


        def _parse_price_currency(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        price_currency = _parse_price_currency(d.pop("priceCurrency", UNSET))


        def _parse_price_pro(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_pro = _parse_price_pro(d.pop("pricePro", UNSET))


        def _parse_symbols(data: object) -> list[MT5ConSubscriptionSymbol] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                symbols_type_0 = []
                _symbols_type_0 = data
                for symbols_type_0_item_data in (_symbols_type_0):
                    symbols_type_0_item = MT5ConSubscriptionSymbol.from_dict(symbols_type_0_item_data)



                    symbols_type_0.append(symbols_type_0_item)

                return symbols_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MT5ConSubscriptionSymbol] | None | Unset, data)

        symbols = _parse_symbols(d.pop("symbols", UNSET))


        def _parse_type_(data: object) -> MT5SubscriptionType | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                type_type_1 = MT5SubscriptionType(data)



                return type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MT5SubscriptionType | None | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))


        def _parse_url_agreement(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        url_agreement = _parse_url_agreement(d.pop("urlAgreement", UNSET))


        def _parse_url_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        url_description = _parse_url_description(d.pop("urlDescription", UNSET))


        mt5_con_subscription = cls(
            control_mode=control_mode,
            countries=countries,
            depends_id=depends_id,
            description=description,
            flags=flags,
            groups=groups,
            id=id,
            image=image,
            name=name,
            parent_id=parent_id,
            period_custom=period_custom,
            period_free_custom=period_free_custom,
            period_free_mode=period_free_mode,
            period_mode=period_mode,
            price=price,
            price_cost=price_cost,
            price_currency=price_currency,
            price_pro=price_pro,
            symbols=symbols,
            type_=type_,
            url_agreement=url_agreement,
            url_description=url_description,
        )

        return mt5_con_subscription

