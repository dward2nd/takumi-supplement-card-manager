"""SlipCreditPromotion — a fixed credit per qualifying slip, until a pooled cap (SUP1, PTT2, IS3).

deterministic + idempotent — pure functions of the transactions handed in.

The bank looks at each sales slip on its own: ฿1,500–3,999 at a supermarket
earns ฿35 and ฿4,000 or more earns ฿120 (SUP1); a PTT fill-up of ฿1,200 or
more earns ฿60 (PTT2). Slips never add up. What the period's slips earn is then
capped per primary card account, and the cap is claimed first come, first
served, like any credit cap. A subclass states `slip_credit`.

One charge on Takumi's primary card can be split across ledgers: his part, and
a friend's `[บัตรหลัก]` share of the same slip (user, 2026-12-04: a ฿3,000
UNIQLO slip on Krungsri JCB, Takumi ฿1,804.58 + Baiboon ฿1,195.42). The bank
sees one slip, so its rows are screened and credited as one (`shared_slips`),
and the slip's credit is shared between them by amount. UnionPay QR reads its
slips the same way (`instant.slips`).
"""

from __future__ import annotations

from abc import abstractmethod
from dataclasses import replace
from decimal import Decimal
from itertools import groupby

from ..holders import primary
from ..ledger import PRIMARY_PREFIX
from .base import Allocation, Tx
from .capped import CreditCapPromotion
from .instant import slips

_ONE = Decimal(1)


def shared_slips(txs: list[Tx]) -> dict[str, Decimal]:
    """{row id → the whole slip's amount} for the rows of one charge on the primary
    card split across ledgers: a `[บัตรหลัก]` share and another holder's part of it
    (same card, day and merchant). Other rows are their own slip and aren't listed."""
    owner = primary().key
    on_primary = sorted((t for t in txs if t.amount > 0
                         and (t.holder == owner or t.name.startswith(PRIMARY_PREFIX))),
                        key=lambda t: t.card)
    out: dict[str, Decimal] = {}
    for _, same_card in groupby(on_primary, key=lambda t: t.card):
        for slip in slips(list(same_card)):
            if len(slip) > 1:
                whole = sum((t.amount for t in slip), Decimal(0))
                out |= {t.id: whole for t in slip}
    return out


class SlipCreditPromotion(CreditCapPromotion):
    # A fixed ฿120 on a ฿4,045.50 slip isn't a rate: `% cb` stays as the household
    # keeps it, and the money lives in the Bureau's shares and the trackers.
    marks_rows = False
    split_text = (
        "Linked rows (รายการใช้จ่ายจาก…) are what the household counts toward this quota.",
        "Each slip earns its own fixed credit; slips never add up to a bigger tier.",
        "A slip split across ledgers (Takumi's part and a [บัตรหลัก] share of the same charge) is one "
        "slip: it earns on its whole amount, and each row gets the credit in proportion to its amount.",
        "The period's credits are capped per primary card account, first come, first served by "
        "Transaction Datetime: slips after the cap is full earn nothing.",
    )

    # {row id → whole slip amount} for the period's shared slips; set by `see`.
    _shared: dict[str, Decimal] = {}

    @abstractmethod
    def slip_credit(self, tx: Tx) -> Decimal | None:
        """What one slip earns on its own, or None when it doesn't qualify."""

    def see(self, txs: list[Tx]) -> None:
        self._shared = shared_slips(txs)

    def as_slip(self, tx: Tx) -> Tx:
        """The row as the slip it belongs to: its whole amount when it's one share of a slip."""
        whole = self._shared.get(tx.id)
        return tx if whole is None else replace(tx, amount=whole)

    def screen(self, tx: Tx) -> tuple[str, str | None]:
        return super().screen(self.as_slip(tx))

    def counted(self, txs: list[Tx]) -> list[Tx]:
        return [t for t in txs if self.counts_linked(self.as_slip(t))]

    def rate(self, tx: Tx) -> Decimal | None:
        # The cap walk asks for a rate; a slip's credit is fixed, so `line_credit` returns it whole.
        return _ONE if self.slip_credit(self.as_slip(tx)) is not None else None

    def line_credit(self, tx: Tx, rate: Decimal) -> Decimal:
        slip = self.as_slip(tx)
        return (self.slip_credit(slip) or Decimal(0)) * rate * tx.amount / slip.amount

    def split(self, txs: list[Tx]) -> Allocation:
        self.see(txs)   # the rows handed in, refunds netted
        return super().split(txs)
