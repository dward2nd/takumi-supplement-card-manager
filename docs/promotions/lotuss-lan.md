---
tags: [promotion, lotuss]
---

# Lotus's LAN "ช้อปโลตัส รับคืนซูเปอร์คุ้ม" (Oct–Dec 2026) and LNY (Jan–Feb 2027)

Lotus's credit-card cashback on spend **at Lotus's itself**: every branch and Lotus's Shop Online, pooled per calendar month on Takumi's [[../cards/lotuss-beyond|Lotus's Beyond]] account, supplements included. Takumi registered on or before 2 Oct 2026 (user, 2026-10-05). Tracked in the [[../concepts/promotion-bureau|Promotion Bureau]] from October 2026. It ended on 31 Dec 2026; [[#LNY, the successor (Jan–Feb 2027)|LNY]] carries on with the same ladder.

> **Structured source of truth**: `scripts/python/lib/bureau/lotus_store.py` (`LANPromotion`, `LNYPromotion`).

## The monthly ladder

**Only the single highest tier pays** ("สงวนสิทธิ์การให้เครดิตเงินคืนเพียงระดับสูงสุดเพียงระดับเดียวเท่านั้น"):

| Pooled Lotus's spend in the month | Cashback |
|---|---|
| under ฿2,000 | nothing |
| every whole ฿2,000, while under ฿20,000 | ฿40, at most ฿200 |
| or every whole ฿20,000, from ฿20,000 | ฿300, at most ฿600 |

So ฿19,999 earns ฿200 and ฿20,000 earns ฿300. Caps: ฿600 a month and ฿1,800 for the campaign per primary account, which three full months reach exactly.

## What counts

- Every Lotus's branch (`LOTUS'S <branch> …`) and Lotus's Shop Online, in Thailand.
- Paid by **EDC, tap or UCHOOSE QR only — no e-wallet of any kind**, so `TMN*LOTUS HYPER` / `TMN LOTUS` don't count. That's unlike the card's coins, which do pay 1.5 on `TMN*LOTUS HYPER` ([[../cards/lotuss-beyond|card note]]).
- Settled spend, as billed on the statement; cancelled or returned spend comes back out.
- Supplements count, and their credit goes to the primary account. The untracked supplement …6524 counts toward the same pool but sits in Takumi's ledger as one `โอนยอดจากบัตรเสริม` lump, so **the bank can pay a higher tier than the Bureau's linked rows reach**.
- Register once: UCHOOSE → `LAN`, or SMS `LAN <16-digit card no.>` to 081-250-7777. Only spend from the registration day on counts.
- Cards approved from 1 Aug 2026 on can't join.

**Excluded**: shops renting space and food courts inside Lotus's malls (they post under their own names, e.g. `884 WATSONS LOTUS'S JO CITY TH`); Lotus's abroad; Lotus's goods bought through another platform; gift baskets, alcohol, cigarettes and stage 1–2 infant formula (taken out of a slip, so the ledger can't see them); utility bills, mutual funds, insurance, installments, cash advances, balance transfers, fees and interest.

## Stacking

The page has no clause against other promotions. [[lotuss-smp1|SMP1]] and [[lotuss-lbs3|LBS3]] both exclude Lotus's own spend, so nothing is counted twice anyway.

## Crediting

Within 60 days after each month-end, on the primary account's statement: October's by December, November's by January 2027, December's by February 2027. `% cb` stays unset on Lotus's rows; the money goes in the Bureau and Takumi's tracker.

## LNY, the successor (Jan–Feb 2027)

"ช้อปโลตัส รับคืนสุดคุ้ม", 1 Jan – 28 Feb 2027, on the same page (read 2027-01-02). Takumi registered at the start of 1 Jan 2027, so the whole campaign counts (user, 2027-01-02). The ladder, the ฿600 month, the highest-tier-only clause and the exclusions are LAN's. What moved:

- **Two months**, so ฿1,200 for the campaign (LAN: ฿1,800).
- **A new registration**: UCHOOSE → `LNY`, or SMS `LNY <16-digit card no.>` to 081-250-7777. It counts when made before **or on the day of** the purchase ("ลงทะเบียนก่อนหรือภายในวันที่ทำรายการ").
- Cards approved from 1 Nov 2026 on can't join (LAN: 1 Aug 2026).
- TrueMoney with the card linked is now ruled out by name. LAN already excluded every e-wallet.
- The page no longer lists the payment channels (LAN: EDC, tap or UCHOOSE QR).
- **Crediting**: within 60 days after each month-end: January's by March, February's by April 2027.

[[lotuss-smp1|SMP1]]'s and [[lotuss-lbs3|LBS3]]'s successors SMA1 and BSL1 are separate campaigns with their own registration ([[../catalogues/2027-01/krungsri-group|January's research]]).

## Predecessor?

Takumi's ledger has `CB MLO_Promotion 1 - 31 JUL'26`, `… AUG'26` and `CB MLO_Promotion 1 - 30 Sep'26` (6 Oct), ฿40 each, a month after the month they name. That is the size of one ฿2,000 step. His own Lotus's spend in August was well under ฿2,000, so if MLO was LAN's Q3 predecessor, the …6524 supplement's spend made up the rest. Unconfirmed.

## Bureau rows

| Row | Created | State |
|---|---|---|
| `2026M10 — LAN cb 2%` | 2026-10-05 | ฿119 linked (2 Oct); ฿0 until October reaches ฿2,000 |
| `2027M1 — LNY cb 2%` | 2027-01-02 | ฿114 linked (1 and 2 Jan); ฿0 until January reaches ฿2,000 |

**October paid ฿40** (`CB LAN_Promotion 1-31 OCT'26`, 7 Nov 2026, booked −฿40 `×0` in Takumi's 2026-12 cycle). The Bureau's linked rows stayed under ฿2,000 (Takumi's own Lotus's spend that month was ฿216), so it had no share and no tracker for it. The …6524 supplement took the pool past the first step: its October lines on the 5 Nov statement alone come to ฿1,881.25, which with his ฿216 makes ฿2,097.25. This is the case described under *What counts*, and it's the same ฿40 a month that MLO paid.

Source, read 2026-10-05: <https://www.lotussmoney.com/promotion/credit-card/shopping/lotuss-shopping-online>.
