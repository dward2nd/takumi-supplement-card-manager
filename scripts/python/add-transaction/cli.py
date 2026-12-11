#!/usr/bin/env python3
"""add-transaction — write transactions to Notion.

deterministic + idempotent — re-running creates new pages, so callers
should not retry on success. (No upsert: Notion has no natural key on
transactions, and the system relies on bank-statement reconciliation
of verbatim merchant names instead.)

Reads a JSON spec from stdin (or --input <file>). Writes a JSON
envelope to stdout:

  {
    "holder": "nuta",
    "card": "First Choice",
    "bill_cycle": "2026-05-29",
    "due_date": "2026-06-15",
    "count": 1,
    "created": [ { id, url, name, amount }, ... ]
  }

Input schema:

  {
    "holder":      "takumi" | "baiboon" | "nuta",   // required
    "card":        "First Choice",                  // required, exact title match
    "bill_cycle":  "2026-05-29",                    // optional ISO date, applied to
                                                    //   the whole batch; if omitted
                                                    //   (together with due_date),
                                                    //   inferred per row from the
                                                    //   card's bank pattern: today's
                                                    //   cycle, or the next one for a
                                                    //   purchase on/after the cut-off
                                                    //   day — see lib/bill_cycle.py
    "due_date":    "2026-06-15",                    // optional ISO date, paired with
                                                    //   bill_cycle (both or neither)
    "processed":   true,                            // optional, default true
    "multiplier":  "×0",                            // optional, batch-level default;
                                                    //   one of ×0/×2/×3/×4/×5/×6/÷4 or null
    "cashback_percent": 0.01,                       // optional, batch-level default;
                                                    //   Baiboon + Nuta only (% cb does
                                                    //   not exist on Takumi's DS);
                                                    //   raw fraction (0.05 == 5%)
    "points_redeemed": 1400,                        // optional, batch-level default;
                                                    //   writes `ใช้คะแนน` (deduct points
                                                    //   from lifetime; negative = add back).
                                                    //   Usually paired with amount=0 and
                                                    //   multiplier="×0".
    "sync_promotions": true,                        // optional, default true. After writing,
                                                    //   re-sync every Promotion Bureau row the
                                                    //   rows can count toward and fix `% cb` /
                                                    //   multiplier / `ใช้คะแนน` to the split
                                                    //   (lib.bureau.follow); reported under
                                                    //   `promotions`. A dry run only names them.
    "auto_classify": true,                          // optional, default false. When true,
                                                    //   each row is classified by
                                                    //   lib.promotions against the active
                                                    //   promo for (card, tx date) and the
                                                    //   resulting cashback_percent /
                                                    //   multiplier / note are filled in
                                                    //   for any field the spec didn't set.
                                                    //   Per-tx and batch-level values
                                                    //   still win over auto-classified
                                                    //   values. Rejected for holder=takumi.
    "transactions": [                                // required, non-empty
      {
        "date":              "2026-05-13",          // ISO date
        "name":              "TMN 7-11 BANGKOK TH", // verbatim merchant string
        "amount":            89.0,                  // baht (0 for pure points-redemption rows)
        "note":              "...",                 // optional
        "multiplier":        "×2",                  // optional, overrides batch
        "cashback_percent":  0.05,                  // optional, overrides batch
        "points_redeemed":   1400                   // optional, overrides batch
      }
    ]
  }

Hard rules enforced here:
  1. `name` is written verbatim — no trimming or normalization.
  2. Holder routes to the correct transactions DS; never cross-write.
  3. Card relation must resolve to exactly one card; otherwise abort.
  4. `Processed` defaults to true unless the spec says otherwise.
  5. At most one multiplier checkbox is set per page. Absence ⇒ ×1.
  6. cashback_percent writes `% cb`, which all three holders' DSes carry (Takumi's
     since 2026-09-28).

--dry-run builds the payload and reports it without calling Notion.
"""

from __future__ import annotations

import argparse
import datetime as _dt
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from lib import notion_client, promotions
from lib.bill_cycle import active_cycle, cycle_for_purchase
from lib.bureau import follow
from lib.bills import refresh_outstanding_for
from lib.cards import find_card
from lib.holders import resolve_holder
from lib.ledger import is_bill_payment_row
from lib.transaction_write import build_transaction_properties

from validation import validate_spec


def run(spec: dict, *, dry_run: bool = False) -> dict:
    validate_spec(spec)
    holder = resolve_holder(spec["holder"])
    card = find_card(holder.cards_ds, spec["card"])
    card_page_id = card["id"]

    explicit_cycle = (spec.get("bill_cycle"), spec.get("due_date")) if spec.get("bill_cycle") else None
    today_cycle = None if explicit_cycle else active_cycle(spec["card"], _dt.date.today())

    def row_cycle(tx_date: str) -> tuple[str, str]:
        """The row's (Bill Cycle Date, Due Date). Explicit in the spec: as given.
        Inferred (validation guarantees both-or-neither): the cycle accumulating
        today, or the later one that will bill the purchase, so a purchase made
        on the cut-off day goes on the next statement (user, 2026-12-06)."""
        if explicit_cycle:
            return explicit_cycle
        bc, dd = max(today_cycle, cycle_for_purchase(spec["card"], _dt.date.fromisoformat(tx_date[:10])))
        return bc.isoformat(), dd.isoformat()

    cycles = [row_cycle(tx["date"]) for tx in spec["transactions"]]

    processed = spec.get("processed", True)
    batch_multiplier = spec.get("multiplier")
    batch_cashback = spec.get("cashback_percent")
    batch_points_redeemed = spec.get("points_redeemed")
    auto_classify = bool(spec.get("auto_classify", False))

    created: list[dict] = []
    classifications: list[dict] = []
    written: list[follow.Written] = []
    for tx, (bill_cycle, due_date) in zip(spec["transactions"], cycles):
        # Per-transaction spec wins over batch defaults wins over auto-classified values.
        tx_multiplier = tx.get("multiplier", batch_multiplier)
        tx_cashback = tx.get("cashback_percent", batch_cashback)
        tx_points_redeemed = tx.get("points_redeemed", batch_points_redeemed)
        tx_note = tx.get("note")

        classification_info: dict | None = None
        if auto_classify:
            cls = promotions.classify(spec["card"], _dt.date.fromisoformat(tx["date"]), tx["name"])
            classification_info = {
                "promotion_id": cls.promotion_id,
                "reason": cls.reason,
                "cashback_percent": cls.cashback_percent,
                "points_override": cls.points_override,
            }
            # Only fill in fields the user didn't already specify.
            if tx_cashback is None and tx.get("cashback_percent") is None and batch_cashback is None:
                tx_cashback = cls.cashback_percent
            if tx_multiplier is None and tx.get("multiplier") is None and batch_multiplier is None:
                tx_multiplier = cls.points_override
            if tx_note is None and cls.note:
                tx_note = cls.note

        props = build_transaction_properties(
            name=tx["name"],
            amount=float(tx["amount"]),
            transaction_date=tx["date"],
            bill_cycle_date=bill_cycle,
            due_date=due_date,
            card_page_id=card_page_id,
            processed=processed,
            note=tx_note,
            multiplier=tx_multiplier,
            cashback_percent=tx_cashback,
            points_redeemed=tx_points_redeemed,
        )

        entry: dict = {}
        if dry_run:
            entry = {"dry_run": True, "properties": props}
        else:
            page = notion_client.create_page(holder.transactions_ds, props)
            written.append(follow.Written.of(page["id"], holder.key, card_page_id, tx["date"], bill_cycle,
                                             name=tx["name"]))
            entry = {
                "id": page["id"],
                "url": page.get("url"),
                "name": tx["name"],
                "amount": float(tx["amount"]),
                "date": tx["date"],
            }
        entry["bill_cycle"] = bill_cycle
        if classification_info is not None:
            entry["classification"] = classification_info
            classifications.append({"name": tx["name"], **classification_info})
        created.append(entry)

    out: dict = {
        "holder": holder.key,
        "card": spec["card"],
        "card_page_id": card_page_id,
        # One cycle for the batch, as before; None when inference split it.
        "bill_cycle": cycles[0][0] if len(set(cycles)) == 1 else None,
        "due_date": cycles[0][1] if len(set(cycles)) == 1 else None,
        "processed": processed,
        "count": len(created),
        "created": created,
    }
    if auto_classify:
        out["auto_classified"] = True
        out["classifications"] = classifications
    if spec.get("sync_promotions", True):
        if dry_run:
            written = [follow.Written.of(None, holder.key, card_page_id, tx["date"], bc, name=tx["name"])
                       for tx, (bc, _) in zip(spec["transactions"], cycles)]
        out["promotions"] = follow.follow_safely(written, dry_run=dry_run)
    # A bill-payment row (`ชำระ…`, negative) changes its bill's ยอดคงค้าง.
    paid_cycles = sorted({e["bill_cycle"] for e in created if not dry_run
                          and is_bill_payment_row({"name": e["name"], "amount": e["amount"]})})
    if paid_cycles:
        try:
            out["outstanding"] = [o for bc in paid_cycles for o in refresh_outstanding_for(holder, card_page_id, bc)]
        except Exception as e:  # the rows are written; /update-bill on the bill recomputes it
            out["outstanding"] = f"ยอดคงค้าง not refreshed: {e}"
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--input", "-i", type=Path, help="JSON spec file (default: stdin)")
    ap.add_argument("--dry-run", action="store_true", help="Build payloads without calling Notion")
    args = ap.parse_args(argv)

    raw = args.input.read_text(encoding="utf-8") if args.input else sys.stdin.read()
    spec = json.loads(raw)

    out = run(spec, dry_run=args.dry_run)
    json.dump(out, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
