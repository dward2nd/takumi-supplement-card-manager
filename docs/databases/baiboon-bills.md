---
tags: [database, baiboon, bills]
owner: baiboon
role: bills
---

# Baiboon — Bills (`บิลเรียกเก็บค่าบัตรเครดิต`)

One row per monthly **statement** issued by a card for Baiboon's spending. This is where PDFs of statements and payment evidence are stored, and where `จ่ายแล้ว` flips per billing cycle.

- **Notion URL**: https://www.notion.so/dward2nd/192cb755f0f1804e9648e12cf2b97bbd
- **Collection ID**: `192cb755-f0f1-8064-9075-000be05ba72d`
- **Parent page**: `💳 รายการใช้จ่ายผ่านบัตรของใบบุญ` → `Personal Monetary Policy`
- **Last schema-verified**: 2026-09-30

## Properties

| Name (Notion)       | Type     | Notes |
|---------------------|----------|-------|
| (title, blank name) | title    | Free-form, e.g. `UOB Premier — Apr 2025` |
| `Card`              | relation → [[baiboon-cards]] | One-way (no back-link column on Cards). The card this bill is for. A relation since 2026-09-30; before that a SELECT. See [[../concepts/known-divergences]] #1. |
| `Card (old select)` | select   | **Legacy.** The SELECT that `Card` used to be, renamed and kept so existing views grouped/filtered by it still work. To be deleted once the views move to the relation. Scripts ignore it. |
| `วันตัดรอบบิล`        | date     | Statement cut-off date |
| `วันครบกำหนดชำระ`     | date     | Due date (added 2026-12-11). A `[DRAFT]` bill's comes from the ledger: the `Due Date` its cycle's rows carry, else the card's bank pattern. A final bill's is the one printed on the statement. See [[#Due date]]. |
| `ยอดชำระ`            | number (baht) | Total amount due on the statement |
| `ยอดคงค้าง`           | number (baht) | Outstanding amount (added 2026-12-11): what's still unpaid, drafts included. 0 once `จ่ายแล้ว`; otherwise `ยอดชำระ` less the cycle's payment rows. Written by the scripts. See [[#Outstanding amount]]. |
| `จ่ายแล้ว`            | checkbox | Whether the bill has been paid |
| `ใบแจ้งยอด (PDF)`     | files    | Attached PDF statement(s) |
| `หลักฐานการชำระ`      | files    | Payment evidence (transfer slips, screenshots) |
| `Note`              | text     |  |

### Due date

`วันครบกำหนดชำระ` (due date) was added to all three Bills DBs on 2026-12-11, at the user's request: "For draft bills, they are derived from the ledger. For the finalized bills, they are the one on the statements."

- **Drafts.** `/prepare-bill` writes the `Due Date` most of the cycle's rows carry (`lib.bills.ledger_due_date`), or the card's bank pattern when the cycle has no rows. Takumi's drafts read his own rows first, then the friends' (`lib.bill_draft.primary_ledger_due_date`). `/update-bill`'s `refresh_from_transactions` re-derives it on a draft.
- **Final bills.** The date printed on the statement, before any paper-shift mapping (`lib.statements.printed_due_date`). `/update-bill` reads it from a statement PDF attached in the same call, and `/record-statement` writes it on Takumi's bill. A statement the scripts can't read (ttb has no parser) leaves the field to an explicit `due_date`, and the response warns.
- **By hand.** `/update-bill` takes `due_date` and it wins over both.

### Outstanding amount

`ยอดคงค้าง` (outstanding amount) was added to all three Bills DBs on 2026-12-11. Baiboon suggested it, so that she and Nuta can see how much they still owe Takumi, on draft bills too.

- **The rule** (`lib.bills.outstanding_amount`): a bill marked `จ่ายแล้ว` owes **0**. Otherwise it's `ยอดชำระ` less the cycle's bill-payment rows on the holder's own ledger (`ชำระ…` / `จ่าย…` / `AUTO DEBIT`, `lib.ledger.is_bill_payment_row`). On a friend's bill those rows are her transfers to Takumi. On Takumi's, they're his payments to the bank. A negative figure means more was paid than the bill. A bill with no `ยอดชำระ` yet (a placeholder awaiting its statement) leaves it empty.
- **Why paid bills read 0 rather than the sum.** 38 of the 256 bills marked paid on 2026-12-11 had payment rows that don't sum to the bill: Baiboon's 2025 bills from before payment rows were recorded, transfers that covered the next cycle too, overpayments. They're settled, so they owe nothing.
- **Kept in step by the scripts.** `/prepare-bill` writes it on the draft. `/update-bill` recomputes it at the end of every call, after the slip, payment rows, `ยอดชำระ` and `จ่ายแล้ว`. `/record-payment`, Takumi's payment rows (`lib.payments.record_primary_payment`) and `/add-transaction` (when it writes a `ชำระ…` row) recompute the paid cycle's bill. `/record-statement` sets it on Takumi's bill. An edit made in Notion by hand, or a payment row changed with `/update-transaction` or archived, isn't followed: any `/update-bill` call on that bill puts it right.
- **First fill** (2026-12-11): all 256 bills. 12 were unpaid with something owed, none in credit: Takumi ฿43,678.36 on 6 bills, Baiboon ฿13,806.00 on 2, Nuta ฿25,687.81 on 4.

### One transfer, several bills; Takumi paying ahead

- **One transfer for several bills.** When one transfer to Takumi settles several bills, the same slip goes on each bill, and each bill gets its own `ชำระบิลเต็มจำนวน` (paid in full) row for its own `ยอดชำระ`. The gate for `จ่ายแล้ว` is that the slip equals the bills' sum exactly. Each bill's Note names the slip and the bills it covers. First case, 11 Dec 2026: ฿2,517 (memo "Ktc") = KTC Digital VISA ฿640 + KTC UnionPay ฿1,877, and ฿418 (memo "UOB one makro") = UOB One ฿156 + UOB Makro ฿262.
- **Takumi pays the bank first** (user, 2026-12-11: "I paid upfront but Baiboon hasn't paid"). His slip goes on his own bill, with the `โอนยอดจากใบบุญ` (balance transferred from Baiboon) row as usual. Baiboon's bill gets only a Note naming Takumi's slip: time, reference and memo. Baiboon's payment row and `จ่ายแล้ว` wait for Baiboon's own transfer. On his own KTC card …2310, which isn't on Takumi's account, the Note is the only record of Takumi's slip ([[../cards/ktc-unionpay#Paying the bill|KTC UnionPay]]).

### Legacy: `Card (old select)` options (verbatim)

`AEON Next Gen`, `AEON Primo`, `AEON World Mastercard`, `First Choice`, `KBank JCB`, `KBank PLUSTINUM`, `Krungsri JCB`, `Krungsri NOW`, `Krungsri Visa`, `KTC UnionPay`, `Lotus's Beyond`, `SPayLater`, `ttb so smart`, `UOB Makro`, `UOB One`, `UOB Premier`, `UOB World`.

17 options as of 2026-09-27, read live from the DS when the property was still `Card`. `KBank JCB` was added that day by the card's first bill. Nothing adds options any more: new bills set the relation only.

## The former divergence (resolved 2026-09-30)

Until 2026-09-30 `Card` was a **SELECT** with a hardcoded list, not a relation to [[baiboon-cards]]. A new card needed a SELECT option as well as a Cards row, a typo silently disconnected a bill from its card, and no rollup from bills back to cards was possible. `/prepare-bill` had learned to mint the option on a card's first bill.

On 2026-09-30 the user had the SELECT replaced with a one-way relation to [[baiboon-cards]]. All 109 of Baiboon's existing bills were linked, each to the Cards page its old select named (`Krungsri Visa` matched `Krungsri VISA` case-insensitively). Bill titles keep their `<Card> <YYYY-MM>` naming. See [[../concepts/known-divergences]] #1, #8 and #11.

## Views

A single table view filtered to `จ่ายแล้ว = false`, sorted by `วันตัดรอบบิล` (desc) then `ยอดชำระ` (desc) — i.e. "what do I still owe, biggest first?"
