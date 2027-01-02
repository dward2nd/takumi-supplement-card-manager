---
tags: [card, lotus, points, fractional-points]
issuer: Krungsri
holders: [takumi, baiboon]
points: fractional
---

# Lotus's Beyond

Lotus-group co-brand card, issued through Lotus Money Service — a Krungsri Consumer partner, so the card repo files it under `issuer: Krungsri` (user, 2026-09-27). It stays exempt from the Krungsri 7-11 / TrueMoney points exclusion (CP ALL), and Takumi pays it by slip like the rest of the family since the 2026-10 bill (auto-debit until 2026-09) — see [[../databases/takumi-bills#payments|takumi-bills → Payments]]. The issuer awards **fractional coins**, which the ledger holds since 2026-10-05 through the card's `คะแนนต่อ 1 หน่วย` and a `×6` box (below).

## Earning rules

| Where | Rate |
|---|---|
| General (anywhere else)                                                  | **50 ฿ → 0.25 pts** |
| At Lotus stores (card-tap) OR `TMN*LOTUS HYPER BANGKOK TH` (TrueMoney top-up at Lotus) | **50 ฿ → 1.5 pts** |

Notes:

- The "at Lotus" bonus applies to **both** physical card-tap purchases at Lotus and TrueMoney top-ups whose merchant string is `TMN*LOTUS HYPER BANGKOK TH`. This is unlike the UOB One `TMN 7-11` carve-out, where the TrueMoney top-up is *not* treated as 7-Eleven.
- Fractional points are the issuer's real rule, not a Notion artefact. The points balance on a statement will be fractional and accumulate over many small transactions.

### How the statement counts coins (verified 2026-10-05)

Decoded from the 5 Sep 2026 statement (Takumi's …3471 plus the untracked supplement …6524). Each line earns per whole ฿50 of its own amount, floored line by line: `floor(ยอดชำระ / 50)` blocks. A ฿46.75 line earns nothing. The coin summary prints two figures:

| Printed | Rule | 5 Sep 2026 | 5 Oct 2026 |
|---|---|---|---|
| normal | 0.25 a block, every charge line | 56 blocks → 14.00 | 64 blocks → 16.00 |
| special | 1.25 a block, Lotus's lines only (`LOTUS'S …`, `LOTUSS …`) | 49 blocks → 61.25 | 58 blocks → 72.50 |

The 5 Oct 2026 statement reconciles exactly (`/audit-rewards`, 2026-10-07). Takumi's lines give 17 normal blocks and 11 Lotus's blocks (4.25 + 13.75 = his ledger's 18.00). …6524 gives 47 blocks, all at Lotus's (11.75 + 58.75 = the audit's whole −70.5 gap). It also confirms the phone-bill exclusion: `AMP*AIS SERVICESPaymen` ฿2,000 (40 blocks) earned nothing; with it, normal would print 26.00.

So a Lotus's line earns 1.5 a block in all, and every line's coins are a whole number of **quarter-coins**. The flooring has the same shape as [[../formulas/points-realized|`คะแนนที่ได้จริง`]]: floor first, then multiply. With `บาทต่อ 1 คะแนน` = 50, a row's formula points are its quarter-coins at the general rate. Takumi's 16 ledger points on that cycle are his 16 blocks. In quarter-coins, the Lotus's rate is ×6. The `TMN*LOTUS HYPER` case isn't on this statement and is still unverified.

## Notion encoding (since 2026-10-05)

The ledger counts **coins**, fractions included, through two additions made on all three holders' DBs (user, in the Notion UI):

| Where | Property | Lotus's Beyond |
|---|---|---|
| Cards | `คะแนนต่อ 1 หน่วย` (points per unit; number, empty = 1) | `0.25` |
| Cards | `บาทต่อ 1 คะแนน` | `50` (Baiboon's was 200 until 2026-10-05) |
| Transactions | `×6` (checkbox) | ticked on rows at Lotus's |
| Transactions | `คะแนนต่อ 1 หน่วย` (rollup of the card's field) | — |

So a row earns `floor(ยอดชำระ / 50) × (6 at Lotus's, else 1) × 0.25`: ฿151 at Lotus's = 4.5 coins, ฿52 elsewhere = 0.25. The formula multiplies by the per-unit figure *after* the supplements' outer floor, so a quarter-coin survives it, and every card with the field empty earns exactly what it did before (checked row by row on 2026-10-05: of 3,642 rows only Takumi's ten Lotus's Beyond earning rows changed, 16 → 15.25). See [[../formulas/points-realized]].

`auto_classify` ticks `×6` on Lotus's merchants (`LOTUS'S …`, `LOTUSS …`, `TMN*LOTUS HYPER …`, a `[บัตรหลัก]` prefix allowed; reason `+lotus-coins`) and `×0` on the coin exclusions below — `LotussBeyond` in `scripts/python/lib/earning/families.py`.

The card's `คะแนนสะสม` was set to the 5 Sep 2026 statement's 287.5 coins with a `[ปรับคะแนน] ยอดคะแนนคงเหลือตามใบแจ้งยอด 2026-09-05` row (+272.25), like every other card ([[../concepts/points-and-multipliers#Statement balance rows]]). `/audit-rewards` compares the coins too; a cycle's gap includes the untracked supplement …6524, whose spend sits in Takumi's ledger as one `โอนยอดจากบัตรเสริม` lump at `×0` (60 coins on 5 Sep 2026).

## Coin exclusions

From the card's coin terms (8 Jul 2025 – 31 Dec 2027, <https://www.lotussmoney.com/credit-card/platinum-beyond>, pasted by the user 2026-10-05): no coins on Bangchak stations; mutual funds; unit-linked and AIA insurance; currency exchange at Krungsri counters; baht charges at merchants registered abroad; utilities (MCC 4900: MEA, MWA, NT …); government (MCC 9211, 9222, 9223, 9311, 9399, 9402, 9405); public transport and tolls (MCC 4111, 4112, 4131, 4784: BTS, MRT, SRT, Easy Pass, M Pass); e-wallet top-ups; digital assets, crypto and forex; installments; cash advances, interest and fees; phone (MCC 4814), computer network and data services (4816), and wholesale non-durables (5199).

`auto_classify` sets `×0` with a Note (reason `+lotus-coins-exclusion`) on the ones a merchant string shows: Bangchak (`BANGCHAK`, `BCP`, `BSRC`), phone operators (`AIS`, `AWN`, `TRUE MOVE` / `ONLINE` / `ISERVICE`, `DTAC`), utilities, `WWW.MAKRO.PRO` (taken as 5199; open, see below), `AIA`, transport and tolls, top-ups, installments, and foreign-in-THB. The rest are `×0` by hand.

**MCC 5199 and Makro (researched 2026-11-01, user: "Please research more about Lotus's Beyond terms").** The 5199 exclusion is Lotus's notice of 15 Jan 2026 (<https://www.lotussmoney.com/announcement-corporate/coin-exclusion-2026>, an image only). It says no coins on MCC 4814 (telecoms), 4816 (computer network and data services) and 5199 (wholesale non-durables), for spend the company records from 20 Feb 2026. Neither the notice nor the card page names Makro, and lotussmoney.com has no Makro notice. Krungsri's NW4 and points pages and KBank's TSU call Makro and Makro PRO MCC 5199, which would put every Makro channel out of coins. The code withholds coins on `WWW.MAKRO.PRO` only, from a 5411/5199 split between the two Makro PRO strings that came from a misreading (corrected 2026-11-01). The household has no Makro slip on this card yet. UCHOOSE notifies the coins within a day of a slip, so one Makro order would settle it. This is about coins only: LBS3 counts Makro either way.

Phone bills earn no coins but count toward [[../promotions/lotuss-smp1|SMP1 / SMT2]] (`AMP*AIS SERVICESPaymen BANGKOK TH`, 1 Oct 2026).

**Fuel coins end on 1 Dec 2026**: from then, no coins at any MCC 5541 / 5542 station, Shell and PTT included (Lotus's notice of 25 Oct 2026, [[../catalogues/2026-11/krungsri-group]]). Encoded 2026-11-08: `LotussBeyond.FUEL_FROM` makes every fuel row dated from 1 Dec 2026 `×0` (`lib.promotions.looks_petrol`). The user confirmed the same day that Lotus's withholds coins on MCC 5199 but has no Makro- or TrueMoney-specific rule ([[../concepts/makro-truemoney-exclusions]]).

## Bangchak 3% cashback

A standing card benefit, separate from the coins. Source: the card page <https://www.lotussmoney.com/credit-card/platinum-beyond> (read 2026-11-01; the user pointed to it the same day).
- **3% on fuel at participating Bangchak stations, no minimum, no registration.**
- Counted on at most ฿700 a slip, and on at most 3 slips per primary-account cycle, by posting date. So the most is ฿63 a cycle.
- Platinum Rewards gets 2%.
- No coins on those slips. LPG and non-fuel items don't count.
- Lotus's matches the station by the name on the slip and in its own system. A `BSRC-…` (ex-Esso) slip may not be recognised, so prefer a `BANGCHAK…` station.
- Not encoded: no promotion YAML or Bureau class yet. The ฿700-a-slip and 3-a-cycle caps aren't a flat rate, so a row's `% cb` can't express them on its own.
- Catalogue: [[../catalogues/2026-11/bangchak]].

## Campaigns

- [[../promotions/lotuss-lbs3|LBS3]] — big-ticket categories, Sep–Dec 2026.
- [[../promotions/lotuss-smp1|SMP1 / SMT2 / SMT3]] — shopping categories, Sep–Dec 2026, October 2026 and 11–30 Nov 2026; registered.
- [[../promotions/lotuss-lan|LAN]] — spend at Lotus's itself (stores and Lotus's Shop Online, no e-wallet), Oct–Dec 2026; registered by 2 Oct. Its successor LNY runs Jan–Feb 2027; registered from 1 Jan (user, 2027-01-02).
- [[../promotions/lotuss-qrt4|QRT4]] — ฿10 per ฿100 slip at restaurants and four other categories by QR / TrueMoney, ฿40 a month, Jul–Dec 2026. Its credits are the `CB TMN QR QRT4<MON><YY>` lines in Takumi's ledger. Its successor QT1 runs Jan–Jun 2027 by Tap & Go and UCHOOSE QR only, not TrueMoney; joined 2 Jan 2027 (user).

## Coin balance

The 5 Nov 2026 statement printed 10.25 normal + 51.25 special coins earned, an adjustment of **−425** coins, and 12.50 outstanding. The −425 has no row in the ledger: coins used or expired, not known which. `/sync-points-balance` wrote `[ปรับคะแนน] ยอดคะแนนคงเหลือตามใบแจ้งยอด 2026-11-05` (−305.25: the ledger's 317.75 down to the printed 12.50) on 2026-11-07, at the user's request. The same statement billed the card's **annual fee**, `ค่าธรรมเนียมรายปี` ฿1,200 + VAT ฿84, which Krungsri waived on 6 Nov ([[../databases/takumi-bills|takumi-bills]] has the rows).

## See also

- [[_stubs|Card stub index]]
- [[../concepts/points-and-multipliers]] — the multiplier boxes and `คะแนนต่อ 1 หน่วย`.
- Memory: `project_points_earning_complexity` — the cross-card framing.
