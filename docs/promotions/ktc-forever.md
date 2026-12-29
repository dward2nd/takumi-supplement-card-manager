---
tags: [promotion, points, ktc]
---

# KTC FOREVER — how KTC cards earn points

KTC's points programme for every KTC card: Takumi's KTC Digital VISA, KTC JCB and KTC UnionPay (…1346), and Baiboon's own KTC UnionPay (…2310), which gets its own PDF and its own points. The full terms, as the user copied them from KTC on 2026-09-28, are kept verbatim in [[../sources/ktc-forever-terms-2026-09-28.txt|sources/ktc-forever-terms-2026-09-28.txt]]. KTC's website doesn't show them; its pages point to the card networks' MCC manuals.

## Earning

- `ยอดใช้จ่าย … ทุก 25 บาท รับคะแนน 1 คะแนน` (1 point per ฿25 spent), on every KTC Visa, Mastercard, JCB and UnionPay card. 1,000 points are worth ฿100.
- `คะแนน KTC FOREVER จะคำนวณทุกครั้งเมื่อมีรายการ Posting … และปรากฎตามรอบการออกใบแจ้งยอด` (points are calculated as each charge posts, and appear on the statement cycle).
  - On the Aug 2026 statements, flooring the cycle's spend once, `floor(Σ / 25)`, reproduces KTC's figures: Digital VISA 71. Flooring each row gives 65.
  - So [[../../.claude/skills/audit-rewards/SKILL|/audit-rewards]] treats KTC as rounding per cycle, and `/record-statement` adds a `[ปรับคะแนน] ปัดเศษคะแนนรอบบิล` row for the difference.
- Installments earn per term.
- Petrol (MCC 5541/5542) counts only up to ฿30,000 per card per month.

## What earns nothing (terms §2)

| Rule | Cards | What |
|---|---|---|
| (3) | all KTC | 7-Eleven in any channel, including paying through TrueMoney Wallet |
| (9) | all | cash advances, utilities (MCC 4900), funds, unit-linked insurance, interest, penalties, fees, cancelled charges, refunds |
| (10) | all | baht charges at foreign or foreign-registered merchants |
| (11)–(12) | Visa / Mastercard / UnionPay | merchants in the 31 EEA countries; merchants registered in mainland China |
| (16) | **KTC UnionPay** | MCC 8398 charities, 8661 religious bodies, 4899 pay TV, 4900 utilities, **5411 supermarkets and grocers**, 9211/9222/9223/9311/9399/9402/9405 government, 1520 contractors, 4121 taxis, 4215 couriers, 4814 telecom, 5399 general merchandise, **5462 bakeries**, **5499 miscellaneous food shops**, **5814 fast food**, 7832 cinemas, 7999 recreation, **8062 public hospitals**, education (8211, 8220, 8241, 8244, 8249, 8299) |
| (17) | all | public transport and tolls: MCC 4111 (BTS, MRT, ferries), 4112 (SRT), 4131 (BMTA buses), 4784 (Easy Pass / M-Pass expressway tolls); credit card on delivery |
| (2), (4)–(8), (13)–(15) | Mastercard / Visa / Senior | government MCCs, Lotus's go fresh, Makro, TrueMoney-linked cards, payment agents, New Zealand and Japanese travel MCCs, B2B suppliers. Takumi's KTC Digital VISA and KTC Mastercard carry these. The VISA Makro clause (5) dates from 1 Sep 2026, and the TrueMoney-bound clause (6) from 1 May 2026 ([[../concepts/makro-truemoney-exclusions]]) |

## What the classifier knows

The ledger has no MCCs, so only rules that show in the merchant string are encoded (`KTCCard`, `KTCUnionPay` in `lib/earning/families.py`):
- **All KTC cards:** 7-Eleven in any channel, `TMN 7-11 …` included; tolls and public transport (`EXPRESSWAY`, `EASY PASS`, `M-PASS`, `BTS`, `MRT`).
- **KTC UnionPay:** supermarket names (Savemart, Lotus's, Big C, Tops, Rimping and others).
- **KTC Digital VISA and KTC Mastercard** (`KTCTrueMoneyBound`, 2026-11-08): every `TMN …` row from 1 May 2026, since a card paying through TrueMoney is bound to a TrueMoney Wallet. Plus, on the VISA, Makro stores and Makro PRO from 1 Sep 2026 (`points_excluded_merchants` in `ktc-digital-visa.yaml`).
- **Other TrueMoney payments earn on KTC JCB and UnionPay.** The 27 Aug 2026 KTC JCB statement printed 10 points, which needs `TMN LOTUS HYPER` ฿91 to earn 3. Until 2026-11-08 `KTCCard` zeroed every `TMN …` row.

The rest (bakeries, fast food, public hospitals, cinemas, …) depends on the MCC, so those rows get `×0` by hand with a Note, as Baiboon's Savemart rows already have.

## Aug 2026: Baiboon's …2310

KTC paid 61 points. Rounded per cycle, the ledger's `×1` rows give 90 (85 per row, 65 after her own `ปรับคะแนนให้ตรงกับปัจจุบัน` −20 row). So KTC paid nothing on roughly ฿714–738 of that spend. Rule (16) accounts for it:
- `CENTER FOR MEDICAL EXC` ฿423: CMU's public hospital, MCC 8062.
- `BAKERY IN THE ROOM` ฿30: a bakery, MCC 5462.
- Fast-food or food-shop rows (MCC 5814 / 5499) for the rest.

Which food rows those are can't be pinned down without MCCs, so the ledger is left as it is (reconcile, don't correct).

## Sep 2026 statements (2026-09-27)

- **Takumi's …1346:** KTC paid 68. Only one subset of the ×1 lines gives exactly that: `BANGCHAK …` ฿940 + `BSRC-…` ฿686.20 + `AUFU` ฿89.30 = ฿1,715.50 → floor(÷25) = 68. So:
  - **Petrol earns** on KTC UnionPay (up to the ฿30,000 monthly cap). No petrol exclusion on this card.
  - `CNX BC DOM L2 LS(6110) CHIANGMAI THA` (฿478.46) earned nothing. It's **Bonchon**, the fried-chicken chain, at the Chiang Mai airport domestic terminal (user, 2026-09-29): fast food, MCC 5814, rule (16). The airport isn't the reason; no KTC rule names airports, and airport merchants earn elsewhere (`KFC-12335(C.AIRPORT CH …)` at ×5 on another card). Takumi's ฿281.06 and Baiboon's `[บัตรหลัก]` ฿197.40 halves are `×0` with a Note. With them at ×0 the ledger gives 67 + a 1-point cycle-rounding row = 68, exact.
  - The descriptor doesn't say Bonchon (`BC`), so the classifier can't see it. Mark it by hand if it recurs.
- **Takumi's …5549 (Mastercard) and …0581 (Digital VISA):** exact (61 and 0). KTC also moved 2,000 points from 0581 to 5549 and 22 from 1346 to 2310 (`adjusted` on each summary). `/sync-points-balance` set every card to its printed balance.
- **Baiboon's …2310:** KTC paid 50; her rows give 77 once the three lines missing from her ledger were added (BCM LAMPHUN HOSPITAL ฿50, BCM CHAING KAN ฿380 + ฿84). Still open, like August. The Lamphun Hospital rows (฿30, ฿67.68, ฿50) are likely MCC 8062; the rest needs MCCs.

## Oct 2026 statements (audited 2026-11-07)

- **Takumi's …1346:** KTC paid 65 and the ledger gave 101. Leaving out `AIAUN BAKERY CITY THA` ฿940 (3 Oct) gives exactly 65: ฿1,645 ÷ 25. A bakery is MCC 5462, which rule (16) excludes. The row went to `×0` with a Note, and the cycle's `[ปรับคะแนน]` rounding row went from +2 to +1. The card now matches (user, 2026-11-07). `BANGCHAK BGN-CHANGPHUE` ฿940 earned again, so petrol still earns.
- **Baiboon's …2310:** KTC paid 66. Her rows give 76 one by one and 78 rounded once. Every statement line is in her ledger, so ฿287.53–312.52 of the ฿1,962.52 that earns in the ledger earned nothing at the bank. The four food stalls (`KHAWPEIK` ฿50, `PADTHAIYAYKAEA` ฿50, `MAD ROASTERY` ฿65, `ORGANIC VEGETABLES BAN` ฿50: likely MCC 5814 / 5499 / 5411) make ฿215. Either `BCM BUENG KHONG LONG B` ฿82.72 or `DIRECT MINIMAL` ฿95 would complete it, and the totals can't tell which. Still open, like August and September. Left as it is until the MCCs are known.

## Nov 2026 statements (audited 2026-11-29)

- **Takumi's …1346:** KTC paid 58 and the ledger gives 82. Leaving out `KRISPY KREME SVB1 SAMUTPRAKAN TH` ฿641.08 (3 Nov, 25 points) gives exactly 58: (฿940 + ฿517) ÷ 25, rounded once. A doughnut shop is a bakery (MCC 5462, rule 16), like October's `AIAUN BAKERY`. Both `BSRC-SDA-WAT CHET YOT/YOD` petrol lines earned. Fixed 2026-11-29 (user confirmed): the row went `×0` with a Note, and the cycle got its `[ปรับคะแนน] ปัดเศษคะแนนรอบบิล 2026-11` +1 (57 per row, 58 per cycle). The card now matches. The points box also printed −2,134 adjusted and 0 outstanding: the card's points all moved to …0581, whose box printed +2,635 adjusted. `KTCParser` couldn't read that line, because its expiry column printed `-` as a sixth field. Fixed 2026-11-29.
- **Takumi's …0581:** 53 printed against 54. The user explained (2026-11-29) that KTC adds up a card's whole cycle before dividing by ฿25: ฿15 then ฿35 earns 0 then 2. So the split row for Baiboon's `[บัตรหลัก]` share (+1) recovered the same point as the cycle's rounding row (+2). The rounding row went to +1, and the card matches. `/record-statement`'s rounding step doesn't net out split rows on a card that rounds per cycle yet; watch for the same +1.
- **Baiboon's …2310:** 64 printed against 75 (+11). Same open pattern as August to October. The balance was set to the statement's 490 on 2026-11-29 (`[ปรับคะแนน] ยอดคะแนนคงเหลือตามใบแจ้งยอด 2026-11-27`, −20). With `FRY THANK GRILL CITY TH` ฿60 (27 Nov, next cycle, 2 points) the ledger shows 492, the KTC app's figure that day (user).
- **Points moved from …1346 to …0581:** …1346 printed −2,134 adjusted and …0581 +2,635. The `ปรับคะแนน:` pair for 2,134 was written 2026-11-29 (user). It's dated on the statement, since the app's date and ref weren't to hand. …1346 then got a +1 balance row and reads the printed 0.
- **…0581's +2,635 adds up** (resolved 2026-12-08): +2,134 from …1346, +517 from …5549, +35 from …0059 (KTC JCB), −51 to Baiboon's …2310 (2 Nov). The user had moved points from all three of his other KTC cards (2026-12-08). The 552 that the 2026-11-29 audit couldn't place was the 517 + 35. Each transfer got its `ปรับคะแนน:` pair, dated on the 27 Nov statement:
  - **…5549 → …0581, 517 points.** …5549's 27 Nov statement prints −517 adjusted.
  - **…0059 → …0581, 35 points, on 27 Nov** (user). …0581's statement already counts them, but on the JCB they fall in the cycle closing 27 Dec, so the JCB's row is billed there and no JCB statement prints them yet. The JCB's ledger held only 23 points (its 27 Aug balance) and has no rows since, so it now reads −12 until its next statement.
  - …0581's audit is now `ok`. Its balance was 2 short of the printed 5,624 (the cross-cycle points below), so it got its `[ปรับคะแนน] ยอดคะแนนคงเหลือตามใบแจ้งยอด 2026-11-27` row (+2, user 2026-12-08).
- **…5549's cash redemption:** `CASH REDEMPTION` −฿154.50 on 3 Nov took 1,545 points (10 points a baht; the box prints 0 earned, −517 adjusted, 1,545 redeemed, 0 outstanding from September's 2,062). The statement closed on that credit (−฿154.50, ฿0 due), so it gets no bill; a `[ยอดยกมาจากรอบ 2026-11]` pair carries it to the 27 Dec cycle, where `WWW.GRAB.COM BANGKOK TH` ฿154.50 (30 Nov) uses it up. The redemption row carries `ใช้คะแนน` 1,545, and the card reads 6 points (user, 2026-12-08: the Grab's 6).
- **KTC counts across cycles** (user, 2026-11-29: ฿15 then ฿35 earns 0, then 2). A remainder left over in one cycle can finish a ฿25 block in the next. So per-cycle rounding rows can't catch every point. Both cards were 1 short at the 27 Oct statement. …0581's own box also adds up to 5,623 (2,935 + 53 + 2,635) where it prints 5,624. KBank, by contrast, counts strictly within each bill cycle (user).

## Dec 2026 statements (audited 2026-12-28)

Baiboon's …2310 was audited on 2026-12-29, after the four missing lines went into Takumi's ledger.

- **Takumi's …5549:** exact. 6 earned, 6 outstanding.
- **Takumi's …0581:** 8 printed, 500 redeemed, 5,132 outstanding. The cycle's ฿207.00 rounded once gives the 8, and 5,624 + 8 − 500 = 5,132. All of the ledger's gap is two `LOTUS'S 3797 JED YOT3` lines it didn't have yet (฿49, ฿15) plus rounding: nearly every line on this card is under ฿25.
- **Takumi's …0059 (JCB):** 120 printed = ฿3,024.00 rounded once. The −25 adjusted is Baiboon's 16 Dec transfer. The 35 points moved to …0581 on 27 Nov don't print on this statement. 96 outstanding is 13 more than the ledger will hold once the missing `PF_LINE MAN WONGNAI` ฿60 and the rounding row are in: the ledger had 23 points when 35 left (12 short), and the last 1 looks like a remainder carried across cycles.
- **Takumi's …1346:** 173 printed, where all ฿4,433.60 would give 177. So ฿83.61–108.60 earned nothing. `PA NOI COCONUT SMOOTHI` (four lines, ฿95) is the only single merchant that fits, and a smoothie stall is a likely rule (16) shop (MCC 5814 or 5499). Three pairs fit too: any two of `MARKERT SUMMIT DRINK` ฿50, `TOM YUM GOONG NOODLE` ฿50 and `BIRDNOK` ฿40. Baiboon's …2310 statement may help, since it has a `TOM YUM GOONG NOODLE` ฿75 line. **Open**, but …2310 narrows it: `TOM YUM GOONG NOODLE` earned there, which leaves the smoothies or `MARKERT SUMMIT DRINK` + `BIRDNOK` (฿90).
- **Baiboon's …2310:** 68 printed, where all ฿1,761.10 would give 70. So ฿36.11–61.10 earned nothing, and `ORGANIC VEGETABLES BAN` ฿37.60 is the only merchant that fits (a grocer, likely MCC 5411 or 5499). `TOM YUM GOONG NOODLE` ฿75 is too big to be the one left out. The ledger's rows give 68 since `FRY THANK GRILL` ฿400 (16 points) was added on 2026-12-29. That's row-by-row rounding hiding the grocer's 1 point; once per cycle they'd give 70.
- **…1346 printed −25 adjusted, not the −22 expected** from the 9 Dec transfer to …2310 ([[../concepts/points-and-multipliers|points-and-multipliers]]). 25 is all that Baiboon's `[บัตรหลัก]` rows earned there this cycle: `CMU FITNESS` 22 + his ฿79 half of `SUKI CHANGPHUEAK` 3. …2310 confirms the bank moved 25: its +50 adjusted is 25 from the JCB (16 Dec) + 25 from …1346. The ledger holds only the JCB pair; the …1346 pair was left unbooked (user, 2026-12-18: skip for now). Until it's booked, don't let `/sync-points-balance` write either UnionPay row.

## From 1 Dec 2026 (notice on the 27 Oct statements)

> ตั้งแต่ 1/12/69 1) เคทีซีจะจำกัดยอดใช้จ่ายสูงสุด 20,000 บาท/MCC/บัตร/เดือนหรือรอบบัญชี (ตามแต่ละประเภทบัตร) ที่นำมาคำนวณเพื่อมอบคะแนน KTC/เครดิตเงินคืน สำหรับรายการใช้จ่ายผ่านบัตรเครดิต KTC ในหมวดธุรกิจร้านค้าปลีกสินค้าราคาประหยัด ซูเปอร์มาร์เก็ต ไฮเปอร์มาร์เก็ต และร้านค้าในลักษณะเดียวกัน (MCC 5310, 5333, 5411, 5499) 2) ยกเว้นการให้คะแนน KTC FOREVER สำหรับรายการใช้จ่ายผ่านบัตรเครดิต KTC UNIONPAY ณ ร้านค้าที่จดทะเบียนในประเทศนิวซีแลนด์

1. KTC counts at most ฿20,000 of spend per MCC, per card, per month or statement cycle (depending on the card type) toward KTC points or cashback. This covers discount stores, supermarkets, hypermarkets and similar shops (MCC 5310, 5333, 5411, 5499).
2. KTC UnionPay earns no KTC FOREVER points at merchants registered in New Zealand.

Neither is in the classifier. The cap needs MCCs the merchant string rarely shows, and UnionPay already earns nothing at supermarkets (rule 16).
