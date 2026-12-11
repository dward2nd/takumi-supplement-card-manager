"""Earning: how each card turns a transaction into cashback and points.

deterministic + idempotent — the registry is static.

  base      Card: the promotion step (YAML tiers) + hooks a family overrides
  families  UOBCard, UOBMakro (÷4 at Makro), TTBCard (fuel withheld), KrungsriFamilyCard, FirstChoice,
            AEONCard (MCC points exclusions), KTCCard / KTCUnionPay (KTC FOREVER),
            LotussBeyond (×6 coins at Lotus's), CashCard (earns nothing)

`card_for(name)` picks the class: an explicit entry for a card that differs
from its issuer's family, else its issuer's family, else plain `Card`.
`lib.promotions.classify` is the public entry point and delegates here.
"""

from __future__ import annotations

from .. import card_repo
from .base import Card
from .families import (AEONCard, CashCard, FirstChoice, KrungsriFamilyCard, KrungsriJCB, KrungsriPetrolCampaign, KTCCard,
                       KTCTrueMoneyBound, KTCUnionPay, LotussBeyond, TTBCard, UOBCard, UOBMakro)

# Cards whose rules differ from their issuer's family.
BY_NAME: dict[str, type[Card]] = {
    "First Choice": FirstChoice,
    "Krungsri JCB": KrungsriPetrolCampaign,     # points-only petrol campaign
    "Krungsri Lady": KrungsriPetrolCampaign,    # same campaign (Sep 2026 statement)
    "KTC UnionPay": KTCUnionPay,                # its own exclusion list (supermarkets …)
    "KTC Digital VISA": KTCTrueMoneyBound,      # no points through a TrueMoney-bound card (from 2026-05-01)
    "KTC Mastercard": KTCTrueMoneyBound,        # same clause (6)
    "Lotus's Beyond": LotussBeyond,  # Krungsri partner card, not the family: CP ALL keeps earning; ×6 at Lotus's
    "UOB Cash Plus": CashCard,       # a cash card, not a credit card: no points, no cashback
    "UOB Makro": UOBMakro,           # ÷4 at Makro (stores; Makro PRO from 2027)
}
BY_ISSUER: dict[str, type[Card]] = {
    "UOB": UOBCard,
    "ttb": TTBCard,
    "Krungsri": KrungsriFamilyCard,
    "AEON": AEONCard,
    "KTC": KTCCard,
}


def card_for(name: str) -> Card:
    """The card's class, holding the caller's spelling of its name: promotions
    match on it exactly, and notes quote it (card_repo.get is forgiving on case)."""
    repo = card_repo.get(name)
    cls = (BY_NAME.get(repo.name) or BY_ISSUER.get(repo.issuer) if repo else None) or Card
    return cls(name, repo)


__all__ = ["AEONCard", "BY_ISSUER", "BY_NAME", "Card", "CashCard", "FirstChoice", "KrungsriFamilyCard", "KrungsriJCB",
           "KrungsriPetrolCampaign", "KTCCard", "KTCTrueMoneyBound", "KTCUnionPay",
           "LotussBeyond", "TTBCard", "UOBCard", "UOBMakro", "card_for"]
