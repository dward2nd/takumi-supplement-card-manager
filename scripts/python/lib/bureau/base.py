"""BasePromotion — the contract every Promotion Bureau campaign implements.

deterministic + idempotent — pure functions of the transactions handed in.

Bank campaigns differ too much for one schema, so the payout *shape* is a
class too:

  BasePromotion            identity, matching, screening, the FCFS walk, the page
  ├── CashbackPromotion    baht shares, trackers, the `% cb` rule
  │   ├── LadderPromotion      (ladder.py) tranches of pooled spend — NW3, EPW538, ON3 …
  │   └── CreditCapPromotion   (capped.py) a per-row rate until a credit cap — UOB One
  │       └── SlipCreditPromotion  (slips.py) a fixed credit per slip until a cap — SUP1, PTT2, IS3
  │   └── InstantDiscountPromotion (instant.py) a discount taken off the charge itself — UnionPay QR
  ├── UOBWorldBonus        (uob_world.py) a points quota
  └── DrawRightsPromotion  (rights.py) lucky-draw rights per slip, up to a monthly count — BTS

and each campaign subclasses its shape, stating the bank's terms in code:
code, title, cards, campaign, source_url; what counts (`qualifies`, `rules`);
the payout; and the page text. `screen` and `summary_blocks` read the same
`rules`, so the page and the screening can't drift apart.

A refund counts too, as the charge it gives back: `allocate` nets it off its
holder's own charge before the shape's `split` (`net_refunds`).
"""

from __future__ import annotations

import datetime as dt
import re
from abc import ABC, abstractmethod
from collections.abc import Callable
from dataclasses import dataclass, field, replace
from decimal import ROUND_DOWN, Decimal
from itertools import groupby
from typing import Any, ClassVar

from .. import card_repo
from .. import notion_blocks as nb
from ..bill_cycle import cycle_for_month, pattern_for_card
from ..ledger import CANCELLED_PREFIX_RE, PRIMARY_PREFIX, is_refund_row

ELIGIBLE, UNCERTAIN, EXCLUDED = "eligible", "uncertain", "excluded"
CASHBACK, POINTS, RIGHTS = "cashback", "points", "rights"   # RIGHTS: lucky-draw entries, no money
SATANG = Decimal("0.01")

# A household prefix that still marks a real card purchase: the friend's share
# of a charge on Takumi's primary card. Any other `[…]` prefix (`[ยกเลิก]`,
# `[ยกยอด…]`, `[เว็บรับหนี้…]`) marks a ledger adjustment, not spend.
_PURCHASE_PREFIX = PRIMARY_PREFIX
_THAI = re.compile(r"[฀-๿]")
# Household ledger entries that start in Latin script: the bank's auto-debit
# payment, and the balance-and-points reset (docs/concepts/ledger-reset.md).
# Thai *inside* a name is no sign: `traveloka เที่ยวบิน …` is a real purchase.
_LATIN_LEDGER_ENTRIES = ("AUTO DEBIT", "RESET ")


def cycle_billed_on(end: dt.date) -> dt.date:
    """The BC date of the statement a cycle quota ending on `end` is billed on.

    A cycle row runs from the previous BC date to the day before this one:
    spend on the BC date itself lands on the next statement (user, 2026-09-28;
    UOB's terms say the same, and the ledger agrees), so its End Date is the
    day before the BC date: `2026M9 — UOB One cb 1%` is 25 Aug–24 Sep, billed 25 Sep.
    """
    return end + dt.timedelta(days=1)


@dataclass(frozen=True)
class Tx:
    id: str
    holder: str
    name: str
    amount: Decimal
    date: str  # `Transaction Datetime` as stored: an ISO date, or a datetime
    cb: Decimal | None = None             # `% cb` as stored (raw fraction)
    multiplier: str | None = None         # the checked multiplier box; None = ×1
    points_used: Decimal | None = None    # `ใช้คะแนน`
    note: str = ""
    card: str = ""                        # the Card relation's title
    bill_cycle: str | None = None         # `Bill Cycle Date`
    posted: str | None = None             # `Process Date`: the statement's posting date, once recorded

    @property
    def when(self) -> tuple:
        """FCFS order key: the day, then untimed rows (order unknown) before timed ones.

        Two rows with an equal key are simultaneous. Give both shares of a split
        charge the same time, or none, so they stay one group.
        """
        day, _, time = self.date.partition("T")
        return (day, bool(time), dt.datetime.fromisoformat(self.date) if time else None)

    @property
    def day(self) -> dt.date:
        return dt.date.fromisoformat(self.date[:10])

    @property
    def merchant(self) -> str:
        """The bank's merchant string, upper-cased, without `[บัตรหลัก]` or `[ยกเลิก]`."""
        return CANCELLED_PREFIX_RE.sub("", self.name.removeprefix(_PURCHASE_PREFIX).strip()).upper()

    @property
    def is_card_purchase(self) -> bool:
        """False for payments, credits, transfers and other ledger entries.

        Card charges carry the bank's Latin-script merchant string; rows the
        household writes itself (`โอนยอดจาก…`, `ชำระ…`, `แลกคะแนน…`) start in Thai,
        with a couple of Latin-led exceptions (`_LATIN_LEDGER_ENTRIES`).
        """
        name = self.name.removeprefix(_PURCHASE_PREFIX).strip()
        return self.amount > 0 and not name.startswith("[") and not _THAI.match(name) \
            and not name.upper().startswith(_LATIN_LEDGER_ENTRIES)

    @property
    def is_refund(self) -> bool:
        """Money a merchant gave back for a charge (`lib.ledger.is_refund_row`)."""
        return is_refund_row({"name": self.name, "amount": float(self.amount)})

    @property
    def as_charge(self) -> Tx:
        """A refund as the charge it gives back: positive, and without `[ยกเลิก]`."""
        primary = self.name.startswith(_PURCHASE_PREFIX)
        name = CANCELLED_PREFIX_RE.sub("", self.name.removeprefix(_PURCHASE_PREFIX).strip())
        return replace(self, name=f"{_PURCHASE_PREFIX} {name}" if primary else name, amount=-self.amount)


@dataclass(frozen=True)
class Rule:
    """One bank exclusion. `label` is the page text; the rest screens a row.

    A row hits when `pattern` matches its merchant string (or `test` returns
    True) and, if `over` is set, its amount is above it. A rule with neither
    `pattern` nor `test` is page-only — the merchant string can't show it.
    """

    label: str
    pattern: str | None = None
    over: Decimal | None = None
    test: Callable[[Tx], bool] | None = None
    level: str = EXCLUDED
    hint: str | None = None  # why an UNCERTAIN hit is only a maybe

    def hits(self, tx: Tx) -> bool:
        if self.pattern is None and self.test is None:
            return False
        if self.over is not None and tx.amount <= self.over:
            return False
        if self.pattern is not None and not re.search(self.pattern, tx.merchant):
            return False
        return self.test is None or self.test(tx)


@dataclass(frozen=True)
class TxCredit:
    tx: Tx
    counted: Decimal  # baht of this row inside the quota
    credit: Decimal   # unrounded baht (0 for a points campaign)


@dataclass
class Allocation:
    pooled: Decimal                 # every counted row's spend, all holders
    counted: Decimal                # the part inside the quota
    credit: Decimal                 # what the bank pays in baht (0 for points)
    rows: list[TxCredit]
    shares: dict[str, Decimal]      # per holder, to the satang, summing to `credit`
    boundary: list[TxCredit] = field(default_factory=list)  # the group the quota ends in
    warnings: list[str] = field(default_factory=list)
    rights: dict[str, int] = field(default_factory=dict)    # draw rights per holder (RIGHTS campaigns)


class BasePromotion(ABC):
    code: ClassVar[str]                 # the bank's code or a short name, e.g. "NW3"
    title: ClassVar[str]                # the bank's campaign name
    cards: ClassVar[tuple[str, ...]]    # card titles as in each holder's Cards DB
    campaign: ClassVar[tuple[dt.date, dt.date | None]]  # None = open-ended
    source_url: ClassVar[str]
    headline: ClassVar[str]             # short rate for tracker titles, e.g. "2%"
    icon: ClassVar[str] = "🤑"          # page icon for its Bureau rows and trackers (lib.icons)

    reward: ClassVar[str]               # CASHBACK, POINTS or RIGHTS
    nets_refunds: ClassVar[bool] = True # refunds count, netted off the charge they give back
    period_basis: ClassVar[str] = "transaction_date"  # or "bill_cycle": End = the day before the BC date
    name_pattern: ClassVar[str | None] = None         # regex on the Bureau Name; default: the code

    rules: ClassVar[tuple[Rule, ...]] = ()
    ladder_title: ClassVar[str] = "Cashback ladder"
    ladder_header: ClassVar[tuple[str, str]] = ("Pooled spend in the month", "Cashback")
    ladder_rows: ClassVar[tuple[tuple[str, str], ...]] = ()
    inclusions: ClassVar[tuple[str, ...]] = ()
    crediting: ClassVar[tuple[str, ...]] = ()
    split_text: ClassVar[tuple[str, ...]] = ()           # how the household shares it (page text)

    # How the campaign differs from the one it replaces and the ones it sits next
    # to (user, 2026-11-07, after NW4 quietly moved its crediting from NW3's "30
    # business days" to "60 days"). Written from both campaigns' terms when the
    # campaign is added; shown at the top of its Bureau pages and returned by the
    # sync that writes a page, so the user sees what changed before relying on the
    # old habits. One bullet per difference, each naming the old and the new rule.
    predecessor: ClassVar[str | None] = None             # code of the campaign it replaces, e.g. "NW3"
    related: ClassVar[tuple[str, ...]] = ()              # codes it was compared with besides the predecessor
    changes: ClassVar[tuple[str, ...]] = ()

    @classmethod
    def compared_with(cls) -> tuple[str, ...]:
        """Every campaign `changes` compares this one with, predecessor first."""
        return ((cls.predecessor,) if cls.predecessor else ()) + tuple(cls.related)

    @classmethod
    def changes_report(cls) -> dict[str, Any] | None:
        """`changes` for a sync envelope, or None when the campaign names nothing to compare."""
        if not cls.compared_with():
            return None
        return {"compared_with": list(cls.compared_with()), "changes": list(cls.changes)}

    @classmethod
    def issuer(cls) -> str:
        """Who issues the cards the campaign covers: the cards' `brand` in
        scripts/repositories/cards/ (the Bureau's `Issuer`, user 2026-09-30),
        which splits the Krungsri family into Krungsri Card, First Choice,
        Lotus's Money and Central The 1 (user 2026-10-01). UnionPay QR is
        UnionPay's offer but on KTC cards, so KTC."""
        issuers = {card_repo.by_name(c).brand for c in cls.cards}
        if len(issuers) != 1:
            raise ValueError(f"{cls.__name__}'s cards {cls.cards} span issuers {sorted(issuers)}")
        return issuers.pop()

    # -- matching ---------------------------------------------------------

    @classmethod
    def matches(cls, bureau_name: str, start: dt.date, end: dt.date) -> bool:
        """Does a Bureau row with this Name and period belong to this campaign?"""
        pattern = cls.name_pattern or rf"\b{re.escape(cls.code)}\b"
        return bool(re.search(pattern, bureau_name)) and cls.within_campaign(start, end)

    @classmethod
    def within_campaign(cls, start: dt.date, end: dt.date) -> bool:
        """Does a period with these dates belong to the campaign? A cycle quota keeps
        its true end (the day before its BC date) even when the campaign ends inside
        the cycle, so for one only the start has to fall in the campaign."""
        first, last = cls.campaign
        if last is None:
            return first <= start
        return first <= start and (end <= last or (cls.period_basis == "bill_cycle" and start <= last))

    # -- periods ------------------------------------------------------------
    #
    # Which rows belong to a Bureau row's period. The defaults read the ledger's
    # own dates: the transaction date for a calendar month, the Bill Cycle Date
    # for a statement cycle. A campaign whose bank counts some other way (UOB One
    # counts by posting date) overrides the three together.

    @property
    def authoritative_period(self) -> bool:
        """Does a row outside the period no longer belong to it (so an edit that
        moves it unlinks it)? A calendar month by transaction date isn't: the bank
        may count by posting date, and a link across the boundary can be deliberate."""
        return self.period_basis == "bill_cycle"

    def billed_on(self, end: dt.date) -> dt.date:
        """The BC date of the statement a cycle row ending on `end` names
        (`cycle_billed_on`); AEON's periods end on it (`AEONTransactionDated`)."""
        return cycle_billed_on(end)

    def covers(self, start: dt.date, end: dt.date, tx: Tx) -> bool:
        """Is `tx` in the Bureau row's period `start`–`end`?"""
        if self.period_basis == "bill_cycle":
            first, last = self.campaign
            return (tx.bill_cycle or "")[:10] == cycle_billed_on(end).isoformat() \
                and first <= tx.day and (last is None or tx.day <= last)
        return start <= tx.day <= end

    def candidate_filter(self, start: dt.date, end: dt.date) -> list[dict]:
        """A Notion filter (and-ed with card and link) catching every row `covers`
        might accept — a superset; `covers` decides."""
        if self.period_basis == "bill_cycle":
            return [{"property": "Bill Cycle Date", "date": {"equals": cycle_billed_on(end).isoformat()}}]
        return [{"property": "Transaction Datetime", "date": {"on_or_after": start.isoformat()}},
                {"property": "Transaction Datetime", "date": {"on_or_before": end.isoformat()}}]

    def period_for(self, tx: Tx) -> tuple[dt.date, dt.date] | None:
        """The quota period `tx` falls in, or None outside the campaign.

        Default: the calendar month of the transaction date, or — `period_basis`
        "bill_cycle" — the statement cycle the row is billed on, from the card's
        previous BC date to the day before the row's own (`cycle_billed_on`).
        """
        if self.period_basis == "bill_cycle":
            if not tx.bill_cycle:
                return None
            bc = dt.date.fromisoformat(tx.bill_cycle[:10])
            y, m = (bc.year, bc.month - 1) if bc.month > 1 else (bc.year - 1, 12)
            previous, _ = cycle_for_month(pattern_for_card(tx.card), y, m)
            return self._clip_cycle(previous, bc - dt.timedelta(days=1))
        return self._month(tx.day)

    def _month(self, day: dt.date) -> tuple[dt.date, dt.date] | None:
        """`day`'s calendar month, clipped to the campaign; None when `day` is outside it."""
        first, last = self.campaign
        if day < first or (last is not None and day > last):
            return None
        start = day.replace(day=1)
        return self._clip(start, (start + dt.timedelta(days=32)).replace(day=1) - dt.timedelta(days=1))

    def _clip_cycle(self, start: dt.date, end: dt.date) -> tuple[dt.date, dt.date] | None:
        """A statement cycle's dates, its start clipped to the campaign; its end is
        kept, since the End Date is what names the cycle's BC date (`cycle_billed_on`)."""
        first, last = self.campaign
        start = max(start, first)
        return (start, end) if last is None or start <= last else None

    def _clip(self, start: dt.date, end: dt.date) -> tuple[dt.date, dt.date] | None:
        first, last = self.campaign
        start, end = max(start, first), end if last is None else min(end, last)
        return (start, end) if start <= end else None

    def row_name(self, start: dt.date, end: dt.date) -> str:
        """The Bureau Name for a period: `2026M9 — NW3 cb 2%`, `2026M9 — UOB World ×5`.
        The month is the BC date's for a cycle quota, else the period's first."""
        month = self.billed_on(end) if self.period_basis == "bill_cycle" else start
        kind = " cb" if self.reward == CASHBACK else ""
        return f"{month.year}M{month.month} — {self.code}{kind} {self.headline}"

    # -- rules ------------------------------------------------------------

    def qualifies(self, tx: Tx) -> bool:
        """Is the row the kind of spend this quota counts? Default: any purchase."""
        return True

    def screen(self, tx: Tx) -> tuple[str, str | None]:
        """(level, reason): not a purchase, not counted here, the first rule hit, or ELIGIBLE.

        A refund is screened as the charge it gives back, so it's linked
        wherever that kind of charge counts."""
        if tx.is_refund:
            if not self.nets_refunds:
                return EXCLUDED, f"a refund: {self.code} doesn't net refunds"
            tx = tx.as_charge
        elif not tx.is_card_purchase:
            return EXCLUDED, "not a card purchase (payment, credit, transfer or adjustment)"
        if not self.qualifies(tx):
            return EXCLUDED, f"not counted by {self.code} {self.headline}"
        for rule in self.rules:
            if rule.hits(tx):
                return rule.level, f"{rule.label} — {rule.hint}" if rule.hint else rule.label
        return ELIGIBLE, None

    def see(self, txs: list[Tx]) -> None:
        """Look at the period's rows, linked or not, before any is screened. Default:
        nothing. A per-slip campaign groups a charge split across ledgers into one
        slip here (`SlipCreditPromotion`)."""

    # -- the household split ----------------------------------------------

    def allocate(self, txs: list[Tx]) -> Allocation:
        """Hand the period's reward out first come, first served: the linked
        rows, refunds netted off their charges (`net_refunds`), through the
        shape's `split`."""
        if not self.nets_refunds:
            return self.split([t for t in txs if not t.is_refund])
        net, warnings = self.net_refunds(txs)
        alloc = self.split(net)
        alloc.warnings[:0] = warnings
        return alloc

    @abstractmethod
    def split(self, txs: list[Tx]) -> Allocation:
        """The shape's split of the period's charges (see `_walk`). Refunds are
        already netted: each row's `amount` is what's left of the charge."""

    def net_refunds(self, txs: list[Tx]) -> tuple[list[Tx], list[str]]:
        """(the charges less what was refunded, warnings).

        A refund cancels its own holder's charge on the same card in the
        period, so nobody else's place in the queue moves. It takes, in turn:
        a charge of exactly its amount on or before it (same merchant first,
        latest first); else what's left of that holder's charges on the card,
        same merchant first, then the nearest before it, then after it (the
        bank counts net spend, so a refund of a charge from an earlier period
        comes off this one). A fully refunded charge drops out; a part no
        charge can take isn't netted, and a warning says so.
        """
        charges = sorted((t for t in txs if t.amount > 0), key=lambda t: t.when)
        left = {t.id: t.amount for t in charges}
        warnings: list[str] = []
        for r in sorted((t for t in txs if t.is_refund), key=lambda t: t.when):
            want = -r.amount
            mine = [t for t in charges if t.holder == r.holder and t.card == r.card and left[t.id] > 0]
            exact = [t for t in mine if left[t.id] == want and t.day <= r.day]
            order = sorted(exact or mine, key=lambda t: (
                t.merchant != r.merchant, t.day > r.day, abs((r.day - t.day).days), t.id))
            for t in order:
                take = min(left[t.id], want)
                left[t.id] -= take
                want -= take
                if not want:
                    break
            if want:
                warnings.append(f"{r.holder} {r.date[:10]} refund ฿{-r.amount:,.2f} {r.name}: ฿{want:,.2f} of it "
                                f"has no {r.holder} charge on {r.card or 'the card'} left in the period to "
                                f"come off; not netted")
        return [replace(t, amount=left[t.id]) for t in charges if left[t.id] > 0], warnings

    def _walk(self, txs: list[Tx], take: Callable[[Decimal, Decimal, list[Tx]], list[TxCredit]]
              ) -> tuple[list[TxCredit], list[TxCredit], list[str]]:
        """Walk rows first come, first served by `Transaction Datetime`.

        Rows with the same value count as simultaneous (a shared bill split
        across holders, or date-only rows whose order the ledger can't tell), so
        `take` gets one same-time group at a time, with the pooled spend before
        and after it. The group the quota ends in is returned as the boundary.
        Only its day needs exact order; give that day's rows times to settle it.
        """
        spend = sorted((t for t in txs if t.amount > 0), key=lambda t: t.when)
        rows: list[TxCredit] = []
        boundary: list[TxCredit] = []
        cum = Decimal(0)
        for _, grp in groupby(spend, key=lambda t: t.when):
            grp = list(grp)
            size = sum((t.amount for t in grp), Decimal(0))
            credited = take(cum, cum + size, grp)
            rows += credited
            if any(0 < r.counted < r.tx.amount for r in credited):
                boundary = credited
            cum += size

        warnings = []
        if boundary:
            day = boundary[0].tx.when[0]
            if len({t.when[1] for t in spend if t.when[0] == day}) > 1:
                warnings.append(f"{day} mixes timed and date-only rows and the quota ends that day; "
                                f"the date-only ones are placed first — give them times too")
        return rows, boundary, warnings

    def _allocation(self, rows: list[TxCredit], boundary: list[TxCredit], warnings: list[str], *,
                    credit: Decimal) -> Allocation:
        raw: dict[str, Decimal] = {}
        for r in rows:
            raw[r.tx.holder] = raw.get(r.tx.holder, Decimal(0)) + r.credit
        return Allocation(
            pooled=sum((r.tx.amount for r in rows), Decimal(0)),
            counted=sum((r.counted for r in rows), Decimal(0)),
            credit=credit,
            rows=rows,
            shares=_round_to_total(raw, credit) if self.reward == CASHBACK else {},
            boundary=boundary,
            warnings=warnings,
        )

    @abstractmethod
    def expected(self, r: TxCredit) -> dict[str, Any]:
        """The fields a row should carry after the split, as /update-transaction keys."""

    def suggested_note(self, r: TxCredit) -> str | None:
        """A Note to propose alongside a fix, when the household has a convention for it."""
        return None

    # -- Notion text --------------------------------------------------------

    def tracker_title(self, start: dt.date, end: dt.date) -> str:
        """`NW3 2% 1—30 Sep` — the household's naming for tracker rows."""
        span = (f"{start.day}—{end.day} {end:%b}" if (start.year, start.month) == (end.year, end.month)
                else f"{start.day} {start:%b}—{end.day} {end:%b}")
        return f"{self.code} {self.headline} {span}"

    def tracker_date(self, start: dt.date, end: dt.date) -> dt.date:
        """The date a tracker row carries: for a statement-cycle quota, the statement
        date that bills it (the BC date, as the household dates `ttb so smart 1% Sep
        bill`: 27 Sep; user, 2026-09-29) — the period's first day is the previous
        statement date, when nothing happened. Otherwise the period's first day."""
        return self.billed_on(end) if self.period_basis == "bill_cycle" else start

    def summary_blocks(self) -> list[dict]:
        """The Bureau page body: ladder, what counts, exclusions, crediting, split."""
        first, last = self.campaign
        span = f"{first:%-d %b %Y} – {last:%-d %b %Y}" if last else f"since {first:%-d %b %Y}"
        blocks = [
            nb.callout((f"{self.title} ({self.code})", "b"), f" · {span} · {', '.join(self.cards)} · ",
                       ("bank's terms", "", self.source_url)),
        ]
        if self.changes:
            blocks += [nb.heading(f"Changes from {', '.join(self.compared_with())}"),
                       *(nb.bullet(c) for c in self.changes)]
        blocks += [
            nb.heading(self.ladder_title),
            nb.table(list(self.ladder_header), [list(r) for r in self.ladder_rows]),
        ]
        blocks += self._ladder_extras()
        blocks += [nb.heading("What counts"), *(nb.bullet(i) for i in self.inclusions)]
        if self.rules:
            blocks += [nb.heading("Excluded"), *(nb.bullet(r.label) for r in self.rules)]
        blocks += [nb.heading("Crediting"), *(nb.bullet(c) for c in self.crediting)]
        blocks += [nb.heading("Household split"), *(nb.bullet(s) for s in self.split_text)]
        return blocks

    def _ladder_extras(self) -> list[dict]:
        """Blocks to show right under the ladder table (a subclass's worked examples)."""
        return []


class CashbackPromotion(BasePromotion):
    """A campaign paid in baht: shares per holder, tracker rows, and `% cb` on rows."""

    reward = CASHBACK
    # Whether this campaign's split is what a row's `% cb` shows. A row has one
    # `% cb`, but it can earn from two campaigns (UOB One's 1% and EPW538), so
    # only the card's own cashback claims it. An overlay paid as a lump sum on
    # top (EPW538) sets this False and lives in the trackers alone.
    marks_rows: ClassVar[bool] = True
    # Whether each holder's share is a credit still to come, kept in a tracker row.
    # A discount taken off the charge itself (UnionPay QR) sets this False.
    tracked: ClassVar[bool] = True

    def expected(self, r: TxCredit) -> dict[str, Any]:
        """The full rate when the whole row earns; `% cb` unset when only part of
        it does (the row or same-time group the quota ends in) or none of it does
        (user, 2026-09-28). The exact money lives in the Bureau's share fields
        and the trackers, not here."""
        if not self.marks_rows:
            return {}
        if r.counted != r.tx.amount or r.credit <= 0:
            return {"cashback_percent": None}
        return {"cashback_percent": (r.credit / r.tx.amount).quantize(Decimal("0.0001"))}

    def adjustment_for(self, holder: str, adjustments: list[Tx]) -> Decimal:
        """Cashback that reaches `holder` another way, to net out of what they're
        still owed (their share stays the bank's view). None by default."""
        return Decimal(0)


def _round_to_total(raw: dict[str, Decimal], total: Decimal) -> dict[str, Decimal]:
    """Round each share down to the satang, then give the leftover satang to
    the largest remainders, so the shares add up to `total` exactly."""
    floor = {k: v.quantize(SATANG, rounding=ROUND_DOWN) for k, v in raw.items()}
    leftover = int((total.quantize(SATANG) - sum(floor.values(), Decimal(0))) / SATANG)
    for k in sorted(raw, key=lambda k: raw[k] - floor[k], reverse=True)[:max(leftover, 0)]:
        floor[k] += SATANG
    return floor
