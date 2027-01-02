"""Promotion Bureau: household-wide tracking of bank promotions.

deterministic + idempotent — the registry is static; see each module.

The Bureau (a Notion DB) keeps one row per **quota period**: the window a
bank counts a limit over (a calendar month, a statement cycle, or the whole
campaign). The row is named `<year>M<month> — <campaign>`, where the month is
the calendar month, the month of the cycle's closing date, or the campaign's
first month. Every holder's qualifying transactions link to it.

Modules:
  base       BasePromotion (identity, matching, screening, FCFS walk, page)
             and CashbackPromotion (baht shares, trackers, the `% cb` rule)
  ladder     LadderPromotion: steps of pooled spend
  capped     CreditCapPromotion: a per-row rate until a pooled credit cap
  slips      SlipCreditPromotion: a fixed credit per slip until a pooled cap
  rights     DrawRightsPromotion: lucky-draw rights per slip, up to a count per month
  accounts   CardAccount: a quota per primary card account (one Bureau row per card);
             CardNumber: a quota per card number, for two holders' cards with one title
  instant    InstantDiscountPromotion: a discount taken off the charge itself, read back from the net amount
  quota      a campaign's nationwide pool: the bank's page, and `Quotas Exceeded Date` (the day it ran out)
  unionpay_offer  UnionPay International's offer API (the pool left per monthly offer)
  unionpay_qr  UnionPay QR 6% off on KTC UnionPay, monthly from Sep 2026 — per card number
  unionpay_mrt  UnionPay 15% off MRT fares on AEON UnionPay …2918, monthly from Oct 2026 — per card number
  nw3        Krungsri First Choice NW3 (ladder), Jul–Sep 2026
  on3 / dlv3 / is3   First Choice online shopping, delivery, insurance (Jul/Sep 2026 –)
  bts        BTS draw rights, Aug–Nov 2026: a First Choice pool and a Krungsri Card pool
  onq3 / sup1 / ptt2  Krungsri Card online, supermarket, PTT — per card account
  jdining    Krungsri JCB J Dining 3% per ฿1,000 restaurant slip, Jan–Sep 2026
  eat        Krungsri Card EAT dining ("DN"), ฿100 for the month's 1st and 3rd slip — per card account
  bangchak   Krungsri Card at Bangchak: the card's 1% per cycle, BC3P per slip — per card account
  ttb_campaigns  ttb Caltex (CTG) and Bangchak (BCG) fuel, hypermarket (BMG)
  krungsri_now  Krungsri NOW online ฿25 per ฿500 slip, ฿300 a month
  aeon_unionpay  AEON UnionPay 3% in CNY/HKD/MOP/TWD, ฿2,500 a cycle
  slip_count SlipCountPromotion: a credit for the Nth qualifying slip in a period
  lbs3       Lotus's big-ticket categories (ladder), Sep–Dec 2026
  ttb_so_smart  ttb so smart 1%, ฿2,000 a cycle (credit cap)
  aeon_rabbit / aeon_world / ntw1  AEON Rabbit 5%, AEON World 5% supermarkets, Everyday with AEON
  aeon_cycle AEONTransactionDated: an AEON cycle quota counted by transaction date, 11th – 10th (all four AEON campaigns)
  epw538     UOB e-Commerce & e-Wallet EPW538 (ladder), Jul–Sep 2026
  spw796     its Q4 successor, Oct–Dec 2026
  spw592     UOB supermarkets SPW592 (฿50 / ฿150 bands), Jul–Dec 2026
  nw4 / on4 / is4   First Choice Q4 2026: NW3, ON3, IS3's successors (NW4 caps supermarket and fuel spend)
  nw1        NW4's successor, Jan–Mar 2027 (same ladder and caps)
  bxp        Krungsri Card at Bangchak from Oct 2026: the card's 1% and BXP, per ฿700 a slip — per card account
  lotus_exclusive  Krungsri Card LOTA / LOTB at Lotus's, per slip, Aug–Oct 2026 — per card account
  lotus_shopping  Lotus's SMP1 shopping ladder (Sep–Dec 2026), SMT2 ฿200 at ฿2,000 (Oct 2026), SMT3 (11–30 Nov 2026) and SMT4 (12–31 Dec 2026)
  lotus_store  Lotus's LAN ladder at Lotus's and Lotus's Shop Online, Oct–Dec 2026, and LNY, its successor, Jan–Feb 2027
  lotus_qr   Lotus's QRT4 ฿10 per ฿100 slip in five categories by QR / TrueMoney, ฿40 a month, Jul–Dec 2026, and QT1,
             its successor without TrueMoney, Jan–Jun 2027
  uniqlo     UNIQLO per slip, Oct 2026 – Feb 2027: UOB UNO, Krungsri UNQ (per card account), KBank UQN (per card), ttb UQCB,
             CardX UQC
  ttb_shopping  ttb MUJI (MUJC) and Big C / GO Wholesale (BGO), Oct–Dec 2026, one quota per campaign
  cardx_hypermarket  CardX HY1 per hypermarket slip (monthly) and HYP ฿3,000 at ฿300k (campaign), Oct–Dec 2026
  bbl_unionpay  Bangkok Bank UnionPay 2% all spend once the month reaches ฿2,000, ฿1,000 a month (credit cap), Jul 2026 –
             Jun 2027
  central_invite  Central The 1 "T1 Invite" (by invitation): ฿200 per whole ฿10,000 over 16 Nov 2026 – 15 Jan 2027,
             ฿400 per primary account (one campaign quota)
  kbank_makro  KBank MKR at Makro (฿100/240 bands, and ฿1,500 per ฿300,000), Oct–Dec 2026 — per card
  b2s        Central The 1 B2SN1 at B2S: ฿30 on a ฿600 slip once a month, +฿100 per ฿3,500 a slip, Dec 2026
  lady_fashionista  Krungsri Lady's LADY'S FASHIONISTA, ฿140 per whole ฿2,000 slip at seven fashion brands, Jan 2025 –
             Dec 2026 — per card account; ×0 on the slips that earn
  uob_makro  UOB Makro Gold Mission UMK26 (MPW823), Oct–Dec 2026: Makro stores (monthly bands), Makro PRO
             (per slip, one campaign quota), other spend (฿300 a month)
  uob_one    UOB One 10%/5% (2026) and 3%/2% (2027) monthly, and 1% per cycle (credit caps)
  uob_world  UOB World ×5 (a points quota per cycle)
  store      Notion reads/writes for Bureau rows, linked transactions, trackers
  sync       a row's linked rows, candidates and adjustments
  settle     a cashback row's money: shares and trackers
  report     flagged rows, field mismatches, the boundary, drift
  runner     one Bureau row's sync (/sync-promotion's core)
  follow     re-sync the rows a ledger write touched, and apply the split to them

To add a campaign: subclass the shape that fits (or BasePromotion for a new
shape) in a new module, then list it in PROMOTIONS below.
"""

from __future__ import annotations

import datetime as dt

from . import (bangchak, bts, bxp, eat, jdining, kbank_makro, krungsri_now, lady_fashionista, lotus_exclusive,
               lotus_qr, lotus_shopping, lotus_store, onq3, ptt2, sup1, uniqlo, unionpay_mrt, unionpay_qr,
               uob_makro)
from .accounts import CardAccount, CardNumber
from .aeon_rabbit import AEONRabbitCashback
from .aeon_unionpay import AEONUnionPayCashback
from .aeon_world import AEONWorldCashback
from .base import (CASHBACK, ELIGIBLE, EXCLUDED, POINTS, RIGHTS, UNCERTAIN, Allocation, BasePromotion,
                   CashbackPromotion, Rule, Tx, TxCredit)
from .b2s import B2SN1Promotion
from .bbl_unionpay import BBLUnionPayCashback
from .bts import BTSDrawPromotion
from .capped import CreditCapPromotion
from .cardx_hypermarket import CardXHypermarketBonus, CardXHypermarketPromotion
from .central_invite import CentralInvitePromotion
from .dlv3 import DLV3Promotion
from .epw538 import EPW538Promotion
from .instant import InstantDiscountPromotion
from .is3 import IS3Promotion
from .is4 import IS4Promotion
from .ladder import LadderPromotion, Tranche
from .lbs3 import LBS3Promotion
from .ntw1 import NTW1Promotion
from .nw1 import NW1Promotion
from .nw3 import NW3Promotion
from .nw4 import NW4Promotion
from .on3 import ON3Promotion
from .on4 import ON4Promotion
from .rights import DrawRightsPromotion
from .slip_count import SlipCountPromotion
from .slips import SlipCreditPromotion
from .spw592 import SPW592Promotion
from .spw796 import SPW796Promotion
from .ttb_campaigns import TTBBangchakPromotion, TTBCaltexPromotion, TTBHypermarketPromotion
from .ttb_shopping import TTBBigCGoPromotion, TTBMujiPromotion
from .ttb_so_smart import TTBSoSmartCashback
from .uob_one import UOBOneBase, UOBOneBonus, UOBOneBonus2027
from .uob_world import UOBWorldBonus

PROMOTIONS: tuple[type[BasePromotion], ...] = (
    NW3Promotion, EPW538Promotion, UOBOneBonus, UOBOneBase, UOBWorldBonus,
    ON3Promotion, DLV3Promotion, IS3Promotion, *bts.POOLS,
    *onq3.ACCOUNTS, *sup1.ACCOUNTS, *ptt2.ACCOUNTS, *jdining.ACCOUNTS, *eat.ACCOUNTS, *bangchak.ACCOUNTS,
    *krungsri_now.ACCOUNTS, AEONUnionPayCashback,
    TTBCaltexPromotion, TTBBangchakPromotion, TTBHypermarketPromotion,
    LBS3Promotion, TTBSoSmartCashback, AEONRabbitCashback, AEONWorldCashback, NTW1Promotion,
    *unionpay_qr.ACCOUNTS,
    # From Oct 2026 (read 2026-10-01): Q4 successors and the new campaigns.
    NW4Promotion, ON4Promotion, IS4Promotion, SPW796Promotion, SPW592Promotion,
    *bxp.ACCOUNTS, *lotus_exclusive.ACCOUNTS, *uniqlo.PROMOTIONS,
    TTBMujiPromotion, TTBBigCGoPromotion, *kbank_makro.ACCOUNTS,
    CardXHypermarketPromotion, CardXHypermarketBonus,
    # Read 2026-10-03: UOB Makro's 26th-anniversary Gold Mission (registered that day).
    *uob_makro.PROMOTIONS,
    # Read 2026-10-05: Lotus's SMP1 and SMT2 (both registered before Takumi's 1 Oct AIS bill);
    # SMT3 read 2026-11-13 (registered before his 13 Nov AIS bill); SMT4 read 2026-12-14
    # (registered before his 12 Dec AIS bill).
    *lotus_shopping.PROMOTIONS,
    # Read 2026-10-05: Lotus's LAN at Lotus's (registered by 2 Oct) and QRT4 per ฿100 slip (paying since Sep).
    # LNY, LAN's successor (1 Jan – 28 Feb 2027), read 2027-01-02; registered from the start of 1 Jan (user).
    # QT1, QRT4's successor (1 Jan – 30 Jun 2027), read and joined 2027-01-02 (user).
    *lotus_store.PROMOTIONS, *lotus_qr.PROMOTIONS,
    # Read 2026-10-28: Krungsri Lady's LADY'S FASHIONISTA card benefit (1 Jan 2025 – 31 Dec 2026, no registration).
    *lady_fashionista.ACCOUNTS,
    # 2026-11-01: UnionPay 15% off MRT fares (16 Mar – 31 Dec 2026, no registration), on Takumi's AEON UnionPay.
    *unionpay_mrt.ACCOUNTS,
    # 2026-11-26: Central The 1's invitation-only ฿200 per ฿10,000 (16 Nov – 15 Jan), terms typed in by the user.
    CentralInvitePromotion,
    # 2026-11-26: Takumi's new Bangkok Bank UnionPay (with Baiboon's supplement), 2% all-spend cashback.
    BBLUnionPayCashback,
    # 2026-12-01: UOB One's 2027 terms (27CA93): 3%/2% from posting 1 Jan 2027; the 1% class spans both years.
    UOBOneBonus2027,
    # 2026-12-06: Central The 1 at B2S (B2SN1), joined by Baiboon's 6 Dec slip (user); bank dates 1 May – 31 Dec.
    B2SN1Promotion,
    # 2027-01-02: First Choice NW1, NW4's successor (1 Jan – 31 Mar 2027); registered (user, 2027-01-02).
    NW1Promotion,
)


def promotion_for(bureau_name: str, start: dt.date, end: dt.date) -> BasePromotion:
    """The campaign a Bureau row belongs to, by its Name and its period."""
    hits = [cls for cls in PROMOTIONS if cls.matches(bureau_name, start, end)]
    if len(hits) != 1:
        known = ", ".join(f"{c.__name__} ({c.name_pattern or c.code})" for c in PROMOTIONS)
        raise LookupError(
            f"{len(hits)} registered promotions match {bureau_name!r} ({start}→{end}); "
            f"known: {known}. Add a BasePromotion subclass in lib/bureau/ for a new campaign.")
    return hits[0]()


__all__ = ["CASHBACK", "ELIGIBLE", "EXCLUDED", "POINTS", "RIGHTS", "UNCERTAIN", "Allocation",
           "AEONRabbitCashback", "AEONUnionPayCashback", "AEONWorldCashback", "BBLUnionPayCashback", "BTSDrawPromotion", "BasePromotion", "CardAccount",
           "CardXHypermarketBonus", "CardXHypermarketPromotion", "CentralInvitePromotion",
           "CardNumber", "CashbackPromotion", "CreditCapPromotion", "DLV3Promotion", "DrawRightsPromotion",
           "EPW538Promotion", "IS3Promotion", "IS4Promotion", "InstantDiscountPromotion", "LBS3Promotion", "LadderPromotion", "NTW1Promotion",
           "NW1Promotion", "NW3Promotion", "NW4Promotion", "ON3Promotion", "ON4Promotion", "PROMOTIONS", "Rule", "SlipCountPromotion", "SlipCreditPromotion", "SPW592Promotion", "SPW796Promotion", "TTBBangchakPromotion", "TTBBigCGoPromotion", "TTBCaltexPromotion",
           "TTBHypermarketPromotion", "TTBMujiPromotion",
           "TTBSoSmartCashback", "Tranche", "Tx", "TxCredit", "UOBOneBase", "UOBOneBonus", "UOBOneBonus2027",
           "UOBWorldBonus", "promotion_for"]
