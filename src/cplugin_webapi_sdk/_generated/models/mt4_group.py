from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.margin_controlling_type import MarginControllingType
from ..models.margin_mode import MarginMode
from ..models.news_mode import NewsMode
from ..models.otp_mode import OTPMode
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="MT4Group")



@_attrs_define
class MT4Group:
    """ Trading group configuration: margin, leverage, rights and news settings.
    Server file paths, mail-server credentials and platform-internal arrays are not returned;
    the security entries of a group are read with `GroupSecGroupsGet` and
    `GroupSecMarginsGet`. Enums are returned as their names, and `GroupRights` is a
    flags string holding the names of the set bits.

        Attributes:
            archive_max_balance (int | Unset): Maximum balance under which an account is eligible for archiving
            archive_pending_period (int | Unset): Pending orders clean-up period (days)
            archive_period (int | Unset): Inactivity period (days) before account moves to archive
            check_ie_prices (int | Unset): 0 = no IE check, non-zero = check Instant Execution prices
            close_fifo (int | Unset): 0 = LIFO, non-zero = FIFO close rule
            close_reopen (int | Unset): 0 = standard close, non-zero = close-and-reopen mode
            company (None | str | Unset): Company name shown on statements
            copies (int | Unset): Number of statement copies sent to support address
            credit (float | Unset): Virtual credit applied to the group's accounts
            currency (None | str | Unset): Deposit currency (e.g. "USD")
            default_deposit (float | Unset): Default deposit applied when an account omits its own balance
            default_leverage (int | Unset): Default leverage applied when an account omits its own leverage
            enable (int | Unset): 0 = group disabled, non-zero = enabled (accounts in this group can log in)
            group (None | str | Unset): Group name (unique per platform, max 16 chars)
            group_rights (str | Unset): Flags: names of the set bits joined by ", " ("Signals, Trailing"), "None" when none
                is set; a set bit without a name is "Bit<n>" (bit number). Bits: Signals = 0x1, Trailing = 0x2, Advisor = 0x4,
                Expiration = 0x8, SignalAll = 0x10, SignalsOwn = 0x20, RiskWarning = 0x40, ForcedOTPUsage = 0x80. Example:
                Signals, Trailing.
            hedge_large_leg (int | Unset): 0 = standard hedge, non-zero = treat large hedged leg specially
            hedge_prohibited (int | Unset): 0 = hedging allowed, non-zero = hedging prohibited
            interest_rate (float | Unset): Annual interest rate (percent)
            margin_call (int | Unset): Margin call threshold (percent of equity)
            margin_controlling_type (MarginControllingType | Unset):
            margin_mode (MarginMode | Unset):
            margin_stopout (int | Unset): Stop-out threshold
            max_positions (int | Unset): Maximum simultaneous orders and open positions
            max_securities (int | Unset): Max simultaneously open securities
            news_mode (NewsMode | Unset):
            otp_mode (OTPMode | Unset):
            reports (int | Unset): 0 = statements disabled, non-zero = nightly statements enabled
            sec_margins_total (int | Unset): Count of special securities settings (SecMargins) in use
            signature (None | str | Unset): Statement signature line
            stopout_skip_hedged (int | Unset): 0 = include hedged accounts in stop-out checks, non-zero = skip them
            support_email (None | str | Unset): Support email shown to clients
            support_page (None | str | Unset): Support page URL shown to clients
            timeout (int | Unset): Trade confirmation timeout, seconds
            use_swap (int | Unset): 0 = no rollovers, non-zero = use rollovers and interest rate
     """

    archive_max_balance: int | Unset = UNSET
    archive_pending_period: int | Unset = UNSET
    archive_period: int | Unset = UNSET
    check_ie_prices: int | Unset = UNSET
    close_fifo: int | Unset = UNSET
    close_reopen: int | Unset = UNSET
    company: None | str | Unset = UNSET
    copies: int | Unset = UNSET
    credit: float | Unset = UNSET
    currency: None | str | Unset = UNSET
    default_deposit: float | Unset = UNSET
    default_leverage: int | Unset = UNSET
    enable: int | Unset = UNSET
    group: None | str | Unset = UNSET
    group_rights: str | Unset = UNSET
    hedge_large_leg: int | Unset = UNSET
    hedge_prohibited: int | Unset = UNSET
    interest_rate: float | Unset = UNSET
    margin_call: int | Unset = UNSET
    margin_controlling_type: MarginControllingType | Unset = UNSET
    margin_mode: MarginMode | Unset = UNSET
    margin_stopout: int | Unset = UNSET
    max_positions: int | Unset = UNSET
    max_securities: int | Unset = UNSET
    news_mode: NewsMode | Unset = UNSET
    otp_mode: OTPMode | Unset = UNSET
    reports: int | Unset = UNSET
    sec_margins_total: int | Unset = UNSET
    signature: None | str | Unset = UNSET
    stopout_skip_hedged: int | Unset = UNSET
    support_email: None | str | Unset = UNSET
    support_page: None | str | Unset = UNSET
    timeout: int | Unset = UNSET
    use_swap: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        archive_max_balance = self.archive_max_balance

        archive_pending_period = self.archive_pending_period

        archive_period = self.archive_period

        check_ie_prices = self.check_ie_prices

        close_fifo = self.close_fifo

        close_reopen = self.close_reopen

        company: None | str | Unset
        if isinstance(self.company, Unset):
            company = UNSET
        else:
            company = self.company

        copies = self.copies

        credit = self.credit

        currency: None | str | Unset
        if isinstance(self.currency, Unset):
            currency = UNSET
        else:
            currency = self.currency

        default_deposit = self.default_deposit

        default_leverage = self.default_leverage

        enable = self.enable

        group: None | str | Unset
        if isinstance(self.group, Unset):
            group = UNSET
        else:
            group = self.group

        group_rights = self.group_rights

        hedge_large_leg = self.hedge_large_leg

        hedge_prohibited = self.hedge_prohibited

        interest_rate = self.interest_rate

        margin_call = self.margin_call

        margin_controlling_type: str | Unset = UNSET
        if not isinstance(self.margin_controlling_type, Unset):
            margin_controlling_type = self.margin_controlling_type.value


        margin_mode: str | Unset = UNSET
        if not isinstance(self.margin_mode, Unset):
            margin_mode = self.margin_mode.value


        margin_stopout = self.margin_stopout

        max_positions = self.max_positions

        max_securities = self.max_securities

        news_mode: str | Unset = UNSET
        if not isinstance(self.news_mode, Unset):
            news_mode = self.news_mode.value


        otp_mode: str | Unset = UNSET
        if not isinstance(self.otp_mode, Unset):
            otp_mode = self.otp_mode.value


        reports = self.reports

        sec_margins_total = self.sec_margins_total

        signature: None | str | Unset
        if isinstance(self.signature, Unset):
            signature = UNSET
        else:
            signature = self.signature

        stopout_skip_hedged = self.stopout_skip_hedged

        support_email: None | str | Unset
        if isinstance(self.support_email, Unset):
            support_email = UNSET
        else:
            support_email = self.support_email

        support_page: None | str | Unset
        if isinstance(self.support_page, Unset):
            support_page = UNSET
        else:
            support_page = self.support_page

        timeout = self.timeout

        use_swap = self.use_swap


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if archive_max_balance is not UNSET:
            field_dict["archiveMaxBalance"] = archive_max_balance
        if archive_pending_period is not UNSET:
            field_dict["archivePendingPeriod"] = archive_pending_period
        if archive_period is not UNSET:
            field_dict["archivePeriod"] = archive_period
        if check_ie_prices is not UNSET:
            field_dict["checkIEPrices"] = check_ie_prices
        if close_fifo is not UNSET:
            field_dict["closeFIFO"] = close_fifo
        if close_reopen is not UNSET:
            field_dict["closeReopen"] = close_reopen
        if company is not UNSET:
            field_dict["company"] = company
        if copies is not UNSET:
            field_dict["copies"] = copies
        if credit is not UNSET:
            field_dict["credit"] = credit
        if currency is not UNSET:
            field_dict["currency"] = currency
        if default_deposit is not UNSET:
            field_dict["defaultDeposit"] = default_deposit
        if default_leverage is not UNSET:
            field_dict["defaultLeverage"] = default_leverage
        if enable is not UNSET:
            field_dict["enable"] = enable
        if group is not UNSET:
            field_dict["group"] = group
        if group_rights is not UNSET:
            field_dict["groupRights"] = group_rights
        if hedge_large_leg is not UNSET:
            field_dict["hedgeLargeLeg"] = hedge_large_leg
        if hedge_prohibited is not UNSET:
            field_dict["hedgeProhibited"] = hedge_prohibited
        if interest_rate is not UNSET:
            field_dict["interestRate"] = interest_rate
        if margin_call is not UNSET:
            field_dict["marginCall"] = margin_call
        if margin_controlling_type is not UNSET:
            field_dict["marginControllingType"] = margin_controlling_type
        if margin_mode is not UNSET:
            field_dict["marginMode"] = margin_mode
        if margin_stopout is not UNSET:
            field_dict["marginStopout"] = margin_stopout
        if max_positions is not UNSET:
            field_dict["maxPositions"] = max_positions
        if max_securities is not UNSET:
            field_dict["maxSecurities"] = max_securities
        if news_mode is not UNSET:
            field_dict["newsMode"] = news_mode
        if otp_mode is not UNSET:
            field_dict["otpMode"] = otp_mode
        if reports is not UNSET:
            field_dict["reports"] = reports
        if sec_margins_total is not UNSET:
            field_dict["secMarginsTotal"] = sec_margins_total
        if signature is not UNSET:
            field_dict["signature"] = signature
        if stopout_skip_hedged is not UNSET:
            field_dict["stopoutSkipHedged"] = stopout_skip_hedged
        if support_email is not UNSET:
            field_dict["supportEmail"] = support_email
        if support_page is not UNSET:
            field_dict["supportPage"] = support_page
        if timeout is not UNSET:
            field_dict["timeout"] = timeout
        if use_swap is not UNSET:
            field_dict["useSwap"] = use_swap

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        archive_max_balance = d.pop("archiveMaxBalance", UNSET)

        archive_pending_period = d.pop("archivePendingPeriod", UNSET)

        archive_period = d.pop("archivePeriod", UNSET)

        check_ie_prices = d.pop("checkIEPrices", UNSET)

        close_fifo = d.pop("closeFIFO", UNSET)

        close_reopen = d.pop("closeReopen", UNSET)

        def _parse_company(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        company = _parse_company(d.pop("company", UNSET))


        copies = d.pop("copies", UNSET)

        credit = d.pop("credit", UNSET)

        def _parse_currency(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency = _parse_currency(d.pop("currency", UNSET))


        default_deposit = d.pop("defaultDeposit", UNSET)

        default_leverage = d.pop("defaultLeverage", UNSET)

        enable = d.pop("enable", UNSET)

        def _parse_group(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        group = _parse_group(d.pop("group", UNSET))


        group_rights = d.pop("groupRights", UNSET)

        hedge_large_leg = d.pop("hedgeLargeLeg", UNSET)

        hedge_prohibited = d.pop("hedgeProhibited", UNSET)

        interest_rate = d.pop("interestRate", UNSET)

        margin_call = d.pop("marginCall", UNSET)

        _margin_controlling_type = d.pop("marginControllingType", UNSET)
        margin_controlling_type: MarginControllingType | Unset
        if isinstance(_margin_controlling_type,  Unset):
            margin_controlling_type = UNSET
        else:
            margin_controlling_type = MarginControllingType(_margin_controlling_type)




        _margin_mode = d.pop("marginMode", UNSET)
        margin_mode: MarginMode | Unset
        if isinstance(_margin_mode,  Unset):
            margin_mode = UNSET
        else:
            margin_mode = MarginMode(_margin_mode)




        margin_stopout = d.pop("marginStopout", UNSET)

        max_positions = d.pop("maxPositions", UNSET)

        max_securities = d.pop("maxSecurities", UNSET)

        _news_mode = d.pop("newsMode", UNSET)
        news_mode: NewsMode | Unset
        if isinstance(_news_mode,  Unset):
            news_mode = UNSET
        else:
            news_mode = NewsMode(_news_mode)




        _otp_mode = d.pop("otpMode", UNSET)
        otp_mode: OTPMode | Unset
        if isinstance(_otp_mode,  Unset):
            otp_mode = UNSET
        else:
            otp_mode = OTPMode(_otp_mode)




        reports = d.pop("reports", UNSET)

        sec_margins_total = d.pop("secMarginsTotal", UNSET)

        def _parse_signature(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        signature = _parse_signature(d.pop("signature", UNSET))


        stopout_skip_hedged = d.pop("stopoutSkipHedged", UNSET)

        def _parse_support_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        support_email = _parse_support_email(d.pop("supportEmail", UNSET))


        def _parse_support_page(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        support_page = _parse_support_page(d.pop("supportPage", UNSET))


        timeout = d.pop("timeout", UNSET)

        use_swap = d.pop("useSwap", UNSET)

        mt4_group = cls(
            archive_max_balance=archive_max_balance,
            archive_pending_period=archive_pending_period,
            archive_period=archive_period,
            check_ie_prices=check_ie_prices,
            close_fifo=close_fifo,
            close_reopen=close_reopen,
            company=company,
            copies=copies,
            credit=credit,
            currency=currency,
            default_deposit=default_deposit,
            default_leverage=default_leverage,
            enable=enable,
            group=group,
            group_rights=group_rights,
            hedge_large_leg=hedge_large_leg,
            hedge_prohibited=hedge_prohibited,
            interest_rate=interest_rate,
            margin_call=margin_call,
            margin_controlling_type=margin_controlling_type,
            margin_mode=margin_mode,
            margin_stopout=margin_stopout,
            max_positions=max_positions,
            max_securities=max_securities,
            news_mode=news_mode,
            otp_mode=otp_mode,
            reports=reports,
            sec_margins_total=sec_margins_total,
            signature=signature,
            stopout_skip_hedged=stopout_skip_hedged,
            support_email=support_email,
            support_page=support_page,
            timeout=timeout,
            use_swap=use_swap,
        )

        return mt4_group

