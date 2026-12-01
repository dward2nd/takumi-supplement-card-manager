"""UOB One cashback — two quotas: the bonus tiers per calendar month, 1% per statement cycle.

deterministic + idempotent — declarations and pure functions only.

Terms read from https://www.uob.co.th/personal/credit-cards/cash-back/one-cash-back-credit-card.page
on 2026-09-28:

  10% — BTS via LINE Pay or Rabbit Rewards packages, MRT Blue & Purple lines
        (tap-to-pay at the gate), Café Amazon
   5% — 7-Eleven and ALL ONLINE, Grab, Watsons (and Watsons online)
        ฿500 of credit a month for 10% and 5% together, counted by post date,
        credited on the last day of the month
   1% — everything else not excluded; ฿2,000 a statement cycle, credited in
        the cycle

**2027 terms** (reference 27CA93; PDF dated 25 Nov 2026, read 2026-12-01 from
https://www.uob.co.th/assets/web-resources/pdf/personal/credit-cards/cash-back/one-cash-back-credit-card/uob-one-cvp-2027-th.pdf),
for spend *posted* 1 Jan – 31 Dec 2027:

   3% — the same places as 2026's 10% (BTS via LINE Pay or Rabbit Rewards
        packages, MRT Blue & Purple tap-to-pay, Café Amazon)
   2% — the same places as 2026's 5% (7-Eleven and ALL ONLINE, Grab, Watsons)
        ฿500 of credit a month for 3% and 2% together, per card account
   1% — unchanged, ฿2,000 a statement cycle
   none — new exclusions: TrueMoney Wallet; public transport and tolls (MCC
        4111 bar BTS/MRT, 4112, 4131, 4784); government services (MCC 9222,
        9311, 9399, 9402, 9405); MCC 5199, which takes in Makro PRO as well as
        Makro stores, in any channel. They live in uob-one-2027.yaml as
        `rate: 0` tiers. What changed is listed on UOBOneBonus2027.changes.

Two caps, two periods, so the Bureau keeps two rows a month:
`2026M9 — UOB One cb 10%/5%` (1–30 Sep) and `2026M9 — UOB One cb 1%` (the
cycle closing 25 Sep). Both caps are shared by everyone on the account and
split first come, first served (user, 2026-09-28). Once the ฿500 is used up,
the month's remaining 10%/5% spend earns 1% instead (user, 2026-09-28): such
a row is marked `% cb` 1%, and the 1% quota counts it from that mark.

Which tier a row falls in is not decided here: it comes from the card's
promotion YAML (`uob-one-2026.yaml`, `uob-one-2027.yaml` in
`scripts/repositories/promotions/`) through `lib.promotions.classify`, the
same classifier /add-transaction uses, asked about the row's **posting date**
(UOB's terms change by posting date: a charge of 31 Dec 2026 posted 2 Jan 2027
earns the 2027 rate). /add-transaction classifies by the transaction date, so
the sync corrects such a row's `% cb`. This module adds only what the
classifier can't see: the pooled caps, and which period a row counts in.

**UOB counts by posting date, and rounds per line** (reproduced to the satang
from the Aug/Sep 2026 statements; user, 2026-09-28: the household's credits
follow the same rules):
  - 1%: rows posted from the previous statement date to the day before this
    one; anything posted *on* the statement date counts in the next cycle —
    installment terms included, which post on it (user's catch, 2026-09-28:
    reproduces Jul/Aug/Sep 2026 to the satang; August's new 2C2P *SHOPEE 01/10
    ฿1,032.60 earned its 1% in September).
  - 10%/5%: rows posted from the previous month's last day to the day before
    this month's last day; spend posted on a month's last day counts next month.
The posting date is the row's `Process Date` (stamped by /record-statement
from the statement's POST column), or, until the statement comes, the next
working day (`lib.bill_cycle.posting_date`).
"""

from __future__ import annotations

import datetime as dt
import re
from decimal import ROUND_HALF_UP, Decimal
from typing import Any, ClassVar

from .. import bill_cycle, promotions
from .base import SATANG, Rule, Tx, TxCredit, cycle_billed_on
from .capped import CreditCapPromotion

# Makro in-store earns nothing on UOB One (bank's 1% exclusion list); the YAML's
# catch-all 1% tier doesn't know that. Makro PRO online (`MAKRO.PRO`) earns.
_MAKRO_IN_STORE = re.compile(r"^MAKRO_")
BASE_RATE = Decimal("0.01")
BONUS_2026 = frozenset({Decimal("0.1"), Decimal("0.05")})
BONUS_2027 = frozenset({Decimal("0.03"), Decimal("0.02")})
_DAY = dt.timedelta(days=1)


def posted_on(tx: Tx) -> dt.date:
    """When the row posted: its `Process Date`, else the issuer's inferred posting."""
    return bill_cycle.posting_date(tx.card or "UOB One", tx.day, tx.name, tx.posted)


def in_statement_cycle(tx: Tx, previous_bc: dt.date, bc: dt.date) -> bool:
    """Does `tx` count in the cycle closing on `bc`? Posted from the previous
    statement date up to the day before this one. No exceptions: an installment
    term posts on the statement date, so it counts in the next cycle. Shared by
    the 1% quota and the household's per-cycle credits (lib.crediting.uob_one)."""
    return previous_bc <= posted_on(tx) < bc


def in_month(tx: Tx, month_start: dt.date) -> bool:
    """Does `tx` count in the month starting `month_start`? Posted from the previous
    month's last day up to the day before this month's last day."""
    last = (month_start + dt.timedelta(days=32)).replace(day=1) - _DAY
    return month_start - _DAY <= posted_on(tx) < last


class _UOBOne(CreditCapPromotion):
    code = "UOB One"
    title = "UOB One cashback"
    cards = ("UOB One",)
    campaign = (dt.date(2026, 1, 1), dt.date(2026, 12, 31))  # uob-one-2026.yaml
    source_url = "https://www.uob.co.th/personal/credit-cards/cash-back/one-cash-back-credit-card.page"
    tiers: ClassVar[frozenset[Decimal]]

    ladder_title = "Cashback tiers"
    ladder_header = ("Where", "Cashback")

    def rate(self, tx: Tx) -> Decimal | None:
        if _MAKRO_IN_STORE.match(tx.merchant) or promotions.looks_wallet_top_up(tx.merchant):
            return None
        tier = self._tier(tx)
        return tier if tier in self.tiers else None

    def _tier(self, tx: Tx) -> Decimal | None:
        """The row's tier under the terms in force on its posting date."""
        c = promotions.classify(self.cards[0], posted_on(tx), tx.name)
        return None if c.cashback_percent is None else Decimal(str(c.cashback_percent))

    # UOB counts by posting date, so a row's place is settled by it: an edit or a
    # statement that moves it unlinks it from the old period.
    authoritative_period = True

    def line_credit(self, tx: Tx, rate: Decimal) -> Decimal:
        """UOB rounds each line's cashback to the satang (half up)."""
        return (rate * tx.amount).quantize(SATANG, rounding=ROUND_HALF_UP)

    def adjustment_for(self, holder: str, adjustments: list[Tx]) -> Decimal:
        """A carry-forward leg carrying `% cb` in this quota's tiers moves cashback
        between periods: e.g. Nuta's `[ยอดยกมาจากรอบ 2026-08]` −฿231 at 1%, whose
        ฿2.31 already reached her in August's credit although UOB pays it in
        September (user, 2026-09-28: the bank's view stays in the share, the
        holder's net goes to the tracker and the ledger credit)."""
        return sum((t.amount * t.cb for t in adjustments
                    if t.holder == holder and t.cb is not None and t.cb in self.tiers), Decimal(0))


class UOBOneBonus(_UOBOne):
    name_pattern = r"\bUOB One cb 10%/5%"
    headline = "10%/5%"
    tiers = BONUS_2026
    cap = Decimal(500)

    # The Bureau row keeps the calendar month's dates (1–30 Sep); the rows in it
    # are those *posted* 31 Aug–29 Sep.
    def covers(self, start: dt.date, end: dt.date, tx: Tx) -> bool:
        return in_month(tx, start.replace(day=1))

    def candidate_filter(self, start: dt.date, end: dt.date) -> list[dict]:
        # Posting trails the transaction by days, never precedes it.
        return [{"property": "Transaction Datetime", "date": {"on_or_after": (start - 10 * _DAY).isoformat()}},
                {"property": "Transaction Datetime", "date": {"on_or_before": end.isoformat()}}]

    def period_for(self, tx: Tx) -> tuple[dt.date, dt.date] | None:
        return self._month(posted_on(tx) + _DAY)   # a month's last day belongs to the next

    def expected(self, r: TxCredit) -> dict[str, Any]:
        """Inside the ฿500: the row's own rate. Wholly past it: 1% (the bank drops
        the rest of the month to the base rate). The row the cap runs out on is
        left unset, like any boundary row."""
        if r.counted == r.tx.amount:
            return {"cashback_percent": self.rate(r.tx)}
        return {"cashback_percent": BASE_RATE if r.counted == 0 else None}

    ladder_rows = (
        ("BTS via LINE Pay or Rabbit Rewards packages; MRT Blue & Purple (tap-to-pay at the gate); "
         "Café Amazon", "10%"),
        ("7-Eleven and ALL ONLINE; Grab; Watsons and Watsons online", "5%"),
        ("Cap", "฿500 a calendar month, 10% and 5% together, per account"),
        ("Past the cap", "the rest of the month's 10%/5% spend earns 1%"),
    )
    inclusions = (
        "Counted per calendar month by the bank's post date; Notion uses Transaction Datetime, "
        "so a charge posted a day or two later can land in the next month.",
        "Paying through an e-wallet earns 1%, not these tiers (BTS via LINE Pay is the exception). "
        "TrueMoney at 7-Eleven (TMN 7-11) is therefore 1%.",
        "Everyone on the account shares the ฿500 (Takumi's card and the supplements).",
    )
    rules = (
        Rule("Utility bills (MCC 4900) and top-ups into an e-wallet — no cashback at all since 1 Jan 2025"),
        Rule("Refunds in the same month are deducted from the month's cashback"),
    )
    crediting = (
        "On the last day of each month (next working day if it's a holiday), for the month's spend.",
        "Spend posted on the last day of the month is counted in the next month.",
    )


class UOBOneBonus2027(UOBOneBonus):
    """The 2027 terms' bonus tiers: 3%/2%, the same ฿500 a month, counted and
    credited as in 2026. `2027M1 — UOB One cb 3%/2%` onwards."""
    name_pattern = r"\bUOB One cb 3%/2%"
    headline = "3%/2%"
    campaign = (dt.date(2027, 1, 1), dt.date(2027, 12, 31))  # uob-one-2027.yaml
    source_url = ("https://www.uob.co.th/assets/web-resources/pdf/personal/credit-cards/cash-back/"
                  "one-cash-back-credit-card/uob-one-cvp-2027-th.pdf")
    # A row posted on 31 Dec 2026 counts in January (a month's last day belongs to
    # the next), at the 2026 rate it posted under.
    tiers = BONUS_2027 | BONUS_2026

    ladder_rows = (
        ("BTS via LINE Pay or Rabbit Rewards packages; MRT Blue & Purple (tap-to-pay at the gate); "
         "Café Amazon", "3%"),
        ("7-Eleven and ALL ONLINE; Grab; Watsons and Watsons online", "2%"),
        ("Cap", "฿500 a calendar month, 3% and 2% together, per card account"),
        ("Past the cap", "the rest of the month's 3%/2% spend earns 1% (the household's 2026 reading, kept)"),
    )
    inclusions = (
        "Counted per calendar month by the bank's post date (31 Dec 2026 – 30 Jan 2027 for January).",
        "Domestic spend only.",
        "Everyone on the account shares the ฿500 (Takumi's card and the supplements).",
    )
    rules = (
        Rule("TrueMoney Wallet, from 1 Jan 2027: `TMN 7-11` and every other `TMN` charge earn nothing "
             "(1% in 2026)"),
        Rule("Public transport and tolls other than BTS and MRT (MCC 4111, 4112, 4131, 4784): the Airport "
             "Rail Link, SRT Red Line, expressways"),
        Rule("Government services (MCC 9222, 9311, 9399, 9402, 9405)"),
        Rule("Makro PRO and Makro stores (MCC 5199), any channel; utility bills (MCC 4900) and e-wallet "
             "top-ups (MCC 6540) as before"),
        Rule("Refunds are deducted from the cashback; a refund in a later cycle comes off the next cycle's"),
    )

    predecessor = "UOB One 10%/5% (2026)"
    changes = (
        "Rates: 10% → 3% at BTS (LINE Pay fares, Rabbit Rewards packages), MRT Blue/Purple and Café Amazon; "
        "5% → 2% at 7-Eleven / ALL ONLINE, Grab and Watsons. The 1% base is unchanged.",
        "Cap: still ฿500 a month for the two bonus tiers together, now worded per card account (2026: per "
        "cardmember, 500 บาท/สมาชิกบัตร); the household already pooled it per account.",
        "TrueMoney Wallet: 2026 paid 1% on TrueMoney spend (`TMN 7-11` fell through to 1%); 2027 pays nothing.",
        "Public transport and tolls (MCC 4111 bar BTS/MRT, 4112, 4131, 4784): 2026 paid 1% (SRT Red Line, "
        "Airport Rail Link); 2027 pays nothing.",
        "Government services (MCC 9222/9311/9399/9402/9405): not on 2026's exclusion list; 2027 pays nothing.",
        "Makro: 2026 excluded Makro stores only (Makro PRO online earned 1%); 2027 excludes MCC 5199, Makro PRO "
        "and every Makro store, in any channel.",
        "The 1% exclusion list now names LTF and RMF beside funds and unit-linked insurance.",
        "Refunds: the 2027 terms state only the per-cycle deduction; 2026's page also deducted 10%/5% refunds "
        "per month.",
        "Unchanged: counting by posting date; bonus credited on the month's last day (next business day), with "
        "last-day postings counted next month; 1% credited in the cycle, with statement-date postings counted "
        "next cycle; bonus tiers domestic only; PayAnything 1% to ฿100,000 a cycle; Pay Bills 1% except "
        "MEA/PEA/MWA; supplements pooled with the primary.",
    )


class UOBOneBase(_UOBOne):
    name_pattern = r"\bUOB One cb 1%(?!\d)"
    headline = "1%"
    period_basis = "bill_cycle"
    tiers = frozenset({BASE_RATE})
    cap = Decimal(2_000)
    # One class for both years: the 1% quota, its cap and its counting didn't change,
    # and the cycle closing 25 Jan 2027 straddles the switch. Which rows earn 1%
    # does change (TrueMoney, transport, Makro PRO): the YAML of the row's posting
    # date decides, through `_tier`.
    campaign = (dt.date(2026, 1, 1), dt.date(2027, 12, 31))  # uob-one-2026.yaml + uob-one-2027.yaml

    # Start = the previous statement date, End = the day before this one: the
    # Bureau row's dates are the posting window itself.
    def covers(self, start: dt.date, end: dt.date, tx: Tx) -> bool:
        return in_statement_cycle(tx, start, cycle_billed_on(end))

    def candidate_filter(self, start: dt.date, end: dt.date) -> list[dict]:
        # Billed on this cycle, or on the last one but posted on its statement date.
        return [{"or": [{"property": "Bill Cycle Date", "date": {"equals": start.isoformat()}},
                        {"property": "Bill Cycle Date", "date": {"equals": cycle_billed_on(end).isoformat()}}]}]

    def period_for(self, tx: Tx) -> tuple[dt.date, dt.date] | None:
        pattern = bill_cycle.pattern_for_card(tx.card or "UOB One")
        bc, _ = pattern.active(posted_on(tx) + _DAY)   # the first statement date after it posted
        previous, _ = pattern.closed(bc)
        return self._clip_cycle(previous, bc - _DAY)

    def rate(self, tx: Tx) -> Decimal | None:
        """1% rows, plus 10%/5% rows that ran past the month's ฿500 and are marked
        `% cb` 1% (UOBOneBonus.expected asks for that mark)."""
        if super().rate(tx) is not None:
            return BASE_RATE
        overflowed = self._tier(tx) in BONUS_2026 | BONUS_2027 and tx.cb == BASE_RATE
        return BASE_RATE if overflowed and not _MAKRO_IN_STORE.match(tx.merchant) else None

    ladder_rows = (
        ("Everything else that isn't excluded, including e-wallet payments and each billed "
         "installment term", "1%"),
        ("10%/5% (3%/2% from 2027) spend past that month's ฿500 cap (marked `% cb` 1%)", "1%"),
        ("Cap", "฿2,000 a statement cycle, per account"),
    )
    inclusions = (
        "Counted per statement cycle: rows whose Bill Cycle Date is the cycle's close.",
        "Everyone on the account shares the ฿2,000 (Takumi's card and the supplements).",
        "UOB PayAnything earns 1% on up to ฿100,000 a cycle; UOB Pay Bills earns 1% (except "
        "MEA/PEA electricity and MWA water).",
    )
    rules = (
        Rule("Funds, unit-linked insurance, unbilled installment balances, cash advances, "
             "Fund Transfer, currency exchange"),
        Rule("Petrol stations and Makro in-store (Makro PRO online still earns)"),
        Rule("MEA/PEA electricity and MWA water bills; utility bills and anything under MCC 4900; "
             "top-ups into an e-wallet"),
        Rule("Posted from 1 Jan 2027 (uob-one-2027.yaml): TrueMoney Wallet; public transport and tolls bar "
             "BTS/MRT (MCC 4111/4112/4131/4784); government services (MCC 9222/9311/9399/9402/9405); "
             "Makro PRO as well as Makro stores (MCC 5199); LTF and RMF"),
        Rule("Baht charges at foreign merchants or foreign-registered sites"),
        Rule("Interest, fees and penalties; cancelled charges; business spend; spend over twice "
             "the credit limit; UOB i-Plan at participating schools"),
    )
    crediting = (
        "Within the statement cycle, on the statement.",
        "Spend posted on the statement date is counted in the next cycle.",
        "Refunds in the same cycle are deducted; a refund in a later cycle comes off that cycle's "
        "cashback.",
    )
