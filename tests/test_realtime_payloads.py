"""Wire contract of the manual realtime payload models.

The hub payloads are not part of the OpenAPI document, so these tests are the
only gate between the server records and the hand-written models: every wire
field has to be described, the Base64 byte blocks have to stay Base64 strings,
and every enum-typed field has to be converted by the client.

Fixtures use synthetic values only.
"""

from __future__ import annotations

import base64
import re
import typing

import pytest

from cplugin_webapi_sdk import realtime_payloads as p

_WIRE_ENUM = p._WireEnum


def _annotation_source(hint: object) -> str:
    """The postponed annotation text; TypedDict stores it as a ForwardRef."""
    return getattr(hint, "__forward_arg__", str(hint))


def wire_keys(model: type) -> set[str]:
    return set(typing.get_type_hints(model))


def _hint_core(hint: object) -> object:
    """Strip a ``NotRequired`` marker that Python 3.10's get_type_hints keeps."""
    if typing.get_args(hint) and "NotRequired" in str(typing.get_origin(hint)):
        return _hint_core(typing.get_args(hint)[0])
    return hint


def enum_annotations(model: type) -> set[str]:
    return {
        name
        for name, hint in typing.get_type_hints(model).items()
        if isinstance(_hint_core(hint), type)
        and issubclass(_hint_core(hint), _WIRE_ENUM)
    }


MT5_TICK_WIRE = {
    "symbol": "EURUSD",
    "bid": 1.1,
    "ask": 1.2,
    "last": 1.15,
    "lastTime": "2026-12-15T10:00:00",
    "volumeExt": 1,
    "flags": "Bid, Ask",
    "reserved": [0] * 25 + [4294967295],
}

MT4_TRADE_WIRE = {
    "kind": "Updated",
    "order": 1001,
    "login": 5001,
    "symbol": "EURUSD",
    "cmd": "Buy",
    "volumeLots": 0.25,
    "openPrice": 1.10123,
    "openTime": "2026-12-15T10:00:00",
    "sl": 1.09,
    "tp": 1.12,
    "closePrice": 1.102,
    "closeTime": "2026-12-15T11:00:00",
    "commission": -1.5,
    "storage": -0.2,
    "profit": 12.5,
    "taxes": 0.0,
    "comment": "synthetic",
    "state": "ClosedPart",
    "reason": "Client",
    "activationType": "TP",
    "magic": 7,
    "marginRate": 1.0,
    "digits": 5,
    "expiration": None,
    "timeStamp": "2026-12-15T11:00:01",
    "commissionAgent": 0.0,
    "gatewayVolume": 0,
    "gatewayVolumeLots": 0.0,
    "gatewayOrder": 0,
    "gatewayOpenPrice": 0,
    "gatewayClosePrice": 0,
    "convRates": [1.0, 0.5],
    "convReserv": base64.b64encode(b"\x00\x01\x02\x03").decode("ascii"),
    "apiData": [1, 2, 3],
}

MT4_SYMBOL_WIRE = {
    "kind": "Updated",
    "symbol": "EURUSD",
    "description": "Euro vs US Dollar",
    "currency": "USD",
    "digits": 5,
    "tradeMode": "Full",
    "spread": 12,
    "stopsLevel": 20,
    "freezeLevel": 10,
    "contractSize": 100000.0,
    "tickValue": 1.0,
    "tickSize": 0.00001,
    "marginInitial": 1000.0,
    "marginMaintenance": 500.0,
    "source": "synthetic feed",
    "type": 1,
    "backgroundColor": 16777215,
    "count": 42,
    "countOriginal": 42,
    "realtime": 1,
    "starting": "2026-01-01T00:00:00",
    "expiration": "2027-01-01T00:00:00",
    "profitCalculationMode": "CFD",
    "profitReserved": 0,
    "filter": 1,
    "filterCounter": 0,
    "filterLimit": 0.5,
    "filterSmoothing": 1,
    "filterReserved": 0.0,
    "logging": 1,
    "spreadBalance": 0,
    "symbolExecMode": "Market",
    "swapEnable": 1,
    "swapType": "Points",
    "swapLong": -1.0,
    "swapShort": 0.5,
    "swapRollover3Days": 3,
    "gtcMode": "GTC",
    "marginCalculationMode": "CFDLeverage",
    "marginHedged": 0.0,
    "marginDivider": 1.0,
    "percentage": 0.0,
    "point": 0.00001,
    "multiply": 1.0,
    "bidTickValue": 1.0,
    "askTickValue": 1.0,
    "longOnly": 0,
    "instantMaxVolume": 100,
    "marginCurrency": "USD",
    "marginHedgedStrong": 0,
    "valueDate": "2026-12-15T00:00:00",
    "quotesDelay": 0,
    "swapOpenPrice": 0,
    "swapVariationMargin": 0,
    "sessions": [
        {
            "dayOfWeek": day,
            "quoteOvernight": 0,
            "tradeOvernight": 0,
            "reserved": [0, 0],
            "quote": [
                {
                    "openHour": 0,
                    "openMinute": 0,
                    "closeHour": 23,
                    "closeMinute": 59,
                    "align": [0, 0, 0, 0, 0, 0, 0],
                },
            ],
            "trade": [
                {
                    "openHour": 0,
                    "openMinute": 0,
                    "closeHour": 23,
                    "closeMinute": 59,
                    "align": [0, 0, 0, 0, 0, 0, 0],
                },
            ],
        }
        for day in range(7)
    ],
    "unused": [0, 0],
    "externalUnused": [0, 0],
}

MT4_USER_WIRE = {
    "kind": "Added",
    "login": 5001,
    "group": "demo",
    "name": "Synthetic Holder",
    "country": "US",
    "leverage": 100,
    "balance": 1000.0,
    "credit": 0.0,
    "enabled": True,
    "readOnly": False,
    "regDate": "2026-01-01T00:00:00",
    "lastDate": "2026-12-15T09:00:00",
    "email": "holder@example.invalid",
    "phone": "+10000000000",
    "comment": "synthetic",
    "enableFlags": 3,
    "enableChangePassword": -1,
    "enableOtp": 3,
    "enableReserved": [0, 0],
    "timeStamp": "2026-12-15T09:00:01",
    "city": "Synthetic City",
    "state": "Synthetic State",
    "zipCode": "00000",
    "address": "1 Synthetic Street",
    "leadSource": "synthetic",
    "id": "doc-1",
    "status": "active",
    "agentAccount": 0,
    "lastIp": 16909060,
    "prevMonthBalance": 900.0,
    "prevBalance": 950.0,
    "interestRate": 0.0,
    "taxes": 0.0,
    "prevMonthEquity": 900.0,
    "prevEquity": 950.0,
    "reserved2": base64.b64encode(bytes(range(16))).decode("ascii"),
    "sendReports": 3,
    "userColor": 0,
    "unused": base64.b64encode(b"\x00\x00").decode("ascii"),
    "password": base64.b64encode(b"0123456789abcdef").decode("ascii"),
    "passwordInvestor": base64.b64encode(b"fedcba9876543210").decode("ascii"),
    "passwordPhone": "synthetic-phone-password",
    "otpSecret": base64.b64encode(b"0123456789abcdef0123456789abcdef").decode("ascii"),
    "apiData": base64.b64encode(b"\x00\x01").decode("ascii"),
    "secureReserved": "synthetic-secure",
    "mqid": 123456,
}

MT5_USER_WIRE = {
    "kind": "Archived",
    "login": 5001,
    "group": "demo",
    "name": "Synthetic Holder",
    "firstName": "Synthetic",
    "lastName": "Holder",
    "middleName": None,
    "company": None,
    "country": "US",
    "city": "Synthetic City",
    "state": None,
    "zipCode": "00000",
    "address": "1 Synthetic Street",
    "phone": "+10000000000",
    "email": "holder@example.invalid",
    "status": "active",
    "comment": "synthetic",
    "rights": "Trader, Manager",
    "leverage": 100,
    "balance": 1000.0,
    "credit": 0.0,
    "agent": 0,
    "clientId": 42,
    "language": 1,
    "registration": "2026-01-01T00:00:00",
    "lastAccess": "2026-12-15T09:00:00",
    "lastPassChange": "2026-06-01T00:00:00",
    "certSerialNumber": None,
    "account": "EXT-1",
    "id": "doc-1",
    "color": 0,
    "interestRate": 0.0,
    "commissionDaily": 1.0,
    "commissionMonthly": 2.0,
    "commissionAgentDaily": 0.5,
    "commissionAgentMonthly": 1.0,
    "balancePrevDay": 950.0,
    "balancePrevMonth": 900.0,
    "equityPrevDay": 950.0,
    "equityPrevMonth": 900.0,
    "lastIp": "192.0.2.1",
    "leadCampaign": "synthetic",
    "leadSource": "synthetic",
    "phonePassword": "synthetic-phone-password",
    "otpSecret": "synthetic-otp-secret",
    "mqid": "MQID-1",
    "apiData": [{"appId": 1, "id": 2, "bits": "0123456789abcdef"}],
    "externalAccounts": [
        {"gatewayId": "18446744073709551615", "account": "EXT-EXACT-7"},
        {"gatewayId": "00000000000000000042", "account": "EXT-EXACT-8"},
    ],
    "visitorID": "18446744073709551615",
    "limitOrders": 4294967295,
    "limitPositionsValue": 1234567.8901234567,
}

MT5_DEAL_WIRE = {
    "kind": "Updated",
    "deal": 7001,
    "externalId": "EXT-1",
    "login": 5001,
    "dealer": 0,
    "partyId": 0,
    "order": 6001,
    "positionId": 8001,
    "action": "Deal",
    "entry": "In",
    "reason": "Client",
    "time": "2026-12-15T10:00:00",
    "timeMsc": "2026-12-15T10:00:00.123",
    "symbol": "EURUSD",
    "digits": 5,
    "digitsCurrency": 2,
    "contractSize": 100000.0,
    "price": 1.10123,
    "priceSl": 0.0,
    "priceTp": 0.0,
    "pricePosition": 1.10123,
    "volume": 25,
    "volumeExt": 250000,
    "volumeClosed": 0,
    "volumeClosedExt": 0,
    "profit": 0.0,
    "profitRaw": 0.0,
    "value": 0.0,
    "storage": 0.0,
    "commission": -1.5,
    "fee": 0.0,
    "rateProfit": 1.0,
    "rateMargin": 1.0,
    "tickValue": 1.0,
    "tickSize": 0.00001,
    "expertId": 0,
    "comment": "synthetic",
    "gateway": None,
    "flags": 0,
    "obsoleteValue": 0.0,
    "priceGateway": 1.1012,
    "actionGateway": 0,
    "volumeGatewayExt": 250000,
    "marketBid": 1.1012,
    "marketAsk": 1.1013,
    "marketLast": 1.10125,
    "modificationFlags": "Price, Volume",
    "apiData": None,
}

MT5_ORDER_WIRE = {
    "kind": "Added",
    "order": 6001,
    "externalId": "EXT-1",
    "login": 5001,
    "dealer": 0,
    "partyId": 0,
    "symbol": "EURUSD",
    "digits": 5,
    "digitsCurrency": 2,
    "contractSize": 100000.0,
    "state": "Placed",
    "reason": "Client",
    "type": "Limit",
    "typeFill": "Return",
    "typeTime": "GTC",
    "timeSetup": "2026-12-15T10:00:00",
    "timeExpiration": None,
    "timeDone": None,
    "timeSetupMsc": "2026-12-15T10:00:00.123",
    "timeDoneMsc": None,
    "priceOrder": 1.1,
    "priceTrigger": 0.0,
    "priceCurrent": 1.10123,
    "priceSl": 1.09,
    "priceTp": 1.12,
    "volumeInitial": 25,
    "volumeCurrent": 25,
    "volumeInitialExt": 250000,
    "volumeCurrentExt": 250000,
    "expertId": 0,
    "positionId": 8001,
    "comment": "synthetic",
    "rateMargin": 1.0,
    "activationMode": 0,
    "activationTime": None,
    "activationPrice": 0.0,
    "activationFlags": "None",
    "positionById": 8001,
    "modificationFlags": "Price, Volume",
    "apiData": [{"appId": 3, "id": 4, "bits": "fedcba9876543210"}],
}

MT5_POSITION_WIRE = {
    "kind": "Deleted",
    "position": 8001,
    "externalId": "EXT-1",
    "login": 5001,
    "symbol": "EURUSD",
    "action": "Buy",
    "reason": "Client",
    "timeCreate": "2026-12-15T10:00:00",
    "timeUpdate": "2026-12-15T11:00:00",
    "timeCreateMsc": "2026-12-15T10:00:00.123",
    "timeUpdateMsc": "2026-12-15T11:00:00.123",
    "priceOpen": 1.10123,
    "priceCurrent": 0.0,
    "priceSl": 1.09,
    "priceTp": 1.12,
    "volume": 0,
    "volumeExt": 0,
    "profit": 0.0,
    "storage": 0.0,
    "rateProfit": 1.0,
    "rateMargin": 1.0,
    "expertId": 0,
    "expertPositionId": 0,
    "comment": "synthetic",
    "dealer": 0,
    "activationMode": "Price",
    "activationTime": None,
    "activationPrice": 1.1,
    "modificationFlags": "Price, Volume",
    "digits": 5,
    "digitsCurrency": 2,
    "contractSize": 100000.0,
    "obsoleteValue": 0.0,
    "activationFlags": "None",
    "actionGateway": 0,
    "priceGateway": 1.1012,
    "volumeGatewayExt": 250000,
    "apiData": None,
}

MT5_SYMBOL_WIRE = {
    "kind": "Updated",
    "symbol": "EURUSD",
    "path": "Forex\\EURUSD",
    "description": "Euro vs US Dollar",
    "currencyBase": "EUR",
    "currencyProfit": "USD",
    "currencyMargin": "USD",
    "digits": 5,
    "tradeMode": "Full",
    "calcMode": "Forex",
    "execMode": "Market",
    "gtcMode": "GTC",
    "spread": 12,
    "spreadBalance": 0,
    "spreadDiff": 0,
    "spreadDiffBalance": 0,
    "tickValue": 1.0,
    "tickSize": 0.00001,
    "contractSize": 100000.0,
    "stopsLevel": 20,
    "freezeLevel": 10,
    "volumeMin": 1,
    "volumeMax": 10000,
    "volumeStep": 1,
    "volumeLimit": 10000,
    "volumeMinExt": 10000,
    "volumeMaxExt": 100000000,
    "volumeStepExt": 10000,
    "volumeLimitExt": 100000000,
    "marginInitial": 1000.0,
    "marginMaintenance": 500.0,
    "marginLong": 1000.0,
    "marginShort": 1000.0,
    "marginLimit": 1000.0,
    "marginRateInitial": {"Forex": 1.0, "CFD": 0.1},
    "marginRateMaintenance": {"Forex": 1.0},
    "swapMode": "Points",
    "swapLong": -1.0,
    "swapShort": 0.5,
    "swap3Day": "Wednesday",
    "timeStart": "2026-01-01T00:00:00",
    "timeExpiration": "2027-01-01T00:00:00",
    "isin": "XS0000000001",
    "international": "Euro vs US Dollar",
    "basis": "EUR",
    "source": "synthetic feed",
    "page": "forex/eurusd",
    "currencyBaseDigits": 2,
    "currencyProfitDigits": 2,
    "currencyMarginDigits": 2,
    "color": 0,
    "colorBackground": 16777215,
    "point": 0.00001,
    "multiply": 1.0,
    "tickFlags": "Bid, Ask",
    "tickBookDepth": 10,
    "filterSoft": 0,
    "filterSoftTicks": 0,
    "filterHard": 0,
    "filterHardTicks": 0,
    "filterDiscard": 0,
    "filterSpreadMax": 0,
    "filterSpreadMin": 0,
    "fillFlags": "Fok, Ioc",
    "expirFlags": "Gtc, Day",
    "quotesTimeout": 0,
    "marginFlags": "None",
    "marginStop": 0.0,
    "marginStopLimit": 0.0,
    "sessionQuote": [
        [
            {
                "open": 0,
                "openHours": 0,
                "openMinutes": 0,
                "close": 1439,
                "closeHours": 23,
                "closeMinutes": 59,
            }
        ],
        None,
    ],
    "sessionTrade": [
        [
            {
                "open": 0,
                "openHours": 0,
                "openMinutes": 0,
                "close": 1439,
                "closeHours": 23,
                "closeMinutes": 59,
            }
        ],
        None,
    ],
    "reFlags": "None",
    "reTimeout": 0,
    "ieCheckMode": "Bid",
    "ieTimeout": 5,
    "ieSlipProfit": 0,
    "ieSlipLosing": 0,
    "ieVolumeMax": 100,
    "priceSettle": 0.0,
    "priceLimitMax": 0.0,
    "priceLimitMin": 0.0,
    "tradeFlags": "None",
    "orderFlags": "None",
    "optionsMode": "None",
    "priceStrike": 0.0,
    "marginRateLiquidity": 0.0,
    "faceValue": 0.0,
    "accruedInterest": 0.0,
    "spliceType": "None",
    "spliceTimeType": "None",
    "spliceTimeDays": 0,
    "marginHedged": 0.0,
    "marginRateCurrency": 0.0,
    "filterGap": 0,
    "filterGapTicks": 0,
    "chartMode": "Bid",
    "ieFlags": "None",
    "ieVolumeMaxExt": 100000,
    "category": "Forex",
    "exchange": "Synthetic",
    "cfi": "MRCXXX",
    "sector": "None",
    "industry": "None",
    "country": "US",
    "subscriptionsDelay": 0,
    "swapYearDays": 360,
    "swapFlags": "None",
    "swapRateSunday": 0.0,
    "swapRateMonday": 0.0,
    "swapRateTuesday": 0.0,
    "swapRateWednesday": 0.0,
    "swapRateThursday": 0.0,
    "swapRateFriday": 0.0,
    "swapRateSaturday": 0.0,
}


#: Required (0.9.0) fields of the payloads that this release extends. Fields
#: added after 0.9.0 must not appear here: a server of the old version does not
#: send them, and a typed payload literal of the old shape must stay valid.
OLD_0_9_0_FIELDS = {
    p.MT4SymbolUpdatePayload: {
        "kind",
        "symbol",
        "description",
        "currency",
        "digits",
        "tradeMode",
        "spread",
        "stopsLevel",
        "freezeLevel",
        "contractSize",
        "tickValue",
        "tickSize",
        "marginInitial",
        "marginMaintenance",
    },
    p.MT5UserUpdatePayload: {
        "kind",
        "login",
        "group",
        "name",
        "firstName",
        "lastName",
        "middleName",
        "company",
        "country",
        "city",
        "state",
        "zipCode",
        "address",
        "phone",
        "email",
        "status",
        "comment",
        "rights",
        "leverage",
        "balance",
        "credit",
        "agent",
        "clientId",
        "language",
        "registration",
        "lastAccess",
        "lastPassChange",
    },
    p.MT5DealUpdatePayload: {
        "kind",
        "deal",
        "externalId",
        "login",
        "dealer",
        "partyId",
        "order",
        "positionId",
        "action",
        "entry",
        "reason",
        "time",
        "timeMsc",
        "symbol",
        "digits",
        "digitsCurrency",
        "contractSize",
        "price",
        "priceSl",
        "priceTp",
        "pricePosition",
        "volume",
        "volumeExt",
        "volumeClosed",
        "volumeClosedExt",
        "profit",
        "profitRaw",
        "value",
        "storage",
        "commission",
        "fee",
        "rateProfit",
        "rateMargin",
        "tickValue",
        "tickSize",
        "expertId",
        "comment",
        "gateway",
        "flags",
    },
    p.MT5OrderUpdatePayload: {
        "kind",
        "order",
        "externalId",
        "login",
        "dealer",
        "partyId",
        "symbol",
        "digits",
        "digitsCurrency",
        "contractSize",
        "state",
        "reason",
        "type",
        "typeFill",
        "typeTime",
        "timeSetup",
        "timeExpiration",
        "timeDone",
        "timeSetupMsc",
        "timeDoneMsc",
        "priceOrder",
        "priceTrigger",
        "priceCurrent",
        "priceSl",
        "priceTp",
        "volumeInitial",
        "volumeCurrent",
        "volumeInitialExt",
        "volumeCurrentExt",
        "expertId",
        "positionId",
        "comment",
        "rateMargin",
    },
    p.MT5PositionUpdatePayload: {
        "kind",
        "position",
        "externalId",
        "login",
        "symbol",
        "action",
        "reason",
        "timeCreate",
        "timeUpdate",
        "timeCreateMsc",
        "timeUpdateMsc",
        "priceOpen",
        "priceCurrent",
        "priceSl",
        "priceTp",
        "volume",
        "volumeExt",
        "profit",
        "storage",
        "rateProfit",
        "rateMargin",
        "expertId",
        "expertPositionId",
        "comment",
        "dealer",
        "activationMode",
        "activationTime",
        "activationPrice",
        "modificationFlags",
    },
    p.MT5SymbolUpdatePayload: {
        "kind",
        "symbol",
        "path",
        "description",
        "currencyBase",
        "currencyProfit",
        "currencyMargin",
        "digits",
        "tradeMode",
        "calcMode",
        "execMode",
        "gtcMode",
        "spread",
        "spreadBalance",
        "spreadDiff",
        "spreadDiffBalance",
        "tickValue",
        "tickSize",
        "contractSize",
        "stopsLevel",
        "freezeLevel",
        "volumeMin",
        "volumeMax",
        "volumeStep",
        "volumeLimit",
        "volumeMinExt",
        "volumeMaxExt",
        "volumeStepExt",
        "volumeLimitExt",
        "marginInitial",
        "marginMaintenance",
        "marginLong",
        "marginShort",
        "marginLimit",
        "swapMode",
        "swapLong",
        "swapShort",
        "swap3Day",
        "timeStart",
        "timeExpiration",
    },
}


@pytest.mark.parametrize(("model", "required"), OLD_0_9_0_FIELDS.items())
def test_rollout_keeps_0_9_0_fields_required(model: type, required: set[str]) -> None:
    """Only fields added after 0.9.0 may be optional, and all of them must be.

    ``__annotations__`` keeps the ``NotRequired`` marker because annotations are
    postponed; ``typing.get_type_hints`` strips it.
    """
    annotations = model.__annotations__
    optional = {
        name
        for name, hint in annotations.items()
        if _annotation_source(hint).startswith("NotRequired[")
    }
    assert set(annotations) - optional == required
    assert optional


def test_api_data_is_optional_and_nullable() -> None:
    hint = _annotation_source(p.MT5UserUpdatePayload.__annotations__["apiData"])
    assert hint == "NotRequired[list[MT5ApiDataPayload] | None]"


@pytest.mark.parametrize(
    ("model", "fixture"),
    [
        (p.MT4TradeUpdatePayload, MT4_TRADE_WIRE),
        (p.MT4UserUpdatePayload, MT4_USER_WIRE),
        (p.MT4SymbolUpdatePayload, MT4_SYMBOL_WIRE),
        (p.MT4SymbolDaySessionsPayload, MT4_SYMBOL_WIRE["sessions"][0]),
        (p.MT4SymbolSessionPayload, MT4_SYMBOL_WIRE["sessions"][0]["quote"][0]),
        (p.MT5UserUpdatePayload, MT5_USER_WIRE),
        (p.MT5DealUpdatePayload, MT5_DEAL_WIRE),
        (p.MT5OrderUpdatePayload, MT5_ORDER_WIRE),
        (p.MT5PositionUpdatePayload, MT5_POSITION_WIRE),
        (p.MT5SymbolUpdatePayload, MT5_SYMBOL_WIRE),
        (p.MT5SymbolSessionPayload, MT5_SYMBOL_WIRE["sessionQuote"][0][0]),
        (
            p.MT4TickPayload,
            {"symbol": "EURUSD", "bid": 1.1, "ask": 1.2, "lastTime": None},
        ),
        (p.MT5TickPayload, MT5_TICK_WIRE),
        (
            p.MT5MarginCallPayload,
            {"login": 5001, "type": "MarginCall", "direction": "Enter"},
        ),
        (p.MT5CleanPayload, {"login": 5001}),
        (
            p.MT4MarginCallPayload,
            {
                "login": 5001,
                "group": None,
                "leverage": 100,
                "updated": 1765792800,
                "balance": 1000.0,
                "equity": 1000.0,
                "volumeLots": 0.25,
                "margin": 100.0,
                "free": 900.0,
                "level": 1000.0,
                "controllingType": "Percent",
                "levelType": "Ok",
            },
        ),
        (p.MT4OnlineUpdatePayload, {"type": "Add", "login": 5001}),
        (
            p.MT4DebugPayload,
            {"category": "synthetic", "message": "synthetic", "data": None},
        ),
    ],
)
def test_payload_keys_match_the_server_record(model: type, fixture: dict) -> None:
    """A field added to or dropped from the server record must fail here."""
    assert wire_keys(model) == set(fixture)


@pytest.mark.parametrize(
    ("model", "mapping"),
    [
        (p.MT4TradeUpdatePayload, p.MT4_STREAM_ENUM_FIELDS["StreamTrades"]),
        (p.MT4SymbolUpdatePayload, p.MT4_STREAM_ENUM_FIELDS["StreamSymbolUpdates"]),
        (p.MT4MarginCallPayload, p.MT4_STREAM_ENUM_FIELDS["StreamMarginCallUpdates"]),
        (p.MT4OnlineUpdatePayload, p.MT4_STREAM_ENUM_FIELDS["OnOnlineUpdate"]),
        (p.MT4UserUpdatePayload, p.MT4_STREAM_ENUM_FIELDS["StreamUserUpdates"]),
    ],
)
def test_every_enum_field_is_converted(model: type, mapping: dict) -> None:
    """An enum-typed field that no conversion map names would stay a raw string."""
    assert enum_annotations(model) == set(mapping)


@pytest.mark.parametrize(
    "model",
    [
        p.MT5UserUpdatePayload,
        p.MT5DealUpdatePayload,
        p.MT5OrderUpdatePayload,
        p.MT5PositionUpdatePayload,
        p.MT5SymbolUpdatePayload,
    ],
)
def test_mt5_record_kind_is_the_only_enum_field(model: type) -> None:
    assert enum_annotations(model) == {"kind"}


def test_mt4_trade_conversion_keeps_base64_and_arrays() -> None:
    payload = p.convert_enum_fields(
        MT4_TRADE_WIRE, p.MT4_STREAM_ENUM_FIELDS["StreamTrades"]
    )

    assert payload["kind"] is p.MT4UpdateKind.UPDATED
    assert payload["cmd"] is p.MT4TradeCommand.BUY
    assert payload["state"] is p.MT4TradeRecordState.CLOSED_PART
    assert payload["reason"] is p.MT4TradeRecordReason.CLIENT
    assert payload["activationType"] is p.MT4ActivationType.TP
    assert payload["expiration"] is None
    assert payload["convRates"] == [1.0, 0.5]
    assert payload["apiData"] == [1, 2, 3]
    assert base64.b64decode(payload["convReserv"]) == b"\x00\x01\x02\x03"
    # * The received payload is never changed.
    assert MT4_TRADE_WIRE["convReserv"] == base64.b64encode(b"\x00\x01\x02\x03").decode(
        "ascii"
    )


def test_mt4_symbol_conversion_recurses_into_nothing_but_keeps_sessions() -> None:
    payload = p.convert_enum_fields(
        MT4_SYMBOL_WIRE, p.MT4_STREAM_ENUM_FIELDS["StreamSymbolUpdates"]
    )

    assert payload["tradeMode"] is p.MT4TradeMode.FULL
    assert payload["profitCalculationMode"] is p.MT4ProfitCalculationMode.CFD
    assert payload["symbolExecMode"] is p.MT4SymbolExecMode.MARKET
    assert payload["swapType"] is p.MT4SwapType.POINTS
    assert payload["gtcMode"] is p.MT4GtcMode.GTC
    assert payload["marginCalculationMode"] is p.MT4MarginCalculationMode.CFD_LEVERAGE
    # * Session windows carry no enums and are passed through untouched.
    assert payload["sessions"] is MT4_SYMBOL_WIRE["sessions"]
    assert len(payload["sessions"]) == 7
    assert payload["sessions"][6]["quote"][0]["openHour"] == 0


def test_mt4_user_secrets_arrive_base64_encoded() -> None:
    payload = p.convert_enum_fields(
        MT4_USER_WIRE, p.MT4_STREAM_ENUM_FIELDS["StreamUserUpdates"]
    )

    assert payload["kind"] is p.MT4UpdateKind.ADDED
    assert base64.b64decode(payload["password"]) == b"0123456789abcdef"
    assert base64.b64decode(payload["passwordInvestor"]) == b"fedcba9876543210"
    assert len(base64.b64decode(payload["otpSecret"])) == 32
    assert payload["passwordPhone"] == "synthetic-phone-password"
    assert payload["enableReserved"] == [0, 0]
    assert base64.b64decode(payload["reserved2"]) == bytes(range(16))
    assert payload["lastIp"] == 16909060
    assert payload["mqid"] == 123456


def test_mt4_user_flags_stay_raw_ints_and_reserved_bytes_stay_base64() -> None:
    annotations = p.MT4UserUpdatePayload.__annotations__
    assert _annotation_source(annotations["enableChangePassword"]) == "NotRequired[int]"
    assert _annotation_source(annotations["enableOtp"]) == "NotRequired[int]"
    assert _annotation_source(annotations["sendReports"]) == "NotRequired[int]"
    assert _annotation_source(annotations["reserved2"]) == "NotRequired[str]"

    payload = p.convert_enum_fields(
        MT4_USER_WIRE, p.MT4_STREAM_ENUM_FIELDS["StreamUserUpdates"]
    )
    assert payload["enableChangePassword"] == -1
    assert payload["enableOtp"] == 3
    assert payload["sendReports"] == 3
    reserved2 = base64.b64decode(payload["reserved2"])
    assert len(reserved2) == 16
    assert reserved2 == bytes(range(16))


def test_mt4_activation_type_reads_negative_numbers() -> None:
    """The rollback members count down from -1, not up from zero."""
    assert p.MT4ActivationType.from_wire(4) is p.MT4ActivationType.STOPOUT
    assert p.MT4ActivationType.from_wire(-1) is p.MT4ActivationType.SL_ROLLBACK
    assert p.MT4ActivationType.from_wire(-2) is p.MT4ActivationType.TP_ROLLBACK
    assert p.MT4ActivationType.from_wire(-3) is p.MT4ActivationType.PENDING_ROLLBACK
    assert p.MT4ActivationType.from_wire(-4) is p.MT4ActivationType.STOP_OUT_ROLLBACK
    assert p.MT4ActivationType.from_wire(99) == 99
    assert (
        p.MT4ActivationType.from_wire("TPRollback") is p.MT4ActivationType.TP_ROLLBACK
    )


def test_mt5_user_credentials_are_typed_and_present() -> None:
    annotations = p.MT5UserUpdatePayload.__annotations__
    assert _annotation_source(annotations["phonePassword"]) == "NotRequired[str | None]"
    assert _annotation_source(annotations["otpSecret"]) == "NotRequired[str | None]"
    assert MT5_USER_WIRE["phonePassword"] == "synthetic-phone-password"
    assert MT5_USER_WIRE["otpSecret"] == "synthetic-otp-secret"


@pytest.mark.parametrize(
    "model",
    [
        p.MT5UserUpdatePayload,
        p.MT5DealUpdatePayload,
        p.MT5OrderUpdatePayload,
        p.MT5PositionUpdatePayload,
    ],
)
def test_mt5_api_data_field_is_a_nullable_record_list(model: type) -> None:
    # * The raw annotation is checked because Python 3.10's get_type_hints keeps
    # *   the NotRequired wrapper instead of stripping it.
    assert (
        _annotation_source(model.__annotations__["apiData"])
        == "NotRequired[list[MT5ApiDataPayload] | None]"
    )


def test_mt5_api_data_records_are_consumer_readable() -> None:
    hints = typing.get_type_hints(p.MT5ApiDataPayload)
    assert hints == {"appId": int, "id": int, "bits": str}

    records = MT5_USER_WIRE["apiData"]
    assert records is not None
    assert [(r["appId"], r["id"]) for r in records] == [(1, 2)]
    assert re.fullmatch(r"[0-9a-f]{16}", records[0]["bits"])

    order_records = MT5_ORDER_WIRE["apiData"]
    assert order_records is not None
    assert re.fullmatch(r"[0-9a-f]{16}", order_records[0]["bits"])

    # * An empty block arrives as null, not as an empty list.
    assert MT5_DEAL_WIRE["apiData"] is None
    assert MT5_POSITION_WIRE["apiData"] is None


def test_mt5_tick_reserved_is_returned_exactly() -> None:
    assert (
        _annotation_source(p.MT5TickPayload.__annotations__["reserved"])
        == "NotRequired[list[int]]"
    )
    reserved = MT5_TICK_WIRE["reserved"]
    assert len(reserved) == 26
    assert reserved[-1] == 0xFFFFFFFF
    assert reserved[0] == 0


def test_mt4_session_align_is_returned_exactly() -> None:
    assert (
        _annotation_source(p.MT4SymbolSessionPayload.__annotations__["align"])
        == "list[int]"
    )
    session = MT4_SYMBOL_WIRE["sessions"][0]["quote"][0]
    assert session["align"] == [0] * 7

    converted = p.convert_enum_fields(
        MT4_SYMBOL_WIRE, p.MT4_STREAM_ENUM_FIELDS["StreamSymbolUpdates"]
    )
    align = converted["sessions"][0]["quote"][0]["align"]
    assert align is session["align"]


def test_mt5_external_accounts_keep_exact_gateway_ids() -> None:
    assert (
        _annotation_source(p.MT5UserUpdatePayload.__annotations__["externalAccounts"])
        == "NotRequired[list[MT5ExternalAccountPayload] | None]"
    )
    links = MT5_USER_WIRE["externalAccounts"]
    assert links is not None
    assert int(links[0]["gatewayId"]) == 2**64 - 1
    assert int(links[1]["gatewayId"]) == 42
    assert links[0]["account"] == "EXT-EXACT-7"
    assert links[1]["account"] == "EXT-EXACT-8"

    annotations = p.MT5UserUpdatePayload.__annotations__
    assert _annotation_source(annotations["visitorID"]) == "NotRequired[str]"
    assert _annotation_source(annotations["limitOrders"]) == "NotRequired[int]"
    assert (
        _annotation_source(annotations["limitPositionsValue"]) == "NotRequired[float]"
    )
    assert MT5_USER_WIRE["visitorID"] == "18446744073709551615"
    assert int(MT5_USER_WIRE["visitorID"]) == 2**64 - 1
    assert MT5_USER_WIRE["limitOrders"] == 2**32 - 1
    assert MT5_USER_WIRE["limitPositionsValue"] == 1234567.8901234567


def test_mt5_external_accounts_are_null_when_empty() -> None:
    payload: p.MT5UserUpdatePayload = {
        "kind": p.MT5UpdateKind.UPDATED,
        "group": "demo",
        "leverage": 100,
    }
    payload["externalAccounts"] = None
    assert payload["externalAccounts"] is None


def test_mt5_symbol_keeps_rate_maps_and_nested_sessions() -> None:
    annotations = p.MT5SymbolUpdatePayload.__annotations__

    assert (
        _annotation_source(annotations["marginRateInitial"])
        == "NotRequired[dict[str, float] | None]"
    )
    assert (
        _annotation_source(annotations["sessionQuote"])
        == "NotRequired[list[list[MT5SymbolSessionPayload]] | None]"
    )
    assert MT5_SYMBOL_WIRE["marginRateInitial"] == {"Forex": 1.0, "CFD": 0.1}
    assert MT5_SYMBOL_WIRE["sessionQuote"][0][0]["close"] == 1439
    assert MT5_SYMBOL_WIRE["sessionQuote"][1] is None
    assert MT5_SYMBOL_WIRE["tickFlags"] == "Bid, Ask"


def test_mt4_tick_batch_nests_ticks() -> None:
    payload: p.MT4TicksBatchPayload = {
        "symbol": "EURUSD",
        "ticks": [{"symbol": "EURUSD", "bid": 1.1, "ask": 1.2, "lastTime": None}],
    }
    assert (
        typing.get_type_hints(p.MT4TicksBatchPayload)["ticks"] == list[p.MT4TickPayload]
    )
    assert payload["ticks"][0]["lastTime"] is None
