"""Central The 1 at B2S (B2SN1) — ฿30 on a ฿600 slip once a month, plus ฿100 per whole ฿3,500 of a slip, 1 May – 31 Dec 2026.

deterministic + idempotent — declarations and pure functions only.

Terms read from centralthe1card.com's promotion list (`gcspromotion`, item
`b2s-store-online-202605`, "B2S Store+Online") on 2026-12-06; the tiers are on
its poster, read for docs/catalogues/2026-10/the1.md §B5. The household calls it
B2SN1, the UCHOOSE registration code (user, 2026-12-06: Baiboon's
`[บัตรหลัก] CENTRAL-B2S CHIANGMAI TH` ฿784 joins it). Two cashbacks at B2S, every
branch and online, counted per sales slip after every discount, full payment or
installments:

  (3) "เครดิตเงินคืน 5%": ฿30 on a slip of ฿600 or more. One right per primary
      card account per month, the first 800 accounts a month.
  (4) "เครดิตเงินคืนเพิ่ม": ฿100 per whole ฿3,500 of a slip, at most ฿500 a slip
      and ฿5,000 per primary card account for the campaign.

Register in UCHOOSE before spending; only spend after the confirmation counts.
Supplement spend pools with the primary account, and the bank credits the
primary account within 7 days after the merchant bills the charge; the credit
prints on the next statement.

Excluded from (3): shops in rented space, mail order, gift cards and e-gift
cards, purchases for resale, charges not made on an EDC terminal, and e-wallets
of every kind. Excluded from (4): e-wallets. Interest and fees never count.

One Bureau row per calendar month (`2026M12 — B2SN1 cb ฿30`). The ฿30 right goes
to the month's first ฿600 slip, first come first served. The (4) credit has no
monthly limit, so the month's cap is ฿30 plus what its slips earn under (4); the
campaign-wide ฿5,000 isn't enforced, since the household's B2S slips are far
below ฿3,500. The household joined in December 2026 (no slip of ฿600 or more
at B2S before then), so the class starts there.

Also on the page, not tracked here: 5% off regular-price items at the till on
REDZ (10% on LUXE and up), already inside the charge, and The 1 points ×3 on
REDZ (×4 on LUXE and up).
"""

from __future__ import annotations

import datetime as dt
import re
from decimal import Decimal
from typing import ClassVar

from .base import Allocation, Rule, Tx
from .slips import SlipCreditPromotion

RIGHT = Decimal(30)          # (3): once a month per primary account
RIGHT_FROM = Decimal(600)
STEP = Decimal(3500)         # (4): per whole ฿3,500 of a slip
PER_STEP = Decimal(100)
SLIP_CAP = Decimal(500)
SOURCE = "https://www.centralthe1card.com/Promotion/B2S-OfficeMate-Cashback"

_B2S = re.compile(r"\bB2S\b")   # `CENTRAL-B2S CHIANGMAI TH`


def extra(amount: Decimal) -> Decimal:
    """(4): ฿100 per whole ฿3,500 of one slip, at most ฿500."""
    return min(SLIP_CAP, int(amount // STEP) * PER_STEP)


class B2SN1Promotion(SlipCreditPromotion):
    code = "B2SN1"
    icon = "📚"
    title = "B2S Store+Online — รับเครดิตเงินคืน 5% + เครดิตเงินคืนเพิ่ม รวมสูงสุด 5,000 บาท"
    cards = ("Central The 1",)
    campaign = (dt.date(2026, 12, 1), dt.date(2026, 12, 31))   # bank: 1 May – 31 Dec 2026
    source_url = SOURCE
    headline = "฿30"
    cap = RIGHT   # per month; `split` adds the slips' (4) credits

    # Compared on 2026-12-06 with OFMN, Central The 1's OfficeMate campaign of the same dates
    # (docs/catalogues/2026-10/the1.md §B5).
    related: ClassVar = ("OFMN",)
    changes: ClassVar = (
        "Tiers: B2SN1 pays ฿30 from ฿600 once a month plus ฿100 per ฿3,500 a slip; OFMN pays per "
        "slip from ฿5,000 (฿100 / ฿250 / ฿700 / ฿1,500), up to ฿30,000 per account.",
        "Crediting: both within 7 days after the merchant bills, on the next statement.",
        "Registration: both in UCHOOSE before spending.",
    )

    def slip_credit(self, tx: Tx) -> Decimal | None:
        if not _B2S.search(tx.merchant) or tx.amount < RIGHT_FROM:
            return None
        return RIGHT + extra(tx.amount)

    def split(self, txs: list[Tx]) -> Allocation:
        self.see(txs)
        self.cap = RIGHT + sum((extra(self.as_slip(t).amount) * t.amount / self.as_slip(t).amount
                                for t in self.counted(txs)), Decimal(0))
        return super().split(txs)

    ladder_title = "Cashback per slip"
    ladder_header = ("B2S slip", "Cashback")
    ladder_rows: ClassVar = (
        ("under ฿600", "nothing"),
        ("฿600 or more", "฿30, once a month per primary card account (the first 800 accounts)"),
        ("every whole ฿3,500 on the slip", "+฿100, at most ฿500 a slip and ฿5,000 per account"),
    )
    inclusions: ClassVar = (
        "Central The 1 cards, registered in UCHOOSE before spending.",
        "B2S, every branch and online, per sales slip after every discount; full payment or installments.",
        "Supplement spend pools with the primary account; the credit goes to the primary account.",
    )
    rules: ClassVar = (
        Rule("Paid through an e-wallet", r"^TMN[ *]|TRUE ?MONEY|^LINEPAY\*|^LPTH\*|SHOPEEPAY"),
        Rule("Gift cards and e-gift cards, mail order, purchases for resale, shops in rented space, "
             "charges not made on an EDC terminal (the ฿30 only)"),
    )
    crediting: ClassVar = (
        "Within 7 days after the merchant bills the charge, to the primary card account; on the next statement.",
        "Missing or wrong credits: raise with the card centre within 90 days of the end (31 Mar 2027).",
    )
