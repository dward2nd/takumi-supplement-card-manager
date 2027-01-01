---
tags: [promotion, first-choice]
---

# First Choice campaigns, H1 2027 — NW1 (and ON1, DLV1, IS1)

First Choice's Q4 2026 campaigns ([[first-choice-2026h2]]) ended on 31 Dec, and their successors started on 1 Jan 2027. The household tracks **NW1** in the [[../concepts/promotion-bureau|Promotion Bureau]]. The other three are read but not tracked; their terms are in the [[../catalogues/2027-01/krungsri-group|January research]].

> **Structured source of truth**: `scripts/python/lib/bureau/nw1.py` (`NW1Promotion`, a subclass of `NW4Promotion`). Edit the class and re-render the Bureau page (`/sync-promotion` with `replace_summary`) rather than editing the page.

## NW1 — ปลดล็อกคุ้มทุกการใช้จ่าย รูดก็ได้เงินคืน กดก็ได้แคชเบ็ค

- **Campaign**: 1 Jan – 31 Mar 2027, per calendar month by transaction date, pooled over Takumi's primary card and both supplements.
- **Registered** (user, 2027-01-02). First Choice enrolled NW4 registrants with more than ฿10,000 of NW4 spend in both October and November 2026. Spend before registration doesn't count.
- **Source**: <https://www.firstchoice.co.th/promotion/credit-card-firstchoice-cashback>, read 2027-01-01 and 2027-01-02.
- **Pays** ฿50 at ฿5,000–9,999, then ฿200 per whole ฿10,000, up to ฿2,000 a month (at ฿100,000) and ฿6,000 for the campaign. Supermarkets and fuel each count up to ฿30,000 a month.

### Changes from NW4

- **Crediting**: within 30 business days after each month-end, as NW3 had it. NW4 took up to 60 days. January's credit is due by about 15 Mar 2027, February's by 12 Apr and March's by 21 May (Thai holidays per the `holidays` library).
- **MCC 5199** now reads "อาทิ Makro, Makro PRO และ Big C (เฉพาะรายการที่เข้าหมวด 5199)" (such as Makro, Makro PRO and Big C, only charges filed under 5199). Big C is also still on the supermarket list, so the Bureau counts a Big C charge. Its merchant string can't show the MCC.
- **`TMN MAKRO` isn't settled.** NW4 counted it because Makro PRO's copy of NW4's terms said so. NW1's own page has no such note, and [Makro PRO's page](https://www.makro.pro/th/static/first-choice-credit-card) still showed NW4 on 2 Jan. The Bureau flags such a row instead of linking it. UCHOOSE's NW1 list, or an updated Makro PRO page, will settle it.
- **Government spend** adds MCC 9311 (tax payments).
- **Cash advances** (the second part) pay ฿200 a month, ฿600 in all. NW4 paid up to ฿600 and ฿1,800. The household takes none.
- **Sister campaigns**: marketplaces go to `ON1`, delivery to `DLV1` (to 30 Apr), insurance to `IS1`.

Everything else reads as NW4, including the household's readings in [[first-choice-nw3#Household readings of the terms]]: TrueMoney card payments count, and public organizations don't.

## Months

| Month | Bureau row | Result |
|---|---|---|
| Jan 2027 | `2027M1 — NW1 cb 2%` | created 2027-01-02 with Nuta's `TMN*TMN 7-11` ฿150 of 1 Jan; nothing until ฿5,000 |
