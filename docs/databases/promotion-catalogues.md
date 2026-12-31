---
tags: [database, household, promotion]
owner: household
role: promotion-catalogues
---

# Promotion Catalogues

A page per **merchant (or programme) per month** summarising every payment promotion worth knowing there, plus a spending plan for the household's cards. Written for Baiboon and the household to read, in Thai. Created by Takumi 2026-09-30. Unlike the [[promotion-bureau|Promotion Bureau]], nothing here is linked to transactions: it's reading material, not accounting.

- **Data source**: `3ebcb755-f0f1-80d5-a580-000bf9448d23` (database `3ebcb755-f0f1-80c4-80aa-f0b87391e7e0`), under Personal Monetary Policy. Shared with the scripts' integration.
- **View**: Gallery with page-cover preview, so every page has a **cover** (the merchant's logo on a white plate, the Thai month, a fan of issuer-coloured cards) and an **emoji icon** (user, 2026-09-30).

The research behind each page is archived in [[../catalogues/index|catalogue research]]. It holds the monthly reports, the campaign lineage ([[../catalogues/campaigns|campaigns]]) and how each site can be read ([[../catalogues/research-methods|research methods]]).

Written with [[../../.claude/skills/write-catalogue/SKILL|/write-catalogue]] (`scripts/python/write-catalogue/cli.py`, `lib/catalogue/`): it creates the page, sets the dates, icon and logo cover, and writes the body from Markdown; `{"status": "YYYY-MM"}` reports the month's Bureau usage for the plan.

## Schema

| Property | Type | Meaning |
|---|---|---|
| `Name` | title | `<Merchant> — <Mon YYYY>`, e.g. `Makro — Sep 2026` |
| `Start Date` / `End Date` | date | the month the page covers |

## Page body

The shape the user set with the Makro example (2026-09-30):

1. A callout: who it's for, the period, the "updated" date, what ends today.
2. **แผนการทำยอด** (spending plan): the household's cards ranked **strictly by value, most first**, with each line's rate shown. It notes the quotas already used this month (from the Promotion Bureau) and gives a worked example. Points redemptions follow in their own list, ordered by baht per point. **No one's points balance appears on a page** (private; user, 2026-10-01).
3. **รวมโปร** (catalogue): one section per issuer. Tier tables with the effective rate (`<= 1.5%`), caps, period, registration code, and `ref:` link to the bank's page. `*====== ซ้อนโปร ======*` marks a promotion that stacks on the one above.
4. Other cards the household doesn't hold, the merchant's own deals, and what wasn't found.

Thai narrative, card and code names verbatim. Say where a figure is third-party only.

## Pages

| Page | Icon | Written |
|---|---|---|
| `Makro — Sep 2026` | 🛒 | 2026-09-30 |
| `GO Wholesale — Sep 2026` | 🧺 | 2026-09-30 |
| `Shopee — Sep 2026` | 🛍️ | 2026-09-30 |
| `Lazada — Sep 2026` | 💗 | 2026-09-30 |
| `TikTok Shop — Sep 2026` | 🎵 | 2026-09-30 |
| `Central The 1 — Sep 2026` | 💳 | 2026-09-30 |
| `Makro — Oct 2026` | 🛒 | 2026-10-01 |
| `GO Wholesale — Oct 2026` | 🧺 | 2026-10-01 |
| `Shopee — Oct 2026` | 🛍️ | 2026-10-01 |
| `The 1 — Oct 2026` | 💳 | 2026-10-01 |
| `Sriphat Medical Center — Oct 2026` | 🏥 | 2026-10-02 |
| `Yunomori Onsen & Spa — Oct 2026` | ♨️ | 2026-10-02 |
| `Thaiticketmajor — Oct 2026` | 🎫 | 2026-10-03 |
| `Apple Products — Oct 2026` | 🍎 | 2026-10-03 |
| `UNIQLO — Oct 2026` | 👕 | 2026-10-05 |
| `Jampha — Oct 2026` | 🛒 | 2026-10-06 |
| `CMU Tuition — Nov 2026` | 🎓 | 2026-10-22 |
| `Makro — Nov 2026` | 🛒 | 2026-11-01 |
| `GO Wholesale — Nov 2026` | 🧺 | 2026-11-01 |
| `Shopee — Nov 2026` | 🛍️ | 2026-11-01 |
| `The 1 — Nov 2026` | 💳 | 2026-11-01 |
| `Shell — Nov 2026` | 🐚 | 2026-11-01 |
| `PTT — Nov 2026` | ⛽ | 2026-11-01 |
| `AIS Bill Payment — Nov 2026` | 📱 | 2026-11-01 |
| `Bangchak — Nov 2026` | ⛽ | 2026-11-01 |
| `Makro — Dec 2026` | 🛒 | 2026-12-01 |
| `GO Wholesale — Dec 2026` | 🧺 | 2026-12-01 |
| `Shopee — Dec 2026` | 🛍️ | 2026-12-01 |
| `The 1 — Dec 2026` | 💳 | 2026-12-01 |
| `UNIQLO — Dec 2026` | 👕 | 2026-12-01 |
| `AIS Bill Payment — Dec 2026` | 📱 | 2026-12-01 |
| `Shell — Dec 2026` | 🐚 | 2026-12-01 |
| `PTT — Dec 2026` | ⛽ | 2026-12-01 |
| `Bangchak — Dec 2026` | ⛽ | 2026-12-01 |
| `Caltex — Dec 2026` | ⭐ | 2026-12-01 |
| `PT — Dec 2026` | ⛽ | 2026-12-01 |
| `AIS Bill Payment — Jan 2027` | 📱 | 2027-01-01 |
| `Allianz Ayudhya — Jan 2027` | 🛡️ | 2027-01-01 |
| `Bangchak — Jan 2027` | ⛽ | 2027-01-01 |
| `Caltex — Jan 2027` | ⭐ | 2027-01-01 |
| `GO Wholesale — Jan 2027` | 🧺 | 2027-01-01 |
| `Makro — Jan 2027` | 🛒 | 2027-01-01 |
| `MUJI — Jan 2027` | 🏷️ | 2027-01-01 |
| `PT — Jan 2027` | ⛽ | 2027-01-01 |
| `PTT — Jan 2027` | ⛽ | 2027-01-01 |
| `Shell — Jan 2027` | 🐚 | 2027-01-01 |
| `Shopee — Jan 2027` | 🛍️ | 2027-01-01 |
| `ThaiMart — Jan 2027` | 🐘 | 2027-01-01 |
| `The 1 — Jan 2027` | 💳 | 2027-01-01 |
| `UNIQLO — Jan 2027` | 👕 | 2027-01-01 |

From October the Central The 1 page is **`The 1 — <Mon YYYY>`**. It covers the The 1 membership (points, member-only deals, network coupons in the The 1 app) as well as the Central The 1 credit card, and says where the two differ (user, 2026-10-01: "they overlap mostly but can be different in some aspects").

## Readings worth keeping

- **The pages are read by all three** (Jan 2027), so a page names whose card each line is for, and never quotes a real purchase, its date or anyone's monthly spend. Use typical amounts.
- **Allianz Ayudhya takes only the insured's own card, or one from someone with the same surname** (its FAQ, Jan 2027). So the plan goes by the name printed on the card. It lists Visa, Mastercard and JCB, no UnionPay. Its MCC isn't confirmed; banks count 5960 and 6300 as insurance, and KBank names Allianz Ayudhya outright.
- **MUJI bills as `CENTRAL-MJT CHIANGMAI` or `MJT-CPN CHIANGMAI`** in Chiang Mai. Central The 1's 5% covers regular-price goods only, so the best card depends on the price tag. The Japanese-brand offers at UNIQLO don't cover MUJI.
- **ThaiMart is thaimart.com**, not `thaimartonline.com`, an older unrelated shop. No bank campaign names it, and First Choice's `ON1` lists its marketplaces without it, so only all-spend and online rewards count there. LINE Pay is one of its payment methods.

- **Paying at a Makro store depends on the bank** (Oct 2026):
  - Krungsri Card and First Choice promotions count only when you scan to pay in UCHOOSE.
  - KBank's October round (MKR) counts a normal card swipe; September's needed K Scan to Pay.
  - CardX's HY1 has no scan rule.
  - KTC cards can't be used at Makro stores at all. KTC's own article says so; its points offer counts only through a KTC Mobile scan or TrueMoney.
  - AEON, GSB and Krungsri NOW's 5% count Makro PRO only.
- **Makro PRO posts under two strings, and the card doesn't choose.** `HTTPS://WWW.MAKRO.PRO/` and `WWW.MAKRO.PRO`; the same First Choice card got both in Aug 2026. Which MCC each posts under isn't known. A 5411/5199 split was written here from a misreading of the user (corrected 2026-11-01). Krungsri's and KBank's pages call Makro and Makro PRO MCC 5199.
  - First Choice NW4 excludes "MCC 5199 อาทิ Makro และ Makro PRO". The household reads that as every Makro channel except `TMN MAKRO` (user, 2026-11-01).
  - AEON gives no points on 5199, and the household treats `WWW.MAKRO.PRO` as 5199 there. That is points only: AEON World's 5% and NTW1 paid on `WWW.MAKRO.PRO`-only spend (11 Jul – 10 Aug 2026).
  - Krungsri NOW's 5% paid on both.
  - A points exclusion doesn't take a slip out of a cashback campaign. Write each one where it applies, never as "5% only on one string".
- **Some quotas are shared across pages.** Krungsri SUP1 (per card per month), CardX HY1, NW4's ฿30,000 supermarket allowance, AEON NTW1 and AEON World's 5% (Makro PRO and Tops) all count Makro and GO Wholesale (and Tops) together, so each page that uses them says so.
- **GO Wholesale posts as `CFW-<BRANCH> …`** (Central Food Wholesale), e.g. `CFW-CHIANGMAI 1 CHIANGMAI TH`.
- **Hospitals and spas are paid by category campaigns, not named deals** (Oct 2026). No bank names Sriphat for cashback (only KTC's 0.69% public-hospital installment), and only KTC and JCB name Yunomori. The money is in:
  - Lotus's LHB2 / LFS4 (public and private hospitals, spas);
  - Central The 1 HBF (hospital, beauty and spa, ≥ ฿15,000 a month);
  - First Choice NW4 (hospitals count unless they post as government MCC 9399/9405/7800);
  - the 1% cards and the UnionPay QR 6%.
- **Sriphat posts as a hospital, not as government**, although KTC lists it as a government hospital: its ฿800 (Sep 2026) and CMEx's ฿450 counted in NW3, which was reconciled to UCHOOSE's eligible list. Its MCC isn't published; 8062 is the household's reading.
- **Hospital earning traps**: every AEON card withholds points at MCC 8062 (from 11 Nov 2025); KTC UnionPay gets no points there either; Central The 1 REDZ and Lotus's earn nothing if a hospital posts as 9399, while Krungsri Card keeps hospitals even under government codes.
- **Hospital and spa quotas are shared between pages**: HBF and LHB2 / LFS4 pool hospital and spa spend on one account, and the UnionPay QR 6% (฿300 per card a month) is shared with every QR merchant.
- **The fuel pages are ranked at the household's fill size** (Nov–Dec 2026): ฿300–500 a slip, rarely ฿700–800. So campaigns with a per-slip minimum of ฿900–1,200 (KTC, PaySave II, UOB SPW109, ttb's Shell GO+ ฿50) rank below the small-fill ones. Those are Lotus's invited ดีต่อใจ fuel code, the UnionPay QR 6%, Lotus's Tap & Go 3%, ttb CTG / BCG from ฿600, and Krungsri Bangchak700 per whole ฿700. Several quotas run across all five fuel pages, and each page says so:
  - ดีต่อใจ fuel pays once a month, whichever station.
  - Tap & Go allows 4 slips a cycle, pooled across Bangchak, PT and PTT. It needs a contactless tap and doesn't cover Shell or Caltex.
  - The UnionPay QR allows ฿300 a card a month across every QR merchant.
  - NW4 counts at most ฿30,000 of fuel a month.
  - T1 MILLION `OUT1` counts at most ฿10,000 of fuel a month, at any station except PTT.
- **Fuel dealers can bill under a company name.** `GENSTATION CO.,LTD CHIANGMAI TH` is บจก. เจนสเตชั่น, a Caltex dealer in Chom Thong, on Caltex's own station list (`caltexpayday.html`, Dec 2026). PT stations post as `PT.(<code>)<place>` (Nuta's `PT.(82K)BANGPHRA 1`). `lib.promotions.looks_petrol` catches GENSTATION but not the PT form.
- **Lotus's coins stopped at every fuel station on 1 Dec 2026.** Lotus's fuel reward is now Tap & Go 3% (Beyond) at Bangchak, PT and PTT, 1 Dec 2026 – 31 Dec 2027, at most ฿700 a slip and 4 slips a cycle.
- **KBank cards earn nothing at Makro, Makro PRO, MCC 5199, 7-Eleven or TrueMoney from 1 Dec 2026**: no K Point, LINE POINTS or cashback (KBank notice of 19 Oct 2026). Cash campaigns that name Makro (MKR) still pay.
- **Krungsri NOW's 5% stacks with Krungsri's merchant campaigns** (user, 2026-12-02: the page's "not combinable" line applies to something else). NOW's page does say `รายการส่งเสริมการขายนี้ไม่สามารถใช้ร่วมกับรายการส่งเสริมการขายอื่นๆ ได้`, but SUP1 (฿120) and NOW (฿200) both paid on Baiboon's ฿4,159 Makro PRO slip on NOW in September 2026. The line closes every box on the NOW page: the 5%, the 2× dining points and the new-card gift. So a plan counts NOW's 5% on top of UNQ or the Central App discount on the same online slip, cites the SUP1 precedent, and gives what one alone pays as the fallback. Never write it as "only one of the two". On 1 Dec, `UNIQLO — Dec 2026` was corrected to count only one; that reading is withdrawn.
- **UNIQLO takes only Visa, Mastercard and JCB** (Oct 2026): no UnionPay online (and none named in store), no QR paid from a credit card, e-wallets not officially supported, full payment only online. So KTC UnionPay, AEON UnionPay, the UnionPay QR 6%, Bangkok Bank's UnionPay 2% and every wallet route are out there.
- **UNIQLO's bank campaigns pay per slip from ฿3,000 and never add slips up**: ฿150 per ฿3,000 (CardX ฿120, KBank ฿100), then a jump at ฿10,000 (Krungsri ฿700 / ฿800 on JCB, CardX ฿700) or ฿12,000 (UOB, ttb ฿800; KBank ฿600). A ฿100 UNIQLO coupon can pull a slip under a tier. The household's UNIQLO slips have been ฿600–2,000, below every tier.
- **UNIQLO's Chiang Mai stores post under UNIQLO's own name** (`UNIQLO-C.FESTIVAL CHIA`, `UNIQLO-CENTRAL CHIANGMA`); uniqlo.com posts as `UNIQLO THAILAND CO.,LT Pathum Wan THA` and earned UOB World's online ×5.
- **Yunomori has no Chiang Mai branch** (Sukhumvit 26, Sathorn 10, Pattaya), so its page is for trips; it ends with a short list of Chiang Mai spa offers.
- **Thaiticketmajor charges 3% on every online method** (card, QR, TrueMoney, ShopeePay) plus ฿30 a ticket, none refundable (Oct 2026). A card only beats paying with no fee when its reward tops 3%; the merchant's own per-slip deals (CardX ฿200, KBank ฿120, Central The 1 ฿100, once a month each) do, so the plan splits a multi-ticket purchase into one order per card. Visa and Mastercard are certain there; JCB and UnionPay acceptance is unconfirmed. No TTM event is in Chiang Mai, so its page is for trips and TTM LIVE streams.
- **Apple Products is a product page, not a merchant page** (user, 2026-10-03: "not specific to any merchants … mostly I'm looking for resellers who offer the best deal"). Its plan ranks card × reseller routes for a reference purchase (iPhone 18 Pro ฿48,900), and adds a short list for small items. apple.com/th takes only Visa, Mastercard and Amex, and its 0% plan leaves out KTC and AEON. The money is in the issuers' iPhone launch deals at resellers, mostly on installments, and in Shopee and Lazada codes.
- Bank discount codes are one per order and "not combinable"; the net charge still counts toward the card's own accumulating campaigns.
- **`CMU Tuition — Nov 2026` is a payment page, not a shop** (2026-10-22): Baiboon pays one semester of over ฿60,000 at Chiang Mai University, in CMU's window of 30 Nov – 4 Dec 2026. It is dated November, the month the window opens, and compares paying on 30 Nov (November's campaigns) with 1–4 Dec (December's).
- **CMU charges every card a surcharge**: 2.1% online, 0.9% by card at the Finance Division counter (`กองคลัง`), 1.7% on Alipay / WeChat Pay; its Thai QR is free. No bank is exempt, unlike Chulalongkorn, which waives its fee for KBank cards (user, 2026-10-22). So the plan rates every card net of the fee against the free QR, and almost everything loses money online.
- **What clears the fee at CMU**: First Choice paying CMU's free QR through TrueMoney with the linked Visa (NW4's 2%, no fee; untested at this size), Lotus's Beyond if Takumi's account is invited to the Q4 `small-ticket` ladders, First Choice at the counter (+1.5%), Central The 1 `ED1` (+0.3–0.8%), UOB One / ttb so smart (+0.1%). Every AEON card and KTC UnionPay earn no points at education MCCs.
- **Education MCCs decide the tuition plans**: Krungsri's 0% × 4, ttb so goood and KBank's 0% × 3 count MCC 8211–8299 rather than a list of institutions. CMU's MCC isn't published, and 9399 (government) would drop them along with NW4, `ED1` and Krungsri, REDZ and Lotus's points.
