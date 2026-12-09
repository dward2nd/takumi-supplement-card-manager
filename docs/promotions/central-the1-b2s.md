---
tags: [promotion, central-the-1, b2s]
---

# Central The 1 at B2S (B2SN1): ฿30 a month from ฿600, plus ฿100 per ฿3,500 a slip (1 May – 31 Dec 2026)

**B2S Store+Online: รับเครดิตเงินคืน 5%\* + เครดิตเงินคืนเพิ่ม รวมสูงสุด 5,000 บาท\*** ("5% cashback credit plus extra cashback credit, up to ฿5,000 in all") at B2S, every branch and online. The household calls it **B2SN1**, the UCHOOSE registration code (user, 2026-12-06). It is tracked in the [[../concepts/promotion-bureau|Promotion Bureau]] as one row per calendar month, starting with `2026M12 — B2SN1 cb ฿30`.

> **Structured source of truth**: `scripts/python/lib/bureau/b2s.py` (`B2SN1Promotion`).

## Terms

Read on 2026-12-06 from centralthe1card.com's promotion list (`gcspromotion`, item `b2s-store-online-202605`, page https://www.centralthe1card.com/Promotion/B2S-OfficeMate-Cashback). The page text gives no tiers. They're on the poster, read for [[../catalogues/2026-10/the1|October's The 1 report]] §B5.

| Part | Per sales slip | Limit |
|---|---|---|
| (3) "5%" cashback | ฿30 on a slip of ฿600 or more | **1 right per primary card account per month**, the first 800 accounts a month |
| (4) extra cashback | ฿100 per whole ฿3,500 | ฿500 a slip, ฿5,000 per primary card account for the campaign |

- **Counted on:** each slip on its own, after every discount, paid in full or in installments.
- **Registration:** in UCHOOSE, before spending. Only spend after the confirmation counts.
- **Pooling:** supplement spend counts with the primary account (Takumi's …2611), and the credit lands there. Baiboon's supplement rows and her `[บัตรหลัก]` rows both count.
- **Excluded from (3):**
  - shops in rented space;
  - mail order;
  - gift cards and e-gift cards;
  - purchases for resale;
  - charges not made on an EDC terminal;
  - every e-wallet.
- **Excluded from (4):** every e-wallet.
- **Never counted:** interest and fees.
- **Crediting:** within 7 days after the merchant bills the charge, to the primary account. The credit prints on the next statement. A missing credit must be raised within 90 days of the end.
- **Also on the page, not tracked in the Bureau:**
  - 5% off regular-price items at the till on REDZ (10% on LUXE and up). This is already inside the charge.
  - The 1 points ×3 on REDZ (×4 on LUXE and up), per ฿25 of a slip.

## In the Bureau

The month's ฿30 right goes to its first slip of ฿600 or more, first come, first served by `Transaction Datetime`. The (4) credit has no monthly limit, so the class sets the month's cap at ฿30 plus whatever its slips earn under (4). The ฿5,000 campaign-wide cap isn't enforced: the household's B2S slips are far below ฿3,500. The class starts in December 2026, when the household joined. There was no B2S slip of ฿600 or more before then.

First slip: Baiboon's `[บัตรหลัก] CENTRAL-B2S CHIANGMAI TH` ฿784 on 6 Dec 2026, on Takumi's card. It takes December's ฿30 right, and her tracker `B2SN1 ฿30 1—31 Dec` expects ฿30. The bank credited it on 8 Dec as `CB B2S PROMOTION 1DEC26-31DEC26` −฿30 on Takumi's card. Since it is hers, it sits on her ledger as `[บัตรหลัก] CB B2S PROMOTION 1DEC26-31DEC26` (user, 2026-12-09), linked to her tracker through `Slip Transaction`; the tracker ticks once the month ends ([[../concepts/promotion-bureau|trackers]]).

## Compared with OFMN

OFMN is Central The 1's OfficeMate campaign of the same dates ([[../catalogues/2026-10/the1|October's report]] §B5):

- **Tiers:**
  - B2SN1: ฿30 from ฿600 once a month, plus ฿100 per ฿3,500 a slip.
  - OFMN: per slip from ฿5,000 (฿100 / ฿250 / ฿700 / ฿1,500), up to ฿30,000 per account.
- **Crediting:** the same for both: within 7 days after the merchant bills, on the next statement.
- **Registration:** the same for both: UCHOOSE before spending.
