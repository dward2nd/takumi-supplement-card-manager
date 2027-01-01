"""Krungsri First Choice NW1 — "ปลดล็อกคุ้มทุกการใช้จ่าย รูดก็ได้เงินคืน กดก็ได้แคชเบ็ค", 1 Jan – 31 Mar 2027.

deterministic + idempotent — declarations and pure functions only.

Terms read from https://www.firstchoice.co.th/promotion/credit-card-firstchoice-cashback
on 2027-01-02. NW4's successor with the same ladder, caps and ฿30,000-a-month
allowances for supermarkets and fuel, so all of that is inherited. `changes`
lists what moved.

`TMN MAKRO` is UNCERTAIN here. NW4 counted it only because Makro PRO's copy of
NW4's terms said so; First Choice's own NW1 page has no such note, and Makro PRO
still showed NW4 on 2027-01-02. Settle it from UCHOOSE's NW1 list.
"""

from __future__ import annotations

import datetime as dt
from dataclasses import replace
from typing import ClassVar

from .base import UNCERTAIN, Rule
from .nw4 import NW4Promotion


def _reworded(rules: tuple[Rule, ...], labels: dict[str, str]) -> tuple[Rule, ...]:
    """`rules` with new page text for each one whose label starts with a key of
    `labels`; the screening stays. Each key must fit exactly one rule."""
    out = list(rules)
    for start, label in labels.items():
        hits = [i for i, r in enumerate(out) if r.label.startswith(start)]
        if len(hits) != 1:
            raise ValueError(f"{len(hits)} rules start with {start!r}, expected 1")
        out[hits[0]] = replace(out[hits[0]], label=label)
    return tuple(out)


class NW1Promotion(NW4Promotion):
    code = "NW1"
    title = "ปลดล็อกคุ้มทุกการใช้จ่าย รูดก็ได้เงินคืน กดก็ได้แคชเบ็ค"
    campaign = (dt.date(2027, 1, 1), dt.date(2027, 3, 31))
    source_url = "https://www.firstchoice.co.th/promotion/credit-card-firstchoice-cashback"

    # NW4's terms (nw4.py) against this page, 2027-01-02. The ladder, the ฿2,000 / ฿6,000
    # caps and the ฿30,000 supermarket and fuel allowances are the same.
    predecessor = "NW4"
    changes: ClassVar = (
        "Crediting: within 30 business days after each month-end, as NW3 had it (NW4: within 60 days).",
        "MCC 5199 now reads \"such as Makro, Makro PRO and Big C (only charges filed under 5199)\" "
        "(NW4 named Makro and Makro PRO). Big C is still on the supermarket list, so it counts unless "
        "the charge posts under 5199.",
        "TMN MAKRO is open: the note that let it count (Makro PRO's copy of NW4's terms) isn't on "
        "NW1's page.",
        "Government spend adds MCC 9311, tax payments (NW4: 9399, 9405, 7800).",
        "Enrolment: NW4 registrants with over ฿10,000 of NW4 spend in both Oct and Nov 2026 were "
        "enrolled for Jan–Mar; registering is otherwise as NW4.",
        "The cash-advance part pays ฿200 a month, ฿600 for the campaign (NW4: ฿600 and ฿1,800). "
        "Not modelled: the household takes none.",
        "The sister campaigns are now ON1, DLV1 (to 30 Apr) and IS1 (NW4's were ON4, DLV3 and IS4).",
    )

    examples: ClassVar = ((4_900, 0), (5_000, 50), (8_000, 50), (10_000, 200), (30_000, 600), (120_000, 2_000))
    inclusions: ClassVar = (
        *NW4Promotion.inclusions[:-1],
        "Counts from the moment registration is confirmed: UCHOOSE → \"NW1\", or SMS \"NW1 <16-digit "
        "card no.>\" to 081-256-3333, once for the campaign. NW4 registrants with more than ฿10,000 of "
        "NW4 spend in both Oct and Nov 2026 were enrolled for the whole of Jan–Mar.",
    )
    rules: ClassVar = (
        Rule("Not settled yet: Makro paid through TrueMoney at a branch (`TMN MAKRO`). NW4 counted it on "
             "Makro PRO's word; NW1's page doesn't say", r"^TMN\W*MAKRO", level=UNCERTAIN,
             hint="check UCHOOSE's NW1 list"),
        *_reworded(NW4Promotion.rules, {
            "Marketplaces": "Marketplaces: Shopee, Lazada, TikTok (ON1 covers them)",
            "Food delivery": "Food delivery: LINE MAN (`LPTH*PF_LM_…` included), ShopeeFood, Robinhood, "
                             "Bolt, and everything in the Grab app (DLV1)",
            "Travel": "Travel: flights, hotels, travel agencies, car booking & rental, duty-free",
            "Insurance": "Insurance of any kind (IS1)",
            "MCC 5199": "MCC 5199, \"such as Makro, Makro PRO and Big C (only charges filed under 5199)\": "
                        "both Makro PRO strings and a card or QR at a Makro store (`MAKRO_…`, `CP AXTRA …`). "
                        "A Big C charge counts as supermarket spend, since its string can't show the MCC",
            "Government bodies": "Government bodies — taxes, state fees, some public hospitals (MCC 9399, "
                                 "9405, 7800, 9311) — and public organizations (องค์การมหาชน) such as Museum Siam",
        }),
    )
    crediting: ClassVar = (
        "Within 30 business days after each month-end, to the primary account; it shows on the statement.",
        *NW4Promotion.crediting[1:],
    )
