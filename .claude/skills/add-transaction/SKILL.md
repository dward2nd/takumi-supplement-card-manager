---
name: add-transaction
description: Add one or more transaction records to a cardholder's Notion Transactions database. Use when the user lists spending (merchant name + amount, optionally a date and card) and asks to record it in Notion. Enforces verbatim merchant names, correct holder→database routing, correct Card relation, and Processed=true as the default.
---

# add-transaction

Adds transaction page rows to **one** cardholder's Notion Transactions database, all mapped to **one** of that holder's supplement cards.

This is the only sanctioned write path for transactions. It overrides the project's general "don't mutate Notion without explicit instruction" rule because the user invoked this skill explicitly.

## Primary execution path — the deterministic script

This skill is backed by a Python CLI at `scripts/python/add-transaction/cli.py`. Use it; do not reinvent the write with raw MCP calls when the script is available. The script enforces every "hard rule" below in code — verbatim merchant name, holder → DS routing, exact card-title resolution, `Processed=true` default, leaving non-policy fields alone — so cooperation is "build the JSON, hand it off".

Invocation:

```sh
echo '<JSON-spec>' | uv run scripts/python/add-transaction/cli.py
# add --dry-run to preview the payload without writing
```

JSON spec:

```json
{
  "holder": "takumi | baiboon | nuta",
  "card": "First Choice",
  "bill_cycle": "2026-05-29",
  "due_date": "2026-06-15",
  "processed": true,
  "multiplier": "×0",
  "auto_classify": true,
  "sync_promotions": true,
  "points_redeemed": 1400,
  "transactions": [
    { "date": "2026-05-13", "name": "TMN 7-11 BANGKOK TH", "amount": 89.0, "note": "optional", "multiplier": "×2", "points_redeemed": 1400 }
  ]
}
```

**`auto_classify: true`** runs `lib.promotions.classify(card, tx_date, name)` for each row and fills in `cashback_percent`, `multiplier`, and `note` from the active promotion's tier rules + foreign-in-THB policy + installment rule + petrol exclusion. Per-row spec values still win, then batch-level values, then auto-classified values; the explicit precedence keeps user overrides authoritative. Works for all three holders (Takumi's DS gained `% cb` on 2026-09-28). The response gains an `auto_classified: true` flag and a `classifications` array showing the reason per row (`tier`, `foreign-default-exclude`, `foreign-override`, `installment`, `petrol-exclusion`, `no-promo`, `no-tier-match`).

**The Promotion Bureau follows automatically** (`sync_promotions`, default `true`; user, 2026-09-28). After writing, the CLI re-syncs every [[../../../docs/databases/promotion-bureau|Bureau]] row the new rows can count toward: for each campaign on the card, the row for the quota period the transaction date (or, for a cycle quota, the `Bill Cycle Date`) falls in. Eligible rows are linked, the reward is split again first come first served, and the shares and trackers are updated. Then **every linked row's `% cb` / multiplier / `ใช้คะแนน` is set to what the split expects**. The split can overrule `auto_classify`: a 5% row past UOB One's ฿500 becomes 1%, and a UOB World row past the ฿20,000 becomes `×2`. See [[../../../docs/concepts/promotion-bureau#Kept in step with the ledger|Kept in step with the ledger]]. `--dry-run` only names the rows it would sync. Pass `"sync_promotions": false` only when the user asks for it.

**`bill_cycle` and `due_date` are optional.** Omit them and the CLI infers both, per row, from the card's bank pattern (see [[../../../docs/concepts/bill-cycle-patterns|bill-cycle-patterns]]): the cycle accumulating today, or the later cycle that will bill the purchase. **A purchase made on the cut-off day goes on the next statement** (user, 2026-12-06), even when it's entered that day; AEON is the exception. So one batch can span two cycles: the envelope's top-level `bill_cycle` / `due_date` are then `null`, and each `created` entry carries its own `bill_cycle`. Pass them explicitly whenever the transaction's cycle isn't the inferred one — that covers both **backdating** (a row that belongs to a closed statement, e.g. a late-posted purchase) and **foredating** (a row scheduled into a future cycle, e.g. an installment term, a prepayment, or a row dated next month). They're "both or neither" — supplying only one is a spec error.

`multiplier` is optional. At top level it applies to every transaction in the batch; per-transaction it overrides the batch default. Valid values: `"×0"`, `"×2"`, `"×3"` (Takumi only), `"×4"`, `"×5"`, `"×6"`, `"÷4"`. **At most one** multiplier checkbox is set per page — that's a hard rule on the Notion side; if you tried to set two, the formulas would double-count. Omitting `multiplier` leaves all checkboxes false, which Notion's formula treats as **×1** (the default earning rate).

Output: a JSON envelope `{holder, card, card_page_id, bill_cycle, due_date, processed, count, created: [{id, url, name, amount, date}, ...], promotions}`. Surface the count + a compact list back to the user. Don't dump full URLs unless asked.

`promotions` is `{synced, fixed, missing, warnings}`. `synced` has one entry per Bureau row, with the credit and shares for cashback campaigns, its `writes`, and any of *your* rows it left `not_linked` or `flagged` (with the reason). `fixed` lists the fields changed to match the split. `missing` lists periods that have no Bureau row yet, each with the `create_with` spec for [[../sync-promotion/SKILL.md|/sync-promotion]]. An `error` key means the sync failed but the rows **are written**: never re-run the add. Re-run `/sync-promotion` instead.

**Rollback** (cleanup or mistakes): `uv run scripts/python/add-transaction/archive.py --ids <page-id>[,<page-id>...]`. Archiving is idempotent, but it doesn't re-sync the Bureau: if the archived row was linked to one, re-run `/sync-promotion` on that row.

## What the user supplies

1. **Cardholder** — one of `Takumi` (เว็บ) / `Baiboon` (ใบบุญ) / `Nuta` (นุตา). Determines which Transactions DB you write to and which Cards DB you query for the relation.
2. **Card name** — e.g. `First Choice`, `UOB World`. Must match an existing row in that holder's Cards DB by `Name`.
3. **Billing window for the batch** — `Bill Cycle Date` and `Due Date`, both single ISO dates, applied uniformly to every transaction in the batch unless the user splits the batch. Almost always **leave these out of the spec**: the CLI infers them from the card's bank pattern using today's date and each row's date (see [[../../../docs/concepts/bill-cycle-patterns|bill-cycle-patterns]] for the per-issuer rules and the cut-off behaviour). Supply them explicitly whenever the transaction's cycle isn't today's active one — backdating to a closed statement *or* foredating to an upcoming one. The two dates **must be consistent for the same card** — a bill cycle has exactly one due date on each card, set by the bank. If the user gives you a `bill_cycle` you've already seen paired with a different `due_date` on the same card, stop and confirm before writing.
4. **The transaction list** — one or more entries, each carrying:
   - **Transaction date** (`Transaction Datetime`) — ISO date.
   - **Merchant string** — the *full*, *verbatim* merchant name as supplied.
   - **Amount in baht** (`ยอดชำระ`).
   - Optional **Note**.
5. **Point multiplier** (optional) — see `multiplier` in the JSON spec above. For cards that **never** earn points (e.g. UOB One), the user expects `×0` set on every transaction; ask once per session and then apply for the whole batch.

The user often bundles entries under date headings ("## 13 May") — split them out into one Notion page per amount, all sharing that date.

## Hard rules (the script enforces these — listed here so you can explain them when the user asks)

### 1. Merchant name is verbatim

The `Name` field (title) must contain the **entire merchant string the user provided**. No truncation, no normalization, no expanding abbreviations, no removing currency tags or country codes.

- `TMN 7-11 BANGKOK TH` → `Name = "TMN 7-11 BANGKOK TH"`. Not `"TMN 7-11"`, not `"7-Eleven"`.
- `HTTPS://WWW.MAKRO.PRO/ BANGKOK TH` → `Name = "HTTPS://WWW.MAKRO.PRO/ BANGKOK TH"`. Not `"Makro"`.
- When the user says **"repeat this exact name"**, every page in that group gets the same `Name`, even if the amounts differ.

If you ever feel tempted to shorten a name to make it look tidier, **stop** — the verbatim string is what lets the user reconcile against their bank statement.

### 2. Correct holder → correct database

Pick the data source by holder. **Never** cross-write — a Baiboon transaction must never land in Nuta's DB, etc.

| Holder   | Transactions data source ID                | Cards data source ID                       |
|----------|--------------------------------------------|--------------------------------------------|
| Takumi   | `1aacb755-f0f1-81dc-8e9f-000b20891025`     | `1aacb755-f0f1-818a-a284-000b17d155de`     |
| Baiboon  | `181cb755-f0f1-8167-b5b6-000bc6d47469`     | `99bb5ba6-79b1-47e2-9b8f-fa3102d5b294`     |
| Nuta     | `2a1cb755-f0f1-8110-9795-000bf7d48b4f`     | `2a1cb755-f0f1-8188-9b00-000b5fa448b8`     |

`CLAUDE.md` at the repo root is the source of truth for these IDs — re-read it if anything feels stale.

### 3. The Card relation must resolve

Before creating any pages:

1. The CLI resolves the card with `lib.cards.find_card(<holder cards DS>, "<card name>")`, which queries the holder's Cards DS through the Notion API.
2. Filter the results to an **exact** match on the card's title. Reject substring matches (`Krungsri JCB` is not `Krungsri NOW`; `UOB One` is not `UOB World`).
3. Capture the card page URL (`https://www.notion.so/<id>`). Pass it in the `Card` property as a **JSON array string** containing one element:

   ```json
   "Card": "[\"https://www.notion.so/<card-page-id>\"]"
   ```

   The Notion `Card` relation column is documented in the schema as "JSON string of a single page URL". A single-element JSON array is the working format.

- **Zero matches** → stop and tell the user the card name was not found in that holder's Cards DB. Do not invent or guess. Suggest they check the spelling against `docs/cards/_stubs.md`.
- **Multiple exact matches** → stop and ask which one.

### 4. `Processed` is true by default

Always set `"Processed": "__YES__"`, regardless of the real processing status. This is current user policy — only override if the user explicitly says "leave Processed false" for a batch.

### 4a. Multipliers are mutually exclusive

Only **one** of `×0` / `×2` / `×3` / `×4` / `×5` / `×6` / `÷4` can be checked per transaction page. If a card's policy says it always earns at a particular tier (e.g. UOB One = `×0`), pass `multiplier` once at the batch level and the CLI applies it to every entry. A page with **no** multiplier checkbox set is treated as `×1` (default earning) by Notion's `คะแนนที่ได้จริง` formula — never set `×1` manually because that field does not exist.

### 4b. Cashback rate (`% cb`) on Baiboon's and Nuta's transactions

All three holders' Transactions DSes have a `% cb` field (number, percent display); Takumi's since 2026-09-28. The CLI accepts `cashback_percent` at batch and per-tx level; the value is the **raw fraction** (e.g. `0.05` for 5%).

When the user supplies tier rules per card (see *Card-specific earning policies* below), classify each transaction's merchant against the tier table and pass the resulting `cashback_percent` per tx. Don't ask the user to compute the fraction — apply the policy yourself, but surface ambiguity (e.g. an aggregator merchant that could bundle several tiers).

**Zero-cashback rows: leave `% cb` unset.** When the tier classification yields 0% (a row that earns no cashback under the card's policy), **omit** `cashback_percent` entirely rather than passing `0`. The Notion field stays empty, which is how the user wants ineligible rows represented. Only pass a numeric `cashback_percent` when the row actually earns something.

### 4c. Note explains exclusion reasons

If a transaction earns **no** cashback / points for a reason that is **not** the card's default policy, write the reason into `Note`. Examples that need a Note:

- A foreign merchant (country suffix like `US`, `USA`, `JP`, `SG` in the merchant string) charged in THB → `"Foreign merchant (<country>) charged in THB — no points/cashback on Thai-issued cards."`
- A UOB-card petrol-station charge → `"Petrol station — UOB cards earn no points/cashback at fuel merchants."`

Examples that **don't** need a Note:

- A UOB One transaction at `×0` — that's the card's default policy, already obvious from the card relation.
- A UOB One transaction at 1% cashback (the "everything else" tier) — that's normal tiering, not an exclusion.
- A Nuta UOB One `TMN 7-11` row at 1% (not 5%) — the cashback tier table already documents that `TMN 7-11` is the "else" tier; no per-row Note required.

The Note exists so a future reviewer of the transactions can immediately see *why* a row diverges from the card's normal earning rate without having to consult the card's policy doc.

### 5. Properties to set on each page

| Notion property                          | Value                                                                |
|------------------------------------------|----------------------------------------------------------------------|
| `Name`                                   | verbatim merchant string                                             |
| `Card`                                   | JSON array string with the matched card's page URL                   |
| `ยอดชำระ`                                 | numeric, in baht                                                     |
| `date:Transaction Datetime:start`        | ISO date (e.g. `"2026-05-13"`)                                       |
| `date:Transaction Datetime:is_datetime`  | `0` (unless the user supplied a time)                                |
| `date:Bill Cycle Date:start`             | ISO date for the batch                                               |
| `date:Bill Cycle Date:is_datetime`       | `0`                                                                  |
| `date:Due Date:start`                    | ISO date for the batch                                               |
| `date:Due Date:is_datetime`              | `0`                                                                  |
| `Processed`                              | `"__YES__"`                                                          |
| `Note`                                   | only if the user provided one                                        |

**Leave alone** (do NOT set unless the user explicitly asks):

- `Process Date` — bank-side; we don't know it at write time.
- `Credit Return`, `ชำระแล้ว` — payment-lifecycle flags.
- Takumi-only `หมวดหมู่` (category) relation.

**`ใช้คะแนน`** (points-redemption) IS supported via the `points_redeemed` spec field — positive deducts from the lifetime balance (e.g. `1400` for "Major Combo set 1 ชุด redeemed for 1,400 points"), negative adds back (manual adjustment / refund of a prior redemption). The field exists on all three holders' Transactions DSes. Two conventions for a clean redemption row:

- Pair with **`amount: 0`** (zero baht — the bank doesn't deduct baht on a redemption).
- Pair with **`multiplier: "×0"`** so the realized-points formula doesn't accidentally earn anything on a 0-baht row.

**Off-cycle dating — backdate *and* foredate are both supported.** The CLI's default `bill_cycle` / `due_date` inference uses *today* as a floor (a row dated after the cut-off day moves on to the cycle that will bill it), so a row that belongs to a closed statement (backdate, e.g. dated three weeks ago), or one the inference would misplace (foredate, e.g. an installment term) — pass `bill_cycle` and `due_date` explicitly so the pair stays consistent with the card's bank pattern (see [[../../docs/concepts/bill-cycle-patterns]]). They're "both or neither". Same rule whether you're shifting earlier or later — the inference is just a default, never a constraint.

Point-multiplier checkboxes (`×0` `×2` `×4` `×5` `×6` `÷4`, plus Takumi-only `×3`) are set explicitly via the spec's `multiplier` field — see *Rule 4a* and the card-specific policies below.

**`% cb`** (all three holders) is a writable `number` property displayed as a percent — storage is the raw fraction, so `0.05` shows as `5%` in the Notion UI. The CLI accepts it as `cashback_percent` at batch level or per-tx. **`cashback`** (all three holders) is a read-only formula = `% cb` × `ยอดชำระ` — never write to it.

## Active promotions (apply per card, per transaction date)

Cashback rates are **promotion-driven**, not permanent card properties. Active promotions live as structured YAML at `scripts/repositories/promotions/<id>.yaml` (see [[../../scripts/repositories/README|repositories/README]] for the schema and [[../../docs/concepts/promotions|docs/concepts/promotions.md]] for the cross-cutting model). When you classify a transaction, the **easiest path is `"auto_classify": true`** in the spec — the CLI runs the lib for you, fills `% cb` / multiplier / Note per the active promo, and surfaces the reason for each row.

If you want to classify by hand (e.g. to override a heuristic the lib can't yet make), use the per-promo rules documented in `scripts/repositories/promotions/<id>.yaml` and set `cashback_percent` per row explicitly.

### UOB One — [[../../docs/promotions/uob-one-2026|UOB One 2026 promotion]] (effective `2026-01-01` → `2026-12-31`)

- **Points**: this card **does not earn points** — card-level rule, not promo-driven. Always pass `"multiplier": "×0"` at the batch level. No exceptions.
- **Cashback tiers**:
  - **10%** on BTS / MRT / AMZ (Café Amazon).
  - **5%** on 7-11 (**not** `TMN 7-11` — that's a TrueMoney top-up at 7-Eleven, falls through to 1%), WATSON, GRAB Thailand-only (`WWW.GRAB.COM` and `GRABTAXI`).
  - **1%** on everything else not excluded.
- **Installment rule**: rows whose merchant name ends `NN/NN` get **1% per installment row**, regardless of merchant tier. The cashback is *not* given all at once at purchase time — it accrues per installment.
- **Caps**: ฿500 a calendar month for 10% and 5% together, and ฿2,000 a statement cycle for 1%. Both are shared across the whole account and split first come, first served. `auto_classify` can't see them. The Bureau sync after the write applies them: past the ฿500, a 10%/5% row becomes 1%; past the ฿2,000, `% cb` is unset.
- Subject to the [general earning exclusions](#general-earning-exclusions) below; the promo does not override either default exclusion.

### UOB One — [[../../docs/promotions/uob-one-2027|UOB One 2027 promotion]] (posting date `2027-01-01` → `2027-12-31`)

UOB's 2027 terms (27CA93) cut the bonus tiers and add exclusions. `uob-one-2027.yaml` encodes them, so `auto_classify` handles rows dated 2027:

- **3%** (was 10%) on BTS / MRT / AMZ; **2%** (was 5%) on 7-11, WATSON, GRAB. Same ฿500 a month for both together, same ฿2,000 a cycle for 1%.
- **No cashback** (`% cb` unset, the reason in `Note` from the YAML): **every `TMN` charge** (TrueMoney Wallet, so `TMN 7-11` drops from 1% to nothing), **Makro PRO and Makro stores** (MCC 5199), **public transport and tolls other than BTS/MRT** (`SRT RED LINE`, `ARL.`, expressways), and government services (MCC 9222/9311/9399/9402/9405 — no string shows these; mark by hand).
- **Posting date decides, not the transaction date.** A charge on 30–31 Dec 2026 that posts in January earns the 2027 rate. `auto_classify` reads the transaction date and gives it the 2026 rate; the Bureau sync after the write classifies by posting date and fixes its `% cb` (reported under `fixed`). It only fixes rows it links: a `TMN …` or Makro PRO row that posts in January keeps the 1%, so clear its `% cb` and add the Note by hand.

When in doubt about whether a particular merchant string falls into a tier, surface the ambiguity to the user — don't try to re-classify by editing the merchant name (that would violate Rule 1).

### Lotus's Beyond — coins in quarters, `×6` at Lotus's (since 2026-10-05)

The card earns Lotus's coins: 0.25 a whole ฿50 per statement line, 1.5 at Lotus's. The card's `คะแนนต่อ 1 หน่วย` is 0.25 at ฿50 a point, so `auto_classify` ticks **`×6`** on `LOTUS'S …` / `LOTUSS …` / `TMN*LOTUS HYPER …` rows (reason `+lotus-coins`), and **`×0` with a Note** on what the card's coin terms exclude and the merchant string shows: Bangchak (and every fuel station from 1 Dec 2026), phone operators (AIS, TRUE, dtac), utilities, `WWW.MAKRO.PRO` (taken as MCC 5199; Makro's MCC is open, see the card note), AIA, transport and tolls, e-wallet top-ups, installments (`+lotus-coins-exclusion`). Leave `% cb` unset; Lotus's cashback campaigns ([[../../../docs/promotions/lotuss-lbs3|LBS3]], [[../../../docs/promotions/lotuss-smp1|SMP1 / SMT2 / SMT3]]) pay through the Bureau and Takumi's tracker, so a `×0` phone bill can still count toward SMP1. [[../../../docs/promotions/lotuss-lan|LAN]] (Oct–Dec 2026) and its successor LNY (Jan–Feb 2027) pay on Lotus's own spend, card or UCHOOSE QR only, never `TMN*LOTUS`. [[../../../docs/promotions/lotuss-qrt4|QRT4]] pays ฿10 on each ฿100 slip at restaurants and four other categories; its credits arrive within days as `CB TMN QR QRT4<MON><YY>`: book them negative, `×0`, `% cb` unset, like the other `CB …` lines. Its successor QT1 (Jan–Jun 2027) takes Tap & Go and UCHOOSE QR only, never `TMN …`. See [[../../../docs/cards/lotuss-beyond|card note]].

### AEON World Mastercard — Makro PRO earns no points (from 2025-11-11)

AEON withholds points on a list of MCCs from 11 Nov 2025 ([[../../docs/cards/aeon-world-mastercard|card note]]). Both Makro PRO strings, `WWW.MAKRO.PRO BANGKOK TH` and `HTTPS://WWW.MAKRO.PRO/ BANGKOK TH`, are treated as MCC **5199** (excluded) → `×0` with Note. The second was added on 2026-11-13, when the AEON app showed no points on it (user). The exclusion is **points only**: AEON World 5% and NTW1 still count both strings (user, 2026-11-01). Encoded as `points_excluded_merchants` in the card YAML, so `auto_classify` applies it (reason suffix `+merchant-points-exclusion`), `[บัตรหลัก]` prefix included.

**AEON Rabbit** (Takumi-only) goes further: no points on **any** transaction from 2025-11-11 — the same field with `prefix: "*"`. See [[../../docs/cards/aeon-rabbit|card note]].

### UOB Makro & Makro merchants — standalone `MAKRO_…` vs `MAKRO.PRO` / `TMN MAKRO`

Makro appears under two very different merchant strings that earn **oppositely** (confirmed by user 2026-07-13 — see [[../../docs/cards/uob-makro|UOB Makro card note]]):

- **`HTTPS://WWW.MAKRO.PRO/…`** (Makro PRO online) and **`TMN MAKRO…`** (TrueMoney-Makro) → **normal earning**: points + cashback per the card's usual policy. These are *not* a Makro carve-out.
- **Standalone `MAKRO_…`** (in-store, e.g. `MAKRO_CHIANG MAI … TH`) → **no cashback** and **`×0` points** on UOB cards generally (seen on UOB One / UOB World / UOB Premier).
  - **Exception — the UOB Makro co-brand card**: standalone `MAKRO_…` earns **`÷4` points** (quarter rate), still **no cashback**. Pass `"multiplier": "÷4"` and leave `% cb` unset.

Only the **UOB Makro** card gets `÷4`; every other UOB card stays `×0` on standalone `MAKRO_…`. Encoded since 2026-12-11 (`UOBMakro`, reason `+makro-rate`), so `auto_classify` applies it.

**From 1 Jan 2027** (UOB's terms, by posting date): UOB World, Premier and Makro earn **no points** on TrueMoney (`TMN…`), 7-Eleven, transport and tolls (BTS and MRT included), government and MCC 5199. On World and Premier that includes Makro PRO and Makro. UOB Makro keeps `÷4` at Makro stores and now at Makro PRO too. All of it is in the card YAMLs' `points_excluded_merchants`, so `auto_classify` handles it. A 30–31 Dec 2026 row that posts in January needs `×0` by hand, except on UOB World, where the ×5 sync corrects it. See [[../../../docs/cards/uob-world#From 1 Jan 2027|UOB World]] and [[../../../docs/cards/uob-makro|UOB Makro]].

### UOB World — `×5` points bonus, `×2` base, no cashback ever

A **points** card, not a cashback one — leave `% cb` unset on every row, always. The earning rules predate the promotions system and were only written down 2026-08-20; they are now encoded, so **`auto_classify` handles this card**.

- **`×5`** — the standing bonus ([[../../docs/promotions/uob-world-points|uob-world-points]], effective `2025-01-01` → open-ended).
- **`×2`** — the card's *base* Thailand rate and the post-quota fallback (`points_default` on the card YAML). Note it is `×2`, not `×1`: an unboosted row still earns double.
- **`×0`** — petrol and e-wallet top-ups (`… (TOP` / `TOP UP`; both UOB-wide, `UOBCard`, no cashback either), and foreign-merchant-in-THB.
- **No 7-11 / TrueMoney exclusion until 31 Dec 2026**, so `TMN 7-11` and `TMN ISERVICECCP` earn the full `×5` through December. From spend posted 1 Jan 2027, TrueMoney, 7-Eleven, transport (BTS/MRT included) and Makro earn `×0`: see *UOB Makro & Makro merchants* above.

**The ≈฿20,000 per-cycle bonus quota is the Bureau's job, not `auto_classify`'s.** `lib.promotions.classify` is a pure function of (card, date, merchant). It can't see cycle-to-date spend, so it always returns `×5`. The Bureau sync after the write fixes that when the cycle has a `<year>M<month> — UOB World ×5` row. A row wholly past the quota becomes `×2` with the quota Note. The row the quota ends in keeps `×5` and gives the over-quota points back through `ใช้คะแนน` (`UOBWorldBonus`). If the cycle has no Bureau row, `promotions.missing` says so. See [[../../docs/cards/uob-world|UOB World card note]].

### KTC UnionPay — UnionPay QR 6% off, already inside the charge

Takumi (…1346) and Baiboon (her own …2310) pay with KTC UnionPay by UnionPay QR only, and UnionPay's monthly offer takes 6% off at payment (up to ฿60 a slip, one slip a card a day, ฿300 a card a month, until UnionPay's pool runs out). `ยอดชำระ` is **what KTC charged**, i.e. the net amount (฿67.68 for a ฿72 price). A receipt, or the app at payment time, may show the price before the discount: use the charged figure. Leave `% cb` unset, since nothing is credited later. The Bureau follow-up keeps `UnionPay QR …1346` / `…2310` in step and reports the month's pool under `quota`. See [[../../../docs/promotions/unionpay-qr|unionpay-qr]].

### UnionPay at the MRT — 15% off, already inside the charge

A participating UnionPay card (AEON UnionPay, KTC UnionPay, …) tapped at an MRT Blue or Purple Line gate gets 15% off the fare, 16 Mar – 31 Dec 2026, up to ฿550 a card a month, while UnionPay's monthly pool lasts. The statement shows the net fare, so `MRT-BEM …` ฿50.15 is a ฿59 fare less ฿8.85. Book what was charged and leave `% cb` unset: nothing is credited later. On Takumi's AEON UnionPay …2918 the Bureau follow-up keeps `UnionPay MRT …2918` in step (from Oct 2026, user 2026-11-01). See [[../../../docs/promotions/unionpay-mrt|unionpay-mrt]].

### CardX JCB — ongoing card-level policy (not yet framed as a dated promotion)

- **Cashback**:
  - **3%** on **in-store** transactions billed in the **local currency** of **Japan, South Korea, Hong Kong, Singapore, or Taiwan** (e.g. a JPY purchase at a Tokyo shop, a HKD purchase in Hong Kong). Online purchases are excluded; assume in-store unless the merchant string clearly indicates online (`HTTPS://…`, `*.COM`, etc.).
  - **No cashback** everywhere else — including domestic Thai (`… BANGKOK TH`), foreign merchants billed in THB, and any of the five eligible countries when the bill is in THB instead of local currency.
- **Points**: no special multiplier; default earning (no `multiplier` field set).
- Pass `cashback_percent: 0.03` for eligible rows; **omit** `cashback_percent` entirely for ineligible ones (see Rule 4b on leaving 0% rows unset).
- If/when the issuer publishes a dated CardX promotion, promote this section into `docs/promotions/cardx-jcb-<year>.md` and link from here.

### First Choice — ad-hoc promotions (not yet documented)

The user runs First Choice cashback as short-duration promos and patches rows manually as they're announced. **Don't infer** a cashback rate on First Choice — wait for the user's instruction. When the user is ready to document a First Choice promo at the promotion level, create `docs/promotions/first-choice-<period>.md` and link from this skill.

**Installments on First Choice earn nothing — two credit lines, not one.** The card runs a credit-card line *and* a personal-loan line simultaneously (user, 2026-08-10). A pay-in-full purchase lands on the card line and earns normally; a **merchant-offered installment** (0% interest, up to 10 months) is booked against the **personal-loan** line, which earns no points and no cashback at all. That's a different product doing the lending, not a reward exclusion — so there's no promo override to look for.

The other shape is **U Plan**: pay in full at the merchant, then ask Krungsri to re-split it; the charge stays on the card line for good (the statement's `FIRST CHOICE PLAN ON DEMAND` block), never the personal-loan line (0% over 3 months, or with interest over 4–10). Those rows earn no points but **may** earn cashback per the active promotion, and the original charge still counts toward NW4 and the like. U Plan is tracked as a plan-level campaign — see [[../../docs/concepts/installment-reward-campaigns]] and [[../add-installment/SKILL.md|/add-installment]]'s `campaign` key.

### Installment terms on Krungsri cards earn nothing (`KrungsriFamilyCard`)

On four Krungsri cards — First Choice, Krungsri JCB, Krungsri NOW, Krungsri Visa (the ones carrying the flag) — an installment purchase's points and cashback are granted **in full at the moment of purchase**, not spread across the terms. Each `NN/NN` term therefore earns nothing on its own; crediting them would double-count the reward.

Card-level flag, so `auto_classify` applies it automatically — reason tag `<base>+installment-rewards-upfront`, and it zeroes **both** axes (unlike the 7-11 / TrueMoney rule, which is points-only). A promo with an explicit `installment_rule` outranks it.

### Installment campaigns — ดีจังผ่อน (CardX) and U Plan (Krungsri)

Some plans belong to a bank campaign that withholds points for the plan's whole life. Both known campaigns are post-purchase conversions, so **the merchant string can't reveal them** and `auto_classify` cannot infer them:

- **`dee-jang`** — CardX ดีจังผ่อน 0%, typically **4** terms, `×0` points, cashback unaffected. Only plans in this campaign lose points; other CardX JCB installments earn normally, which is why this is not a card flag.
- **`u-plan`** — Krungsri U Plan: 0% over **3** terms, or with interest over 4–10. `×0` points, cashback varies by promotion. The original charge still counts toward Krungsri's cashback campaigns (NW4, IS4), once.

These are declared at plan start via [[../add-installment/SKILL.md|/add-installment]]'s `campaign` key and then inherited by [[../populate-installment/SKILL.md|/populate-installment]] from the `Note` on earlier terms. If you're writing an installment row through *this* skill instead, set `multiplier: "×0"` and copy the campaign's exact note from `scripts/repositories/installment-campaigns/<id>.yaml` — the note is what makes future terms inherit correctly.

### Foreign-merchant-in-THB → promotion overrides

By default, foreign-merchant-in-THB earns neither cashback nor points. An active promo can grant **cashback** if it explicitly names the merchant; **points** are almost never overridden — set `×0` on the row to encode "no points despite the cashback exception". Document the override in the promo's note (`docs/promotions/<…>.md`) and reference it in the row's `Note`.

## General earning exclusions

These apply across **every** card we manage (Takumi, Baiboon, Nuta) by **default**. An active promotion can override the cashback side of rule 1 with an explicit merchant inclusion, but the points side almost never moves:

1. **Foreign merchants billed in THB earn neither points nor cashback** by default, even when the card would normally earn at a higher tier. Examples in the data: `X CORP. PAID FEATURES BASTROP US`, `Google YouTubePremium Mountain View USA`, `AGODA.COM THE QUARTE Internet SG`. Country suffix tells you the merchant is foreign, but the exclusion hinges on the charge being **billed in THB** — the suffix alone is not enough. Promotion overrides for cashback are possible (e.g. First Choice May 2026 → 1.5% on Agoda); promotion overrides for points are almost never seen — set `×0` on the row.
   - **Both alpha-2 and alpha-3 suffixes count.** The same issuer bills `APPLE.COM/BILL CORK IE` one month and `… CORK IRL` the next, so `lib.promotions` matches both forms. Three tokens are **deliberately treated as domestic** — don't "complete" the list with them:
     - **`THA`** — the alpha-3 form of Thailand, on 712 rows (`WWW.SFCINEMACITY.COM-C BANGKOK THA`). Domestic.
     - **`MTH`** — an issuer variant spelling of Thailand (`7-11 PHOTHARAM ROAD CHANGPHUEAK MTH`). Domestic.
     - **`VAT`** — the tax line `SALES DR RETR FEE - INC OF VAT`, not Vatican City. An accounting row.
     - **`CHN`** — foreign, but *not* foreign-in-THB: every occurrence is a CNY-billed `Alipay Shanghai CHN` / `UNIONPAY MERCHANT BEIJING CHN` row on Nuta's AEON UnionPay, i.e. the genuine-foreign-currency case below. Excluding it would zero out the one card that earns on them. Note the asymmetry with alpha-2 `CN`, which *is* treated as foreign — `CN` has never appeared in the data.
   - **Not excluded — genuine foreign-currency charges.** A transaction billed in the actual foreign currency (the line reads `X USD (Y THB)` — a foreign amount converted to a THB figure for the statement; enter the THB figure in `ยอดชำระ` and record the foreign original in `Note`) is a normal international purchase and earns points/cashback per the card's policy + any active promo. Don't mark it excluded on the country suffix alone. Any `×0` / no-cashback on such a row comes from a *different* rule (e.g. Krungsri NOW's online-category → `×0` and its ฿300/calendar-month cashback cap) — say **that** in the `Note`, not a foreign exclusion.
2. **Petrol stations earn neither points nor cashback — on the cards that carry the exclusion.** Watch for merchant strings containing PTTST, PTT, BCP, BANGCHAK, BSRC, ESSO, SHELL, CALTEX. Note that Thai brands bill under multiple string forms — Bangchak appears as `BCP`, the spelled-out `BANGCHAK-…`, and `BSRC-…` (Bangchak Sriracha, the former Esso Thailand network — e.g. `BSRC-PHAAPOOM ENERGY LAMPHUN TH`).
   - **Confirmed excluding**: all **UOB** cards (One, World, Premier, Makro) and **ttb so smart**.
   - **Confirmed *not* excluding**: **First Choice** (Krungsri) — SHELL / PTT rows earn at the card's normal rate (confirmed by user 2026-05-28).
   - **Points-only, automatic**: **Krungsri JCB** — Krungsri's year-long Thai-petrol campaign withholds *points* on fuel (user, 2026-09-27). `auto_classify` sets `×0` with the Note `Petrol station — Krungsri's year-long Thai-petrol campaign withholds reward points on fuel spend.` (reason `+petrol-points-exclusion`), leaving cashback alone — `KrungsriJCB` in `scripts/python/lib/earning/families.py` since 2026-09-28. Rows hand-marked before then carry the older `(Bangchak/BSRC)` wording; leave them.
   - **Confirmed *not* excluding (points)**: **KTC UnionPay** — the 2026-09-27 …1346 statement's 68 points need both `BANGCHAK …` ฿940 and `BSRC-…` ฿686.20 to earn. KTC's terms only cap petrol at ฿30,000 per card per month ([[../../docs/promotions/ktc-forever|ktc-forever]]).
   - **Unknown**: Krungsri Visa / Krungsri NOW / CardX / other KTC cards / AEON / Lotus / SPayLater — surface to the user before applying or denying cashback.

   The exclusion is card-level (the `UOBCard` / `TTBCard` classes in `scripts/python/lib/earning/`), so `auto_classify` applies it automatically for the confirmed cards — reason tag `petrol-exclusion`.
3. **7-11 and TrueMoney earn no *points* on Krungsri-family cards** (user, 2026-08-08; applied to rows dated 2026-08-01 onward). Covers direct 7-Eleven (`7-11 …`), 7-Eleven via TrueMoney (`TMN 7-11 …`), and **every** other TrueMoney charge — `TMN*PROMPTPAY30`, `TMN*LOTUS`, `TMN*FAST FOOD`, `TMN MAKRO`, etc. TrueMoney is matched on the `TMN ` / `TMN*` prefix.
   - **Points-only.** Cashback is *not* withdrawn — First Choice cashback promos still pay at these merchants, and the user adjusts First Choice cashback by hand. A row carrying both `% cb = 2%` and `×0` is correct, not a mistake.
   - **Confirmed excluding**: First Choice, Krungsri JCB, Krungsri NOW, Krungsri Visa (the cards carrying the flag — not every `issuer: Krungsri` card).
   - **Exempt**: **Lotus's Beyond** — Lotus's, 7-Eleven and TrueMoney are all CP ALL businesses, so those merchants keep earning there.
   - **Not in the family**: **CardX JCB** — CardX is SCB X group, unrelated to Krungsri. It shares only the `bill_cycle_pattern: krungsri` key (a BC/DD *shape*, day 5 + 20 days); don't read that as family membership.

   Card-level rule (`KrungsriFamilyCard` in `scripts/python/lib/earning/`), so `auto_classify` applies it automatically — reason tag suffix `+truemoney-711-points-exclusion`. Full rule: [[../../docs/concepts/krungsri-truemoney-711-exclusion]].
4. The Notion **cashback formula** on Baiboon's and Nuta's transactions and the **realized-points formula** on every transaction already encode these rules where they can; but the formulas can't tell "foreign-merchant-in-THB" apart from a regular domestic THB charge, so the computed cashback/points on such transactions may overstate reality. Flag it when the user asks for a cashback total.

### A note on Notion percentage fields

Notion's `number` property type with a "percent" format displays as `1%` while the underlying stored value is `0.01`. If you ever read a `% cb` value via the API and want to render it, multiply by 100. When writing via the API, pass the raw fraction (`0.01`), not `1`. We don't currently write percentage fields directly — this caveat is documented so future formula work doesn't trip on it.

## Procedure

1. **Confirm holder and parse the batch.** If the holder is ambiguous from context, ask.
2. **Build the JSON spec** described in *Primary execution path*. Every amount the user listed becomes its own entry in `transactions`, even when the merchant string repeats across amounts.
3. **Run the script.** Pipe the JSON in, read the JSON envelope back.
4. **Report back** with the count, the merchant/amount/date list, and the card. Don't dump every Notion URL unless asked. From `promotions`, report: the fields it `fixed`, any row of yours `not_linked` or `flagged`, each Bureau row's new share when it changed, `missing` periods (offer to create them), and `warnings`.

## After writing

If anything in the API response looks off (a `Card` field that didn't resolve, a missing amount, a date that came back unset), surface it immediately and offer to retry the affected pages.

## What this skill does NOT do

- Does **not** edit existing transactions. For property patches on already-created rows (filling `% cb` after tier classification, adding a `Note`, fixing a missed multiplier), use [[../update-transaction/SKILL.md|/update-transaction]].
- Does **not** create bills (`บิลเรียกเก็บค่าบัตรเครดิต`). Bills are separate DBs and out of scope.
- Does **not** add cards. The card must already exist in the holder's Cards DB.
- Does **not** translate Thai labels. Property names stay verbatim in code-spans, per project doc conventions.
