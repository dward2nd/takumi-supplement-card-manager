---
tags: [concept, temporal, billing]
---

# Bill-cycle patterns by issuer

Every card has a fixed monthly **billing pattern**: which calendar day is the cycle cut-off, and how many days later the bill is due. The patterns are consistent within an issuer family (and, in the user's experience, stable enough to encode in code).

This note is the source of truth for those patterns. The [bill_cycle library](../../scripts/python/lib/bill_cycle.py) implements them; [[../../.claude/skills/add-transaction/SKILL|add-transaction]] uses the library to auto-fill the `Bill Cycle Date` and `Due Date` on new transactions when the caller doesn't supply them explicitly.

## Which cycle is "active"?

Rule, applied per card:

> The active cycle is the one whose **bill-cycle date is the next one on or after today** — i.e., the upcoming cut-off the bill is currently accumulating toward.

A transaction posted today lands on that bill. The cut-off day itself already belongs to *its own* cycle (so on day-5 of the month, the cycle closing day-5 is still the active one — it closes at end-of-day).

**A purchase made on the cut-off day goes on the next statement** (user, 2026-12-06: "that's probably every card's default"). It posts after the cut. `lib.bill_cycle.cycle_for_purchase` gives the first cycle whose BC is *after* the purchase date, and `/add-transaction` takes the later of that and today's active cycle for each row. So a row dated on the BC day lands in the next cycle even when it's entered that same day, and a row dated next month lands in next month's cycle. The evidence: UOB bills BC-day spend on the next statement (see [[promotion-bureau]]), and Takumi's two Central The 1 charges of 5 Dec 2026 (`KANOMJEEN P LEK CITY TH` ฿65, `CENTRAL-MJT CHIANGMAI TH` ฿1,052.17) were missing from the app's 5 Dec total and were moved to the 2027-01-05 cycle. **AEON is the exception** (`AEONCycle.cutoff_day_spend_on_closing_statement`): its 10 Nov 2026 statement printed Nuta's AEON UnionPay `Alipay Shanghai` ฿2,525.40 of that day.

**Once the statement is in hand, it decides** (user, 2026-11-25: "We'll stick with the statement"). A charge goes in the cycle of the statement that prints it, whatever was guessed at entry. Nuta's AEON `Alipay Shanghai` of 10 Nov 2026 had been booked on the 2026-12-10 cycle and was moved to 2026-11-10 (due 2026-12-02) when AEON printed it. Refunds follow the same rule ([[payment-lifecycle]]). Even a purchase a day before the cut can miss it: the 4 Dec 2026 UNIQLO slip on Krungsri JCB went to the 2027-01-05 cycle (user, 2026-12-06), while the same evening's UNIQLO slip on Central The 1 made the 5 Dec statement.

Concretely, to find the active cycle:

1. Compute this month's bill-cycle date for the card.
2. If today **≤** that date → it's the active cycle.
3. Otherwise → roll forward one month and use that.

For UOB this comparison uses the *shifted* bill-cycle date (see UOB below), not the nominal day 25.

## The patterns

| Issuer family             | Bill cycle day  | Due date                          | Notes                          |
|---------------------------|-----------------|-----------------------------------|--------------------------------|
| Krungsri / First Choice / CardX / Lotus's | day **5**   | bill cycle **+ 20 days**          | consistent, no shifts; Lotus's joined 2026-08-08 |
| KTC                       | day **27**      | bill cycle **+ 15 days**          | consistent, no shifts          |
| ttb                       | day **27**      | bill cycle **+ 20 days**          | same BC day as KTC, longer grace |
| AEON                      | day **10**      | day **2** of the **next** month   | consistent, no shifts; fixed-day due |
| KBank                     | day **25**      | day **10** of the **next** month  | consistent, no shifts; fixed-day due |
| ~~Lotus~~ *(historical)*  | day **28**      | bill cycle **+ 20 days**          | **retired 2026-08-08** — see below |
| SPayLater                 | day **15**      | bill cycle **+ 10 days**          | consistent, no shifts          |
| Grab                      | day **1**       | bill cycle **+ 6 days** (⇒ day 7) | Takumi-only; labelled a day *after* the bank's cut — see below |
| Bangkok Bank (BBL)        | day **10**      | bill cycle **+ 15 days** (⇒ day 25) | user, 2026-11-26, before the first statement; shifts unknown |
| UOB                       | day **25**      | the **18th** of next month (cycles from Dec 2026; before: bill cycle **+ 20 days**) | see *UOB exceptions* below     |

### Card → pattern mapping (by name prefix, case-insensitive)

| Card name prefix     | Pattern        |
|----------------------|----------------|
| `Krungsri …`         | Krungsri/etc   |
| `First Choice`       | Krungsri/etc   |
| `CardX …`            | Krungsri/etc   |
| `KTC …`              | KTC            |
| `ttb …`              | ttb            |
| `AEON …`             | AEON           |
| `KBank …`            | KBank          |
| `Lotus's Beyond`     | Krungsri/etc   |
| `SPayLater`          | SPayLater      |
| `Grab PayLater`      | Grab           |
| `BBL …`              | Bangkok Bank   |
| `UOB …`              | UOB            |

### Grab PayLater is labelled a day after the bank's cut

Grab's statement actually cuts at the turn of the month — the bank's own period ends on the 30th/31st — and is due on the 7th. The pattern nonetheless anchors **BC day 1**, one day later than the cut.

That's deliberate. It was set under the old same-day convention, when a purchase dated *on* the BC day fell into the cycle closing that day: labelled `09-30`, a purchase made on the 30th would land in the cycle that just closed; labelled `10-01`, it lands in the cycle due 10-07, which is where Grab actually bills it. The label still works under the cut-off-day rule of 2026-12-06 (above), and better: a purchase is billed by the first cycle labelled *after* its date, so the 30th goes to `10-01` and the 1st to `11-01`, where Grab bills them both. Under the old rule the 1st fell into `10-01`.

Deciding this by relabelling rather than by special-casing the comparison keeps one rule for all nine patterns. Set by the user 2026-09-23.

The 29 pre-2025-07 rows on the card still carry the old labelling (BC day 31, or day 28 in February) and now sit one day off the pattern. They are history on a reset ledger and were left as-is; `/audit-transaction-dates` will flag them.

### KTC: Takumi's history predates the current cycle

Every dated KTC row in [[../databases/takumi-transactions]] through 2025-06 sits at **BC day 2 / due +15**, not the day 27 above. All four of his KTC products agree, across 48 rows.

The `ktc` pattern is nonetheless correct today: Baiboon's KTC UnionPay is a supplement on Takumi's KTC account — necessarily the same billing cycle — and it currently bills BC day 27 / due day 12. So KTC moved the cycle sometime after 2025-06 and the day-2 rows are history.

His four KTC cards are registered against `ktc` on that basis, each with the caveat in its YAML. If a fresh KTC statement ever shows day 2, add a `ktc_day2` pattern rather than editing `ktc` — Baiboon's and Nuta's live cards depend on it.

### Matching

The match is on the card's title in the Cards DB. Looking up the `ธนาคาร/บริษัท` (bank/company) select is unreliable — many rows have it blank — so we key off the card name itself. See [[known-divergences#9. Takumi's Cards DB omits ธนาคาร/บริษัท]].

**Apostrophes: use ASCII `'`.** It is the preferred spelling in both Notion titles and the card YAMLs. Notion's editor inserts the typographic `’` (U+2019) readily and it is visually identical, so a mismatch is silent — `Lotus's Beyond` was mis-titled in Notion for months, and `card_repo` returned `None` for it, meaning the card had *no* bill-cycle pattern and *no* exclusion flags. `lib.card_repo.by_name` now folds curly→ASCII as a safety net, but the titles themselves should stay ASCII. If a card reports "no registered pattern", check the apostrophe first.

### Lotus's Beyond changed pattern on 2026-08-08

The card moved from the retired `lotus` pattern (day 28, +20d) onto `krungsri` (day 5, +20d), matching the rest of the Krungsri family.

- **Pre-switch rows keep their old dates and were deliberately not migrated** (user instruction). The card's two existing rows stay on BC `2026-05-28` / DD `2026-06-17`.
- The `lotus` key (`LotusCycle`) is retained in `lib.bill_cycle.PATTERNS` purely so that history reads correctly; no card points at it.
- Inference has no notion of a dated pattern change, so it now answers with day-5 for *every* date. **Backdating a row into a pre-switch cycle must pass explicit `bill_cycle` + `due_date`.**
- The shared pattern key does **not** make this a Krungsri-family card for reward purposes — it stays exempt from the 7-11 / TrueMoney points exclusion. See [[krungsri-truemoney-711-exclusion]].

### A statement's printed date can sit off the cycle

The printed `STATEMENT DATE` / `PAYMENT DUE DATE` aren't always the cycle's. UOB printed 27 Sep / 19 Oct 2026 on the statement for the cycle that closed 25 Sep: the last posting date on it is 25 Sep, and 25 Sep purchases went onto the next statement. The user: "they just shifted BC/DD on paper". The ledger keeps the card's cycle (25 Sep / 15 Oct). `/record-statement` maps a printed date within 5 days of a cycle date onto that cycle (`lib.statements.record.ledger_cycle`), and puts the printed dates in the bill's Note. It refuses anything further off. When the printed date *is* the cycle date, the printed due date is kept (UOB's August statement: 25 Aug, due 18 Sep).

## UOB exceptions — weekend / Thai public holiday shifts

The nominal cycle is **day 25**. If it falls on a Saturday, Sunday or Thai public holiday, the bill cycle date is shifted **earlier** to the closest preceding workday.

The due date has two rules, by the cycle's month (user, 2026-12-11: "you should since you are quite confident with the pattern"):

- **Cycles from December 2026 on: the 18th of the next month**, moved to the **nearest** workday when it isn't one, the earlier on a tie. So a Saturday 18th becomes Friday the 17th, and a Sunday 18th Monday the 19th. This is what UOB printed on 17 of the 22 statements from Feb 2025 to Nov 2026 (see below). The cycle open when the rule changed, 25 Dec 2026, takes it too: its 90 rows across the three ledgers were moved from 14 Jan to 18 Jan 2027 on 2026-12-11, at the user's request.
- **Cycles up to November 2026: nominal day 25 + 20 days** (day 14 or 15 of the next month), shifted **later** to the closest following workday. The ledger rows of those cycles carry this date, and `/audit-transaction-dates` checks them against it.

Either way, a shifted bill cycle date doesn't change the due date: it is worked out from the nominal day 25's month (`UOBCycle` in `lib/bill_cycle.py`).

The "active cycle" comparison from the top of this note uses the *shifted* bill cycle date for UOB. So if day 25 has been pulled back to day 22 (because 23–25 are all non-working), then on day 22 onwards we're already in the next cycle.

Thai public holidays are sourced from the [`holidays`](https://pypi.org/project/holidays/) Python package, country code `TH`, official public-holiday set. The Bank of Thailand calendar can occasionally diverge by a day around substitution holidays — if a real-world bank statement disagrees with what the library computed, the script's output is overridable: pass `bill_cycle` / `due_date` explicitly in the add-transaction spec and the library is bypassed for that batch.

### Observed exception — cycle 2026-08-25 due 18 Sep

The UOB statement dated 25 Aug 2026 printed a due date of **18 Sep 2026** — 24 days after the bill cycle, where the pattern gives 14 Sep (+20; a Monday, not a holiday). Every UOB row in that cycle, across all three holders, was set to 18 Sep on 2026-09-27 at Takumi's request. One statement wasn't enough to change the pattern, so `/audit-transaction-dates` flags these rows against the old +20 rule.

**Two years of UOB statements (read 2026-12-11, filling the Bills DBs' `วันครบกำหนดชำระ`):** every UOB statement from Feb 2025 to Nov 2026 printed a due date on the **16th–19th** of the next month, 21–26 days after the cycle date (e.g. 25 Nov 2026 → 18 Dec, 22 Oct 2026 → 17 Nov, 24 Apr 2026 → 19 May). The +20 pattern gives the 14th–15th, so most UOB ledger rows from 2026 carry a due date 1–5 days earlier than the bank's. Final bills carry the printed date in `วันครบกำหนดชำระ`, and the ledger rows' `Due Date` is left as written.

The 18th moved to the nearest workday matches 17 of the 22. The five misses, all within three days:

| Cycle | Printed | 18th rule |
|---|---|---|
| 25 May 2025 | 16 Jun (Mon) | 18 Jun (Wed) |
| 25 Dec 2025 | 16 Jan (Fri) | 19 Jan (Mon) |
| 23 Jan 2026 | 17 Feb (Tue) | 18 Feb (Wed) |
| 24 Apr 2026 | 19 May (Tue) | 18 May (Mon) |
| 22 Oct 2026 | 17 Nov (Tue) | 18 Nov (Wed) |

No count of days or working days after the cut-off fits better (21–26 days, 13–18 working days). The user chose the 18th rule on 2026-12-11, from the December 2026 cycle on.

## Worked examples

Today is **2026-05-21** (the date this note was written). Active cycle by pattern:

| Pattern        | Day | This month's date | Today vs. that date | Active bill cycle | Active due date |
|----------------|----:|-------------------|---------------------|-------------------|-----------------|
| Krungsri/etc   |   5 | 2026-05-05        | after → advance     | 2026-06-05        | 2026-06-25      |
| KTC            |  27 | 2026-05-27        | before → keep       | 2026-05-27        | 2026-06-11      |
| ttb            |  27 | 2026-05-27        | before → keep       | 2026-05-27        | 2026-06-16      |
| AEON           |  10 | 2026-05-10        | after → advance     | 2026-06-10        | 2026-07-02      |
| Lotus          |  28 | 2026-05-28        | before → keep       | 2026-05-28        | 2026-06-17      |
| SPayLater      |  15 | 2026-05-15        | after → advance     | 2026-06-15        | 2026-06-25      |
| UOB            |  25 | 2026-05-25 (Mon)  | before → keep       | 2026-05-25        | 2026-06-14 (Sun) → **2026-06-15** |

The UOB row shows the old rule's right-side shift: 2026-06-14 is a Sunday, so the due date is pushed to Monday 2026-06-15. Under the 18th rule (cycles from December 2026) the same cycle would be due Thursday 18 Jun.

## See also

- [[billing-cycle]] — the four date axes on every transaction (this note is about how *bill cycle* and *due date* are computed; the other two are bank-driven).
- [[../../.claude/skills/add-transaction/SKILL]] — the write skill that consumes these patterns.
- [[known-divergences#9. Takumi's Cards DB omits ธนาคาร/บริษัท]] — why we key off card name, not issuer field.
