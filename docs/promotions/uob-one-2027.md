---
tags: [promotion, uob-one]
---

# UOB One 2027 cashback promotion

UOB One's card benefits for 2027 (สิทธิประโยชน์ปี 2570), reference **27CA93**. The bonus tiers drop from 10%/5% to **3%/2%**, and TrueMoney, rail and tolls other than BTS/MRT, government services and all of Makro stop earning altogether. The 1% base and both caps stay as they were. It replaces [[uob-one-2026]].

> **Structured source of truth**: `scripts/repositories/promotions/uob-one-2027.yaml` (tiers and exclusions) and `scripts/python/lib/bureau/uob_one.py` (`UOBOneBonus2027`, `UOBOneBase`: caps, periods, and the same list of changes as below).
> This page is the narrative. Don't duplicate the structured fields here.

- **Effective**: spend **posted** `2027-01-01` → `2027-12-31` (the terms count by posting date, "สำหรับรายการที่บันทึกเข้าระบบตั้งแต่ 1 ม.ค. 70").
- **Card**: [[../cards/uob-one]] (Takumi primary; Baiboon and Nuta supplements).
- **Source**: [UOB One CVP 2027, Thai](https://www.uob.co.th/assets/web-resources/pdf/personal/credit-cards/cash-back/one-cash-back-credit-card/uob-one-cvp-2027-th.pdf) (PDF dated 25 Nov 2026, read 2026-12-01; the [English version](https://www.uob.co.th/assets/web-resources/pdf/personal/credit-cards/cash-back/one-cash-back-credit-card/uob-one-cvp-2027-en.pdf) says the Thai one prevails). The card page already carries the five new exclusions as a notice under the 2026 terms.

## Tiers

| Tier | Where | Cap |
|---|---|---|
| **3%** | BTS (fares paid with LINE Pay, packages bought in the Rabbit Rewards app), MRT Blue and Purple (tap-to-pay at the gate; not the Airport Rail Link), Café Amazon | ฿500 a calendar month for 3% and 2% together, per card account |
| **2%** | 7-Eleven and ALL ONLINE, Grab, Watsons | (shared with 3%) |
| **1%** | everything else not excluded | ฿2,000 a statement cycle, per card account |
| none | TrueMoney Wallet; public transport and tolls other than BTS/MRT (MCC 4111, 4112, 4131, 4784); government services (MCC 9222, 9311, 9399, 9402, 9405); e-wallet top-ups (MCC 6540); Makro PRO and Makro stores (MCC 5199), in any channel | — |

The 3%/2% tiers are domestic only. Past the month's ฿500, the household keeps its 2026 reading: the rest of the month's bonus spend earns 1% (user, 2026-09-28; the terms don't say either way).

## Changes from uob-one-2026

Compared against the 2026 terms on the [card page](https://www.uob.co.th/personal/credit-cards/cash-back/one-cash-back-credit-card.page) (read 2026-09-28 and again 2026-12-01):

- **Rates.** 10% → **3%** at BTS, MRT and Café Amazon. 5% → **2%** at 7-Eleven / ALL ONLINE, Grab and Watsons. 1% unchanged.
- **Cap wording.** Still ฿500 a month for the bonus tiers together and ฿2,000 a cycle for 1%, now per card account (บัญชีบัตร). 2026 said per cardmember (สมาชิกบัตร / ผู้ถือบัตร). The household already pooled both per account, and the 2026 statements reproduced that to the satang.
- **TrueMoney Wallet: 1% → nothing.** In 2026, `TMN 7-11` and every other `TMN …` charge fell through to 1%. From 2027 they earn nothing.
- **Public transport and tolls: 1% → nothing**, except BTS and MRT at 3%. That covers `SRT RED LINE …`, `STATE RAILWAY OF THAIL…`, the Airport Rail Link (`ARL. SVB. …`), expressways and buses.
- **Government services: 1% → nothing** (MCC 9222 fines, 9311 tax, 9399 government services, 9402 postal, 9405 intra-government). They weren't on 2026's exclusion list. No string seen on UOB One shows these, so mark them by hand.
- **Makro PRO: 1% → nothing.** 2026 excluded Makro stores only. 2027 excludes MCC 5199, which includes Makro PRO and every Makro store, "ผ่านทุกช่องทางการชำระเงิน" (in any payment channel).
- **LTF and RMF** are named in the 1% exclusions, beside funds and unit-linked insurance.
- **Refunds.** The 2027 terms state only the per-cycle deduction: a refund in the same cycle comes off its cashback, and one in a later cycle comes off the next cycle's. The 2026 page also had a per-month rule for 10%/5%.
- **Unchanged.**
  - **Posting date** decides everything.
  - **Bonus crediting:** 3%/2% is credited on the month's last day (the next business day if that's a holiday). Spend posted on the last day counts next month.
  - **1% crediting:** credited within the cycle. Spend posted on the statement date counts next cycle, and a weekend or holiday statement date cuts at the day before the last business day.
  - **PayAnything:** 1% on up to ฿100,000 a cycle.
  - **Pay Bills:** 1%, except MEA/PEA electricity and MWA water.
  - **Supplements** are pooled with the primary.
  - **Installments:** billed installment terms earn 1%, and unbilled installment balances are excluded.

### What it does to the household's spend

Counted from every UOB One row in the three ledgers (read 2026-12-01):

| Spend | 2026 | 2027 |
|---|---|---|
| Nuta's Grab (`WWW.GRAB.COM`, ~450 rows) | 5% | 2% |
| Café Amazon, BTS via LINE Pay, MRT | 10% | 3% |
| Nuta's `TMN 7-11` (~140 rows), `TMN MAKRO`, `TMN FAST FOOD` | 1% | nothing |
| Takumi's `SRT RED LINE`, `ARL.`; Nuta's `STATE RAILWAY` | 1% | nothing |
| LINE MAN through LINE Pay (`LINEPAY*PF_…`, `LPTH*PF_LM_…`) | 1% | 1% (LINE Pay isn't excluded) |

The ฿500 bonus cap now takes ฿16,700–25,000 of bonus spend a month to fill, against ฿5,000–10,000 in 2026. September 2026's pooled bonus spend was ฿2,417.50 (฿132.63 of credit), so the household is unlikely to reach it.

## The switch at the year end

UOB applies the new terms by **posting date**, but `/add-transaction`'s `auto_classify` reads the transaction date. The two meet like this:

- A charge made **30–31 Dec 2026** usually posts in January. 31 Dec and 1 Jan are bank holidays and 2–3 Jan a weekend, so the inferred posting date is 4 Jan. It earns the **2027** rate.
  - `auto_classify` gives it the 2026 rate (a Grab at 5%).
  - The Promotion Bureau sync after the write classifies it by posting date (`lib.bureau.uob_one._tier`), counts it in `2027M1 — UOB One cb 3%/2%` at 2%, and sets its `% cb` to 2% (reported under `fixed`).
  - **A row that now earns nothing isn't fixed.** The sync only corrects rows it links, and a `TMN …` or Makro PRO charge posting in January links to neither UOB One row, so `auto_classify`'s 1% stays on it. Clear `% cb` and add the Note with `/update-transaction` (first case: Nuta's `TMN LOTUS HYPER` and `TMN MAKRO` of 31 Dec 2026).
- A charge **posted on 31 Dec 2026** earns the 2026 rate, but counts in January's month, since a month's last-day postings belong to the next. `UOBOneBonus2027` accepts the 2026 tiers for that one day.
- The **1% cycle closing 25 Jan 2027** straddles the switch. It is one quota (`UOBOneBase` spans both years), and each row's 1% is decided by the terms of its own posting date. So `TMN 7-11` posted 29 Dec earns 1%, and posted 4 Jan earns nothing.

### Bureau rows

- **Bonus rows:** `UOB One cb 10%/5%` ends with `2026M12`. The bonus rows from `2027M1` on are `UOB One cb 3%/2%` (`UOBOneBonus2027`).
- **1% rows:** `UOB One cb 1%` continues under the same name and class.
- **Creating the first bonus row:** because `UOBOneBonus2027` has no rows yet, `follow` won't list `2027M1 — UOB One cb 3%/2%` as missing. Create it once with [[../../.claude/skills/sync-promotion/SKILL.md|/sync-promotion]]. Later months are then suggested as usual.

## Crediting

The household's agreement is unchanged ([[uob-one-2026#Cashback crediting]], `lib.crediting.uob_one`): per bill cycle, one credit row per `% cb` tier.

- **1%:** `UOB ONE CASHBACK 1%`, dated the BC date.
- **Bonus tiers:** `UOB ONE CASHBACK 3%` / `2%`, dated the first weekday of the next month.

The cycle closing 25 Jan 2027 can carry both years' tiers: 5% or 10% rows that posted by 31 Dec, and 2% or 3% rows after. It gets a row for each.

## Points

None. UOB One earns no points, so every row is `×0` (card-level rule).

## See also

- [[uob-one-2026]] — the 2026 terms and the posting-date rules reproduced from the statements.
- [[../cards/uob-one]] — the card.
- [[../concepts/promotion-bureau]] — how the caps are split.
- [[../catalogues/campaigns]] — the December 2026 lineage, where this was the one UOB successor found.
