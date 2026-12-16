---
tags: [concept, rewards]
---

# Point multipliers (`×0` `×2` `×3` `×4` `×5` `×6` `÷4`)

Reward points are modelled as **independent boolean multiplier columns**, not as a single number. Each transaction carries several checkbox flags that indicate which promotional rate applies, and the [[../formulas/points-realized|`คะแนนที่ได้จริง`]] formula combines them with the card's `บาทต่อ 1 คะแนน` rate to produce actual points earned.

## The set of multipliers, by person

| Multiplier | [[../people/takumi\|Takumi]] | [[../people/baiboon\|Baiboon]] | [[../people/nuta\|Nuta]] |
|------------|---------|---------|------|
| `×0`       | ✓        | ✓        | ✓     |
| `×2`       | ✓        | ✓        | ✓     |
| `×3`       | ✓        |          |       |
| `×4`       | ✓        | ✓        | ✓     |
| `×5`       | ✓        | ✓        | ✓     |
| `×6`       | ✓        | ✓        | ✓     |
| `÷4`       |          | ✓        | ✓     |

So Takumi's transactions support `×3` but not `÷4`; supplement holders' transactions support `÷4` but not `×3`. `×6` was added to all three on 2026-10-05 for [[../cards/lotuss-beyond|Lotus's coins]] at Lotus's (1.5 coins a ฿50 block = 6 × the 0.25 general rate).

## Why boolean columns instead of one multiplier number

Two reasons inferred from the structure:

1. **Promo identity is preserved**. A `×5` is conceptually different from "five times the base rate" — it's a specific promo campaign. If you stored the resolved multiplier as `5.0`, you'd lose the trace.
2. **Multiple multipliers can co-apply** (or be considered independently for reconciliation). The schema permits more than one checkbox to be true on the same row; the formula must encode priority/combination rules. Decode in [[../formulas/points-realized]] when needed.

## Related fields on the transaction

- `ใช้คะแนน` — points *redeemed* against this transaction (separate axis from points earned).
- `คะแนนที่ได้จริง` (formula) — actual points earned this row.
- `คะแนน unrealized` (formula) — potential/expected points before some condition resolves (likely tied to `Processed` or `Credit Return`).

## On the Cards side

- `บาทต่อ 1 คะแนน` (baht per point) is the per-card base rate, rolled up into each transaction.
- `คะแนนต่อ 1 หน่วย` (points per unit; since 2026-10-05) is what one `บาทต่อ 1 คะแนน` block earns at ×1. Empty means 1; only Lotus's Beyond sets it (0.25). It is applied after the formula's floors, so a card can earn fractions. See [[../formulas/points-realized]].
- `คะแนนสะสม` rolls up `คะแนนที่ได้จริง` across transactions.
- `ให้คะแนนตามรอบบิล` is a per-card checkbox: true if the bank awards points per billing cycle rather than per transaction (changes when "realized" happens).

## Approximation caveat

The `×0/×2/×3/×4/×5/÷4` set is **not** the issuer's real earning rule — it's a **convenience approximation** chosen to be fast to click in Notion's fixed-checkbox UI and to cover the common Thai-credit-card promotional shapes. Real earning rules can be richer:

- **Fractional points** (a transaction earns `0.25 pts` per 50 ฿, not an integer multiple of a base rate). The checkbox enum can't express this alone; since 2026-10-05 the card's `คะแนนต่อ 1 หน่วย` carries the fraction. See [[../cards/lotuss-beyond]].
- **Per-merchant bonus tiers within a card** — the issuer awards different rates depending on the merchant string, not just on whether a promo checkbox is set. See [[../cards/lotuss-beyond]] (general vs at-Lotus) and [[../cards/uob-makro]] (general vs in-store Makro, with the `÷4` checkbox standing in for "this was an in-store-Makro swipe").
- **Conditional fall-back via the merchant string** — UOB Makro's `÷4` only applies when the transaction was physically read by Makro's in-store reader. TrueMoney intermediation (`TMN*…`) breaks that condition and reverts to the base rate. The checkbox alone doesn't encode the "TrueMoney breaks it" rule; the human entering the row has to know.

So the multiplier set is a **lossy projection** of the underlying rules. Where the gap matters, the per-card narrative note is the source of truth (`docs/cards/<card>.md`), not the Notion checkbox. The phase-2 app models the underlying rules directly as `RewardRule` JSON entries on `Transaction` — see [[../future-app/data-model-target]] and [[promotions]].

## Programme quirks the ledger lives with (2026-09-28)

- **Rounding.** UOB and the Krungsri family (Krungsri, Lotus's) round per statement line, like the ledger formula; Krungsri leaves credit lines out of the point base (user, 2026-10-07; the 5 Oct 2026 Visa printed 485, where one rounding on the cycle gives 486, and Lady's 177 ignores its −฿152 of credits). KBank and KTC round once on the cycle's spend, so the ledger runs short each cycle. KBank counts strictly within the bill cycle, and KTC carries remainders across cycles (user, 2026-11-29). But KBank PLUSTINUM's Oct and Nov 2026 statements printed the plain per-row sums: 0 for `LOTUS'S` ฿9 + `TOPS` ฿16, and 118 for five rows that give 119 once on the cycle. Their `[ปรับคะแนน] ปัดเศษคะแนนรอบบิล` +1 rows were archived 2026-11-29 (balance 4,122, as printed). `KBankParser` still rounds per cycle, so check the next KBank rounding row against its statement. The difference goes on a `[ปรับคะแนน] ปัดเศษคะแนนรอบบิล YYYY-MM` row in the principal holder's ledger; `/record-statement` adds it (user). A charge split into `[บัตรหลัก]` shares loses points the same way: `[ปรับคะแนน] <line>` rows, also on the principal holder's ledger. When an app check already shows the loss, the row goes in at once, before the statement (user, 2026-12-11). It is named `[ปรับคะแนน] <line>` and dated on the line's own date, because `/record-statement` skips a split row whose name and date already exist. First case: Krungsri JCB's ฿3,000 UNIQLO slip of 4 Dec 2026. The bank gives 120 base points, while Takumi's ฿1,804.58 earns 72 and Baiboon's ฿1,195.42 earns 47, so a +1 row went on Takumi's ledger and the card matched the app's 3,959.
- **Bonus points and redemptions outside a card.** KBank prints `BONUS POINTS` per product (Shopee +800 in Aug 2026, PLUSTINUM +1,000 in Sep 2026); these are recorded as `[คะแนนพิเศษ] KBank BONUS POINTS` rows. A `CASH REBATE` redemption can draw on bonus points that belong to no card; only the part a card pays shows on it (PLUSTINUM −69, `แลกคะแนน CASH REBATE 69 คะแนน`).
- **Krungsri-family bonus points are booked with the purchase** (user, 2026-12-04: "the bonus points are quite hard to track for Krungsri-family cards"). When a Krungsri-family card earns a merchant bonus, such as Krungsri JCB's 3× at UNIQLO ([[../promotions/uniqlo-2026#Points, not Bureau campaigns|uniqlo-2026]]), don't wait for a statement. Write the bonus at once:
  - one `[คะแนนพิเศษ] <merchant string>` row per holder;
  - ฿0, `×0`, `ใช้คะแนน` = −bonus;
  - the purchase's card, date and cycle;
  - a slip shared across ledgers splits the bonus by each row's share, in whole points, with the remainder to Takumi.

  First case: the ฿3,000 UNIQLO slip on Krungsri JCB, 4 Dec 2026, 240 bonus points (120 base × 2 extra): Takumi 145, Baiboon 95. Central The 1's `[คะแนนพิเศษ] THE BARISTRO …` rows have the same shape, but are dated the day the points arrived.
- **Lotus's coins are fractional**: 0.25 coin per ฿50, or 1.5 coins per ฿50 at Lotus's, counted per statement line (decoded 2026-10-05). Until 2026-10-05 the household kept whole points everywhere and Lotus's coins weren't audited (user, 2026-09-28); now the ledger holds them (`คะแนนต่อ 1 หน่วย` = 0.25, `×6` at Lotus's) and `/audit-rewards` and `/sync-points-balance` cover them. See [[../cards/lotuss-beyond]].
- **Makro, MCC 5199 and TrueMoney**, issuer by issuer: [[makro-truemoney-exclusions]] (2026-11-08). The Krungsri family's Makro rule (from 1 Nov 2026), KTC VISA's Makro rule and KTC VISA/Mastercard's TrueMoney-bound rule are in the classifier.
- **No points at Bangchak on Krungsri** (user, 2026-10-07: "whether you receive cashback or not"). The Bangchak promotion's terms ([krungsricard.com/th/promotion/bangchak](https://www.krungsricard.com/th/promotion/bangchak), 1 Oct 2026 – 31 May 2027) say `สงวนสิทธิ์ยกเลิกการให้คะแนนสะสมปกติ` (the card's normal reward points are withheld). The cards it lists include Krungsri Visa Platinum, Mastercard Platinum, JCB Platinum and Lady Titanium; the household's Visa is the Platinum. `BSRC-…` stations are Bangchak's. `KrungsriPetrolCampaign` is narrower in its cards and broader in its stations than the bank: it covers JCB and Lady only, but zeroes points at every petrol brand (PTT, Shell, Caltex, Esso too). The 5 Sep 2026 JCB statement printed +0 on `BSRC-PHAAPOOM ENERGY` ฿800, its only line. **Krungsri JCB, 5 Oct 2026 (/audit-rewards, 2026-10-07):** printed +305 against the ledger's 253. With per-line rounding and credits left out, exactly one of the 256 ways to include or exclude its 8 charge lines gives 305: `HTTPS://WWW.MAKRO.PRO/` 161 + `SUSHIRO` 53 + `AGODA.COM INTERNET INT` ฿2,289.43 91. So, unconfirmed:
  1. **That Agoda line earned**, though the ledger has it `×0` under the foreign-in-THB default. Whether it is a foreign merchant at all is unclear: the statement prints `INTERNET INT`, not a country (user, 2026-10-07) ([[promotions#Foreign merchant billed in THB]]).
  2. ~~Posting-date deferral~~ *Unlikely* (user, 2026-10-07): UCHOOSE showed 3,857 on 6 Oct, the statement's figure, with no spending since 5 Oct. So the two lines dated 05/10 most likely just didn't earn. **The two lines posted on the statement date earned nothing yet**: `MJT-CPN` ฿980 (39) and `AGODA.COM CHAROEN TH` ฿964.21 (38), both posting 05/10/26. That looks like UOB's posting window (points for lines posted up to the day before the statement date). If so, the 5 Nov 2026 statement prints +39, or +77 if the second Agoda earns too, beyond its own lines. Lotus's lines posted 04/10 did earn on 5 Oct; no earning line on these statements posted on 05/10 except these two.
  3. **Petrol earned nothing**, as on Lady (BSRC ฿800) and the 5 Sep JCB (BSRC ฿800).
  The ledger's account balance agrees: Takumi 3,390 + Baiboon 415 = 3,805 against 3,857 on the statement and in UCHOOSE. That is the same 52, since the Sep balance was set to the statement's 3,552. Without the deferral, the only line mix that fits is: `MJT-CPN CHIANGMAI` ฿980 (Takumi's) earned nothing, Agoda ฿2,289.43 earned 91, and Agoda ฿964.21 earned nothing (253 − 39 + 91 = 305). But `MJT-CPN` is MUJI Thailand and should earn (user, 2026-10-07). With it earning, **no mix of the statement's lines gives 305**, even with any line at ×2 or ×3. The lines give 253, 291, 344 or 382, depending on which Agoda lines earn. So the +305 includes points not printed as a line, most simply a +52 bonus or adjustment on top of a ledger that is right line by line (Krungsri's points box has no separate bonus figure). UCHOOSE's points history or Krungsri's call centre can say what it was.
  **Backtest (2026-10-07).** The rule was checked on all 16 Krungsri-family statements with a points box on the Bills rows: JCB Feb/Apr 2025 and Sep/Oct 2026, Lady Sep/Oct 2026, NOW Jun–Oct 2026, Visa Sep/Oct 2026, and Lotus's May/Sep/Oct 2026. The check uses per-line points, credits left out, installment terms at 0 (Krungsri pays their points upfront), and NOW at 0. First Choice and Central The 1 were skipped (taken then for statements with no points, wrongly; see below); Visa Feb 2025 has no points box; Visa Apr 2025 is a photo.
  - Only the 5 Oct 2026 JCB has an earning line posted on its statement date. It fits with the deferral and is +77 without it. On every other statement both models give the same figure, so they neither support nor contradict the rule. No statement credits a line posted on its own statement date. The carry-in side has never been testable: no earlier statement had such a line. The 5 Nov 2026 JCB is the first test.
  - Eleven statements match exactly, all those from Sep 2026 on plus NOW Jun–Aug.
  - Three mismatches have nothing to do with timing. JCB Feb 2025 printed 1,842: 1,789 is the upfront points on `2C2P (THAILAND) - SAMSUN` ฿44,736 (`001/010`), and the rest only fits if the `TMN 7-11` lines earned, so the [[krungsri-truemoney-711-exclusion|7-11 exclusion]] postdates it. JCB Apr 2025 printed 129, and only one mix fits: `SPOTIFY STOCKHOLM SWE` ฿219 + `AGODA.COM` ฿2,103.87 + ฿948.29. So foreign merchants in THB earned on JCB then too, except a third Agoda line (฿1,035.23) that got nothing. Lotus's 28 May 2026 (the old cycle) only fits if …6524's Lotus's lines earned double special coins.
  - Krungsri NOW printed 0 points on all five statements, Jun–Oct 2026, with nothing outstanding, though the classifier gives its non-online lines points (`HTTPS://WWW.MAKRO.PRO/`, `AMP*AIS`). The ledger already has them at `×0`. **5 Nov 2026 printed 0 again (the sixth).** But the new `AMP*AIS SERVICESPaymen BANGKOK TH` ฿500 (8 Oct) was written at `×1`, so it earns 20 in the ledger. Fixed 2026-11-29: the user paid that bill online, so it earns nothing ("the same condition applied"). The row went `×0`, and `AMP*AIS SERVICESPAYMEN` is in `krungsri-now.yaml`'s `points_excluded_merchants`, so auto_classify gives the next AIS payment `×0`.
  - **The 5 Nov 2026 test (/audit-rewards, 2026-11-29).** JCB printed +141 against a ledger of 0. All of Baiboon's charge lines are `×0` there: `BSRC-T C H DEVELOPMENT` ฿1,000 and `SHELL 0732F` ฿1,600 under `KrungsriPetrolCampaign`, and `AGODA.COM INTERNET INT` ฿1,598.85 as foreign-in-THB. Takumi has no charge lines. Two per-line mixes give 141:
    1. `SHELL` ฿1,600 (64) + `MJT-CPN` ฿980 (39) + `AGODA.COM CHAROEN TH` ฿964.21 (38). This means three things:
       - the two lines posted on 5 Oct earn on the next statement, so the deferral holds after all;
       - Shell earns, and only Bangchak is withheld, as the bank's page says;
       - this month's Agoda earned nothing.
    2. `BSRC` ฿1,000 (40) + `AGODA.COM INTERNET INT` ฿1,598.85 (63) + `AGODA.COM CHAROEN TH` (38). This means:
       - Bangchak earns, against the bank's terms and the 5 Sep +0 on `BSRC` ฿800;
       - MUJI never earns, though CHAROEN, posted the same day, carried.

    Mix 1 also explains October with no unitemized bonus: 161 + 53 + 91 = 305 once both 05/10 lines move to November. Over the two statements the ledger is then 193 short. That is Agoda ฿2,289.43 (91) + Shell (64) + Agoda CHAROEN (38), all Baiboon's `×0` rows. MUJI's 39 is only a matter of timing. **Applied 2026-11-29** (user: "proceed anyway"): the three rows lost `×0`, each with a Note. The card's ledger balance at 5 Nov then equals the printed 3,998 exactly. The audit now shows Oct +77 / Nov −77, which is just the two 05/10 lines earning a cycle late. Still open: `KrungsriPetrolCampaign` zeroes every petrol brand on JCB and Lady, but the bank's terms withhold Bangchak only (`BCP`, `BANGCHAK`, `BSRC`). The classifier is unchanged because the user said all fuel on 2026-09-27; check the next Shell/PTT/Caltex row on JCB against its statement. Agoda's foreign-in-THB `×0` doesn't fit Krungsri JCB either.
- **A cancellation doesn't take points back.** The formula earns only on positive amounts ([[../formulas/points-realized]] rule 6), so a `[ยกเลิก] …` row leaves its charge's points standing. Nuta's CardX JCB, 5 Nov 2026: `OMISE*Lenslineup` ฿20,000 (16 Oct) earns 800 while its `[ยกเลิก]` −฿20,000 takes none back. CardX printed 38, the ฿950 line alone. Ticking `×0` on the cancelled charge clears the gap, and so does `ใช้คะแนน` on the `[ยกเลิก]` row. The user preferred the pair to cancel out (2026-11-29), so the `[ยกเลิก]` row carries `ใช้คะแนน` 800. The audit then shows +800 earned and +800 redeemed, net 0. The balance matches the printed 118.
- **KTC** has the longest exclusion list; see [[../promotions/ktc-forever]].

## First Choice, Central The 1 and AEON points (read since 2026-11-29)

These three statements print a points box. Earlier notes and the audit said they didn't, until the user corrected it ("I remember reading their statements"). The box's headings come out of the PDF as unreadable glyphs, so `KrungsriParser` and `AEONParser` read it by its shape: `_FIRST_CHOICE_POINTS`, `_THE1_POINTS` and `_HAPPY_POINTS` in `lib/statements/`.

| Statement | Bank | Ledger | Gap | State |
|---|---|---|---|---|
| First Choice 5 Sep / 5 Oct / 5 Nov 2026 | 1,770 + 80 special / 1,002 + 118 / 3,665 + 138 | 3,229 / 897 / 3,027 | +1,379 / −223 / −776 | Open, row by row. The balance got its first statement row on 2026-11-29 (14,807 at 5 Nov, +5,141; user: "obviously incorrect"). |
| Central The 1 5 Sep / 5 Oct / 5 Nov 2026 | 0 / 0 / 15 | 22 / 110 / 30 | +22 / +243 (adjustments) / +53 | Open. The box is dated three days early (`as of 02/11/26` on 5 Nov) and prints no redemptions (3,912 → 2,446 with +15 earned). Balance not synced yet. |
| Central The 1 5 Dec 2026 | 410 + 9 special | 409 + 1 split + 24 bonus | 0 earned, +15 bonus | Earned matches: 410 is Σ floor(line / 25) exactly, once `[ปรับคะแนน] THE BARISTRO CHIANGMAI THA` +1 put back the ฿230 line's split loss (85 / 145). The 9 special points are the 25 Nov `THE BARISTRO` bonus pair (Takumi 4 + Baiboon 5). The +15 is The 1 store points (below), kept on purpose. The card's first balance row: +1,714, i.e. the printed 1,477 plus the 119 points of rows dated 30 Nov – 4 Dec that the box leaves out (below; written as +1,595 on 2026-12-08, corrected 2026-12-09). |

**Central The 1's points are the household's The 1 account** (user, 2026-12-08: "points go there at one place whether it's from the store or the card"). The card earns The 1 points, and so does showing The 1 membership at a Central-group store without the card. The box's total is that account's balance, so it moves with store points and redemptions that no card line shows. The ledger keeps them anyway, "since we operate in our own way":
- **Store points** go in as `[คะแนนพิเศษ] <merchant>` rows on the card, though the box's special figure leaves them out. On 5 Dec 2026 that was `TOPS-SCO283` 7 Nov (5) and the 23 Nov `THE BARISTRO` pair (5 + 5), so `/audit-rewards` shows the bonus +15 over. Expect this gap every month there are store points.
- **Redemptions** go in as `แลกคะแนน …` rows on the ledger of whoever used them: Baiboon's `แลกคะแนน The 1 แทนการใช้จ่าย` 1,600 (Beautrium, 30 Oct 2026, points for cash), Takumi's `แลกคะแนน SF Popcorn Combo Set L` 1,290 (21 Nov 2026). Store points earned without the card are `[คะแนนพิเศษ]` rows too: Takumi's `[คะแนนพิเศษ] Tops / Tops Food Hall` +5 (3 Dec 2026). All dated on the day, ฿0, `×0`, on the cycle that day falls in (booked 2026-12-08, user).
- **The balance chain, 5 Nov → 5 Dec:** 2,446 + 410 + 9 + 15 store − 1,290 = 1,590, against 1,477 printed. The box's lag (next bullet) explains 119 of the 113 in the other direction, leaving 6, probably the 5 Nov box's own lag (it printed 15 earned where its four lines give 30).
- **The box lags the purchases** (The 1 app history, 9 Dec 2026, user). A card purchase's points show up in the app as `Central The 1 Credit Card · Earned (Special)`, stamped on the purchase day at 00:00, but they're credited a few days later. The 5 Dec box (`as of 02/12/26`) held card points for purchases up to 29 Nov only: 1,477 + 21 (30 Nov – 2 Dec) + 450 (3–9 Dec) = 1,948, the app's figure to the point. So a balance row must add the points of the cycle's rows the box hasn't caught up with: the 5 Dec row is +1,714, not the +1,595 `/sync-points-balance` computes, and a re-run would put it back. Check the next statement's cut-off against the app before syncing. At a Central-group store the app shows the card's points at the time of purchase (`Earned`, ×2: Muji ฿1,052.17 → +84) next to the store's own (`Muji` +42, `B2S` +31). Each `Earned (Special) … 00:00` entry is the card's points for one day's lines (4 Dec +78 = the shared UNIQLO slip ฿1,974; 6 Dec +84 = Baiboon's `EMPATHY CLINIC` ฿2,100). A `[คะแนนพิเศษ] CENTRAL-MJT` +84 row dated 6 Dec, read off that 6 Dec entry, counted EMPATHY's points twice and was archived 2026-12-09.
| AEON World Mastercard 10 Nov 2026 | −526 this month, −502 outstanding | 0 | +526 | The user is asking AEON (2026-11-29). **Don't sync it** until AEON answers. |
| AEON UnionPay, AEON Rabbit Sep–Nov; AEON World Oct | | | 0 | Match. AEON Rabbit's balance (1,602 printed) is Takumi's to adjust by hand. |

The Krungsri reader picks the Lotus's parser for any Krungsri PDF that mentions `LOTUS` (a First Choice `TMN*LOTUS …` line). `LotusParser.rewards` now falls back to the Krungsri reader when it finds no coins line.

## Points transfers between card numbers

KTC keeps points per card number and lets a holder move them between card numbers in the app (`โอนคะแนน`). Each transfer is recorded as a pair of ฿0 rows, `×0`, `% cb` unset, one in each card's ledger (user, 2026-11-02):

| Ledger, card | `Name` | `ใช้คะแนน` (points used) |
|---|---|---:|
| sender's, e.g. Takumi's `KTC Digital VISA` (…0581) | `ปรับคะแนน: โอนคะแนนไปบัตร <card> …<to> (<holder>)` | +N (takes points off) |
| receiver's, e.g. Baiboon's `KTC UnionPay` (…2310) | `ปรับคะแนน: รับโอนคะแนนจากบัตร <card> …<from> (<holder>)` | −N (adds points) |

They're dated on the slip and billed on that day's cycle; the Note gives the app's reference number and names the other row. The bare `ปรับคะแนน` prefix, with no bracket, is deliberate. `/audit-rewards` counts such rows as hand adjustments, which it doesn't compare with the bank. KTC prints a transfer in the statement's `adjusted` column, not as a redemption. Named any other way, the row would count as a redemption and open a `delta_redeemed` gap. A bracketed `[ปรับคะแนน]` would count toward points earned. A ฿0 row prints no statement line, so `/record-statement` doesn't flag it.

First pair: 51 points, …0581 → …2310, 2 Nov 2026 02:44, ref 099657559. Earlier transfers (2,000 points …0581 → …5549 and 22 points …1346 → …2310, Sep 2026; [[../promotions/ktc-forever|ktc-forever]]) have no rows: `/sync-points-balance` absorbed them into each card's statement balance.


Second pair (2026-11-29): all 2,134 points of KTC UnionPay …1346 to KTC Digital VISA …0581, dated on the 27 Nov statement (date and ref unknown). Third and fourth pairs (2026-12-08): 517 points KTC Mastercard …5549 → …0581 and 35 points KTC JCB …0059 → …0581 (27 Nov), which were the 552 the audit couldn't place in …0581's +2,635. A transfer made on the cut-off day can land in different cycles on the two cards: the JCB's leg is billed on its 27 Dec cycle while …0581's 27 Nov statement already counts it. See [[../promotions/ktc-forever#Nov 2026 statements (audited 2026-11-29)]].

**A friend's own points coming home get no Takumi → friend pair** (user, 2026-12-09). On 9 Dec 2026 (09:54, ref 101353024) Takumi moved 22 points from …1346 to Baiboon's …2310: the 22 her `[บัตรหลัก] CMU FITNESS CHIANGMAI TH` ฿564 (8 Dec) earned on his card. Her ledger already holds those points through the `[บัตรหลัก]` row, so a pair would count them twice on her side and take 22 off Takumi's. The pair was booked and archived the same day. The KTC statements of 27 Dec 2026 will still print −22 adjusted on …1346 and +22 on …2310, so per card number the ledgers read 22 high on …1346 and 22 low on …2310 until that cycle is handled. Don't let `/sync-points-balance` absorb the ±22 as balance rows: that would bring back the same double count. Both legs belong on Baiboon's ledger (her share leaving …1346, arriving on …2310). The Sep 2026 transfer of 22 points …1346 → …2310 above was probably the same case.

**Both legs on the friend's ledger** (user, 2026-12-16: "transfer 25 points from Baiboon's KTC JCB to KTC UnionPay"). Her 16 Dec `[บัตรหลัก] FOCUS STORE-C.CHIANGMA CHIANGMAI TH` ฿640 earned 25 points on Takumi's KTC JCB …0059, and they went to her …2310. Both rows sit on her ledger, ฿0, `×0`, dated on the transfer and billed on its cycle:

| Her card | `Name` | `ใช้คะแนน` |
|---|---|---:|
| `KTC JCB` (her row for …0059) | `[บัตรหลัก] ปรับคะแนน: โอนคะแนนไปบัตร KTC UnionPay …2310 (ใบบุญ)` | +25 |
| `KTC UnionPay` (…2310) | `ปรับคะแนน: รับโอนคะแนนจากบัตร KTC JCB …0059 (เว็บ)` | −25 |

The `[บัตรหลัก]` prefix puts the sending leg on …0059's points account, where KTC prints the −25 as adjusted. `/audit-rewards` reads the name past the prefix (2026-12-16), so the leg counts as a hand adjustment, not a redemption. Her total doesn't move and Takumi's ledger gets nothing. The 9 Dec ±22 can be booked the same way.

## Statement balance rows

A card's `คะแนนสะสม` is the sum of its ledger rows, and each ledger only goes back so far. Takumi's reset rows (2026-09-22, [[ledger-reset]]) zeroed his cards, and the friends' ledgers never held the whole account. So on **2026-09-29** each card's running points were set to what the bank prints, with one row per card and statement. [[../../.claude/skills/sync-points-balance/SKILL|`/sync-points-balance`]] writes and maintains these rows:

| Property | Value |
|---|---|
| `Name` | `[ปรับคะแนน] ยอดคะแนนคงเหลือตามใบแจ้งยอด <statement BC>` ("points outstanding per the statement") |
| `ยอดชำระ` | `0`, `×0` |
| `ใช้คะแนน` | −(printed outstanding − the ledgers' points as of the statement). Negative adds points. |
| `Transaction Datetime` / `Bill Cycle Date` / `Due Date` | the statement's cycle |
| ledger | the account holder's: **Takumi's** for a pooled account (UOB, KBank, Krungsri); the card's own holder where the bank prints one statement per card number (KTC, CardX) |

**The rule** (user, 2026-09-29): *the points total on a statement = Takumi's points + his friends' points.* The row is sized so that the sum over all three ledgers, as of the statement, equals the printed outstanding points. On a KTC or CardX statement, which covers one card number, that sum is the card number's own rows, plus friends' `[บัตรหลัก]` shares on Takumi's principal card.

**As of the statement** uses `/audit-rewards`' period rule. For UOB, charges count if they *posted* before the statement's cycle date. For other issuers, rows count if they're billed on or before the statement's cycle. `Reset …` rows always count. Rows after the statement, such as open-cycle charges and a redemption made since, stay on top. So the card reads the bank's figure plus what has happened since.

`/audit-rewards` and `/record-statement`'s rounding step leave these rows out (`BALANCE_ADJUSTMENT` in `lib/points_account.py`). They set an opening balance; they aren't points earned in the cycle. `/record-statement` already ignores `[ปรับคะแนน…` rows when matching statement lines.

Rows written 2026-09-29 (the printed figures):

| Card | Statement | Printed | Ledgers before | Row |
|---|---|---:|---:|---:|
| UOB World …9310 | 2026-09-25 | 17,618 | 1,020 | +16,598 |
| UOB Premier …4721 | 2026-09-25 | 162 | 0 | +162 |
| UOB Makro …1649 | 2026-09-25 | 1,545 | 1,540 | +5 |
| KBank Shopee …0052 | 2026-09-25 | 5,792 | 1,003 | +4,789 |
| KBank PLUSTINUM …3831 | 2026-09-25 | 4,004 | 3,811 | +193 |
| Krungsri JCB …8391 | 2026-09-05 | 3,552 | 201 | +3,351 |
| Krungsri Visa …7679 | 2026-09-05 | 2,678 | 230 | +2,448 |
| KTC Digital VISA …0581 | 2026-08-27 | 4,932 | 71 | +4,861 |
| KTC JCB …0059 | 2026-08-27 | 23 | 10 | +13 |
| KTC UnionPay …1346 | 2026-08-27 | 1,964 | 53 | +1,911 |
| KTC UnionPay …2310 (Baiboon) | 2026-08-27 | 235 | 238 | −3 |
| CardX JCB …1265 (Nuta) | 2026-09-05 | 70 | 66 | +4 |
| Lotus's Beyond …3471 (written 2026-10-05) | 2026-09-05 | 287.5 coins | 15.25 | +272.25 |

KBank JCB, Krungsri Lady and Krungsri NOW already matched at 0. No row was written for:
- **Lotus's Beyond** on 2026-09-29: the statement prints fractional coins (287.5), which the ledger couldn't hold then. Its row followed on 2026-10-05 (above).
- **AEON, First Choice, Central The 1, ttb, UOB One**: thought then to print no points, or the card earns none. Wrong for AEON, First Choice and Central The 1 (2026-11-29): they print a points box whose headings don't extract from the PDF. First Choice got its first row on 2026-11-29 (5 Nov statement, 14,807: +5,141). Central The 1 got its first on 2026-12-08 (5 Dec statement, 1,477: +1,595; the ledgers stood at −118 after the SF Popcorn redemption). The user had earned The 1 points for years without recording them (user, 2026-12-08).
- **KBank LINE Points, KTC Mastercard**: no points summary or statement is on file.

Re-running `/sync-points-balance` recomputes each row and updates it in place. That matters if older rows are backfilled into a ledger later. After each new statement, a matching audit makes the new row `ok`, so no row is written.
