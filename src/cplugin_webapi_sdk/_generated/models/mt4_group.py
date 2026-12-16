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

if TYPE_CHECKING:
  from ..models.mt4_group_margin import MT4GroupMargin
  from ..models.mt4_group_sec import MT4GroupSec





T = TypeVar("T", bound="MT4Group")



@_attrs_define
class MT4Group:
    """ Trading group configuration: margin, leverage, rights, news settings and the full
    platform record, including the mail-server settings, the path template, the securities
    hash, the reserved blocks and the nested MT4Group.SecGroups/MT4Group.SecMargins
    tables. Enums are returned as their names, and `GroupRights` is a flags string
    holding the names of the set bits.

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
            news_languages (list[int] | None | Unset): News language ids delivered to the group (fixed 8-slot platform
                array)
            news_languages_total (int | Unset): Number of news languages in use
            news_mode (NewsMode | Unset):
            otp_mode (OTPMode | Unset):
            reports (int | Unset): 0 = statements disabled, non-zero = nightly statements enabled
            reserved (list[int] | None | Unset): Platform reserved block
            sec_groups (list[MT4GroupSec] | None | Unset): 32 per-security-group overrides (index = symbol security group)
            sec_margins (list[MT4GroupMargin] | None | Unset): 128 per-symbol margin and swap overrides (unused slots are
                all-zero rows)
            sec_margins_total (int | Unset): Count of special securities settings (SecMargins) in use
            securities_hash (None | str | Unset): Platform hash of the group's security settings (bookkeeping value)
            signature (None | str | Unset): Statement signature line
            smtp_login (None | str | Unset): SMTP account login used for statement mail
            smtp_password (None | str | Unset): SMTP account password used for statement mail
            smtp_server (None | str | Unset): SMTP server used for statement mail (host name or address)
            stopout_skip_hedged (int | Unset): 0 = include hedged accounts in stop-out checks, non-zero = skip them
            support_email (None | str | Unset): Support email shown to clients
            support_page (None | str | Unset): Support page URL shown to clients
            templates (None | str | Unset): Statement template path on the trade server
            timeout (int | Unset): Trade confirmation timeout, seconds
            unused_rights (list[int] | None | Unset): Unused rights block kept for wire compatibility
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
    news_languages: list[int] | None | Unset = UNSET
    news_languages_total: int | Unset = UNSET
    news_mode: NewsMode | Unset = UNSET
    otp_mode: OTPMode | Unset = UNSET
    reports: int | Unset = UNSET
    reserved: list[int] | None | Unset = UNSET
    sec_groups: list[MT4GroupSec] | None | Unset = UNSET
    sec_margins: list[MT4GroupMargin] | None | Unset = UNSET
    sec_margins_total: int | Unset = UNSET
    securities_hash: None | str | Unset = UNSET
    signature: None | str | Unset = UNSET
    smtp_login: None | str | Unset = UNSET
    smtp_password: None | str | Unset = UNSET
    smtp_server: None | str | Unset = UNSET
    stopout_skip_hedged: int | Unset = UNSET
    support_email: None | str | Unset = UNSET
    support_page: None | str | Unset = UNSET
    templates: None | str | Unset = UNSET
    timeout: int | Unset = UNSET
    unused_rights: list[int] | None | Unset = UNSET
    use_swap: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.mt4_group_margin import MT4GroupMargin
        from ..models.mt4_group_sec import MT4GroupSec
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

        news_languages: list[int] | None | Unset
        if isinstance(self.news_languages, Unset):
            news_languages = UNSET
        elif isinstance(self.news_languages, list):
            news_languages = self.news_languages


        else:
            news_languages = self.news_languages

        news_languages_total = self.news_languages_total

        news_mode: str | Unset = UNSET
        if not isinstance(self.news_mode, Unset):
            news_mode = self.news_mode.value


        otp_mode: str | Unset = UNSET
        if not isinstance(self.otp_mode, Unset):
            otp_mode = self.otp_mode.value


        reports = self.reports

        reserved: list[int] | None | Unset
        if isinstance(self.reserved, Unset):
            reserved = UNSET
        elif isinstance(self.reserved, list):
            reserved = self.reserved


        else:
            reserved = self.reserved

        sec_groups: list[dict[str, Any]] | None | Unset
        if isinstance(self.sec_groups, Unset):
            sec_groups = UNSET
        elif isinstance(self.sec_groups, list):
            sec_groups = []
            for sec_groups_type_0_item_data in self.sec_groups:
                sec_groups_type_0_item = sec_groups_type_0_item_data.to_dict()
                sec_groups.append(sec_groups_type_0_item)


        else:
            sec_groups = self.sec_groups

        sec_margins: list[dict[str, Any]] | None | Unset
        if isinstance(self.sec_margins, Unset):
            sec_margins = UNSET
        elif isinstance(self.sec_margins, list):
            sec_margins = []
            for sec_margins_type_0_item_data in self.sec_margins:
                sec_margins_type_0_item = sec_margins_type_0_item_data.to_dict()
                sec_margins.append(sec_margins_type_0_item)


        else:
            sec_margins = self.sec_margins

        sec_margins_total = self.sec_margins_total

        securities_hash: None | str | Unset
        if isinstance(self.securities_hash, Unset):
            securities_hash = UNSET
        else:
            securities_hash = self.securities_hash

        signature: None | str | Unset
        if isinstance(self.signature, Unset):
            signature = UNSET
        else:
            signature = self.signature

        smtp_login: None | str | Unset
        if isinstance(self.smtp_login, Unset):
            smtp_login = UNSET
        else:
            smtp_login = self.smtp_login

        smtp_password: None | str | Unset
        if isinstance(self.smtp_password, Unset):
            smtp_password = UNSET
        else:
            smtp_password = self.smtp_password

        smtp_server: None | str | Unset
        if isinstance(self.smtp_server, Unset):
            smtp_server = UNSET
        else:
            smtp_server = self.smtp_server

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

        templates: None | str | Unset
        if isinstance(self.templates, Unset):
            templates = UNSET
        else:
            templates = self.templates

        timeout = self.timeout

        unused_rights: list[int] | None | Unset
        if isinstance(self.unused_rights, Unset):
            unused_rights = UNSET
        elif isinstance(self.unused_rights, list):
            unused_rights = self.unused_rights


        else:
            unused_rights = self.unused_rights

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
        if news_languages is not UNSET:
            field_dict["newsLanguages"] = news_languages
        if news_languages_total is not UNSET:
            field_dict["newsLanguagesTotal"] = news_languages_total
        if news_mode is not UNSET:
            field_dict["newsMode"] = news_mode
        if otp_mode is not UNSET:
            field_dict["otpMode"] = otp_mode
        if reports is not UNSET:
            field_dict["reports"] = reports
        if reserved is not UNSET:
            field_dict["reserved"] = reserved
        if sec_groups is not UNSET:
            field_dict["secGroups"] = sec_groups
        if sec_margins is not UNSET:
            field_dict["secMargins"] = sec_margins
        if sec_margins_total is not UNSET:
            field_dict["secMarginsTotal"] = sec_margins_total
        if securities_hash is not UNSET:
            field_dict["securitiesHash"] = securities_hash
        if signature is not UNSET:
            field_dict["signature"] = signature
        if smtp_login is not UNSET:
            field_dict["smtpLogin"] = smtp_login
        if smtp_password is not UNSET:
            field_dict["smtpPassword"] = smtp_password
        if smtp_server is not UNSET:
            field_dict["smtpServer"] = smtp_server
        if stopout_skip_hedged is not UNSET:
            field_dict["stopoutSkipHedged"] = stopout_skip_hedged
        if support_email is not UNSET:
            field_dict["supportEmail"] = support_email
        if support_page is not UNSET:
            field_dict["supportPage"] = support_page
        if templates is not UNSET:
            field_dict["templates"] = templates
        if timeout is not UNSET:
            field_dict["timeout"] = timeout
        if unused_rights is not UNSET:
            field_dict["unusedRights"] = unused_rights
        if use_swap is not UNSET:
            field_dict["useSwap"] = use_swap

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.mt4_group_margin import MT4GroupMargin
        from ..models.mt4_group_sec import MT4GroupSec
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

        def _parse_news_languages(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                news_languages_type_0 = cast(list[int], data)

                return news_languages_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        news_languages = _parse_news_languages(d.pop("newsLanguages", UNSET))


        news_languages_total = d.pop("newsLanguagesTotal", UNSET)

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

        def _parse_reserved(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                reserved_type_0 = cast(list[int], data)

                return reserved_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        reserved = _parse_reserved(d.pop("reserved", UNSET))


        def _parse_sec_groups(data: object) -> list[MT4GroupSec] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                sec_groups_type_0 = []
                _sec_groups_type_0 = data
                for sec_groups_type_0_item_data in (_sec_groups_type_0):
                    sec_groups_type_0_item = MT4GroupSec.from_dict(sec_groups_type_0_item_data)



                    sec_groups_type_0.append(sec_groups_type_0_item)

                return sec_groups_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MT4GroupSec] | None | Unset, data)

        sec_groups = _parse_sec_groups(d.pop("secGroups", UNSET))


        def _parse_sec_margins(data: object) -> list[MT4GroupMargin] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                sec_margins_type_0 = []
                _sec_margins_type_0 = data
                for sec_margins_type_0_item_data in (_sec_margins_type_0):
                    sec_margins_type_0_item = MT4GroupMargin.from_dict(sec_margins_type_0_item_data)



                    sec_margins_type_0.append(sec_margins_type_0_item)

                return sec_margins_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MT4GroupMargin] | None | Unset, data)

        sec_margins = _parse_sec_margins(d.pop("secMargins", UNSET))


        sec_margins_total = d.pop("secMarginsTotal", UNSET)

        def _parse_securities_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        securities_hash = _parse_securities_hash(d.pop("securitiesHash", UNSET))


        def _parse_signature(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        signature = _parse_signature(d.pop("signature", UNSET))


        def _parse_smtp_login(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        smtp_login = _parse_smtp_login(d.pop("smtpLogin", UNSET))


        def _parse_smtp_password(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        smtp_password = _parse_smtp_password(d.pop("smtpPassword", UNSET))


        def _parse_smtp_server(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        smtp_server = _parse_smtp_server(d.pop("smtpServer", UNSET))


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


        def _parse_templates(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        templates = _parse_templates(d.pop("templates", UNSET))


        timeout = d.pop("timeout", UNSET)

        def _parse_unused_rights(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                unused_rights_type_0 = cast(list[int], data)

                return unused_rights_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        unused_rights = _parse_unused_rights(d.pop("unusedRights", UNSET))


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
            news_languages=news_languages,
            news_languages_total=news_languages_total,
            news_mode=news_mode,
            otp_mode=otp_mode,
            reports=reports,
            reserved=reserved,
            sec_groups=sec_groups,
            sec_margins=sec_margins,
            sec_margins_total=sec_margins_total,
            securities_hash=securities_hash,
            signature=signature,
            smtp_login=smtp_login,
            smtp_password=smtp_password,
            smtp_server=smtp_server,
            stopout_skip_hedged=stopout_skip_hedged,
            support_email=support_email,
            support_page=support_page,
            templates=templates,
            timeout=timeout,
            unused_rights=unused_rights,
            use_swap=use_swap,
        )

        return mt4_group

