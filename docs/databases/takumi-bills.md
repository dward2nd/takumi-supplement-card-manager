---
tags: [database, takumi, bills]
owner: takumi
role: bills
---

# Takumi — Bills (`บิลเรียกเก็บค่าบัตรเครดิตของเว็บ`)

One row per card per **bank statement** — the amount [[../people/takumi|Takumi]] actually pays the issuer. Created by Takumi on 2026-09-27 when he started keeping his own ledger again, and shared with the scripts' integration the same day.

- **Collection ID**: `63dcb755-f0f1-83df-aaa8-871bb9069dae` (data source; its database is `3e3cb755-f0f1-80a0-80be-f0151b47a900`)
- **Schema**: identical to [[baiboon-bills]] — untitled title property, `Card` (one-way relation → [[takumi-cards]]), `Card (old select)` (legacy SELECT), `วันตัดรอบบิล` (bill cycle date), `วันครบกำหนดชำระ` (due date, 2026-12-11: the ledgers' on a draft, the printed one on a final bill, see [[baiboon-bills#Due date]]), `ยอดชำระ` (amount due), `ยอดคงค้าง` (outstanding amount, 2026-12-11: 0 once paid, else `ยอดชำระ` less his payment rows on the cycle, see [[baiboon-bills#Outstanding amount]]), `จ่ายแล้ว` (paid), `ใบแจ้งยอด (PDF)` (statement), `หลักฐานการชำระ` (payment evidence), `Note`.
- **`Card`**: a relation to Takumi's own Cards DB since 2026-09-30. Before that it was a SELECT whose options began as Baiboon's list, because the DB started as a copy of hers. That SELECT was renamed `Card (old select)` and kept so existing views still work; it will be deleted once the views move to the relation, and scripts ignore it. All 28 existing bills were linked, each to the Cards page its old select named. `/record-statement` links the bills it creates to his Cards page. See [[../concepts/known-divergences]] #1.
- **Last schema-verified**: 2026-09-30

## Different in kind from the supplement holders' Bills

A supplement holder's bill is **computed**: the sum of *their own* Transactions rows for the cycle, drafted by `/prepare-bill` and reconciled against the statement afterwards. Takumi's bill is **the statement**:

- `ยอดชำระ` is the issuer's printed total for that card — principal **plus every supplement section**. Takumi pays the whole card to the bank, usually after Baiboon and Nuta have paid their shares to him.
- The title has no `[DRAFT] ` prefix once the statement is recorded. Before that, a `[DRAFT] ` row is either an estimate from the ledgers (see *Drafting before the statement* below) or a placeholder drafted from a payment slip (see *Slip before statement* below).
- `จ่ายแล้ว` means *Takumi paid the bank*, not *a friend paid Takumi*.

In code Takumi is a `PrimaryHolder` (`scripts/python/lib/holders.py`), whose `statement_bills` is `True`; Baiboon and Nuta are `SupplementHolder`s. That makes the automatic full-bill payment row refuse him: the one that `/update-bill` and `/record-payment` write on a slip (see *Payments* below). `/prepare-bill` drafts his bills from all three ledgers instead of his own rows, and `/update-bill`'s `refresh_from_transactions` re-estimates such a draft the same way. A final bill can't be refreshed (see *Drafting before the statement* below). Slips, statement PDFs, `Note` and an explicit `paid: true` all work through `/update-bill` as usual.

## Drafting before the statement (2026-10-06)

The friends' bills are drafted when a cycle closes. Takumi asked for his own to be drafted alongside them ("draft my own bills too"), with each friend's subtotal shown. Because every statement line lives in exactly one ledger (next section), the printed card total can be estimated before the PDF arrives:

- **Takumi's statement-line rows**, his bank credits (`CB…`) included.
- **Each friend's statement-line rows on that card**, plus their cashback rows. On these cards a friend's cashback row is the bank's credit booked in their ledger: Krungsri `CB…`, their share of First Choice's NW3, AEON's `CASH BACK …`. The exception is a card whose cashback comes back as household credit rows, which the bank never prints (`lib.crediting`: UOB One). On KTC and CardX, which print one statement per card number, only a friend's `[บัตรหลัก]` rows are on his statement.
- **An unmonitored supplement's total**, which no ledger holds. The user reads it off the bank's app and passes it as `unmonitored`. Lotus's 6524 was ฿2,603.25 for 2026-10. The app's total for Lotus's Beyond covers Takumi's …3471 only (user, 2026-12-06), so it checks his part of the bill and …6524's figure is a separate number. For 2026-12 the app's ฿2,486.00 matched his ledger rows to the baht.
- **The previous statement's credit balance**, when it closed below zero (2026-11-10). Nothing is paid against such a statement, so the bank prints the credit as the next one's `BALANCE BROUGHT FORWARD` and the total due falls by that much. The figure is Takumi's bill for the previous cycle when there is one. A credit cycle gets no bill (see [[#Credit balances]]), so otherwise the previous cycle is estimated from the ledgers, going back at most three cycles. The friend's `[ยอดยกมาจากรอบ …]` ± pair records the same credit in their ledger and stays out of the sum, since it would count the credit twice. An overpayment pair also has that shape, and the bank never prints it. First case: Baiboon's AEON World, whose 10 Oct statement closed at −฿15,701.78. The 2026-11 draft had read ฿32,051.00 (her two Makro PRO orders), and became ฿16,349.22 = ใบบุญ ฿32,051.00 + credit brought forward from the 2026-10-10 statement ฿-15,701.78. That matches her own bill and the AEON app's credit used.

`/prepare-bill` with `holder: takumi` writes `[DRAFT] <Card> <YYYY-MM>` at that sum. Its `Note` gives the split, e.g. `฿12,046.73 = เว็บ ฿-5.27 + ใบบุญ ฿12,052.00`, plus a warning when the previous bill isn't marked paid, since the statement would carry that balance. Window mode finds the cycles in all three ledgers, so a card Takumi didn't use still gets a draft when a friend did. It skips cycles with nothing on the principal's statement, such as Nuta's own CardX JCB or a ledger reset. The code is `lib/bill_estimate.py` and `lib.bill_draft.draft_primary_bill`.

`/record-statement` completes the draft in place: title, printed `ยอดชำระ` and `Note`. It reports `estimate_off_by` (printed − estimate). A gap is a lead, not an error: a line nobody recorded, a credit that posted for a different amount, or Takumi's share of a pooled credit that isn't in his ledger yet. When rows are added after the draft, `/update-bill` with `refresh_from_transactions` re-estimates it from the three ledgers (`lib.bill_draft.reestimate_primary_bill`). Pass `unmonitored` again for Lotus's. First uses, 2026-10-06: Krungsri NOW ฿3,839.00 → ฿5,739.00 after his `AMP*AIS SERVICESPaymen` ฿2,000 and its `CB` −฿100, and Krungsri Lady ฿4,305.00 → ฿5,073.00 after his Bangchak ฿800, its −฿8 discount and `CB12_BC3P` −฿24.

**From the bank's app** (2026-10-24). UOB's app shows the account's bill total and each supplement's "transferred" balance before the PDF exists. When the user reads them out, the draft takes the app's total and its Note gives the split, with Takumi's share as the remainder, next to the ledger estimate and the gap. On UOB One the supplement figure includes the cycle's installment terms and leaves out the bank's `UOB One Cashback 1%`, which posts on the primary on the statement date. Purchases dated on a UOB statement date post the next working day, so they go in the next cycle (22 Oct 2026 → 26 Oct, bill 25 Nov). First case, BC 2026-10-22:

| Draft | App total | Split from the app | Ledger estimate |
|---|---:|---|---:|
| UOB One 2026-10 | 36,582.81 | เว็บ 3,295.63 + ใบบุญ 463.00 + นุตา 32,824.18 | 35,121.47 (นุตา ฿1,311.34 and เว็บ ฿150.00 short) |
| UOB World 2026-10 | 18,811.25 | เว็บ 1,892.25 + ใบบุญ 16,919.00 | 19,006.25 (เว็บ ฿195.00 over) |

UOB Makro 2026-10 was ฿0.00 in the app (user: the waived fee and the points). The waived `CR CARD MEMBERSHIP FEE - INC OF VAT` −฿2,033.00 and Baiboon's `PWP: MAKRO_CHIANGMAI 2` −฿171.43 print on this statement, but both had already paid the 2026-09 bill (see *Payments*). The ledger estimate gave −฿2,204.43 because it counts those credits again. It skips their `[ยกยอดมาจาก 2026-09]` cancelling rows as household brackets. The draft was set to the app's ฿0.00.

Lotus's Beyond 2026-12 is the same case. The app showed ฿2,486.00 for Takumi's …3471 and ฿5,298.00 for the card, so …6524 is ฿2,812.00 (user, 2026-12-06). The ledger estimate gave ฿4,014.00: it skips `[ยกยอดมาจาก 2026-11]` +฿1,284.00 but counts the annual-fee waivers it cancels (−฿1,200.00, −฿84.00). The draft was set to the app's ฿5,298.00.

**The 25 Nov 2026 UOB statements** (due 18 Dec) were audited and recorded on 2026-11-27. All 164 of Takumi's lines were already in his ledger, so nothing was created:

| Bill | Printed | Split | Estimate | Off by |
|---|---:|---|---:|---:|
| UOB World 2026-11 | 8,478.79 | เว็บ 6,966.86 + ใบบุญ 1,706.93 − 195.00 carried | 8,673.79 | −195.00 |
| UOB One 2026-11 | 34,607.62 | เว็บ 725.18 + ใบบุญ 164.00 + นุตา 33,718.44 | 32,165.90 | +2,441.72 |
| UOB Makro 2026-11 | 400.00 | เว็บ 138.00 + ใบบุญ 262.00 | 400.00 | 0 |
| UOB Cash Plus 2026-11 | 3,065.58 | นุตา 3,065.58 | 3,148.09 | −82.51 |

- **UOB World**: the −฿195.00 is October's overpayment ([[#Overpayments]]), printed as a credit. The statement nets it.
- **UOB One**:
  - Nuta's section had six lines nobody had recorded, ฿2,785 in all. Grab ฿31 (31 Oct), ฿90 (2 Nov) and ฿100 (11 Nov), and in Chonburi `(M300)M.K.SUKI -C.CHON` ฿1,038, `UNIQLO-C.PLAZA CHONBUR` ฿1,472 (10 Nov) and `LINEPAY*PF LINE 362249` ฿54 (11 Nov). They were added from the statement (user).
  - Two of her 24 Nov rows weren't printed, Grab ฿163 and a Shopee refund −฿134. They post on the 25 Dec statement, so they moved to cycle 2026-12-25.
  - Takumi's estimate predated the bank's `UOB One Cashback 1%` −฿314.28, which posts on the statement date.
  - With posting dates stamped, Bureau `2026M11 — UOB One cb 1%` came to exactly ฿314.28. Nuta's 23 Nov Shopee ฿452 posted on 25 Nov and moved to December.
  - Her household credits were recomputed in place, keeping the tracker link: 1% ฿292.48 → ฿313.60, 5% ฿133.90 → ฿144.95. Her bill was refreshed from ฿30,536.06 to ฿33,259.89.
  - Her −฿117 Shopee refund is dated 19 Nov in the ledger but printed 11 Nov, so the recording doesn't pair it. The cycle and amount are right.
- **UOB Makro**: Baiboon's row became `[บัตรหลัก] MAKRO_MAE RIM CHIANG MAI TH`.
- **UOB Cash Plus** has its own PDF (see [[../cards/uob-cash-plus|uob-cash-plus]]). The estimate predated Nuta's PRIN/INT rows.
- The two `CB-020` credits were the reverse of the statement, which puts `SEP26` on World and `AUG26` on One. The rows' cards were swapped to match (user, 2026-11-27; see [[../promotions/uob-epw538|uob-epw538]]).

First batch, 2026-10-06, BC 2026-10-05:

| Draft | `ยอดชำระ` | Split |
|---|---:|---|
| First Choice 2026-10 | 32,657.03 | เว็บ 11,204.44 + ใบบุญ 17,877.51 + นุตา 3,575.08 |
| Krungsri JCB 2026-10 | 12,227.14 | เว็บ 980.00 + ใบบุญ 11,247.14 |
| Krungsri Visa 2026-10 | 12,046.73 | เว็บ −5.27 + ใบบุญ 12,052.00 |
| Lotus's Beyond 2026-10 | 5,372.25 | เว็บ 2,769.00 + unmonitored …6524 2,603.25 |
| Krungsri Lady 2026-10 | 4,305.00 | ใบบุญ 4,305.00 |
| Krungsri NOW 2026-10 | 3,839.00 | ใบบุญ 3,839.00 |
| Central The 1 2026-10 | 2,763.00 | ใบบุญ 2,763.00 |

First Choice includes the August NW3 credit, ฿800 split three ways and all under `NW3 Cashback 2% (1–31 Aug 2026)`: ใบบุญ −674.54, นุตา −17.84 and Takumi's remainder −107.62. Takumi's share was added the same day, and the draft was re-estimated from ฿32,657.03 to ฿32,549.41.

**Watch the dry run when the 2026-10 statement is recorded.** July's three shares carried the bank's text (`เครดิตเงินคืน NW3_1JUL26-31JUL26`), so `/record-statement` claimed the friends' rows as shares of the bank's line and matched Takumi's remainder. The August rows don't carry that text. A friend's row that says `Cashback` is left out of the share pool, and the first two words (`NW3 Cashback`) won't match the bank's line either. The dry run will then plan a new −฿800 row for Takumi on top of the three shares. Rename the three rows to the printed text before the real run.

## Every statement line lives in exactly one ledger

The ledger model that makes the numbers add up:

| Statement line | Recorded in |
|---|---|
| On a supplement card number | that supplement holder's Transactions DB, plain name |
| On Takumi's primary card, spent by (or charged to) a friend | the friend's Transactions DB, `[บัตรหลัก]`-prefixed — see [[../concepts/supplement-card-model]] |
| On Takumi's primary card, his own | Takumi's Transactions DB |
| Bank fees and Takumi's own credits on the primary card (annual fees, point rebates, cashback his own spending earned) | Takumi's Transactions DB |
| Bank cashback earned by a friend's spending (Krungsri `CB…` campaign credits, AEON `CASH BACK - CREDIT CARD PROMOTION`, First Choice `เครดิตเงินคืน …` shares) | that friend's Transactions DB (`[บัตรหลัก]`-prefixed when printed on the primary card). If the friend's bill for that cycle is already paid, it goes into their **next** cycle so it reduces the next bill (user, 2026-09-27) |
| On a supplement nobody tracks (`unmonitored` — Lotus's 6524, P. PETCHKULJINDA) | no ledger; counted in the bill only |

So for each card, **Σ Takumi's rows + Σ the friends' statement-line rows = the statement's card total**. The friends' household-only rows — computed `UOB ONE CASHBACK n%` credits, `[ยอดยกมา…]` carry-forwards, payment rows — are not statement lines and sit outside that identity.

Bank credits going to Takumi follows his own 2025 ledger, which recorded the bank's `UOB One Cashback 10% 5%` and fee lines on his cards. The friends' cashback is a separate, household-internal credit.

## Recording a statement

[[../../.claude/skills/record-statement/SKILL|/record-statement]] does all of the below from the PDF: it parses the statement (UOB, KBank and AEON so far), splits the lines by card number, adds the `[บัตรหลัก]` prefixes, writes Takumi's rows and creates his bill. Card numbers map to holders through `statement_numbers` in the card YAMLs.

## First statements — 2026-09-27

Takumi began with UOB and KBank (bill cycle 2026-08-25) and AEON (2026-09-10). Each card reconciled to the satang except UOB One, where Notion ran ฿22.00 over the statement: Nuta's `WWW.GRAB.COM BANGKOK TH` ฿22 (7 Aug) had no statement line. Takumi had it archived the same day.

| Bill | `ยอดชำระ` | Split |
|---|---:|---|
| UOB One 2026-08 | 16,005.65 | Takumi 390.97 + Baiboon (2497) 169.00 + Nuta (3818) 15,445.68 |
| UOB World 2026-08 | 4,628.73 | Takumi 4,288.73 + Baiboon (1009) 340.00 |
| UOB Makro 2026-08 | 89.00 | Baiboon `[บัตรหลัก]` 89.00 |
| KBank Shopee 2026-08 | 5,077.00 | Takumi |
| KBank PLUSTINUM 2026-08 | 33,496.44 | Takumi |
| KBank LINE Points 2026-08 | 1,290.00 | Takumi |
| AEON World Mastercard 2026-09 | 35,745.00 | Baiboon `[บัตรหลัก]` 34,260.00 + Takumi 1,485.00 (annual fee − cashback) |
| AEON Rabbit 2026-09 | 1,939.04 | Takumi |
| AEON UnionPay 2026-09 | 5,946.13 | Nuta `[บัตรหลัก]` 5,956.18 + Takumi −10.05 (cashback) |

The same pass renamed 13 friend rows that sat on primary card numbers to `[บัตรหลัก] …` (Baiboon's UOB Makro and AEON World Mastercard rows, Nuta's AEON UnionPay rows), and created six cards in [[takumi-cards]]: KBank PLUSTINUM, KBank Shopee, KBank LINE Points, AEON World Mastercard, AEON UnionPay, UOB Makro.

The UOB statement printed a due date of **18 Sep 2026**; the UOB pattern in [[../concepts/bill-cycle-patterns]] gives 14 Sep (25 Aug + 20). Takumi's new rows carry the printed 18 Sep, and the friends' rows in the same cycle carry 14 Sep.

## Payments

Takumi pays the banks **himself, from his own accounts**, and the transfer slips show that (user, 2026-09-27). A slip is therefore his payment for the whole card, and there is no per-friend split to ask about. Record it as a negative row in **his** Transactions DB with these properties:

- **Cycle and date**: tagged to the paid bill's cycle and dated on the slip.
- **Multiplier**: none.
- **Name**: `ชำระบิลเต็มจำนวน` (paid in full) for a single slip. When several slips add up to the bill, use `ชำระบางส่วน` (partial payment) for the earlier ones and `ชำระเพิ่มบางส่วนจนครบ` (final partial payment completing the bill) for the last. Example: UOB One 2026-08 was paid as ฿15,420.18 on 29 Aug plus ฿585.47 on 31 Aug.

Then attach the slip(s) with `/update-bill` and set `จ่ายแล้ว` once the slips sum to `ยอดชำระ`. Since 2026-09-28, `/update-bill` also writes these rows when given the slip's `payment_amount`, plus `payment_covers` when the slip pays friends' shares. It picks the name from what the bill already has paid.

**Slip before statement** (user, 2026-09-28: "put the payment slips to new drafted bills; I'll bring the statements later"). When he pays before the PDF arrives, `/update-bill` creates a placeholder for the slip: `[DRAFT] <Card> <YYYY-MM>`, with no `ยอดชำระ` and a Note naming the slips (`lib.bill_draft.draft_statement_bill`). `/record-statement` later fills in that same row (title, `ยอดชำระ`, Note) instead of creating a second one. First case: KTC Digital VISA (฿20.00), KTC Mastercard …5549 (฿1,545.30) and KTC UnionPay …1346 (฿967.26 + ฿940.00), all cycle 2026-09-27 and paid 28 Sep.

**Payment rows don't wait for the statement** (user, 2026-11-06: "you should add payment rows and attach the slips now. But leave the bills as draft for now since we can adjust later"). This replaces the earlier rule that a slip paid after the cycle closed waited for `/record-statement`. Attach the slip and write the payment row straight away, whether the bill is a ledger estimate or a placeholder. Leave the bill `[DRAFT]` and `จ่ายแล้ว` alone until the statement arrives. The label follows what the slip paid:
- **The bank app's whole bill** → `ชำระบิลเต็มจำนวน`, even when the draft's estimate differs. The gap is then a ledger lead for `/record-statement`, not a reason to call the payment partial. Through the CLI, a draft estimate higher than the slip would make it `ชำระบางส่วน`, so call `lib.payments.record_primary_payment` with `bill_total` set to the slip amount. A placeholder with no `ยอดชำระ` already gives `ชำระบิลเต็มจำนวน`.
- **Only his own share of a card the friends also use** → `ชำระบางส่วน`, then `ชำระเพิ่มบางส่วนจนครบ` for the payment that completes the bill.

First case, the 2026-11-05 Krungsri-family bills plus a new card, all paid 6 Nov from KBank:

| Bill | Slip | Draft estimate | Row |
|---|---:|---:|---|
| First Choice | 4,951.75 | 82,371.27 (เว็บ 4,951.75) | `ชำระบางส่วน`: his share only |
| Krungsri Lady | 3,270.50 | 3,270.50 | `ชำระบิลเต็มจำนวน` |
| Krungsri NOW | 475.00 | 475.00 | `ชำระบิลเต็มจำนวน` |
| Central The 1 | 824.00 | 834.00 | `ชำระบิลเต็มจำนวน`: paid what the app billed; ฿10 open |
| Lotus's Beyond | 2,214.25 | 2,176.00 | `ชำระบางส่วน`: not the whole bill (user, the same day: "the bill payment to Lotus's wasn't full … I'll clarify later once the statement arrives"); written as full at first, then renamed |
| CardX UP2ME | 2,194.11 | placeholder | `ชำระบิลเต็มจำนวน`: card added the same day, statement to come |

The statements arrived the next day and were recorded on 2026-11-07:

- **Krungsri NOW, Krungsri Visa, Krungsri JCB, Krungsri Lady**: printed totals equal the estimates (฿475.00, ฿779.00, ฿4,174.35, ฿3,270.50). Visa and JCB are all Baiboon's. Her `/audit-bill` on both matched every line.
- **First Choice**: printed ฿82,507.82, estimate ฿82,371.27 (+฿136.55). The September NW3 credit (`เครดิตเงินคืน NW3_1SEP26-30SEP26` −฿800) had the August problem again: the three shares were named `NW3 Cashback 2% (1–30 Sep 2026)`, so the first dry run planned a −฿800 Takumi row. The shares (ใบบุญ −415.42, นุตา −50.33, Takumi −334.25) were renamed to the printed text, and the second dry run matched them. The +฿136.55 is all timing and bookkeeping: rows dated 4 Nov that post on the next statement (Takumi ฿27 + ฿50, Nuta ฿119), Nuta's ฿72 Makro PRO refund booked on her 2026-12 cycle, Baiboon's `[หักลบหนี้เก่า]` −฿1,260 deferral, and Baiboon's `AGODA.COM CHAROEN TH Internet SG` ฿855.45 (29 Sep), which isn't on the statement. Nuta's `7-11 NAPHRU` reversal is printed on this statement (dated 3 Oct), while her ledger keeps it on the 2026-10 cycle. The ฿7,175.88 the bank carried from October is that conversion (see [[../concepts/installment-reward-campaigns|installment-reward-campaigns]]). Later the same day (user): the Agoda row was archived as cancelled, and the three 4 Nov rows moved to the 2026-12-05 cycle. Baiboon's bill became ฿64,377.58, her statement section exactly. Nuta's became ฿13,327.57: her section plus the October reversal, less the ฿72 refund booked in December and plus the ฿0.08 carried forward. A re-run dry run now leaves only those two lines unmatched. On 2026-11-08 (user) the ฿72 refund moved to the 2026-11-05 cycle, since this statement prints it. Her bill became ฿13,255.57, and only the October reversal is left unmatched.
- **Lotus's Beyond**: printed ฿5,628.25, including the unmonitored …6524's ฿2,168.25 and the **annual fee** `ค่าธรรมเนียมรายปี` ฿1,200 + `ภาษีมูลค่าเพิ่ม (VAT)` ฿84 (two new rows). The 6 Nov slip (฿2,214.25) and a cash payment on 7 Nov (`ชำระด้วยเงินสด` −฿2,130.00) leave exactly the fee and its VAT unpaid. Krungsri **waived both on 6 Nov**, handled per *Bank credits that post after the cut-off* below. On the 2026-11 cycle there are two `ชำระบางส่วน` rows (−฿1,200, −฿84). On the 2026-12 cycle there are `ANNUAL FEE CANCELLATION` −฿1,200, `VAT WAIVE ON ANNUAL FEE CANCELLATION` −฿84 and `[ยกยอดมาจาก 2026-11]` +฿1,284, all `×0`. The two credits were first booked as `[WAIVED] ค่าธรรมเนียมรายปี` / `[WAIVED] ภาษีมูลค่าเพิ่ม (VAT)`. They were renamed to the bank's own strings on 2026-11-13 (user). `/record-statement` matches them to the December PDF's two credit lines and skips `[ยกยอดมาจาก`. `lib.ledger` reads both names as bank credits, not merchant refunds. The cycle's `โอนยอดจากบัตรเสริม` +฿2,168.25 (…6524) was missing and was added, so the 2026-11 cycle nets to ฿0.
- **Central The 1**: printed ฿824.00, the amount paid. The ฿10 left open was `TOPS-C2B RAMA 9 CITY THA`, printed at ฿49 but entered as ฿59. It was one purchase, so the row was corrected to ฿49 before recording (user, 2026-11-07), and the statement then matched with no new row.
- **Paid**: Krungsri NOW, Krungsri Lady and Central The 1 (slip = statement = `ยอดชำระ`). Baiboon's `Central The 1 2026-11` came to ฿0 (her only row was a ฿0 The 1 points redemption); it got the statement and was closed as paid. Still open: First Choice (the friends' shares) and Krungsri Visa and JCB (Baiboon's shares, no slip yet). Lotus's Beyond is covered by the slip, the cash payment and the waiver. It was marked paid on the user's word (2026-11-07), since the ฿2,130 cash payment has no slip.
- **CardX UP2ME** (recorded 2026-11-08, the card's first statement): printed ฿2,194.11, two last installment terms. `NOZAWAHOSTEL AND ONSEN CHIANGMAI 004/004` ฿750.00 and `AGODA.COM Internet SGP 004/004` ฿1,444.11 became new Takumi rows. Terms 001–003 were never in a ledger, since the card was only added on 6 Nov. The bank printed 0 points on them (17 outstanding). Slip = statement = `ยอดชำระ`, so the bill was marked paid. Its PDF opens with Takumi's DOB as DDMMYYYY, the same format as Nuta's CardX. Until then CardX had no `default` password, only Nuta's. Nuta's `CardX JCB 2026-11` (฿974.00) matched her own statement line for line and was finalized. It stays unpaid until her slip comes.
- **Trackers**: two credits that arrived on 6–7 Nov matched their trackers exactly and were settled: Takumi's `SMT2 ฿200 1—31 Oct` and Nuta's `ON4 1.25–1.8% 1—31 Oct` (`เครดิตเงินคืน ON4_1 OCT 26-31 OCT 26` −฿270, booked on her 2026-12 cycle).

The 2026-12-05 Krungsri statements were filed on 2026-12-07 without `/record-statement`, since every printed line was already in a ledger. `/update-bill` attached each PDF to every holder's bill for the card and finalized them, and `/audit-bill` matched each statement against the three ledgers pooled (a line on Takumi's primary card can sit in any of them):

- **First Choice ฿15,202.78, Lotus's Beyond ฿5,298.00, Central The 1 ฿10,496.00**: each equals its draft, and every printed line matched a ledger row. Three lines are split across ledgers: `LOTUS'S 3797 JED YOT3` ฿97 on First Choice (เว็บ ฿18 + ใบบุญ ฿79), and on Central The 1 `THE BARISTRO` ฿230 (฿85 + ฿145) and `UNIQLO-C.FESTIVAL` ฿1,974 (฿1,187.42 + ฿786.58). Baiboon's First Choice bill is ฿0.58 above her lines: her `[ยอดยกมาจากรอบ 2026-11]`. Nuta's section (฿2,240.00 + U Plan terms ฿5,967.78 − ON4 ฿270.00) equals her ฿7,937.78, and the `NN/NN` terms agree.
- **Lotus's waivers print in Thai.** The statement shows `ยกเลิกค่าธรรมเนียมรายปี` −฿1,200.00 and `ยกเลิกภาษีมูลค่าเพิ่ม (VAT)` −฿84.00 on 9 Nov. The ledger keeps `ANNUAL FEE CANCELLATION` / `VAT WAIVE ON ANNUAL FEE CANCELLATION` on 6 Nov, so they matched on amount only. With the ฿1,284.00 carried from 2026-11, they net to zero.
- **Krungsri JCB ฿0.00** (`ไม่มียอดต้องชำระ`): no lines at all. The 4 Dec UNIQLO slip isn't printed, which confirms its move to 2027-01-05 (see [[../concepts/bill-cycle-patterns|bill-cycle-patterns]]). Both ฿0 bills were finalized and closed as paid.
- **Paid**: Nuta's Central The 1 (slip and her ฿6,519.00 payment row) and both Krungsri JCB bills. Takumi's First Choice and Central The 1 wait for Baiboon's and Nuta's shares. His Lotus's Beyond is covered by two slips (฿3,526.00) and the ฿1,772.00 cash payment. It was marked paid on the user's word (2026-12-07), since the cash part has no slip, as in 2026-11.

**Paid before the cycle closes** (user, 2026-10-25: "Why aren't my advance payment recorded?"). Waiting only applies to a slip that comes after the cycle has closed but before the PDF arrives. A slip paid **on or before the closing date** is an advance payment, so its row is written straight away. That's one `ชำระบิลล่วงหน้า` row per slip (`lib.payments.PAYMENT_LABELS["advance"]`, the label the friends' ledgers have used since February):
- the negative slip amount, dated on the slip
- billed on the cycle it pays, with no multiplier and no `% cb`
- a Note with `Slip memo: …` and how much of the ledger's cycle it covers

The bank prints a payment made inside the period on that same statement, so the printed total is already net of it. The cycle's rows net to the same figure: charges minus the advance. The placeholder bill is still drafted, and `/record-statement` still completes it. The later payment of what's left is then labelled `ชำระเพิ่มบางส่วนจนครบ`. `record_primary_payment` can't write the advance row yet, because it needs a bill total, so write it with `build_transaction_properties`. First case: five slips on 25 Oct, each with a placeholder bill:

| Card | Slip | Cycle |
|---|---:|---|
| KBank PLUSTINUM | ฿25.00 | 2026-10-25, paid on the closing day |
| KBank JCB | ฿14.00 | 2026-10-25, paid on the closing day |
| KTC Digital VISA | ฿34.00 | 2026-10-27 |
| KTC UnionPay …1346 | ฿1,688.00 | 2026-10-27 |
| ttb so smart | ฿548.27 | 2026-10-27 |

**Krungsri-family cards: slips from the 2026-10 bills on.** Takumi cancelled the auto-debit (user, 2026-10-17), so these bills are paid by slip like every other card: `ชำระ…` rows plus `โอนยอดจาก<friend>` rows through `/update-bill`'s `payment_amount` / `payment_covers`. The group is the `issuer: Krungsri` cards: First Choice, Central The 1, Krungsri NOW, Krungsri JCB, Krungsri Visa, Krungsri Lady, and Lotus's Beyond (issued through Lotus Money Service, a Krungsri Consumer partner; `issuer: Krungsri` since 2026-09-27). First case: all seven 2026-10-05 bills, paid 17 Oct by bill payment from his Krungthai account (Krungsri Lady's last ฿195.53 from KBank). First Choice also had a ฿3,575 slip on 14 Oct for Nuta's share. Lotus's unmonitored supplement …6524 gets `โอนยอดจากบัตรเสริม`, which `payment_covers` can't write: add it with `/add-transaction` (`×0`, slip date, paid cycle).

**Up to the 2026-09 bills they were auto-debited** (user, 2026-09-27), with no slip. Each paid bill got one row named `AUTO DEBIT`:

- **Amount**: the negative full `ยอดชำระ`.
- **Cycle and date**: dated on the due date and tagged to the paid bill's cycle.
- **Multiplier**: none.

The bill's `จ่ายแล้ว` was then set by hand, with nothing attached to `หลักฐานการชำระ`. His 2025 ledger named these rows `AUTO DEBIT - <card>`. From 2026 the name is just `AUTO DEBIT`, because the `Card` relation already says which card.

**KTC: transfer rows at statement time** (user, 2026-09-27). KTC bills the principal and each supplement card separately, one PDF per card number, and Takumi may pay a KTC bill in one transfer or split it. So when his principal statement carries a friend's `[บัตรหลัก]` line, add the `โอนยอดจาก<friend>` row **when the statement is recorded**. Date it on the statement date, tag it to that cycle, and set `×0`. His card balance then equals the bill before payment, and the payment row(s) can mirror the slip(s) exactly. First case: KTC UnionPay 2026-08, `โอนยอดจากใบบุญ` +376.00 for `[บัตรหลัก] CMU FITNESS`, making ฿1,447.60 = the bill.

**Bank credits that post after the cut-off pay the closed bill** (user, 2026-10-06). A credit that lands between the statement and its due date, such as a pay-with-points credit or a waived fee, lowers what the bank wants for the closed statement. So it goes on that bill as a payment:

- **Old cycle**: one `ชำระบางส่วน` / `ชำระเพิ่มบางส่วนจนครบ` row per credit, for the credit's amount and dated on its posting date. The Note names the bank line. Write it with `lib.payments.record_primary_payment`, since `/update-bill` only writes payment rows when a slip is attached. A friend's PWP credit also brings in the friend's `โอนยอดจาก<name>` row for her statement-line total.
- **Next cycle**, only for a credit on Takumi's own charges: the bank's line under its statement string verbatim (`ANNUAL FEE CANCELLATION`, `CR CARD MEMBERSHIP FEE - INC OF VAT`; never a `[WAIVED] …` label, user 2026-11-13), plus `[ยกยอดมาจาก <YYYY-MM>]` for the opposite amount, both `×0`. The pair stops the credit counting twice when `/record-statement` reads the next PDF. A friend's PWP credit already has that pair in her ledger: `[หักลบหนี้เก่า] PWP: <merchant>` (debt offset) in the purchase's cycle, then `PWP: <merchant>` and `[ยกยอดมาจาก <YYYY-MM>]` in the cycle that prints it.

**Moving part of a friend's charge to her next bill, against a credit still to come** (user, 2026-11-01: "the same trick I did with UOB Makro"). A friend can skip paying part of a charge now when a campaign credit due later should cover it. Book the same pair: `[หักลบหนี้เก่า] <what>` −X on the current cycle and `[ยกยอดมาจาก <YYYY-MM>]` +X on the next, both `×0`, dated the day it's agreed, each Note naming the other. The credit row nets the +X when it posts. Only the friend's ledger moves: Takumi still pays the bank the whole statement. First case: Baiboon's First Choice, the ฿1,260 processing fee inside `WWW.REG.CMU.AC.TH CHIANGMAI TH` ฿61,260 (22 Oct). It moved from the 2026-11-05 bill to 2026-12-05, against her October NW4 share (฿1,254.13 expected on 1 Nov, ฿5.87 short of the fee). **Undone on 2026-11-07** (user: "since the expected cashback from NW4 hasn't arrived, … let [Baiboon] pay the balance upfront for now"). NW4 pays within 60 days of the month's end, not on the 6th as NW3 did, so the credit could land as late as 30 Dec. Both rows were archived, and her 2026-11-05 bill went from ฿63,973.03 to ฿65,233.03 with the fee in full. Her NW4 share will reduce whichever bill it lands on. Before deferring a charge against a credit, check when the campaign's terms say it pays. **Second case, against a credit already posted** (user, 2026-12-11): the October NW4 credit came on 9 Dec and was booked on the 2027-01-05 cycle, so ฿1,254.13 of her 2026-12-05 bill moved onto it. On 2026-12-05 there is `[หักลบหนี้เก่า] เครดิตเงินคืนจากรายการ NW4: 1-31ต.ค.69` −฿1,254.13, and on 2027-01-05 there is `[ยกยอดมาจาก 2026-12]` +฿1,254.13, both dated 11 Dec. Her December bill was refreshed from ฿3,763.58 to ฿2,509.45, and the credit and the carry net to ฿0 in January. Takumi's and Nuta's NW4 shares stay on their January cycles (user).

First case: UOB Makro 2026-09 (฿3,161.71). The ฿440.35 slip was followed by Baiboon's `PWP: MAKRO_CHIANGMAI 2` ฿171.43 (26 Sep, with `โอนยอดจากใบบุญ` +688.35) and the waived `CARD MEMBERSHIP FEE - WITH VAT 7%`, `CR CARD MEMBERSHIP FEE - INC OF VAT` ฿2,033.00 (30 Sep, with the cancelling pair on 2026-10-22). That leaves Baiboon's ฿516.92 and ฿0.01.

A campaign credit works the same way (user, 2026-12-21: "the bank doesn't require the remaining 1,253.55 Baht if the posted cashback is sufficient to pay off the bill"). First Choice 2026-12 (฿15,202.78) got ฿13,949.23 from three slips. Krungsri's app showed ฿0 owed, because the October NW4 credit (`เครดิตเงินคืนจากรายการ NW4: 1-31ต.ค.69` −฿1,600.00) had posted on 9 Dec, before the 25 Dec due date. The last ฿1,253.55 is Baiboon's ฿1,254.13 NW4 share, deferred against this bill with the `[หักลบหนี้เก่า]` pair, less his ฿0.58 carried forward. It went on the bill as `ชำระเพิ่มบางส่วนจนครบ` −฿1,253.55, dated 9 Dec, with `โอนยอดจากใบบุญ` +฿1,253.55, and the bill was closed as paid. Takumi's ledger needs no next-cycle pair, because Baiboon's ledger already holds the credit and its cancelling `[ยกยอดมาจาก 2026-12]`.

### A payment with no slip

Takumi may pay a bill in cash and get no slip (user, 2026-12-11). The bank's app, showing the payment, is the evidence. His rows are the same as for a slip: the `ชำระ…` row and any `โอนยอดจาก<name>` row. They're written with `lib.payments.record_primary_payment` directly, because `/update-bill` writes his payment rows only alongside a slip. Each row's Note, and the bill's, say "cash, no slip; confirmed in the app". The bill is closed once the payments cover `ยอดชำระ`. First case: Central The 1 `2026-12-05`, ฿1,171.58 in cash for Baiboon's share on 11 Dec, after ฿9,324.42 by slip on 6 Dec.

### Overpayments

When the payments after a statement add up to more than it asked for, the bank credits the excess on the next statement and prints it as part of the previous balance. `/record-statement` reports this as `overpaid` and says so in the bill's Note (2026-10-06). Before that change it was labelled "balance carried from the previous statement". The ledger needs three rows on that card, all `×0` and dated on the extra payment:

| Row | Amount | Cycle |
|---|---:|---|
| `ชำระบางส่วน`, Note naming the bank line and slip | −excess | the overpaid cycle |
| `[ยอดยกมาจากรอบ <YYYY-MM>]` | +excess | the overpaid cycle |
| `[ยอดยกมาจากรอบ <YYYY-MM>]` | −excess | the next cycle |

An advance payment (*Paid before the cycle closes* above) also goes past the previous balance, so `/record-statement` reports it as `overpaid` too. When the cycle already has its `ชำระบิลล่วงหน้า` row for that amount, the warning is expected and none of the three rows are needed.

Attach the extra slip to the overpaid bill with `record_payment: false`, since the script would call it a payment completing the bill. First case: UOB One 2026-08. Takumi's ฿585.47 slip on 31 Aug already covered Baiboon's ฿169.00. Her ฿160.55 then went to UOB a second time (`PAYMENT THANK YOU - BAY 0025/7603`, 31 Aug), and the 25 Sep statement credited it.

### Credit balances

A statement can close below zero, after a refund larger than the cycle's spend. AEON then prints `0.00 Baht` due. **That statement gets no bill**, on Takumi's side or the friend's (user, 2026-10-30). Its lines stay in their own cycle. The friend carries the credit to the next cycle with a `[ยอดยกมาจากรอบ <YYYY-MM>]` pair, both legs `×0` (user, 2026-11-01). The + leg goes on the credit cycle, which then nets to ฿0. The − leg goes on the next cycle, where the next statement prints the credit as its opening balance.

Only case so far: AEON World Mastercard, 10 Oct 2026, at −฿15,701.78 after Baiboon's `[บัตรหลัก] REFUND TRANSACTION` −฿15,807.50. How it was handled:
- **2026-10-21:** filed as a signed bill at −฿15,701.78, with the pair.
- **2026-10-30:** both bills and the pair archived, and her four 10 Oct lines moved to the 10 Nov cycle.
- **2026-11-01:** the user asked for the lines back in their own cycle and the pair re-added. Her 10 Nov cycle is now ฿16,349.22, the app's credit-used figure.
- **2026-11-10:** Takumi's 2026-11 draft first read ฿32,051.00, because the estimate left the carried credit out. `lib/bill_estimate.py` now adds a previous statement's credit balance (see *Drafting before the statement*), and the draft was re-estimated to ฿16,349.22.

See [[../cards/aeon-world-mastercard#Cancelled orders, late posting and credit balances|aeon-world-mastercard]].

- **The 10 Oct PDF** (`E-Statement November 2026.pdf`) was left only on the archived bills when they were trashed. It was attached to both AEON World Mastercard 2026-11 bills, next to the 10 Nov statement, on 2026-11-25.
- **The next statement prints the credit as `OPENING BALANCE 0.00`.** The 10 Nov statement then lists the three cashback credits (฿1,120) and `BALANCE BROUGHT FORWARD -16,821.78`. The AEON parser takes the previous balance as brought-forward minus the opening block (−฿15,701.78, since 2026-11-25). Before that change its self-check refused the statement.
- **/record-statement doesn't know this yet.** `lib/statements/record.py` still files a signed bill on a credit balance. Re-running it on the 10 Oct statement would bring Takumi's 2026-10 bill back. It would find Baiboon's four lines in their own cycle and not book them again. Archive such a bill by hand until the code changes.

### Friends' balances are debts to Takumi, not to the bank

Baiboon's and Nuta's open balances are what they owe **Takumi**. His payment to the bank never touches their ledgers. Their balances clear only through their own `ชำระ…` rows when they transfer to him.

On his side, a full-bill payment would leave his own card balance at **minus the friends' statement lines** on that card. It also leaves out any `unmonitored` supplement. So each payment is paired with one **`โอนยอดจาก<friend>`** row per friend in **his DB only** (user, 2026-09-27, carrying on his 2025 practice). That row brings the friend's share back onto his card without touching the friend's ledger:

- **Name**: `โอนยอดจากใบบุญ` / `โอนยอดจากนุตา`, with no card suffix. The `Card` relation already names the card; his 2025 rows read `โอนยอดจากใบบุญ - UOB One`.
- **Amount**: positive. It is the friend's statement-line sum on that card for the paid cycle: `lib.statements.attribution.is_statement_line_row` over their rows, so household-only rows (their payments, our computed cashback, carry-forwards) don't count.
- **Multiplier**: `×0`. The points formula earns on any positive amount, and those points were already counted on the friend's rows.
- **Date and cycle**: dated on the day his payment covered that share and tagged to the paid bill's cycle.

With the transfers in place, every paid card nets to zero. First batch, same day. Amounts are net of the friend's cashback: the AEON and Krungsri JCB/Visa/NOW figures were reduced once the cashback moved to the friends.

| Card | `โอนยอดจากใบบุญ` | `โอนยอดจากนุตา` |
|---|---:|---:|
| UOB One 2026-08 | 169.00 | 15,445.68 |
| AEON World Mastercard 2026-09 | 34,140.00 | |
| AEON UnionPay 2026-09 | | 5,946.13 |
| First Choice 2026-09 | 39,908.81 | 1,854.84 |
| Krungsri JCB 2026-09 | 768.00 | |
| Krungsri Visa 2026-09 | 4,170.00 | |
| Krungsri NOW 2026-09 | 630.42 | |

**A friend's transfer larger than their bill** (user, 2026-11-08). The excess counts toward that friend's next bill, so it is not refunded and not carried forward on the overpaid card. Their ledger gets two rows from the one slip. The overpaid bill gets a payment row for exactly what is left on it, so it nets to ฿0 and can be marked paid. The next bill gets a `ชำระบางส่วน` row for the excess, dated on the slip. Attach the slip to both bills with `record_payment: false`. Takumi's `โอนยอดจาก<friend>` on the overpaid card is still their remaining statement-line share. First case: UOB One 2026-10.
- Takumi paid UOB the last ฿13,011.83 on 8 Nov (`ชำระเพิ่มบางส่วนจนครบ`). That brought the bank payments to the full ฿36,582.81: his ฿3,145.63, the ฿20,000 UNITRIP loan, Baiboon's ฿425.35 and this slip. His `โอนยอดจากนุตา` was ฿12,824.18, her ฿32,824.18 section less the ฿20,000.
- Nuta sent ฿16,582.81 the same day. That is the statement total less ฿20,000, so it also paid for Takumi's and Baiboon's lines and for her own ฿464.04 cashback.
- In Nuta's ledger, ฿12,360.14 closed UOB One 2026-10. The remaining ฿4,222.67 went to First Choice 2026-11, which now stands at ฿9,032.90 of ฿13,255.57.

**Unmonitored supplements** get the same treatment under the name `โอนยอดจากบัตรเสริม`, again `×0` and positive (user, 2026-09-27; the name comes from his 2025 ledger, 3,052.16 on 2025-04-05). The 6524 card on Lotus's Beyond (P. PETCHKULJINDA) is billed but not tracked in any ledger, so its share isn't a friend's debt. First row: Lotus's Beyond 2026-09, 2,363.00.

### Cashback moved to the friends (2026-09-27)

`/record-statement` currently books every bank credit to Takumi, because `is_statement_line_row` skips a friend's cashback-like rows. On the first statements that duplicated three Krungsri credits Baiboon already had: `CB88_SAV1` on NOW (−100), `CB15_ SUP1` on Visa (−120), and `CB12_BC3P` on JCB (−24, spelled `…1AUG26-31AUG` in her ledger). It also put two AEON credits in his ledger that were earned by friends: `CASH BACK - CREDIT CARD PROMOTION` on AEON UnionPay (−10.05, Nuta's) and on AEON World Mastercard (−120.00, Baiboon's). His Krungsri copies were archived. The AEON pair moved to `[บัตรหลัก] CASH BACK - CREDIT CARD PROMOTION` in the friends' BC 2026-10-10 cycle, because their 2026-09 bills were already paid.

Baiboon's half of the pair was undone on 2026-10-09 (user). Her −฿120.00 was taken for Everyday with AEON (NTW1) for the cycle billed 10 Aug; it was briefly read as the card's own cashback (2026-10-24), but it is NTW1 after all (user, 2026-10-29). Takumi paid it to her by transfer instead, so her row was archived and the slip settles her tracker row `Everyday with AEON 10 Aug`. The credit goes back to his ledger in the 2026-09-10 cycle, like ttb `CB BANGCHAK` below. A dry run of the 10 Sep AEON statement now plans that one row (−฿120.00, `×0`) and moves Baiboon's split on AEON World back to ฿34,260.00. See [[../promotions/aeon-2026#The 2 Sep ฿120, paid by transfer|aeon-2026]].

Nuta's AEON UnionPay cashback stays with her (user, 2026-10-21, "that should align with the previous bill of her"). The 10 Oct statement's `CASH BACK - CREDIT CARD PROMOTION` −฿178.69, her 3% for 10 Aug–9 Sep, was recorded to Takumi at first. It moved to her ledger as `[บัตรหลัก] CASH BACK - CREDIT CARD PROMOTION` in the statement's own cycle (2026-10-10), since that bill wasn't paid yet. His copy was archived. Her tracker `AEON UnionPay 3% 10 Aug—9 Sep` is linked to that row (`Slip Transaction`) and ticked. Her 2026-10 bill went from ฿22,657.63 to ฿22,478.94. Book her next AEON credit in her ledger before `/record-statement` runs, so it matches there rather than writing a Takumi row.

His own credits stayed with him: Krungsri Lady `CB12_BC3P` (his card), First Choice `เครดิตเงินคืน` −21.32 (his remainder after the split), and Lotus's Beyond's `CB…` rows.

Since 2026-09-28 the attribution handles this itself. A friend's row that carries the bank's credit text *is* that primary-section line, booked in their ledger. A match needs the same leading words (`CB12_BC3P CAMPAIGN`, so a truncated date range still matches), the same amount and a date within 3 days. The row can sit in the statement's cycle or, if the credit landed after their bill was paid, in the next one (the AEON pair). It's matched as-is, without the `[บัตรหลัก]` rename, and Takumi gets no copy. A credit only Takumi carries (ttb `CB BANGCHAK`, which he pays Baiboon himself) stays his. Re-running every statement recorded so far plans no new rows.

### KTC — first statements (2026-09-27)

Closing 2026-08-27, due 2026-09-11. Each PDF holds only Takumi's principal card; Baiboon's and Nuta's KTC UnionPay supplements get statements of their own.

| Bill | `ยอดชำระ` | Split |
|---|---:|---|
| KTC UnionPay 2026-08 (1346) | 1,447.60 | Takumi 1,071.60 + Baiboon `[บัตรหลัก]` 376.00 |
| KTC Digital VISA 2026-08 (0581) | 1,841.90 | Takumi |
| KTC JCB 2026-08 (0059) | 269.00 | Takumi |

KTC's rule that the supermarket earns no points was applied by hand to Takumi's two `RIMPING` rows on UnionPay. Petrol on KTC (`BANGCHAK …` ฿940) was left at `×1`; the September statement showed it earns (below).

### KTC — 2026-09 statements (recorded 2026-09-29)

Closing 2026-09-27, due 2026-10-12. Takumi paid all three from slips on 28 Sep, before the PDFs arrived, so `/record-statement` completed the slip-first placeholders.

| Bill | `ยอดชำระ` | Split | Paid |
|---|---:|---|---|
| KTC UnionPay 2026-09 (1346) | 3,797.96 | Takumi 1,907.26 + Baiboon `[บัตรหลัก]` 1,890.70 | ✓ ฿1,907.26 (two `ชำระบางส่วน`, 28 Sep) + Baiboon's ฿1,890.70 (`ชำระเพิ่มบางส่วนจนครบ`, 6 Oct) |
| KTC Mastercard 2026-09 (5549) | 1,545.30 | Takumi | ✓ |
| KTC Digital VISA 2026-09 (0581) | 20.00 | Takumi | ✓ |

- `โอนยอดจากใบบุญ` +1,890.70 was added at statement time, as the KTC rule above says. In August Baiboon paid her 1346 share to KTC herself (`Payment-BAY Internet` −376.00 on 6 Sep). In September she transferred it to Takumi with her own …2310 bill (฿9,797.38, 6 Oct) and he paid KTC the same day (Krungsri bill payment, memo `1346 - KTC UnionPay (ส่วนของใบบุญ)`). Because the transfer row already existed, that slip took only `payment_amount`, no `payment_covers`.
- Baiboon's own statement (…2310, ฿7,906.68) went on **her** KTC UnionPay bill with the 1346 PDF, as in August: ฿9,797.38 = 7,906.68 + her 1,890.70 of `[บัตรหลัก]` shares. Three of its lines (฿514.00) were missing from her ledger and were added.
- Points: `CNX BC DOM L2 LS(6110)` (Bonchon at Chiang Mai airport, ฿478.46, split Takumi 281.06 / Baiboon 197.40) earned nothing: fast food, MCC 5814, KTC UnionPay rule (16). Both halves are `×0`. The petrol lines (`BANGCHAK …` ฿940, `BSRC-…` ฿686.20) earned, so KTC UnionPay has no petrol exclusion (see [[../promotions/ktc-forever|ktc-forever]]).

### KTC — 2026-12 statements (filed 2026-12-28)

Closing 2026-12-27, due 2027-01-11. Filed with `/update-bill`, not `/record-statement`: each draft was completed at the printed total, and the four PDFs were matched against all three ledgers.

| Bill | Printed | Split | Draft estimate |
|---|---:|---|---:|
| KTC UnionPay 2026-12 (1346) | 4,433.60 | เว็บ 3,790.60 + ใบบุญ 643.00 | 4,393.60 |
| KTC JCB 2026-12 (0059) | 3,024.00 | เว็บ 2,384.00 + ใบบุญ 640.00 | 2,964.00 |
| KTC Digital VISA 2026-12 (0581) | 207.00 | เว็บ 207.00 | 143.00 |
| KTC Mastercard 2026-12 (5549) | 0.00 | เว็บ 154.50 − 154.50 carried from 2026-11 | 0.00 |

- **Four lines were in no ledger** when filed, ฿164.00 in all, and were added as Takumi's on 2026-12-29 (user), with `โอนยอดจากใบบุญ` +643.00 (UnionPay) and +640.00 (JCB): `BIRDNOK CITY THA` ฿40 (24 Dec), `PF_LINE MAN WONGNAI BANGKOK THA` ฿60 (22 Dec), and `LOTUS'S 3797 JED YOT3, CH CHIANGMAI THA` ฿49 (22 Dec) and ฿15 (26 Dec). They account for the whole gap between the drafts and the printed totals.
- **The Mastercard's ฿0 bill** was closed as paid. Its statement opens with `ยอดเรียกเก็บรอบที่แล้ว - 154.50`, a detached minus `KTCParser` couldn't read, so it dropped the Grab line and still passed its self-check at 0 = 0. Fixed 2026-12-28.
- **`FOCUS STORE-C.CHIANGMAI A`** ฿2,280 is one printed line: Takumi's ฿1,640 + Baiboon's `[บัตรหลัก]` ฿640. The ledger spells it `FOCUS STORE-C.CHIANGMA`, so `/record-statement` doesn't pair them, and its dry run plans a second ฿2,280 row. Don't run it on this statement as it stands.
- **Baiboon's bills**: `KTC JCB 2026-12` (฿640.00) got the 0059 PDF and was finalized. `KTC UnionPay 2026-12` carries the 1346 and …2310 PDFs. His …2310 printed ฿1,761.10, and with ฿643.00 of `[บัตรหลัก]` shares the bill is ฿2,404.10, finalized 2026-12-29. `FRY THANK GRILL CITY THA` ฿400.00 (25 Dec) was missing from his ledger and was added the same day (user).
- **Points**: [[../promotions/ktc-forever#Dec 2026 statements (audited 2026-12-28)|ktc-forever]].

### UOB — 2026-12 statements (filed 2026-12-29)

Cycle closed 2026-12-25; printed 2026-12-27, due 2027-01-19. The main PDF covers Premier, World, One and Makro, and Cash Plus has its own. Filed with `/update-bill` at the printed totals.

| Bill | Printed | Split | Draft estimate |
|---|---:|---|---:|
| UOB World 2026-12 | 8,442.34 | เว็บ 7,526.84 + ใบบุญ 915.50 | 7,314.15 |
| UOB One 2026-12 | 17,220.81 | เว็บ 768.78 + ใบบุญ 404.00 + นุตา 16,048.03 | 14,572.56 |
| UOB Makro 2026-12 | 1,000.00 | เว็บ 1,000.00 | 1,000.00 |
| UOB Cash Plus 2026-12 | 3,148.09 | นุตา 3,148.09 | 3,148.09 |
| UOB Premier 2026-12 | 5,350.00 | เว็บ 5,350.00 (annual fee) | – |

- **UOB World**: `HACKTHEBOX FOLKESTONE, K` USD 30.00 = ฿1,053.19 (22 Dec) was missing from Takumi's ledger, the only missing line, and was added on 2026-12-29 (user). The two ledgers now sum to the printed total. The draft's other ฿75.00 was rows added after it was drafted.
- **UOB One**: five of Nuta's printed lines weren't in her ledger: `MAKRO_CHONBURI` ฿2,400.25 and `TMN 7-11` ฿55.00 (27 Nov), `WWW.GRAB.COM` ฿52.00 (3 Dec), `SHOPEEFOOD` ฿82.00 (16 Dec), `WWW.GRAB.COM` ฿120.00 (21 Dec). Her ฿61 `WWW.GRAB.COM` of 3 Dec isn't printed: it was the ฿52 ride. On 2026-12-29 (user) the other four were added and the ฿61 became ฿52, net ฿2,648.25. Makro in-store has no `% cb`. Her cashback credit rows were recalculated in place (1% −100.60 → −101.97, 5% −172.75 → −178.30), so nothing linked to them broke. Her bill is final at ฿15,754.76 = 16,048.03 printed − 293.27 cashback.
- **The 1% credit now matches exactly**: UOB credited ฿101.97, and the ledger gives 1% of ฿10,196.78. Before the ฿55 and ฿82 lines went in it gave ฿100.60. The match also shows the ฿2,400.25 at Makro earned nothing.
- **UOB Premier**: the only line is `CARD MEMBERSHIP FEE - WITH VAT 7%` ฿5,350.00 (30 Nov, posted 25 Dec). The row (`×0`) and the bill were made on 2026-12-29. **UOB waived the fee** (user, 2026-12-30), booked as UOB Makro's was in September ([[#Payments]]): `ชำระบิลเต็มจำนวน` −฿5,350.00 on the 2026-12 cycle, and `CR CARD MEMBERSHIP FEE - INC OF VAT` −฿5,350.00 with `[ยกยอดมาจาก 2026-12]` +฿5,350.00 on 2027-01-25, both `×0`. All three are dated 30 Dec, the day the user reported it; check the date and amount against the January statement. The bill's `ยอดคงค้าง` is ฿0, and there is no slip. `/record-statement` still refuses the account, because …4657, a number with no activity, isn't in `uob-premier.yaml`.
- **Friends' bills**: Baiboon's UOB World (฿915.50) and UOB One (฿379.60 = 404.00 − 24.40 cashback) and Nuta's Cash Plus (฿3,148.09) were finalized, unpaid.
- **Points**: [[../cards/uob-world|uob-world]].

### ttb so smart — 2026-12 statement (filed 2026-12-28)

Closing 2026-12-27, due 2027-01-16. ฿1,616.04 = เว็บ ฿215.94 (water bill ฿365.94 − `CB UNIQLO OCT26` ฿150.00) + ใบบุญ ฿1,400.10 (`GENSTATION`, Caltex), equal to the draft. Filed with `/update-bill` on both his bill and Baiboon's, with `due_date` passed by hand because ttb has no parser. `/audit-bill` on the hand-transcribed lines matched every one. Takumi's sub-total prints ฿365.94: ttb leaves credits out of a section's `SUB TOTAL BALANCE` and nets them only in `GRAND TOTAL`. The two November fuel credits hadn't posted yet ([[../promotions/ttb-2026|ttb-2026]]).
