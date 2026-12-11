---
tags: [card, uob, points, merchant-bonus]
issuer: UOB
holders: [takumi, baiboon]
points: integer
---

# UOB Makro

UOB's Makro co-brand card. Earns integer points across the board, with a built-in differentiation between **in-store Makro purchases** and **everything else** that the Notion multiplier enum encodes via the `÷4` checkbox.

## Earning rules

| Where | Rate | Notion encoding |
|---|---|---|
| In-store Makro (merchant string starts with `MAKRO`)  | **100 ฿ → 1 pt** | `÷4` (the standard 25 ฿ → 1 pt rate divided by 4) |
| Anything via TrueMoney (merchant string starts with `TMN`) — *including* `TMN*MAKRO …` | **25 ฿ → 1 pt** | no multiplier (default `×1`) |
| General (everywhere else)                             | **25 ฿ → 1 pt**  | no multiplier (default `×1`) |

Notes:

- Integer points only — no fractional accumulation like [[lotuss-beyond]].
- The `÷4` checkbox is what the user uses to mark "this row earned at the in-store-Makro rate". The reason the user chose `÷4` (rather than introducing a custom integer multiplier) is that the Notion checkbox UI has a fixed enum and `÷4` of the 25 ฿ rate gives the right 100 ฿ → 1 pt result.
- **The bonus is the *worse* rate, not the better one.** In-store Makro earns *fewer* points per baht than other merchants — this is the only example in the household where the per-merchant rule reduces rather than amplifies earning. The card is positioned as a Makro-loyalty card, so this is presumably traded against a separate Makro-cashback or discount layer outside this system.

## Routing rule (the "is this really an in-store Makro swipe?" check)

The `÷4` rate applies **only** when the transaction was physically read by Makro's in-store card reader. The merchant-string signal:

- `MAKRO …` (no prefix) → in-store card reader, **`÷4` applies**.
- `HTTPS://WWW.MAKRO.PRO/ BANGKOK TH` → Makro online; goes through the regular payment processor, not Makro's in-store reader. **Treated as a regular merchant** on the general 25 ฿ → 1 pt rate. Working assumption until contradicted by a statement.
- `TMN*MAKRO …` (TrueMoney top-up at a Makro counter) → routed through TrueMoney's processor, *not* Makro's in-store reader. **`÷4` does not apply**; falls back to 25 ฿ → 1 pt.
- Any other `TMN*…` → not Makro, regular 25 ฿ → 1 pt rate.

The common thread: the `÷4` rate is conditional on the **physical reader**, not the merchant brand. TrueMoney intermediation breaks the connection.

## Cashback, and standalone `MAKRO` on *other* UOB cards

Two clarifications from the user (2026-07-13) that the points table above doesn't capture:

- **Cashback**: standalone in-store `MAKRO_…` earns **no cashback** on any UOB card — including UOB Makro (leave `% cb` unset). `HTTPS://WWW.MAKRO.PRO/…` and `TMN*MAKRO …` are ordinary merchants and *are* eligible for cashback under whatever promo the card runs.
- **The `÷4` rate is UOB-Makro-only.** Standalone `MAKRO_…` on a **non-Makro UOB card** (UOB One / UOB World / UOB Premier) earns **`×0` points and no cashback** — *not* `÷4`. Only the UOB Makro co-brand card applies the reduced Makro rate; every other UOB card zeroes standalone in-store Makro entirely.

So the merchant string alone isn't enough — the `÷4`-vs-`×0` split depends on *which UOB card* the row sits on. The historical `MAKRO_…` rows on Baiboon's UOB World / Premier / One are correctly `×0` and should stay that way. Cross-ref: memory `project_card_uob_makro`, and the `/add-transaction` skill's Makro card-policy section.

## 2027 terms (27BB78, read 2026-12-11)

The 2027 leaflet ("สิทธิประโยชน์บัตรเครดิตยูโอบี แม็คโคร ปี 2570", promotion 1 Jan – 31 Dec 2027, conditions ref 26UA294) changes the card as follows. The new rules take effect from January only, on spend **posted** from 1 Jan 2027 (user: "applied next month, not this month").

- **Makro PRO earns the Makro rate.** "ทุก 100 บาท ที่แม็คโครทุกสาขา และแม็คโคร โปร": 1 point per ฿100, so `÷4`. Through 2026 `HTTPS://WWW.MAKRO.PRO/` earned the general rate (the working assumption above).
- **No points on** (1) TrueMoney Wallet (2) 7-Eleven (3) transport MCC 4111/4112/4131/4784 (4) government MCCs (5) e-wallet top-ups MCC 6540 (6) MCC 5199. Unlike UOB World's list, this one doesn't add "including Makro": the card's own Makro rate stands, so only other 5199 merchants go to `×0`. So `TMN*PROMPTPAY30` (most of Takumi's rows on this card) and `TMN MAKRO` earn nothing from January.
- **×2 on the 16th of every month** for registered cards: SMS `MMID <last 12 digits>` to 4545111, or Rewards+. It covers Makro (2 per ฿100) and other spend (2 per ฿25). The extra points reach the principal account within 60 business days of the month's end. The same offer ran in 2026 ([[../catalogues/2026-10/kbank-cardx-uob-ttb]]).
- **Cap:** 150,000 points per account (principal + supplements) per calendar year.
- **Redemptions:** 5,500 points for a ฿500 Makro voucher; Pay with Points at Makro, 9 points = ฿1, up to 100%.
- **SF Cinema:** ฿69 tickets, 2 seats a month.
- **Fuel 1% (`USC`):** 1% per whole ฿800 per slip at Shell and Caltex. At most ฿1,600 a slip and ฿3,200 a month per cardholder count, all UOB cards together, principal and supplements. It goes by transaction date and is credited to the principal within 60 days of the month's end. Register once (SMS `USC <last 12 digits>` to 4545111, or UOB TMRW) between 1 Feb 2026 and 31 Jan 2027. It isn't encoded: UOB fuel otherwise earns nothing (`UOBCard`).
- **Gold Mission (`UMK26`)** ends 31 Dec 2026 ([[../promotions/uob-makro-gold-mission]]). The leaflet names no successor.

**Encoded 2026-12-11:** the `UOBMakro` class (`lib/earning/families.py`) gives `÷4` to `MAKRO_…` rows, always, and to Makro PRO rows dated from 1 Jan 2027. The YAML's `points_excluded_merchants` gives `×0` to the 2027 exclusions. The ×2 on the 16th and USC aren't encoded.

## Notion encoding

Since 2026-12-11 `auto_classify` applies `÷4` itself (`UOBMakro`, reason `+makro-rate`). The `÷4` checkbox is the cleanest fit on the fixed-enum UI but it's still a *projection* of the true rule — the underlying rule is "this transaction earns at the Makro rate". The phase-2 app should model this as an `EarningRule` on the card that matches merchant-substring `MAKRO` (anchored start) → 1 pt per 100 ฿, and a base rule of 1 pt per 25 ฿ for everything else. See [[../future-app/data-model-target]] and [[../concepts/points-and-multipliers#approximation-caveat]].

## See also

- [[_stubs|Card stub index]]
- [[../concepts/points-and-multipliers]] — explains the Notion enum + its limitations.
- Memory: `project_points_earning_complexity` — the cross-card framing.
