---
tags: [catalogue-research, 2026-12]
researched: 2026-12-01
---

> **Research snapshot**: AIS bill payment — December 2026 research. Read on **2026-12-01** from the official pages, for the December 2026 [[../../databases/promotion-catalogues|Promotion Catalogues]] page `AIS Bill Payment — Dec 2026`. Hub: [[../index|catalogue research]] · lineage: [[../campaigns|campaigns]] · methods: [[../research-methods|research methods]] · last month: [[../2026-11/ais-bill-payment]].
> The raw dumps it mentions stayed in the session's scratchpad and weren't kept; every figure keeps its source URL. Nobody's points balance is recorded here (private).

# AIS bill payment — December 2026

Takumi's AIS postpaid bill (≈ ฿2,000 a month, paid in the myAIS app), plus prepaid top-ups and add-on packages, and any AIS Fibre bill. The question: which card and which channel return the most in December, and what changes on 1 Jan 2027, when most of the 2026 card benefits below run out. Confidence labels: **V** verified on the official page today · **R** my reading of official terms · **T** third-party only · **U** unverified. Point values follow [[../2026-11/all-spend]]: Krungsri ฿0.08 · First Choice ≈ ฿0.09 · K Point ฿0.10 · KTC ฿0.10 · UOB ≈ ฿0.104 · The 1 ฿0.125.

## 1. Headline

1. **New: Lotus's `SMT4` (12.12), ฿200 once at ≥ ฿2,000 in SMP1's categories between 12 and 31 Dec.** A ฿2,000 myAIS bill on the Lotus's Beyond reaches it alone: **10%**. First 500 accounts; register in **UCHOOSE only** (search `SMT4`) **before** paying. SMT3 paid the same way in November (Takumi's 13 Nov bill). Lotus's SMP1 (฿70 per whole ฿3,500 of category spend) also ends 31 Dec. §4.1.
2. **Krungsri NOW 5% online: its last month.** The benefit is dated 1 Jan – 31 Dec 2026, and no 2027 terms are posted. ฿25 per whole ฿500 a slip, ≤ ฿300 a month per account (shared with Baiboon's online spend). The page now prints the TrueMoney exclusion in its own words. §4.2.
3. **KBank Smart Bill Pay `ACCS260499`: apply by 31 Dec** (K PLUS or 02-888-8888). ฿100 per new auto-debit provider (AIS and AIS Fibre are two) after 3 consecutive debits, ≤ ฿900. Unchanged. §4.5.
4. **New to the vault: CardX "ผูกบัตรจ่ายสะดวก ทุกบิลไม่มีพลาด!"** for existing CardX holders: a new AIS / AIS Fiber auto-debit on a CardX card → **Starbucks or Central e-Voucher ฿200** after 3 consecutive debits; SMS `ESB` (Starbucks) or `ECT` (Central) + last 12 digits → **4545777**; apply by **31 Dec**. Takumi's CardX UP2ME qualifies if it has never had a CardX auto-debit. §4.6.
5. **Standing deals that continue into 2027**: KTC `BIL` (399 KTC points → ฿50 per AIS bill ≥ ฿399, to 31 Mar 2027), CardX `OEC` (wallet-routed online ladder, to 31 Jan 2027), KBank LINE Points' LINE Pay rate (card benefit), AEON Next Gen 5% online (card benefit), BBL UnionPay 2% (to 30 Jun 2027, but whether myAIS takes UnionPay is unverified).
6. **Ends 31 Dec with no successor posted today**: Krungsri NOW 2026 benefit, Lotus's SMP1 and SMT4, First Choice NW4, UOB One's 2026 cashback terms, UOB SPW796, KBank Smart Bill Pay sign-ups, CardX first-card and recurring offers, Krungsri `EVD2`, the KBank LINE POINTS on-top campaign, the AIS partner-points transfer bonus (Krungsri, BBL, UOB `APW642`).

## 2. How the household paid AIS (ledger, read-only, 1 Dec)

Takumi's Transactions DB, `name_contains` `AIS` (`/fetch-transactions`; multipliers and Bureau links read from the rows):

| Date | Card | Descriptor | ฿ | Bureau rows · what came back |
|---|---|---|---:|---|
| 2026-11-13 | Lotus's Beyond | `AMP*AIS SERVICESPaymen BANGKOK TH` | 2,000 | `2026M11 — SMP1` + `2026M11 — SMT3 cb ฿200`; `×0`, Note "Phone / internet (MCC 4814) — no Lotus's coins" |
| 2026-11-08 | UOB World | `LINEPAY*LP_AIS SERVICE BANGKOK TH` | 50 | `×5`; linked to `2026M11 — UOB World ×5` **and `2026M11 — SPW796`** (see §4.10: SPW796's terms exclude bill payments) |
| 2026-11-01 | Lotus's Beyond | `AMP*AIS SERVICESPaymen BANGKOK TH` | 2,000 | `2026M11 — SMP1` only (before SMT3's 11 Nov start); `×0` |
| 2026-10-22 | UOB World | `AMP*AIS SERVICESPackag BANGKOK TH` | 80.25 | `×5` |
| 2026-10-19 | KTC Digital VISA | `AMP*AIS SERVICESTopup BANGKOK TH` | 20 | points only |
| 2026-10-08 | Krungsri NOW | `AMP*AIS SERVICESPaymen BANGKOK TH` | 500 | `CB AMP*AIS SERVICESPaymen BANGKOK` −25 |
| 2026-10-01 | Lotus's Beyond | `AMP*AIS SERVICESPaymen BANGKOK TH` | 2,000 | SMP1 + SMT2 (฿200) |
| 2026-09-08 | Krungsri NOW | `AMP*AIS SERVICESPaymen BANGKOK TH` | 2,000 | `CB …` −100 |
| 2026-09-08 · 08-08 | KBank LINE Points | `LP_AIS SERVICE BANGKOK` | 700 · 900 + 100 | LINE Pay |
| 2025-04 – 05 | AEON Rabbit · Krungsri NOW | `LINEPAY*LP_AIS SERVICE BANGKOK THA` | 20–500 | NOW `CB …` −25 on ฿500 (May 2025) |

- **Baiboon**'s only AIS rows are a cancelled ฿34,300 `AMP*AIS ONLINE STORE BANGKOK TH` on First Choice (Aug 2026, a device, not a bill). **Nuta** has none (the one `name_contains` hit is a McDonald's whose name contains "AIS").
- **November moved to Lotus's Beyond**: two ฿2,000 myAIS payments, on the 1st and the 13th, and no Krungsri NOW AIS row. Two ฿2,000 bills in one month suggests the 13 Nov one was paid early to reach SMT3 (AIS accepts advance payments, §3.2). The ledger doesn't say which bill it was.
- **Days of the month**: bills on the 1st, 8th or 13th; top-ups (฿20) and packages (฿80) on scattered days.
- Descriptors: `AMP*AIS SERVICESPaymen` (bill) / `…Packag` (package) / `…Topup` (top-up) = a card in **myAIS**; `LP_AIS SERVICE` / `LINEPAY*LP_AIS SERVICE` = **LINE Pay**. `AMP` is Advanced mPAY, AIS's payment company ([[../2026-11/ais-bill-payment]] §2). MCC 4814 is the vault's reading (Lotus's paid no coins, SMP1 counted it as a phone bill). **R**.

## 3. AIS's own channels, fees and points (re-read today)

### 3.1 Channels

Unchanged from November ([[../2026-11/ais-bill-payment]] §3.1): myAIS (card, LINE Pay, bank account, PromptPay QR; **no fee**, "ไม่มีค่าธรรมเนียม จ่ายปุ๊บตัดยอดปั๊บ"), LINE Pay, mPAY, ShopeePay / Airpay, bank apps and counters, auto-debit (bank account **KBank only** through myAIS, or a credit card), AIS Shop / Telewiz, Lotus's / Big C / Post Office counters, Cen Pay, Boonterm. 7-Eleven / Counter Service and TrueMoney aren't on AIS's list. **V** (`kmid=KM1022269`, `KM1020235`, `KM1020325`, `KM1040736`: "จ่ายบิล AIS ได้ง่ายๆ ฟรี ไม่มีค่าธรรมเนียม … ด้วยบัตรเครดิตหรือบัตรเดบิต ผ่าน myAIS").

- **myAIS auto-debit menu**: AIS's Fibre page still carries the 14 Jul 2026 notice ("ปิดปรับปรุง เมนู จ่ายบิลอัตโนมัติ ชั่วคราว … จะกลับมาใช้งานได้อีกครั้งภายในเดือนสิงหาคม 2569"); the how-to article `KM1082200` describes the menu (Profile → Manage Billing → Auto Payment; bank account "เฉพาะ ธ. กสิกรไทย") with no notice. Whether the menu is back is still **U**. Applying through the bank (KBank Smart Bill Pay, CardX app) works either way.
- **Card networks myAIS accepts** aren't listed on any AIS article read today ("บัตรเครดิต/เดบิต" only). The household has paid with Visa, Mastercard and JCB; **no UnionPay AIS payment** is in any ledger. Whether a UnionPay card (BBL UnionPay, KTC UnionPay) goes through in myAIS: **U**.

### 3.2 AIS Points for paying the bill

Unchanged, **V** (`kmid=KM1020325`): register with `*550#`; 1 AIS Point per ฿25 of service charges (not Goods & Service: donations, Google Pay charges, AIS Top Up, Netflix); the whole bill must be paid by the due date or within 7 days after; **"การชำระยอดบางส่วน หรือชำระค่าบริการล่วงหน้า ระบบจะคำนวณพอยท์ให้หลังจากที่ใบแจ้งออก"** (partial and advance payments are accepted; points come once the bill is issued); the billed number earns them; a combined mobile + Fibre bill earns automatically. Every channel earns them, so they don't favour one card.

### 3.3 AIS's own bill offers this month

- AIS's bank-promotion hub (https://www.ais.th/consumers/promotions/bank-financial) still lists **one** bill deal: **AIS Bill × KTC** ("AIS Bill x KTC จ่ายบิล AIS แลกคะแนนรับเครดิตเงินคืน 50 บาท … สมัครครั้งเดียว ใช้สิทธิ์ได้ตลอดรายการ"). Everything else there is device installments. **V**.
- **AIS partner-points transfer bonus** (+15 / +50 / +150 / +600 / +2,500 AIS Points at 300 / 500 / 1,000 / 3,000 / 5,000 transferred in a month) **ends 31 Dec** on every partner's page read today:
  - **UOB `APW642`** "UOB Rewards x AIS Point" 1 Jun – 31 Dec 2026, 1 right per cardholder a month, 20,000 rights for the campaign, bonus by the 10th of the next month, ref 26RA23 (https://www.uob.co.th/personal/credit-cards/promotions/rewards/uob-rewards-ais-point-apw642-1226.page, JSON twin). The UOB → AIS conversion rate isn't on the page. **V**.
  - **Bangkok Bank** "เติมความสุขให้สุดกว่าเดิม โอนคะแนนมาเป็น เอไอเอส พอยท์" 1 Jun – 31 Dec 2026, same bonus table (bangkokbank.com promotions JSON, fuel researcher's dump today). **V**.
  - **Krungsri** "โอนกรุงศรี พอยต์ เป็น AIS Points" 1 Jan – 31 Dec 69 (https://www.krungsricard.com/th/promotion/ais-points, listing JSON today). **V** (dates).
  - AIS Points have no published baht value and no way to pay the bill with them was found, so none of this lowers the bill. **U** (absence).
- **No CLICX, no AIS × CardX POINTX round, no serenade bill offer** found for December (AIS hub; web search "โปรจ่ายบิล AIS บัตรเครดิต ธันวาคม 2569" returned only the KTC pages).

## 4. Card campaigns that pay on an AIS bill in December

### 4.1 Lotus's `SMT4` (new, 12–31 Dec) and SMP1 (last month)

- **SMT4** "พิเศษ! รูดก่อน ได้ก่อน รับเครดิตเงินคืน คุ้มแบบ Double (SMT4)", posted today on SMP1's page (sitemap `lastmod` 2026-12-01).
  - **฿200** once ("จำกัดเครดิตเงินคืนสูงสุด 200 บาท/สิทธิ์/บัญชีบัตรหลัก/ตลอดรายการ") when the month's spend in SMP1's categories reaches **฿2,000** ("เมื่อใช้จ่ายครบ 2,000 บาทขึ้นไป/เดือน": **banner only**, `…Smallshopping-Detailpro-12-12.webp`, viewed).
  - Period: spend **12 – 31 Dec 2026** after registering ("ลงทะเบียน … ก่อนทำรายการ ระหว่างวันที่ 12 ธ.ค. 2569 – 31 ธ.ค. 2569").
  - **First 500 accounts** that register *and* reach the threshold ("รูดก่อน ได้ก่อน"); check the rights left in UCHOOSE before paying.
  - **Register in UCHOOSE only** (search `SMT4`); no SMS route is printed for SMT4.
  - Supplements of every type count with the primary.
  - Same categories and exclusions as SMP1: **"จ่ายบิลค่าโทร ค่าเน็ต เมื่อชำระผ่านเคาน์เตอร์ เว็บไซต์ และ/หรือแอปพลิเคชั่น ของผู้ให้บริการเครือข่าย … โดยตรง อาทิ AIS Shop, My AIS, TRUE & dtac Shop, True iservice, True Money Wallet (เฉพาะการชำระค่าบริการโทรศัพท์มือถือ/อินเทอร์เน็ตรายเดือน)"**; out: "รายการหักค่าสาธารณูปโภคผ่านบัญชีอัตโนมัติรายเดือนรายปี" (pay by hand, not auto-debit), installments, spend abroad.
  - Credit within 30 days after the month ends, on the primary account's statement.
  - **Value**: a ฿2,000 myAIS bill on the Lotus's Beyond = ฿200 (**10%**). No Lotus's coins on phone bills ([[../../cards/lotuss-beyond]]).
  - https://www.lotussmoney.com/promotion/credit-card/shopping/cashback-nationwide · **V** (text + banner).
- **SMP1** (registered): ฿70 per whole ฿3,500 (≤ ฿350) · or ฿450 per whole ฿25,000 (≤ ฿1,800) · or ฿2,600 from ฿150,000; highest tier only; ≤ ฿2,600 a month; the page header now says "สูงสุด 14,000 บาท/ บัญชีบัตรหลัก/ ตลอดรายการ" while the conditions still say ฿10,400. Registration UCHOOSE `SMP1` or SMS `SMP1 <16 digits>` → **081-250-7777**. **Ends 31 Dec**; no successor posted. **V**.
- **Stacking**: the joint terms bar spend counted in "another promotion of the company", but the app showed the October and November AIS bills in both SMP1 and SMT2 / SMT3 ([[../../promotions/lotuss-smp1]]). **R** for SMT4.
- Lotus's other December pages (ช้อปฮีลใจ `SHJB49`–`SHJB52` on Sundays 6–27 Dec at Watsons / UNIQLO / MR.DIY / Grab / KFC / Sushiro; ดีต่อใจ Dec at department stores, restaurants, fuel; invited `small-ticket`, `matching-merchant`, `shopplearn` Q4 pages) **don't include phone bills** (krungsri-group researcher's dumps today). **V** (absence).

### 4.2 Krungsri NOW 5% online — last month of the 2026 benefit

- **฿25 per whole ฿500 on each online slip, ≤ ฿300 a calendar month** per account; "1 ม.ค. 69 – 31 ธ.ค. 69". Credit within 5 days of posting. No Krungsri points on any NOW spend ("สงวนสิทธิ์ยกเว้นการให้คะแนนสะสม กรุงศรี พอยต์ สำหรับทุกรายการใช้จ่าย"). "Not combinable with other promotions".
- Excluded (re-read today): insurance, funds, travel; online ads; **QR Code payments**; utilities = "ค่าไฟฟ้า ค่าประปา และค่าบริการใดๆ ขององค์การโทรศัพท์แห่งประเทศไทยทุกช่องทาง" (TOT/NT only), public transport, petrol, government; charities; fees; easyBills; Smart Plan online installments; **MCC 5199**; and now **"ทุกการใช้จ่าย รวมถึงการผูกบัตรกับบัญชี และเติมเงินผ่านทรูมันนี่ วอลเล็ท (TrueMoney Wallet)"** — the TrueMoney exclusion the user reported on 6 Nov is now printed. **V**.
- **An AIS bill in myAIS counts** (Sep ฿100, Oct ฿25 credits); LINE Pay counted in 2025 (**R** for now). The ฿300 is shared with Baiboon's online spend (Shopee) first come, first served.
- **No 2027 terms** on the page or in Krungsri's listing JSON today. Whether NOW keeps 5% online from 1 Jan is **U**.
- https://www.krungsricard.com/th/product/creditcard/now (`?a=1` past the WAF) · **V**.

### 4.3 KBank LINE Points through LINE Pay (card benefit)

- Card page today: "รับ LINE POINTS คืนสูงสุด 5%* ที่ LINE MAN และ LINE Pay · รับ LINE POINTS 1%* ที่ร้านค้าออฟไลน์และออนไลน์อื่น ๆ · 1 LINE POINTS = 1 บาท". LINE Pay spend is **summed per calendar month by posting date**, credited by the 3rd of the next month. **V**.
- The LINE Pay tiers (3% per whole ฿1,000 of the month's LINE Pay spend up to ฿10,000, then 5%, ≤ 400 LINE POINTS a month) are the card page's table as read on 2 Oct (`kbank-line-points.yaml`); the table isn't in today's page text (image or collapsed). **R**.
- The 1% base excludes "รายการชำระค่าสาธารณูปโภค (MCC 4900, 4814)" and "MCC 7399 … mPay Shopping, PAYSBUY…" (**V** today), so a **direct card payment in myAIS earns nothing**; the AIS bill **through LINE Pay earns the LINE Pay rate** (user, 2026-11-01). ฿2,000 → ฿60 at 3%.
- Cap: also ≤ 1% of the permanent credit line a cycle (page). **V**.
- **The on-top campaign doesn't help**: "รับเพิ่ม LINE POINTS สูงสุด 1,600 พอยท์" (1 Sep – 31 Dec, register in K PLUS; 50 / 200 points at ฿5,000 / ฿15,000 a month, +800 at ฿80,000) **excludes spend earning the 5% LINE MAN / LINE Pay rate** ("ไม่นับ ยอดใช้จ่ายที่ได้รับ LINE POINTS สูงสุด 5% (ชำระผ่านแอปพลิเคชั่น LINE MAN หรือชำระด้วย LINE Pay)"), and a direct AIS payment earns no 1%. https://www.kasikornbank.com/th/promotion/creditcard/pages/linepoints-promotion.aspx (KBank researcher's dump today) · **V**.
- https://www.kasikornbank.com/th/personal/creditcard/pages/kbank-linepoints.aspx (headless) · **V**.

### 4.4 KTC `BIL` — 399 KTC FOREVER points → ฿50 per AIS bill (to 31 Mar 2027)

Unchanged, re-read today; the page title is now "โปรโมชั่น AIS แค่มีพอยท์จ่ายบิลไหนก็คุ้ม กับบัตรเครดิต KTC".
- **1 Jul 2026 – 31 Mar 2027**. Pay an AIS **mobile or home-internet** bill in full ("ชำระเต็มจำนวน"), **≥ ฿399 a slip**, **at an AIS branch or in myAIS**; KTC deducts **399 KTC FOREVER points** and credits **฿50** (≈ ฿0.125 a point against the standard ฿0.10).
- **Register once**, before or on the day of the first payment: SMS **`BIL <16-digit card number>` → 0613845000**, or ktc.promo/ais-pointredemption; a confirmation SMS is required. Several registered cards are counted per card.
- Not enough points → no credit. No monthly cap written. Splitting one payment into several slips isn't allowed. Satang rounds up for the points calculation.
- Cards: every KTC credit card except ROYAL ORCHID PLUS, **KTC CASH BACK**, the Red Cross card, VISA CORPORATE / government cards and KTC PROUD.
- Credit within 60 days after the month-end.
- https://www.ktc.co.th/promotion/electronics-mobile/mobile-computer-tech-gadgets/ais-pointredemption · **V**. Predecessor `ais-pointredemption-1` (1 Jan – 30 Jun 2026).
- Value: on ฿2,000, ฿50 credit + 80 ordinary points, for 399 points that would cash out at ฿39.90 → ≈ ฿18 better than not using it; it's a good use of KTC points, not new money.
- KTC's other telco pages: `telco-operators` (AIS/True/dtac **goods**: 0% ≤ 10 months, points → 13 / 15%; 1 Jul 69 – 31 Jan 70, `lastmod` 28 Oct) and `truedtac-pointredemption` (True/dtac bills). KTC JCB × LINE Pay (1 Jul – 31 Dec) pays LINE POINTS only for **BTS** rides, not bills. **V**.

### 4.5 KBank Smart Bill Pay `ACCS260499` — apply by 31 Dec

Unchanged, re-read today (headless):
- Bind a KBank credit card as a monthly auto-debit through **KBank Smart Bill Pay** in **K PLUS** or at **02-888-8888**, **1 Oct – 31 Dec 2026**. Campaign code `ACCS260499`; no SMS code.
- **฿100 per provider** after **3 consecutive successful debits**, ≤ ฿100 per provider, **≤ ฿900 per cardholder**. Providers: MEA, PEA, MWA, **AIS** ("บริษัท แอดวานซ์ ไวร์เลส เน็ทเวอร์ค จำกัด"), **AIS Fibre**, NT, True Move H, True Internet, True Visions.
- ต่อ 2: one ฿200 LINE MAN e-voucher (orders ≥ ฿200) for a new MEA / PEA / MWA binding.
- New bindings only (never bound with that provider, or cancelled ≥ 6 months ago).
- Cards: every KBank credit card **except KBank JCB, KBank UnionPay**, corporate, Fleet, ThaiBev, K SME and business cards → **KBank PLUSTINUM, LINE Points and Shopee qualify; KBank JCB doesn't**.
- Credit within 60 days after the month-end of the 3rd debit (page example: bound Jan, debits Feb–Apr, credit in June). A December binding debits in Dec/Jan–Mar, credit by ≈ May 2027.
- "MEA, PEA, MWA and NT … ตามปกติจะไม่ได้รับคะแนน K Point": AIS isn't named, so an AIS debit should earn ordinary K Point on PLUSTINUM / Shopee. **R**.
- **Trade-off**: an auto-debit isn't a myAIS card payment, so it loses SMT4 / SMP1 (they exclude auto-debits) and NOW's 5%. Worth it for a bill no other card rewards (e.g. AIS Fibre), or from January when NOW, SMP1 and SMT4 may be gone.
- https://www.kasikornbank.com/th/personal/promotion/creditcard/pages/smartbillpay.aspx · **V**.

### 4.6 CardX — two auto-debit offers, both apply by 31 Dec

- **Existing CardX holders: "ผูกบัตรจ่ายสะดวก ทุกบิลไม่มีพลาด!"** (`cc-recurring-jul-2026`, 1 Jul – 31 Dec 2026; new to the vault).
  - Set up a monthly auto-debit, or bind the card, on any CardX card (not SCB WEALTH by CardX) through the CardX app, CardX call centre (1468) or the provider's own channel.
  - Providers: utilities **MEA, MWA, True Internet / True Online / True Move H, AIS, AIS Fiber, 3BB, dtac**; subscriptions (Disney+, YouTube, Netflix, Spotify, VIU, TrueID+ …); card-on-file at Lazada, LINE Pay, Shopee, TikTok, TrueMoney, Grab, LINE MAN, Robinhood.
  - First debit in the month of sign-up or the next; then **3 consecutive cycles**, with at least one successful debit in each calendar month.
  - Reward: **Starbucks or Central e-Voucher ฿200**, chosen at registration; ≤ ฿200 per person for the campaign (all cards in one name). Primary and supplement can each join if they are different people.
  - Not for anyone who already has a CardX auto-debit / card binding with a listed provider, or cancelled one on or after 1 Jan 2026.
  - Register on the sign-up day: SMS **`ESB <last 12 digits>`** (Starbucks) or **`ECT <last 12 digits>`** (Central) → **4545777**, or free in the CardX app / cardx.co.th.
  - Delivered in POINTX; a December sign-up (debits Dec–Feb or Jan–Mar) gets it **by June 2027** (table on the page).
  - https://www.cardx.co.th/th-TH/credit-card/promotion/cc-recurring-jul-2026 (KBank/CardX researcher's dump today) · **V**.
  - Household: Takumi's **CardX UP2ME** (first statement 5 Nov 2026) qualifies if it has no CardX auto-debit yet; Nuta's CardX JCB supplement could join in her own name. Value ฿200 in vouchers vs SMT4 / NOW lost on the debited months.
- **New customers: first CardX principal card** (`dacq-q42026-1stcard1500stb`, 1 Oct – 31 Dec): Starbucks ฿500 at ≥ ฿5,000 in 30 days + **Starbucks ฿1,000 for an AIS / AIS Fibre (or other listed) auto-debit** set up within 30 days of approval and kept 3 cycles; ≤ ฿1,500 per person. Only for someone who never held a CardX card (or cancelled ≥ 180 days ago), so **not Takumi** (UP2ME, Oct 2026) and probably not Nuta. Still in CardX's catalogue today with the same dates; terms as read in November. **V** (listing) / **R** (terms).

### 4.7 AEON

- **AEON Next Gen 5% online**: 5% on online slips **≥ ฿500**, **≤ ฿50 a transaction**, ≤ ฿1,000 per primary account a cycle; **only in a cycle with ≥ ฿500 of Scan To Pay**. Excluded: Scan To Pay, QR, **e-wallets**, P2P, airline tickets, funds, insurance, utilities = electricity, water, any TOT service "และค่าโทรศัพท์พื้นฐานทุกช่องทาง (… TOT/True/TT&T/CAT)" (landlines), **"การตัดชำระรายเดือนรายปี"**, easyBills, installments, FX, cash, fees. A one-off myAIS card payment of a **mobile** bill isn't in the list (**R**); LINE Pay is (e-wallet). No points on these. Credit within 2 cycles. ฿2,000 → ฿50 (or ฿100 as two ฿1,000 myAIS payments, which AIS accepts, §3.2). Takumi's card is unused since Nov 2025. https://www.aeon.co.th/aeon/cards/aeon-nextgen-digital-card/ · **V** (terms).
- **AEON Rabbit 5% on LINE Pay**: ≤ ฿50 a transaction, ≤ ฿1,000 per primary card a cycle (11th–10th). The household treats AIS bills through LINE Pay as **excluded** (user, 2026-11-01: "its conditions leave out LINE Pay payments to mobile operators"; `aeon-rabbit-cashback.yaml` excludes `LP_AIS`). **The card page read today lists no such clause**: its exclusions are funds (6211), insurance, "การตัดชำระค่าสาธารณูปโภคและ/หรือการตัดชำระรายเดือนรายปี (MCC Code 4900)", installments, FX, cash, fees, wallet top-ups (easyBills, TrueMoney, ShopeePay), gift cards, digital assets. The clause may sit in an image, the app or a separate LINE Pay page. The household rule stands; the page is flagged. https://www.aeon.co.th/aeon/cards/aeon-rabbit-platinum-card · **V** (page text) / user (exclusion).
- **AEON points**: no points on MCC 4814 on every AEON card except Big C (from 11 Nov 2025, [[../2026-11/ais-bill-payment]] §5). Not re-read.

### 4.8 First Choice NW4 — last month

- **฿50 at ฿5,000–9,999; ฿200 per whole ฿10,000** of pooled full-amount spend in the month, ≤ ฿2,000 a month, ≤ ฿6,000 for the campaign; 1 Oct – 31 Dec 69. Registered (UCHOOSE `NW4` or SMS `NW4 <16 digits>` → **081-256-3333**).
- Utilities excluded = "การชำระค่าไฟฟ้า การประปา และค่าโทรศัพท์พื้นฐาน (ทีโอที) หรือรายการที่เข้า MCC 4900 หรือ MCC Code 9402", plus "รายการหักบัญชีอัตโนมัติรายเดือนรายปี" and e-wallet top-ups. **A myAIS card payment counts** (**R**): ≈ 2% at the margin of the pooled month (+ 1 point per ฿25).
- Credit within 60 days after each month-end. **Ends 31 Dec**; no NW5 on First Choice's index today.
- https://www.firstchoice.co.th/promotion/firstchoice-cashback · **V**.

### 4.9 BBL UnionPay 2% (Takumi's new card, Nov 2026)

- Bangkok Bank UnionPay: **2% of the whole month's spend once it reaches ฿2,000** (principal + Baiboon's supplement), ≤ ฿1,000 a month; 1 Jul 2026 – 30 Jun 2027; no registration; credit within 60 days after the statement date; Thank You points (1 per ฿25) kept alongside ([[../../promotions/bbl-unionpay]]).
- Its exclusions (Alipay / WeChat, China, funds, insurance, cash, fees, tax, installments, FX) **don't name telecom or utilities**, so an AIS bill on it counts (**R**).
- **Blocking question: does myAIS (Advanced mPAY's gateway) take a UnionPay card?** No AIS page lists the networks and the household has never tried. **U**. If it does, ฿2,000 → ฿40 (2%) + 80 points.
- https://www.bangkokbank.com/th-TH/Personal/Cards/Credit-Cards/Bangkok-Bank-UnionPay-Credit-Card (vault, read 2026-11-27) · **R**.
- **UnionPay QR 6%** (KTC UnionPay through KTC Mobile; December offer `260723112622`, listed on UnionPay's Thai offer API today): 6% off, ≤ ฿60 a slip, ≤ ฿300 a card a month, register per card per month ([[../../promotions/unionpay-qr]]). It would reach the bill only if the myAIS / paper-bill QR accepts UnionPay QR; myAIS's QR option is PromptPay (`KM1020325`), and the household has never tried UnionPay QR on it. The pool ran out on 10 Oct and 9 Nov. **U**.

### 4.10 Central The 1, Krungsri, UOB, ttb: spend campaigns where an AIS bill may count

| Campaign | Issuer · cards | Does an AIS bill count? | Terms · label |
|---|---|---|---|
| **T1 Invite** (invitation-only, 16 Nov 2026 – 15 Jan 2027) | Central The 1 · Takumi's REDZ, registered | **Probably yes** (**R**): excludes only "utilities" (undefined; Krungsri-family pages mean electricity, water, TOT), funds, insurance, cash, fees | ฿200 per whole ฿10,000 over the campaign, ≤ ฿400; pooled ฿6,749 on 26 Nov ([[../../promotions/central-the1-invite]]) · user's copy |
| **`TYE` "ช้อปข้ามปีกับ T1"** (1 Nov 2026 – 28 Feb 2027) | Central The 1 (Red, Luxe, Black, The Black) | **Unclear**: it pays on "หมวดออนไลน์ที่ร่วมรายการ" and needs ≥ 5 online merchants a month; myAIS isn't named in or out (**U**) | ฿100 / 350 / 850 / 2,000 at ฿15,000 / 50,000 / 100,000 / 200,000 a month, ≤ ฿8,000; SMS `TYE <16 digits>` → **081-278-2222** or UCHOOSE; excludes installments, 7-11, TrueMoney Lotus's / Makro, e-wallet top-ups, MCC 6540, easyBills, Central Group, travel, beauty, fuel; credit within 90 days (poster + T&C, The 1 researcher's dump) · V terms |
| **`EVD2`** "รูด ช้อป รับคุ้ม Starbucks" (1 Sep – 31 Dec 69) | Krungsri Lady, AIA Visa, **NOW** · UCHOOSE `EVD2` | **Unclear**: "ยอดใช้จ่ายสำหรับหมวดสาธารณูปโภค" is out (undefined) and LINE Pay is out | ฿200 Starbucks per ฿8,000 a month, ≤ ฿600 a month, ≤ ฿2,400; e-coupons in UCHOOSE within 45 days. https://www.krungsricard.com/th/promotion/starbucks-e-coupon · V terms |
| **UOB One 1%** (2026 terms, to 31 Dec) | UOB One | **Yes**: only MCC 4900 and MEA / PEA / MWA bills are out; e-wallets earn 1% | ≤ ฿2,000 a cycle per account. "UOB Pay Bills" also earns 1%. https://www.uob.co.th/personal/credit-cards/cash-back/one-cash-back-credit-card.page (headless) · **V**. **No 2027 terms posted.** |
| **UOB World ×5** | UOB World | Yes when Mastercard flags the slip e-commerce; household AIS rows are ×5 (incl. the 8 Nov LINE Pay ฿50) | ×5 within ฿20,000 a cycle per account, ≈ 2.1% ([[../../promotions/uob-world-points]]) · R |
| **UOB `SPW796`** (to 31 Dec) | UOB | **No**: "การชำระบิล ค่าประกัน ค่าภาษี ค่าบริการสาธารณูปโภคทุกประเภท Easy Pass … ไม่ร่วมในรายการส่งเสริมการขายนี้" | The Bureau linked Takumi's 8 Nov `LINEPAY*LP_AIS SERVICE` ฿50 to `2026M11 — SPW796`; the terms say a bill payment shouldn't count. Flag for `/sync-promotion` (read-only here). JSON twin `…/shopping-online-spw796-1226.json` · **V** |
| **First Choice `RSF2`** "จ่ายได้ทุกที่ VISA ผ่านวงเงินสินเชื่อ" (1 Oct – 31 Dec 69) | First Choice cash card, Central The 1 First Choice, HomePro First Choice (**loan-line cards; not the household's First Choice credit card**) | **Yes** (**R**): utilities = electricity, water, TOT landline, MCC 4900 / 9402; auto-debits and e-wallet top-ups out | **3% once the month's loan-line Visa spend reaches ฿2,000**, ≤ ฿300 a month (≈ ฿10,000 of spend), ≤ ฿900 for the campaign; SMS `RSF2 <16 digits>` → **081-256-3333** or UCHOOSE; credit within 30 business days after each month-end. https://www.firstchoice.co.th/promotion/pay-with-visa-cashback (Krungsri researcher's dump today) · V terms |
| **ttb so smart 1%** | ttb | Yes (**R**): its exclusions name MCC 4900, TrueMoney, 7-Eleven, petrol, installments, Makro (from 3 Nov); telecom isn't named | ≤ ฿2,000 a cycle ([[../../cards/ttb-so-smart]]) · R (not re-read) |
| **CardX `OEC`** (1 Oct 2026 – 31 Jan 2027) | CardX (Nuta's JCB) | **Yes through LINE Pay / ShopeePay / TrueMoney** (**R**) | ฿70 / 300 / 1,000 / 1,800 at ฿5k / 20k / 60k / 100k a month; register monthly `OEC <last 12 digits>` → **4545777**; round 2 counts 1 Dec – 31 Jan. (KBank/CardX researcher's dump today) · V terms |

## 5. Base earning on an AIS bill (MCC 4814), card by card

Unchanged from [[../2026-11/ais-bill-payment]] §5 except where marked.

| Card | myAIS card payment | Through LINE Pay | Label |
|---|---|---|---|
| **Krungsri NOW** | **5%** in whole ฿500 blocks, ≤ ฿300 a month per account, no points (**to 31 Dec**) | 5% (2025 evidence) | V / R |
| Krungsri VISA / JCB / Lady | 1 กรุงศรี พอยต์ per ฿25 (≈ 0.32%) | same | V (Nov) |
| First Choice | 1 point per ฿25 + **NW4 2% at the margin** (to 31 Dec) | same | V |
| Central The 1 REDZ | 1 The 1 point per ฿25 (≈ 0.5%) + T1 Invite (household) | same | R |
| **Lotus's Beyond** | no coins; **SMT4 ฿200 at ฿2,000 (12–31 Dec)** + SMP1 | not in SMP1's channel list | **V** |
| UOB One | **1%**, ≤ ฿2,000 a cycle (2026 terms) | 1% | **V** |
| UOB World | ×5 if e-commerce ≈ 2.1% within ฿20,000 a cycle | ×5 | R |
| KTC Digital VISA / JCB / Mastercard | 1 point per ฿25 (≈ 0.4%) + **`BIL`** | same (BIL needs myAIS / branch) | V |
| KTC UnionPay | no points (MCC 4814); `BIL` still works; myAIS + UnionPay **U** | | V / U |
| KBank PLUSTINUM / Shopee | K Point 1 per ฿25 (≈ 0.4%); Smart Bill Pay if auto-debited | | R |
| **KBank LINE Points** | **none** (MCC 4814 / 7399) | **LINE Pay rate, 3% (5% past ฿10,000 a month)** | V / user |
| AEON World / Primo / UnionPay | no points on 4814 | no points | V (Nov) |
| AEON Rabbit | no points | 5% excluded for operators (user); clause not on today's page | user |
| AEON Next Gen | 5%, ≤ ฿50 a transaction, needs ฿500 Scan To Pay | ✗ (e-wallet) | V |
| ttb so smart | 1%, ≤ ฿2,000 a cycle | | R |
| **BBL UnionPay** (new) | 2% of the month once ≥ ฿2,000, ≤ ฿1,000 + 1 point per ฿25 — **if myAIS takes UnionPay** | | R / U |
| CardX UP2ME (Takumi) · CardX JCB (Nuta) | POINTX; no telecom exclusion known; `OEC` through wallets | `OEC` | U |
| UOB Cash Plus, SPayLater, Grab PayLater | no rewards; SPayLater can't pay the monthly bill | | V (Nov) |

## 6. Ranked answer

### 6.1 Takumi's ฿2,000 bill in December

| # | How | Back | % | Conditions · label |
|---|---|---:|---:|---|
| 1 | **Lotus's Beyond in myAIS, on or after 12 Dec, after registering `SMT4` in UCHOOSE** | **฿200** (+ SMP1 ฿70 if the month's category spend reaches ฿3,500) | **10%** | first 500 accounts; register before paying; not as an auto-debit · V |
| 2 | **Krungsri NOW in myAIS** | ฿100 | 5% | only while ≥ ฿100 of the account's ฿300 is left this month (Shopee competes); last month of the 2026 terms · V |
| 3 | KBank LINE Points through LINE Pay | ฿60 LINE POINTS | 3% | card linked in LINE Pay; 5% past ฿10,000 of the month's LINE Pay spend · R / user |
| 4 | AEON Next Gen in myAIS, 2 × ฿1,000 | ฿100 | 5% | ฿500 Scan To Pay in the cycle; one ฿2,000 payment = ฿50. Ranked below LINE Pay as in November: the card is unused and the Scan To Pay qualifier makes it hard to use (user, 2026-10-01) · R |
| 5 | First Choice in myAIS | ≈ ฿47 | ≈ 2.4% | NW4 2% at the margin of the pooled month + points; last month · R |
| 6 | UOB World in myAIS | ≈ ฿42 | ≈ 2.1% | ×5 inside the ฿20,000 cycle quota · R |
| 7 | BBL UnionPay in myAIS | ฿40 + 80 points | ≈ 2.3% | only if myAIS accepts UnionPay (U) and the month passes ฿2,000 · R |
| 8 | KTC (Visa / MC / JCB) + `BIL` | ฿50 credit + ฿8 points, for 399 points | net ≈ 0.9% | registered once; good use of KTC points · V |
| 9 | UOB One · ttb so smart | ฿20 | 1% | within each card's ฿2,000 a cycle · V / R |
| 10 | REDZ · KBank PLUSTINUM · Krungsri VISA / JCB / Lady | ฿10 · ฿8 · ฿6 | 0.3–0.5% | points; REDZ also feeds T1 Invite · R / V |
| — | KBank LINE Points direct, KTC UnionPay without BIL, AEON World / Primo / UnionPay, AEON Rabbit via LINE Pay | ฿0 | 0% | §5 |

- **SMT4 and NOW don't compete**: SMT4 needs the payment on the Lotus's card between 12 and 31 Dec. If December's bill is paid before the 12th (on NOW, ฿100), SMT4 then needs another ฿2,000 of category spend or an advance AIS payment (AIS accepts advance payments; November's 13th payment looks like one).
- **One-offs**: KBank Smart Bill Pay ฿100 (AIS) + ฿100 (AIS Fibre), CardX recurring ฿200 e-voucher, both applied for by 31 Dec and both costing SMT4 / NOW on the debited months.

### 6.2 A ฿500 bill, top-up or package

| # | How | Back | % |
|---|---|---:|---:|
| 1= | Krungsri NOW in myAIS (฿500 slip) | ฿25 | 5% |
| 1= | AEON Next Gen in myAIS (฿500 slip, with ฿500 Scan To Pay that cycle) | ฿25 | 5% |
| 3 | KBank LINE Points through LINE Pay (counts toward the month's LINE Pay total) | 3% of each whole ฿1,000 of the month | ≈ 3% |
| 4 | KTC + `BIL` (bill ≥ ฿399 only) | ฿50 for 399 points (+ 20 points) | net ≈ 2.4% |
| 5 | UOB World ×5 | ≈ ฿10 | ≈ 2.1% |
| 6 | UOB One · ttb so smart | ฿5 | 1% |

Prepaid top-ups of ฿20 and ฿80 packages: NOW pays nothing below ฿500 and AIS Points exclude top-ups; UOB World ×5 (≈ 2.1%, the household's habit) or LINE Pay on KBank LINE Points are the returns worth naming.

### 6.3 Best in the market (any card)

For a monthly bill paid by hand in December: **Lotus's `SMT4` (10% on ฿2,000)**, then **5%** from Krungsri NOW and AEON Next Gen (≤ ฿50 a payment). One-offs: **KBank Smart Bill Pay** (฿100 per provider, ≤ ฿900), **CardX recurring** (฿200 e-voucher), **CardX first card** (Starbucks ฿1,000, new customers). **KTC `BIL`** is the only standing AIS-bill points offer and AIS's only bank deal. Searched for December AIS-bill campaigns: Krungsri (listing JSON, 595 items), First Choice, Lotus's (sitemap `lastmod` 1 Dec), KBank (campaign list, 242), CardX (catalogue, 408), UOB (`data-promotion.json`, 714), KTC (promotion sitemaps, 11,622 URLs), Bangkok Bank (promotions JSON, 261), Central The 1 (list, 191), AIS's bank hub.

## 7. Ends in December / coming in January

- **Ends 31 Dec 2026**: Krungsri NOW 5% (2026 benefit) · Lotus's SMP1 and SMT4 · First Choice NW4 · UOB One 2026 cashback terms (10% / 5% / 1%) · UOB SPW796 · Krungsri `EVD2` · KBank Smart Bill Pay sign-ups · KBank LINE POINTS on-top campaign · CardX recurring and first-card offers (sign-up / approval by 31 Dec) · AIS partner-points transfer bonuses (Krungsri, BBL, UOB `APW642`) · KTC JCB × LINE Pay (BTS).
- **Runs into 2027**: KTC `BIL` to 31 Mar 2027 · CardX `OEC` to 31 Jan 2027 · KTC `telco-operators` (goods) to 31 Jan 2027 · Central The 1 `TYE` to 28 Feb 2027 and T1 Invite to 15 Jan 2027 · BBL UnionPay 2% to 30 Jun 2027 · card benefits (KBank LINE Points LINE Pay rate, AEON Next Gen 5%, UOB World ×5).
- **Announced for January**: nothing AIS-specific on 1 Dec. No 2027 terms yet for Krungsri NOW, UOB One, NW4 or SMP1 — check each on 1 Jan; the January page may have to rank KTC `BIL`, LINE Pay on KBank LINE Points and an auto-debit offer (if a new round appears) instead.

## 8. Not found / couldn't read

- **Whether myAIS accepts UnionPay** (decides BBL UnionPay 2% and KTC UnionPay + BIL). **U**.
- **AEON Rabbit's mobile-operator clause**: not in the card page's text today (§4.7).
- **KBank LINE Points' LINE Pay tier table** (3% / 5% / 400): not in today's page text; from the 2 Oct reading.
- **Whether the myAIS auto-debit menu is back**, AIS's fees on channels other than myAIS, and whether LINE Pay takes a part payment. **U** (as in November).
- **`TYE` and `EVD2`**: whether a myAIS bill counts as "online" / isn't "utilities". **U**.
- **2027 terms** for NOW, UOB One, NW4, SMP1: not posted.
- **ttb so smart** page not re-read (ttbbank.com needs headless with warm-up); the vault's November reading is used.
- **CardX first-card offer** terms not re-read (listing only).
- LINE Pay / ShopeePay / TrueMoney app-only bill offers can't be read without the apps; none found on the web (searches "LINE Pay จ่ายบิล AIS โปรโมชั่น 2569", "ShopeePay จ่ายบิล AIS รายเดือน โค้ดส่วนลด ธันวาคม"). KTC's `shopeepay-x-mastercard` (฿10 off a bill ≥ ฿100 through ShopeePay, phone bills included) ran 1 Aug – 31 Dec **2025**; its page was last modified 6 Jan 2026 and has no 2026 round. **T** / V (sitemap).
- **AIS Points can't pay the bill**: AIS Points buy packages, movie tickets and Serenade fuel discounts (Bangchak / PTT / PT, 11 Mar – 31 Dec 2026); no bill-discount redemption found. **U** (absence).
- **UnionPay QR on the AIS bill** (§4.9). **U**.

## 9. Logo

Unchanged: Wikimedia Commons `File:Advanced Info Service logo.svg`, 960 px PNG render https://upload.wikimedia.org/wikipedia/commons/thumb/3/3b/Advanced_Info_Service_logo.svg/960px-Advanced_Info_Service_logo.svg.png ([[../2026-11/ais-bill-payment]] §9). Icon 📱.

## Lineage for campaigns.md

| Campaign | Issuer | Pays | Dec 2026 | Pages | Chain |
|---|---|---|---|---|---|
| **SMT4** (12.12) | Lotus's | ฿200 once at ≥ ฿2,000 in SMP1's categories (phone bills included); first 500; UCHOOSE only, before spending | **new**, 12–31 Dec | B T U | SMT2 (Oct) → SMT3 (11–30 Nov) → SMT4 |
| SMP1 | Lotus's | ฿70 / ฿3,500 · ฿450 / ฿25,000 · ฿2,600 at ฿150,000; phone bills a named category | last month (to 31 Dec); header now says ฿14,000 campaign cap | B T U | → none posted |
| Krungsri NOW 5% online | Krungsri Card | ฿25 per whole ฿500 online slip, ≤ ฿300 a month; myAIS bills count; TrueMoney exclusion now printed | last month of the 2026 terms | B M S | card benefit → 2027 terms not posted |
| KTC `BIL` (`ais-pointredemption`) | KTC | 399 points → ฿50 per AIS bill ≥ ฿399 | continues to 31 Mar 2027 | B | `ais-pointredemption-1` → this |
| KBank Smart Bill Pay `ACCS260499` | KBank | ฿100 per new auto-debit provider (AIS, AIS Fibre …), ≤ ฿900 | apply by 31 Dec | B | → none posted |
| **CardX recurring** (`cc-recurring-jul-2026`; `ESB` / `ECT` → 4545777) | CardX | Starbucks / Central e-Voucher ฿200 for a new auto-debit (AIS, AIS Fiber, MEA, MWA, True, 3BB, dtac, subscriptions, wallets) kept 3 cycles | sign up by 31 Dec (missed in Nov) | B | — |
| CardX first card `dacq-q42026-1stcard1500stb` | CardX | Starbucks ฿500 + ฿1,000 for an AIS auto-debit (new customers) | approval by 31 Dec | B | — |
| KBank LINE Points (LINE Pay rate) | KBank | 3% / 5% LINE POINTS on the month's LINE Pay spend; AIS via LINE Pay earns it | standing | B | card benefit |
| KBank LINE POINTS on-top (`linepoints-promotion`) | KBank | 50 / 200 LINE POINTS at ฿5,000 / ฿15,000 a month, +800 at ฿80,000; LINE Pay 5% spend excluded | to 31 Dec | (B: doesn't count) | — |
| AEON Next Gen 5% online | AEON | ≤ ฿50 a transaction; needs ฿500 Scan To Pay | standing | B M S | card benefit |
| First Choice NW4 | First Choice | ฿200 per ฿10,000 pooled; myAIS bills count | last month | B M G S | NW3 → NW4 → none posted |
| BBL UnionPay 2% | Bangkok Bank | 2% of the month at ≥ ฿2,000, ≤ ฿1,000 | to 30 Jun 2027 | B (if myAIS takes UnionPay) | — |
| Central The 1 `TYE` | Central The 1 | online ladder ฿100–2,000 a month, ≥ 5 merchants | to 28 Feb 2027 | S T (B unclear) | TNL → TYE |
| Krungsri `EVD2` | Krungsri Card (Lady, AIA Visa, NOW) | Starbucks ฿200 per ฿8,000 a month; utilities out | ends 31 Dec | (B unclear) | — |
| UOB One 1% (2026) | UOB | 1% incl. AIS bills, ≤ ฿2,000 a cycle | 2026 terms end 31 Dec | B | → 2027 not posted |
| UOB `APW642` · BBL AIS Points · Krungsri `ais-points` | UOB · Bangkok Bank · Krungsri | transfer bonus +15 … +2,500 AIS Points | end 31 Dec | B | — |
| CardX `OEC` | CardX | online + wallet ladder | to 31 Jan 2027 | B S | — |
| UOB `SPW796` | UOB | — (bills excluded) | ends 31 Dec | (B: doesn't count) | EPW538 → SPW796 |
| KTC JCB × LINE Pay | KTC | LINE POINTS for BTS rides only | to 31 Dec | (B: doesn't count) | — |

## New site tricks for research-methods.md

- **lotussmoney.com**: sort `sitemap.xml` by `lastmod` to see what changed overnight; on 1 Dec SMP1's page (`/promotion/credit-card/shopping/cashback-nationwide`) carried a new add-on (SMT4) whose threshold is only in the banner `…Detailpro-12-12.webp` (curl, then `sips -s format png`).
- **krungsricard.com**: the NOW page answered plain curl with `?a=1`. The listing JSON (`/th/promotion`, 595 items) carries each item's `Text_datetime`; filter on "ธ.ค. 69" starts to find December's new pages.
- **kasikornbank.com card pages**: `--virtual-time-budget` timed out twice on `kbank-linepoints.aspx`; `--timeout=25000` with the user-data-dir of a profile that had already loaded a KBank page returned the full DOM (2.7 MB).
- **uob.co.th**: `one-cash-back-credit-card.page` renders headless with `--timeout=20000`; `/personal/credit-cards/uob-one.page` is a 404.
- **AIS Knowledge Center**: the auto-debit how-to (`KM1082200`) and the Fibre channel table (`KM1020235`, which still carries the July closure notice) disagree; read both.
- **KBank card-page images** (`/SiteCollectionDocuments/kcc/linepoints/img/…`) return 403 to curl with a KBank referer and to an in-page `fetch()` over CDP from a fresh headless profile; the LINE Points card's LINE Pay tier table is only in those images, so it stayed unread.
- **Reuse other researchers' dumps**: CardX's full catalogue (`cx_all.json`, 408 tiles) and KBank's campaign list (`kb_all.json`) were in the KBank/CardX folder; Central The 1's list and posters in the The 1 folder; Bangkok Bank's promotions JSON in the fuel-banks folder.
