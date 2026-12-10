---
tags: [promotion, central-the-1, krungsri]
---

# Central The 1 "T1 Invite": ฿200 per ฿10,000, up to ฿400 (16 Nov 2026 – 15 Jan 2027)

**พิเศษเฉพาะคุณ รับเครดิตเงินคืนสูงสุด 400 บาท\*** ("just for you: up to ฿400 cashback credit"). A Central The 1 card offer **by invitation only**, sent to Takumi's account. It is tracked in the [[../concepts/promotion-bureau|Promotion Bureau]] as `2026M11 — T1 Invite cb ฿400`, one row for the whole campaign.

> **Structured source of truth**: `scripts/python/lib/bureau/central_invite.py` (`CentralInvitePromotion`).

## Terms

The user typed these in from the invitation on 2026-11-26. Invitation-only offers have no public page, and a web search that day found nothing.

| Spend over the whole campaign | Cashback credit |
|---|---|
| every whole ฿10,000 | ฿200 |
| cap | **฿400 per primary card account** (`หมายเลขบัญชีบัตรหลัก`) for the campaign, reached at ฿20,000 |

- **Who:** only cardholders who received the invitation.
- **Registration:** by SMS, or free in UCHOOSE, on or before the spend day (`ลงทะเบียนก่อนหรือภายในวันที่ทำรายการ`). Only spend after the confirmation SMS counts.
- **Pooling:** supplement spend counts with the primary account (`ยอดใช้จ่ายจากบัญชีบัตรเสริมจะถูกคำนวณรวมกับบัญชีบัตรหลัก`). On Central The 1 that means Takumi's rows, Baiboon's (both her supplement rows and her `[บัตรหลัก]` rows on his card) and Nuta's `[บัตรหลัก]` rows. Nuta has no supplement on this card.
- **Not counted:**
  - utilities;
  - funds of every kind;
  - insurance of every kind, unit-linked policies included;
  - cash withdrawals and Central The 1 Call for Cash;
  - cancelled or disputed charges;
  - interest and fees.

  Nothing else is excluded. Spend thresholds are read verbatim ([[../concepts/promotion-bureau|Bureau]]), so Makro, marketplaces, delivery apps, TrueMoney payments, foreign spend and subscriptions all count.
- **Installment terms (`NN/NN`) are flagged `uncertain`.** The page doesn't exclude installments, but it's unknown whether the bank counts the purchase once or each term.
- **Crediting:** within 60 days of the date the merchant bills each charge to the bank (`นับจากวันที่ร้านค้าทำการเรียกเก็บ`), into the primary account. The amount counted is what the merchant bills, which can differ from the price at the till. A ฿200 step can therefore arrive before 15 Jan.
- **General conditions:**
  - The account must be open and in good standing when the credit is given.
  - A missing or wrong credit must be raised with the card centre within 90 days of the end, i.e. by 15 Apr 2027.
  - Issued by General Card Services (บริษัท เจเนอรัล คาร์ด เซอร์วิสเซส จำกัด).

## Code

The user didn't give the bank's SMS / UCHOOSE keyword, so the household calls it **`T1 Invite`**. If the statement's credit line shows a code, rename the Bureau row and the trackers to match. The class matches on `\bT1 Invite\b`, so its `code` changes too.

## Registration and the eligible list

UCHOOSE's eligible list on 2026-11-26 (user) showed exactly the three rows the Bureau linked:

| Date | Holder | Row | ฿ |
|---|---|---|---:|
| 22 Nov | Takumi | `THE BARISTRO CHIANGMAI TH` | 85.00 |
| 22 Nov | Baiboon | `[บัตรหลัก] THE BARISTRO CHIANGMAI TH` | 145.00 |
| 26 Nov | Nuta | `[บัตรหลัก] WWW.THAITICKETMAJOR.CO BANGKOK TH` | 6,519.00 |

The ticket purchase was first booked to Takumi. On 2026-11-29 it moved to Nuta's ledger as a `[บัตรหลัก]` row on his card (user), and her Cards DB gained a Central The 1 page for it. The pool is unchanged; only who holds that spend moved.

That makes ฿6,749 pooled, so ฿3,251 more reaches the first ฿200.

**The first ฿200 was reached on 4 Dec 2026, at 18:53, by the UNIQLO slip** (pooled ฿10,371 by that day's end). The order of that day (user, 2026-12-04):
1. Takumi's two LINE MAN orders (฿45 + ฿50), before 18:53. Each earns its full 2%. Their times aren't known, so the rows stay date-only, and the Bureau places date-only rows first, which is right here. Its warning about the day's mixed timed and date-only rows is settled.
2. 18:53, the ฿1,974 UNIQLO slip, shared by Takumi (฿1,187.42) and Baiboon (`[บัตรหลัก]` ฿786.58, [[uniqlo-2026#Readings|split bill]]). Its first ฿1,843 completes the step, shared pro rata: Takumi ฿22.17, Baiboon ฿14.69.
3. 20:46, Baiboon's `[บัตรหลัก] DAISO SANGYO -C.FESTIV CHIANGMAI TH` ฿240, after the step.

The ฿371 past ฿10,000 (UNIQLO's last ฿131 and DAISO's ฿240) counts toward the second ฿200 at ฿20,000. Shares: Takumi ฿52.03, Baiboon ฿17.59, Nuta ฿130.38. Only the day the step ends needs times, and the UNIQLO and DAISO rows carry theirs in `Transaction Datetime`. Takumi registered by 22 Nov. The card has no spend from 16 to 21 Nov, so the exact date costs nothing. The `[คะแนนพิเศษ]` ฿0 rows are not purchases and aren't linked.

**The second ฿200, and with it the ฿400 cap, was reached on 10 Dec 2026 by one ฿7,175 slip at `CELLULAR CHIANGMAI TH`**, shared by Takumi (฿175) and Baiboon (`[บัตรหลัก]` ฿7,000). The pool stood at ฿15,427.17 before it, so its first ฿4,572.83 completes the step. The user asked for that slice to be shared pro rata by contribution (2026-12-10). Both rows are dated 10 Dec with no time, so the Bureau treats them as one same-time group and does exactly that: Takumi ฿111.53 (฿2.23), Baiboon ฿4,461.30 (฿89.23). The last ฿2,602.17 of the slip earns nothing, so neither row carries a `% cb`; every earlier row is now fully paid at 2%. Final shares: Takumi ฿99.28, Baiboon ฿170.34, Nuta ฿130.38 (฿400). Any other Central The 1 purchase dated 10 Dec needs a time against the slip's, or it joins the pro-rata group. From here to 15 Jan 2027 the card earns nothing more from this campaign.

## Changes from NW4 and GWSE

Compared on 2026-11-26 with First Choice [[first-choice-2026h2|NW4]] (the Krungsri group's own ฿200-per-฿10,000 ladder) and with **GWSE**, the Central The 1 card's own one-off threshold (+฿300 at ฿50,000 at GO Wholesale, 14 Oct – 24 Nov; [[../catalogues/2026-11/the1|The 1 research]] §3.1):

- **Period:** one quota for the whole campaign. NW4's ladder resets each calendar month; GWSE also has one quota for its campaign.
- **Ladder:** ฿200 per whole ฿10,000, at most ฿400.
  - NW4: ฿50 at ฿5,000–9,999, then ฿200 per ฿10,000 up to ฿2,000 a month.
  - GWSE: ฿300 once, at ฿50,000.
- **What counts:** nearly everything.
  - NW4 also leaves out marketplaces, delivery apps, travel, Makro (MCC 5199), government, gold, financial services, foreign spend, subscriptions and e-wallet top-ups, and caps supermarkets and fuel at ฿30,000 a month.
  - GWSE counts GO Wholesale only and leaves out every e-wallet.
- **Crediting:** within 60 days of each charge's billing date.
  - NW4: within 60 days after each month-end.
  - GWSE: within 7 days after its end.
- **Who:** invited cardholders only. NW4 and GWSE are open to anyone who registers. Registration works the same way in all three: UCHOOSE or SMS by the spend day, counting from the confirmation.
- **Pooling:** supplement spend pools with the primary account and the credit lands on the primary, as for NW4 and GWSE.

## Household split

First come, first served by `Transaction Datetime`, as for every ladder ([[../concepts/promotion-bureau|Bureau]]). Only spend inside a paid step earns. Rows on the same day share a step boundary pro rata. Takumi receives the credit on his card and pays Baiboon and Nuta their shares ([[../concepts/promotion-bureau|trackers]]).
