---
tags: [catalogue-research, 2026-12]
researched: 2026-12-01
---

> **Research snapshot**: The merchants' own deals and wallets — Makro / Makro PRO, Shopee, UNIQLO Thailand, TrueMoney / ShopeePay / SPayLater / LINE Pay / Pao Tang / Grab PayLater, and the government schemes — December 2026 research. Read on **2026-12-01** from the official pages, for the December 2026 [[../../databases/promotion-catalogues|Promotion Catalogues]] pages (Makro, Shopee, UNIQLO; wallet notes for GO Wholesale, The 1, AIS Bill Payment and the fuel pages). Hub: [[../index|catalogue research]] · lineage: [[../campaigns|campaigns]] · methods: [[../research-methods|research methods]].
> The raw dumps it mentions stayed in the session's scratchpad and weren't kept; every figure keeps its source URL. Nobody's points balance is recorded here (private).

# Merchants & wallets — December 2026 (Makro · Shopee · UNIQLO · wallets · government)

Researcher: `merchants-wallets`. Read Tue 1 Dec 2026 (1 ธ.ค. 69) from about 00:05 local time. Makro's CDN dated its replies Mon 30 Nov 17:11 GMT, just after midnight in Bangkok, so **some December pages weren't up yet** (Makro PRO's 12.12, UNIQLO's 12.12). Egress Hong Kong. Read-only; no Notion writes.
Confidence labels: **V** verified on the official page today · **R** my reading of official terms · **T** third-party only · **U** unverified.
Last month's report: [[../2026-11/merchants-wallets]]. UNIQLO was last researched in October: [[../2026-10/uniqlo]], with the bank terms in [[../../promotions/uniqlo-2026]].

## Headline changes vs November

1. **Makro PRO's partnership hub hasn't changed since 1 Nov.** It's still "All Partnership 2026 - Q4" with the same 12 tiles. **Seven of them end on 31 Dec 69**: UOB Makro `UMK26`, CardX `HY1`/`HYP`/`HY2`, KTC 13%, First Choice NW4, GSB, ShopeePay and both TrueMoney tiles. Only Bangkok Bank `BNYB` (to 28 Feb 70) and the three 0% plans (to 31 Jan 70) run into 2027 (§1.1).
2. **Makro has no December payment campaign of its own yet.** It has no 12.12 page (`fp/12-12`, `fp/1212-2026` etc. → 404) and no member Instant Discount. December's only "ลดทันที" (instant discount) is the **new-customer ฿100 off a first Makro PRO app order of ฿1,000+, 1–31 Dec**. The price events are Red Day (to 1 Dec), Pro Brand Boost (1–6 Dec), Makro Mail 25 (25 Nov – 8 Dec), Father's Day hampers (1–6 Dec) and **TVs → 2,000 PRO Points (26 Nov – 13 Dec, Makro PRO only)**. **PRO Points due to expire must be used by 31 Dec** (§1.2).
3. **TrueMoney at Makro** is unchanged, and every offer ends 31 Dec: Pay Next 3% round 4 (header still "full"), whole-basket 48 months, Pay Next Extra 0% + cashback, and first payment → 50 PRO Points. TrueMoney's Makro page adds two details. **1 TrueMoney Coin per ฿20**. **Paying Makro's PromptPay QR with TrueMoney joins no promotion; you must scan TrueMoney's own QR** (§1.3).
4. **Shopee 12.12 "ลดใหญ่วันเกิด"** (12.12 birthday sale). **Collect codes from Wed 9 Dec; use them Fri 11 – Sat 12 Dec.** Headline offers: buy 3 items → 33% off at ร้านโค้ดคุ้ม Xtra (Shopee's "worth-it code" shops), **gold for ฿12 every 2 hours**, free shipping from ฿0, a "shop together at midnight" opening, and new-customer ฿1 deals with codes up to ฿300. Source: Shopee's Google Play text, **V** (§2.1).
5. **Shopee Coins now have a published expiry rule**: they expire at the end of the third month counting the month you got them (June coins → 30 Sep). Spending uses the oldest first (§2.3).
6. **UNIQLO**:
   - **The Thank You Festival runs 27 Nov – 3 Dec 69.** You get a free fleece blanket-pillow (worth ฿1,490) for every ฿3,500 on one receipt, up to 4 a receipt, while 92,161 last. There's an ANA Bangkok–Tokyo ticket draw at ≥ ฿3,500, and Thank You prices.
   - **12.12 isn't published yet.** Last year's ran 12–18 Dec 2025 (a Click & Collect gift at ≥ ฿3,000).
   - **The bank hub still names six issuers, all to 28 Feb 70.** UNIQLO's CardX page now carries the current Oct–Feb round (`UQC` / `UQB`) instead of the expired Q3 text.
   - **KTC JCB ×2 / ×3 / ×5 ends 31 Dec 69.**
   - UNIQLO's Krungsri page no longer mentions the **JCB Ultimate 5×** line.
   - (§3)
7. **Wallets**:
   - **LINE Pay Wallet caps from 30 Nov 69** (Thai users): ฿30,000 a day, ฿50,000 a month for payments and another ฿50,000 a month for top-up, transfer and withdrawal, and a ฿50,000 balance cap. Card-funded LINE Pay payments don't count toward them.
   - LINE Pay's promotion list is still empty.
   - Grab has no Thai PayLater page (404). GrabPay pays only for Grab services.
   - (§4)
8. **Government**:
   - **ไทยช่วยไทย พลัส 60/40 (เพิ่มเติม) ended 30 Nov 69.** No December phase is on the official site, and no cabinet decision was found (**T**).
   - **No Easy E-Receipt for 2027 has been announced** (**T**).
   - Makro, UNIQLO and Shopee weren't eligible for 60/40 anyway (§5).

---

# 1. Makro / Makro PRO (the merchant's own)

How read: `curl` of `https://www.makro.pro/th`. The homepage keeps its components in `__NEXT_DATA__` → `props.pageProps.dehydratedState.queries[0].state.data.flexiPage.components`. Flexi pages (`https://www.makro.pro/th/fp/<handle>`) keep theirs in `props.pageProps._flexiPage.components`. Static T&C pages (`https://www.makro.pro/th/static/<handle>`) carry their HTML in `props.pageProps.cmsData.attributes.description`. All as in November.

## 1.1 Makro PRO's partnership hub (`/th/fp/partnership`): unchanged since November

The hub is still headed **"All Partnership 2026 - Q4"**, on the homepage banner and on the hub itself. Every tile, its label dates and its static page are **the same as on 1 Nov**. No December tile was added and none was removed. I re-read every static T&C page today; none had changed. **V** (hub JSON and static pages, 1 Dec).

| Tile (label as printed) | Static page (`/th/static/…`) | Terms on Makro PRO's page (re-read 1 Dec) | Ends |
|---|---|---|---|
| UOB header + "UOB Grid (1 Oct – 31 Dec 26)" | `uob-makro-credit-card`, `uob-makro-26th-anniversary` | UOB Makro 26th anniversary Gold Mission `UMK26` (§1.5) | 31 Dec 69 |
| SCB CardX (1 Oct – 31 Dec 26) | `cardx-scb-wealth-cashback-14-percent-makropro` | `HY1` / `HYP` / `HY2` / `FHY` (§1.5) | 31 Dec 69 |
| KTC Cashback 13% (1 Aug – 31 Dec 26) | `ktc-credit-card-cashback` | points → 13% (§1.5) | 31 Dec 69 |
| First Choice (1 Oct – 31 Dec 26) | `first-choice-credit-card` | NW4, including the TrueMoney-only line for Makro (§1.5) | 31 Dec 69 |
| GSB (Jan – 31 Dec 26) | `gsb-cashback-5400thb` | ช้อปซูเปอร์คุ้ม (§1.5) | 31 Dec 69 |
| BBL (1 Nov 26 – 28 Feb 27) | `bangkok-bank-credit-card` | `BNYB` (§1.5) | 28 Feb 70 |
| ShopeePay (1 Oct – 31 Dec 26) | `get-thb-200-off-with-shopeepay-on-a-minimum-spend-of-thb-3000` | T&C **still** says 1–31 Oct 69 (§1.4) | tile 31 Dec / T&C 31 Oct |
| First Choice 0% (1 Oct 26 – 31 Jan 27) | `first-choice-credit-card-installment` | 0% up to 24 months | 31 Jan 70 |
| Card X 0% (1 Oct 26 – 31 Jan 27) | `scb-cardx-electronics-installment` | 0% up to 10 months + points → up to ฿42,000 | 31 Jan 70 |
| KTC 0% (1 Feb 26 – 31 Jan 27) | `ktc-credit-card-redeem-point` | points → 0% for 3 months | 31 Jan 70 |
| TrueMoney: first payment (7 Sep – 31 Dec 26) | `1st-time-pay-at-makropro-get-50-points` | §1.3 | 31 Dec 69 |
| TrueMoney: whole basket up to 48 months (16 Oct – 31 Dec 26) | flexi `pay-next-extra` | §1.3 | 31 Dec 69 |

**Seven of the twelve tiles end on 31 Dec 69.** Watch for a "2027 - Q1" hub in January.

## 1.2 Makro's own (points, Club, December events)

### PRO Points: standing rate, and the 31 Dec expiry
- **Earn rate**: 1 PRO Point per ฿1,000 (0.1%); 1 point = ฿1 off. **V** (unchanged; Makro Club T&C clause 2.1.3).
- **Expiry**: the homepage banner **"Point Expiry (16 Sep – 31 Dec 26)"** is still up. Points due to expire must be used **by 31 Dec 69**. This matters for the plan: use expiring points on a December slip. **V** (homepage JSON).

### Makro Club (paid, ฿1,299 a year): continuing, unchanged
- **Members' rate**: 1 PRO Point per ฿100 on participating items (1%), capped at 1,500 points a month and 10,000 a year; above the cap, back to 1 per ฿1,000.
- **Joining and birthday points**: 100 points on first sign-up (use within 30 days); 50 points in the birthday month.
- **Refund**: 7-day full refund.
- **Club × TrueMoney**: 1% in points, max 50 a month, when you spend ฿5,000+ a month through Pay Next / Pay Next Extra or TrueMoney.
- **Partner banners** on `fp/makro-club-join-now`: TrueMoney, SLC & S'RENE, Bangchak (Hi Premium fuel coupon), Better Vision, MorDee and Cockpit (tyres).
- Source: https://www.makro.pro/th/static/t-n-c-for-makro-club. **V** (T&C and banners unchanged); the perk values are **not printed**.

### December events on Makro PRO (price campaigns, not payment offers)
All **V** (homepage and flexi-page JSON, banners):

| Event | Dates | What | Where |
|---|---|---|---|
| **Makro Red Day** "No.1 เรื่องถูกสุด" ("No. 1 for lowest prices") | 25 Nov – **1 Dec 69** | up to 60% off; "100 เดย์ 100 ดีล" (100 days, 100 deals) | `fp/makro-red-day-25-nov-1-dec-26` |
| **Pro Brand Boost** | 1–6 Dec 69 | brand deals (LAY'S, Unilever, MAMA, Downy, Foremost, LG …) | `fp/pro-brand-boost-1-dec-6-dec-2026` |
| **Makro Mail 25** + brand "OI" banners | 25 Nov – 8 Dec 69 | weekly catalogue prices | `fp/makro-mail-25-2026` |
| **Hamper Gifting: Father's Day** (5 Dec) | 1–6 Dec 69 | "ของขวัญพิเศษเพื่อพ่อ" (special gifts for Dad) | `fp/seasonal-hamper` |
| **Seasonal Hamper** (year-end and New Year hampers) | **9 Oct 69 – 15 Jan 70** | hamper collections ("Find their happy mode") | `fp/seasonal-hamper` |
| **Black Friday TVs → 2,000 PRO Points** | 26 Nov – 13 Dec 69 | buy a participating TV (75-inch, e.g. Samsung Crystal UHD) → 2,000 PRO Points (= ฿2,000 off the next order); "เฉพาะการสั่งซื้อสินค้าที่แม็คโครโปรเท่านั้น" (Makro PRO orders only), limited quantity | `fp/shop-tvs-75inches-get-200-pro-points-26nov-13dec-2026` |
| Happy Mom Week · Home Cleaning Big Saving · Seasonal Fruit · Home Deals | 1–7 Dec · 1–7 Dec · 1–6 Dec · 1–4 Dec 69 | collections | homepage |
| Taste of Chile | 25 Nov – 15 Dec 69 | collection | `fp/taste-of-chile-2026` |
| CNY pre-order (`สั่งจองสินค้าตรุษจีน`) | category open | Chinese New Year pre-orders | homepage category |

- **No 12.12, year-end sale or payday page** on 1 Dec: `fp/12-12`, `fp/1212`, `fp/makro-12-12`, `fp/12-12-2026`, `fp/1212-2026`, `fp/year-end-sale`, `fp/payday`, `fp/instant-discount`, `fp/double-day`, `fp/black-friday` and `fp/black-month` all return 404. **V**.
- **No member "Instant Discount"** like November's ฿280 off ฿17,000 (1–4 Nov) is on the homepage today. **V** (absence on 1 Dec only; Makro ran that one with 3 days' notice, so check again around 10–12 Dec).

### New-customer pack "Live Like a PRO × LYKN" (December round)
- Page: https://www.makro.pro/th/fp/live-like-a-pro-makro.
- Stack "(Dec) Instant Discount": **"ช้อปแรก สุดปัง! ลดทันที 100.- (เมื่อช้อปครบ 1,000.-)", 1 ธ.ค. 69 – 31 ธ.ค. 69** (a first shop gets ฿100 off instantly when you spend ฿1,000). It's for "ลูกค้าใหม่ที่สั่งซื้อผ่านแอป Makro PRO เป็นครั้งแรก" (new customers ordering in the Makro PRO app for the first time), **1 right per member**. **V** (banner `NC_Benefit_Image_Stacker_TH_1_1ac99312a6.png`).
- Also: free shipping on a first order ("Stack (Dec) Free Shipping"), ฿1 items for 1 point, and "Prize 1 THB | Stack All items (25 Nov – 8 Dec 26)". **V** (names); details are in the images.
- Household angle: the household are existing members, so none of this applies to them.

### Referral
- No December referral banner. The October "ชวนปั๊บ รับพอยท์" ("refer and get points") isn't on the homepage. **U** whether it still pays (its T&C is behind a login).

## 1.3 TrueMoney at Makro (wallet / Pay Next)

| Offer | Period | Mechanic | Caps | Conf. |
|---|---|---|---|---|
| **Pay Next / Pay Next Extra, "ผ่อนได้ทั้งตะกร้า นานสูงสุด 48 เดือน"** (installments on the whole basket, up to 48 months) | 16 Oct – **31 Dec 69** | At Makro PRO checkout, pick TrueMoney → Pay Next (up to 5 months) or Pay Next Extra (up to 48 months). **Not 0%**: 18–25% a year on a reducing balance | — | **V** (hub tile, flexi `pay-next-extra`, unchanged) |
| Pay Next / Extra **3% cashback, round 4** | 1 Oct – **31 Dec 69** | 3% back on each Pay Next / Extra payment of ≥ ฿100 at participating shops (scan in the TrueMoney app) | ฿100 per registration round, shared across both services; 20,000 rights a round; 1 right per ID card; "ไม่สามารถใช้ร่วมกับรายการส่งเสริมการขายอื่นๆ" (can't be combined with other promotions) | **V** terms; the page header **still** reads "ขออภัยสิทธิ์เข้าร่วมแคมเปญเต็มแล้ว" ("sorry, the campaign is full"), and only round 3 is marked full in the body. So whether round 4 has rights left is **U**. **No round 5 / 2027 page yet.** https://www.truemoney.com/a/paynext-extra-promotion-02/ |
| Pay Next Extra 0% up to 48 months on appliances + cashback ฿100–2,000 a slip | 1 Mar – **31 Dec 69** | unchanged (tiers ฿3,000 – ฿80,001+) | ฿4,200 per ID a month; 2,750 rights in all | **V** (listing title) https://www.truemoney.com/a/promotion-makro-02/ |
| First TrueMoney payment → 50 PRO Points | Makro PRO's T&C: 7 Sep – **31 Dec 69**, app or web only (TrueMoney's tile: 15 Feb – 31 Dec 69) | ≥ ฿1,000 net per receipt; first-ever TrueMoney payment on Makro PRO; register on the activity page first. Excludes utilities, top-up cards, gift cards, alcohol, tobacco, medicine, infant formula types 1–2, and tenants' shops | 1 per ID card; points within **60 working days** | **V** https://www.makro.pro/th/static/1st-time-pay-at-makropro-get-50-points |
| Card linked in TrueMoney at Makro (`TMN MAKRO`) | since 15 Oct 68 | no fee, no minimum | — | **V** https://www.truemoney.com/a/makro-promotion-04/ |
| **TrueMoney Coins at Makro** (new to the vault) | standing | "ทุก 20 บาท รับ 1 ทรูมันนี่ คอยน์" (1 TrueMoney Coin per ฿20) when you pay Makro (branches and Makro PRO) with TrueMoney. Pay Next "ใช้ก่อน จ่ายทีหลัง" (buy now, pay later) credit line up to ฿20,000 | — | **V** https://www.truemoney.com/makro-retail/ |
| **Which QR counts** (new to the vault) | standing | "การใช้ทรูมันนี่สแกน QR Code พร้อมเพย์ของแม็คโคร ไม่สามารถเข้าร่วมรายการส่งเสริมการขายใดๆ ทั้งสิ้น ต้อง สแกนจ่ายผ่าน QR Code ของทรูมันนี่ เท่านั้น": paying **Makro's PromptPay QR** with TrueMoney joins **no** promotion. Only **TrueMoney's own QR** counts | — | **V** (same page) |
| Makro_THT ×2 PRO Points | ended 30 Sep | **no successor** (TrueMoney's list still shows the ended tile, `makro-promotion-05`) | — | **V** |

**First Choice NW4 at Makro** still carries the line "หมายเหตุ: สำหรับแมคโคร เข้าร่วมรายการเฉพาะ การชำระด้วยบัตรเครดิตผ่านการผูกบนแอป True Money Wallet ที่หน้าสาขาเท่านั้น". It means that at Makro, NW4 counts only First Choice paid through a card **linked in TrueMoney at a branch** (`TMN MAKRO`). The page is unchanged since 1 Nov, and NW4 ends 31 Dec 69. **V** (Makro PRO page). The bank researcher owns the verdict.

## 1.4 Other wallets and QR at Makro

### ShopeePay at Makro: ฿200 off ฿3,000 (existing users) / 5% off ฿500 (new users)
- **How**: pay with **ShopeePay QR in the ShopeePay app**, either scanning Makro's ShopeePay QR or showing your own. Pick the code before confirming. Funding can be the ShopeePay Wallet, a linked bank account, a **credit/debit card** or **SPayLater**.
- **Value**: existing users ฿200 off ≥ ฿3,000; new users 5% off ≥ ฿500.
- **Limits**: 1 use per ShopeePay account per code; 2,000 rights for new users + 5,000 for existing users for the campaign.
- **Dates still conflict**: the tile says **1 Oct – 31 Dec 26**, but the T&C text (published 8 Oct, unchanged today) still says **"1 ตุลาคม 2569 - 31 ตุลาคม 2569[NM2.1] (หรือจนกว่าสิทธิ์จะหมด)"** (1–31 Oct, or until rights run out). Treat December as **U**: check that the code shows in the ShopeePay app at the till.
- **SPayLater** charges 0–25% a year on a reducing balance (T&C).
- URL: https://www.makro.pro/th/static/get-thb-200-off-with-shopeepay-on-a-minimum-spend-of-thb-3000. **V** (page).

### Not found at Makro
- **LINE Pay, Alipay+ and Pao Tang**: no Makro promotion found.
- **UnionPay QR**: still not confirmed at Makro stores.
- Grab PayLater doesn't work outside Grab (§4.5).

## 1.5 Bank tiles on Makro PRO, December status (cross-check for the bank researchers)

Read from Makro PRO's static pages on 1 Dec. All **V** (Makro PRO's copies), unchanged since 1 Nov.

- **UOB Makro `UMK26`** (Gold Mission), 1 Oct – 31 Dec 69, UOB Makro cards only:
  - **Mission 1** (Makro branches): monthly spend ฿50,000–149,999 → ฿150; ฿150,000–399,999 → ฿800; ฿400,000+ → ฿2,500. Max ฿7,500 for the campaign.
  - **Mission 2** (Makro PRO app only): per slip ฿10,000–29,999 → ฿150; ฿30,000–59,999 → ฿500; ฿60,000+ → ฿1,200. Max ฿3,600.
  - **Mission 3** (other categories): ฿10,000+ a month → ฿300. Max ฿900.
  - **All three missions** → an extra ฿1,000 Makro voucher.
  - **Lucky draw**: every ฿1,000 earns one entry; new cards approved 1 Oct – 31 Dec get 10 more entries.
  - **Register**: SMS `UMK26 <last 12 digits>` to **4545111**, or Rewards+ in UOB TMRW.
  - **Excluded**: fuel stations, UOB Pay Anything, e-wallets (TrueMoney, Rabbit LINE Pay).
  - Page: https://www.makro.pro/th/static/uob-makro-26th-anniversary.
- **CardX / SCB WEALTH**, 1 Oct – 31 Dec 69, hypermarkets including online:
  - **`HY1`**: per slip ฿3,000–9,999 → ฿40; ฿10,000–29,999 → ฿200; ฿30,000+ → ฿720. Capped at ฿1,440 a person a month and ฿4,320 for the campaign. Register once: SMS `HY1 <last 12>` to **4545777** (CardX FLEX: `FHY`).
  - **`HYP`**: +฿3,000 at ฿300,000 accumulated, first 150 people. SMS `HYP <last 12>` to 4545777.
  - **`HY2`**: POINTX → **12% Mon–Thu / 14% Fri–Sun**. Max 50,000 points a month and 150,000 for the campaign. Register every time: SMS `HY2 <last 12> <slip amount>` to 4545777.
  - **0% for 4 months** on ฿2,000+ (convert in the CardX app).
  - **Crediting**: within 60 days after the campaign ends.
  - Page: https://www.makro.pro/th/static/cardx-scb-wealth-cashback-14-percent-makropro.
- **KTC points → 13%**, 1 Aug – 31 Dec 69:
  - **Mechanic**: redeem KTC FOREVER points equal to the slip.
  - **Register**: every time, at `ktc.promo/supermarketY26`, on the day.
  - **Cap**: 30,000 points a month per cardholder.
  - **Excluded cards**: ROP and KTC CASH BACK.
  - **Crediting**: within 60 days after the month.
  - Page: https://www.makro.pro/th/static/ktc-credit-card-cashback.
- **First Choice NW4**, 1 Oct – 31 Dec 69:
  - **Mechanic**: monthly full-payment spend ฿5,000–9,999 → ฿50; every whole ฿10,000 → ฿200 (2%).
  - **Caps**: ฿2,000 a month and ฿6,000 for the campaign.
  - **Cash-advance add-on**: ฿200 / ฿600 at ฿20,000 / ฿50,000.
  - **Register**: SMS `NW4 <16 digits>` to **0812563333**, or in UCHOOSE.
  - **Excluded**: MCC 5199, and supermarket spend above ฿30,000 a month. Makro counts only through TrueMoney at a branch (§1.3).
  - **Crediting**: within 60 days of month-end.
  - Page: https://www.makro.pro/th/static/first-choice-credit-card.
- **GSB "ช้อปซูเปอร์คุ้ม"** (super-value shopping), 1 Jan – 31 Dec 69:
  - **Mechanic**: per slip ฿2,000–5,999 → ฿40; ฿6,000–14,999 → ฿150; ฿15,000+ → ฿450.
  - **Caps**: ฿450 a month and ฿5,400 for the campaign, per person (primary and supplements together).
  - **Excluded**: e-wallets.
  - **Register**: SMS `GS#<last 12>` to **0625965522**.
  - **Crediting**: within 30 days of month-end.
  - **Stacking**: not combinable with GSB's other promotions.
  - Page: https://www.makro.pro/th/static/gsb-cashback-5400thb.
- **Bangkok Bank `BNYB`**, 1 Nov 69 – 28 Feb 70:
  - **Mechanic**: Thank You Rewards points equal to the slip → **฿800–1,499: 12% · ฿1,500+: 15% · ฿5,000+: 18%** (18% only on Pinnacle, Infinite and Leader Platinum).
  - **Cap**: 50,000 points a person a month.
  - **Cards**: primary cards only; no Titanium, AirAsia, M Visa or supplements. Full payment only.
  - **Register**: on the day, SMS `BNYB <16 digits>` to **4712008** (฿3 per SMS).
  - **Crediting**: within 90 days.
  - Page: https://www.makro.pro/th/static/bangkok-bank-credit-card.

---

# 2. Shopee (Thailand): platform, Coins, ShopeePay, SPayLater

Shopee's own campaign pages (`shopee.co.th/m/…`) are still captcha-walled. The official sources are Shopee Thailand's **Google Play / App Store listings** and the **Help Center API** (`help.shopee.co.th/api/inhouse/hc/mobile/v1/article?id=<id>`; the text is in `content`).

## 2.1 Shopee 12.12 "ลดใหญ่วันเกิด" (Shopee's birthday sale): Sat 12 Dec 69

- **Google Play** (`com.shopee.th`, page title "Shopee 12.12 ลดใหญ่วันเกิด"), read 1 Dec:
  > "ใส่ตระกร้ารอช้อปกับ 12.12 ลดใหญ่วันเกิด ช้อปสนุกสุดคุ้มกับโปรซื้อ 3 ชิ้น ลด 33% ส่งฟรี* 0.- พร้อมดีลทอง* ราคา 12 บาท (ทุก 2 ชั่วโมง) … ยกทัพกันมาให้คุณเก็บโค้ดส่วนลด **ตั้งแต่วันที่ 9 ธันวาคม และใช้ในวันที่ 11-12 ธันวาคมนี้** ที่ Shopee เท่านั้น"

  **V**.
- **Collect codes from Wed 9 Dec. Use them Fri 11 – Sat 12 Dec.**
- **App Store** (id959841453, v3.87.10 of 27 Nov): the description no longer carries campaign text. The six screenshots are 12.12 mock-ups:
  - **"ซื้อ 3 ชิ้น ลด 33%"**: the voucher card reads "ส่วนลดร้านโค้ดคุ้ม 33% เมื่อซื้อ 3 ชิ้น · ร้านโค้ดคุ้ม Xtra · ใช้ได้ 12 ธ.ค. 69" (33% off at ร้านโค้ดคุ้ม Xtra shops when you buy 3 items, valid 12 Dec). The cap and minimum aren't shown.
  - **"ทอง* ราคา 12 บาท ทุก 2 ชั่วโมง"**: gold for ฿12 every 2 hours. Flash tabs at 00:00 / 12:00 / 18:00 / 20:00; "ดีลเด็ด 12.-" items (a 1-salung Aurora gold bar, a PS5 and a Dyson shown at ฿12); a "เริ่มต้น 9.-" tab (from ฿9).
  - **"ส่งฟรี* ขั้นต่ำ 0.-"**: free shipping from ฿0 at ร้านโค้ดคุ้ม shops ("ร้านค้าที่กำหนด", designated shops; valid 12 Dec), plus a "โค้ดลดจากพาร์ทเนอร์" (partner codes) tab, which is the bank-code hub.
  - **"โค้ดเงินคืน · เงินคืน 25% Coins สูงสุด …"**: 25% Coins cashback; the cap is cut off in the image.
  - **New customers**: "ดีลลูกค้าใหม่ 1.-" (฿1 deals), ShopeeFood "อิ่มคุ้ม ราคา 1.-" (food for ฿1 with a code), and "โค้ดส่วนลดพิเศษ สูงสุด 300.-" (special codes up to ฿300: free shipping ฿0, ฿150 off …).
  - **"ช้อปพร้อมกันเที่ยงคืน 12 ธ.ค. 69"**: shop together at midnight on 12 Dec.
  - Screenshots are marketing mock-ups, so figures not in the listing text are **U**.
- **Bank 12.12 codes**: the bank researchers have them (KTC `12…`, ttb `12TTB…`, Krungsri `12SP…` patterns from November).
- **Lazada 12.12** (comparison only): Lazada's App Store title is "Don't miss out — Lazada 12.12 Sale". Its Google Play text still showed 11.11 on 1 Dec. Dates **not found**.

## 2.2 Shopee Payday (December)
- **Not announced on 1 Dec.** The pattern is the 25th (Fri 25 Dec), with codes at 00:00 and 12:00. **T** (pattern only). Bank Payday codes usually run from the 25th to month-end. November's "Payday" wasn't verified either.

## 2.3 Shopee Coins and Shopee Rewards (standing)
- **1 Coin = ฿1**, usable in the app, at partner shops, in ShopeeFood, and on ShopeePay scans at shops. Article [80515](https://help.shopee.co.th/portal/4/article/80515). **V**.
- **Expiry** (new to the vault): **"Shopee Coins มีอายุ 3 เดือน โดยจะหมดอายุ ณ สิ้นเดือนที่ 3 นับจากวันที่ได้รับมาวันแรก"**. Coins last 3 months and expire at the end of the third month, counting the month received (example: coins received any day in June expire **30 Sep**). The oldest coins are spent first. Article [80760](https://help.shopee.co.th/portal/article/80760). **V**.
- **How Coins are earned**:
  - Coins Cashback vouchers on purchases, credited within 24 hours of pressing "ฉันได้ตรวจสอบและรับสินค้า" (I've checked and received the goods).
  - Daily check-in, Shopee Prizes games, reviews, Live and Video, referrals.
  - ShopeePay scans at shops, "ตามโปรโมชันที่ร่วมรายการ" (when a promotion applies).
  - Coins are clawed back on refunds and can go negative. **V** (80515).
- **Shopee Rewards** tiers per half-year: Silver 6 orders / ฿1,500 · Gold 24 / ฿7,500 · Platinum 50 / ฿30,000. **The 1 Jul – 31 Dec half resets after 31 Dec.** Article [80413](https://help.shopee.co.th/portal/4/article/80413). **V** (unchanged).

## 2.4 ShopeePay and SPayLater
- **ShopeePay Payment Channel Promotion**: an automatic extra discount for eligible users paying by ShopeePay Wallet or ShopeePay bank debit. It stacks with other codes, is first come first served, and isn't refunded on returns. No amounts are published for December. Article [183609](https://help.shopee.co.th/portal/4/article/183609). **V** (mechanism).
- **SPayLater** (App Store text, 1 Dec):
  - **Terms**: installments of 1–24 months, penalty interest up to 25% a year. Shopee's example: ฿1,000 over 3 months = 3 × ฿341.70, ฿25.10 interest, 15% a year effective.
  - **Where it works**: it scans merchant PromptPay QRs (article [183049](https://help.shopee.co.th/portal/4/article/183049)).
  - **Lender**: Monee (Capital) Co., Ltd. (article [183503](https://help.shopee.co.th/portal/4/article/183503)).
  - **No December SPayLater campaign text found.**
- **SEasyCash** (Shopee cash loan): 2–36 months, up to 33% a year, invite-only. **V** (App Store).
- **ShopeePay at Makro**: §1.4. This is still the only ShopeePay merchant offer found for these pages.

---

# 3. UNIQLO Thailand

How read: `r.jina.ai/<url>`, **one request at a time**. The first try is often 403 / "Access Denied" (378 bytes); a retry after 10–12 s works. `im.uniqlo.com` banner images return 403 from the Hong Kong egress, so **tiers that exist only in banners (KBank `UQN`, KTC `UNQ`, ttb `UQCB`, the UOB period) couldn't be re-read today**. They're taken from [[../../promotions/uniqlo-2026]] (read 1–5 Oct).

## 3.1 Chiang Mai stores (unchanged)
- Store-locator API (plain curl): **74 stores**. **UNIQLO Central Chiangmai** (id 11400014, large store, unit 111 floor 1, ex-Festival, Fa Ham) and **UNIQLO Central ChiangMai Airport** (id 11400012, units 254–255 floor 2), both `OPEN`. Central Rayong's flood-closure comment is gone. **V**.
- **Descriptors in the household's ledgers** (read-only `fetch-transactions`, `name_contains: "UNIQLO"`):
  - `UNIQLO-C.FESTIVAL CHIANGMCHIANGMAI TH`: Takumi, ฿3,362, 4 Oct 26, ttb so smart.
  - `UNIQLO-C.FESTIVAL CHIA CHIANGMAI THA`: Baiboon, 2025, UOB World.
  - `UNIQLO-CENTRAL CHIANGMA CHIANGMAI TH`: Baiboon, ฿990, 21 Sep 26, First Choice.
  - `UNIQLO-C.UDONTHANI UDONTHANI TH`: Baiboon, ฿490, 16 Oct 26.
  - `UNIQLO-C.PLAZA CHONBUR CHONBURI TH`: Nuta, ฿1,472, 10 Nov 26, UOB One.
  - `UNIQLO THAILAND CO.,LT Pathum Wan THA`: Baiboon, ฿1,880, Jun 2025, UOB World.
- **Reading (R) from those strings**:
  - The **Central Chiangmai** (Fa Ham, ex-Festival) store posts as **`UNIQLO-C.FESTIVAL CHIANGM…`**. So the different string `UNIQLO-CENTRAL CHIANGMA…` is most likely the **Airport** store. October's report couldn't tell which.
  - `UNIQLO THAILAND CO.,LT Pathum Wan` (UNIQLO Thailand's head-office name) is the likely shape of an **online order**.
  - Both are **R**, not verified against slips.

## 3.2 Payment methods (October terms; not re-read)
UNIQLO's payment FAQ (`faq-th.uniqlo.com … id=kA0Ie000000TPQl`) didn't load through r.jina.ai today (5 tries). October's verified terms stand:
- **In store**: cash, Thai QR (no credit-card-funded QR), **Visa / Mastercard / JCB**, Alipay, WeChat Pay.
- **Not accepted**: Amex; e-wallets (TrueMoney, ShopeePay, Rabbit LINE Pay) aren't officially accepted.
- **Online**: Visa, Mastercard and JCB only, full payment, no wallets, no BNPL.
- See [[../2026-10/uniqlo]] §2.

**New service note**: the hub and the App Benefits page again advertise **Same Day Click & Collect**: order online and pay before 11:00, then collect after 18:00 the same day. It's "ทุกร้านสาขาทั่วกรุงเทพ" (Bangkok stores only). It was suspended in October. Normal Click & Collect is free with no minimum, Chiang Mai included. **V**.

## 3.3 UNIQLO's own deals in December 2026

### Thank You Festival: 27 Nov – 3 Dec 69 (new; runs into December)
https://www.uniqlo.com/th/th/special-feature/thank-you ("Thank You Festival 2026", for UNIQLO's 15 years in Thailand). **V**.
- **Free fleece blanket-pillow** ("หมอนผ้าห่มฟลีซ", worth ฿1,490):
  - **One for every ฿3,500 on a receipt, up to 4 a receipt**, in store or online. Online orders must be placed by 23:59 on 3 Dec.
  - Blue or pink; the colour can't be chosen online. **92,161 pieces** in all, while stocks last.
  - Whether the ฿3,500 is counted before or after coupons isn't stated for the pillow. The ANA draw below counts **before** coupon discounts.
- **ANA Bangkok–Tokyo return ticket draw**:
  - **Who**: UNIQLO App members who buy **≥ ฿3,500 on one receipt** (counted before coupons; receipts can't be combined) between 27 Nov and 3 Dec, then answer a question and subscribe to ANA's newsletter through UNIQLO's form.
  - **Prize**: 1 prize a person. The number of tickets isn't in the page text. Economy class, travel 1 Feb – 31 Jul 2027; the winner pays 5% withholding tax.
  - **Results**: **25 Dec 69, 18:00**, in the app.
- **Thank You Card**: 1 per receipt (385,000 cards).
- **Thank You Price**: special prices 27 Nov – 3 Dec (e.g. a reversible hooded parka ฿990 → ฿790).
- **Household angle**: a ฿3,500 slip also clears every bank's ฿3,000 first tier (§3.5). Four pillows need ฿14,000 on one receipt; UNO / UQCB pay ฿800 from ฿12,000 at that size. **This ends Thu 3 Dec.**

### 12.12: not published yet
- `special-feature/12-12` still shows **2025's** "12.12 JOY OF SHOPPING, **12–18 Dec 2568**". Last year's mechanics:
  - a free travel organiser bag (worth ฿990, 4,000 pieces) for **online Click & Collect orders ≥ ฿3,000** (after coupons);
  - special prices;
  - the UNIQLO × Needles pre-order excluded from the gift.
- **Reading (R)**: expect **12.12 around Fri 11 – Thu 17 Dec 2026**, given UNIQLO's Friday-to-Thursday weeks. Last year it was 12–18 Dec. **U** until the page updates.

### Limited Offers, coupons, other
- **Limited Offers**: weekly, Friday to Thursday. The Digital Flyer shows **27 พ.ย. 69 – 3 ธ.ค. 69** (the festival week). Reading: the next weeks are 4–10 Dec, 11–17 Dec (likely 12.12), 18–24 Dec and 25–31 Dec. **V** for the current week, **R** for the rest. https://www.uniqlo.com/th/th/special-feature/cp/digital-flyer
- **Coupons**: unchanged since October. https://www.uniqlo.com/th/th/special-feature/app-benefit. **V**.
  - **฿100 off ฿1,000** for: the app's first download (30 days, online or in store); the Online Welcome coupon (first account, 30 days); the newsletter coupon (to the end of the next month); the birthday coupon (birth month).
  - **Rules**: one coupon per order, no combining; **coupon items can be exchanged but not returned**.
- **Holiday Gift 2026** (https://www.uniqlo.com/th/th/special-feature/holiday): a gift guide only, with no discount.
  - Online gift wrapping (a drawstring bag) costs ฿130.
  - 15th-anniversary paper bags (฿2) and **15th-anniversary gift cards (฿500)** are on sale.
  - **V**.
- **RE.UNIQLO "Warmth for all"**: winter-coat donation at every store; no coupon. **V**.

## 3.4 Wallets at UNIQLO
Nothing changes October's verdict: **no wallet or BNPL offer pays at UNIQLO**, and UNIQLO doesn't officially take e-wallets. KBank's `UQN` excludes e-wallet payments by name. See §4 for each wallet. **R** (October FAQ + today's wallet lists).

## 3.5 UNIQLO's bank hub, December re-read (cross-check for the bank researchers)

- **Hub**: https://www.uniqlo.com/th/th/special-feature/cp/promotion, "Credit Card Promotion 2026", **republished 30 Nov 2026**. Hub tile: "Credit Card Promotion **1 ต.ค. 2569 - 28 ก.พ. 2570**". Strap: "สิทธิพิเศษเมื่อซื้อสินค้าตั้งแต่ 3,000 บาทขึ้นไปที่ร้านสาขาหรือออนไลน์สโตร์" (privileges on purchases from ฿3,000 in store or online). **V**.
- **The same six issuers**: CardX | SCB, KBank, Krungsri, KTC, ttb, UOB.
- **Help lines on the hub**: CardX 1468 / SCB 02-777-7777, K-Contact 02-888-8888, Krungsri 02-646-3555, KTC 02-123-5000, ttb 1428, UOB 0-2285-1555.

| Bank | Code · SMS | Mechanic (page text) | Caps | Period | Crediting | Conf. |
|---|---|---|---|---|---|---|
| **CardX \| SCB**: **page updated** (published 5 Oct) | **`UQC`**: register once in the CardX app / web, or SMS `UQC <last 12>` → **4545777** | ฿120 per whole ฿3,000 a slip; **฿700 from ฿10,000** a slip; counted after discounts, remainders don't count | ฿700 a person a month; ฿3,500 for the campaign (all cards) | 1 Oct 69 – 28 Feb 70 | Oct–Nov spend by **31 Jan 70**; **Dec–Feb spend by 30 Apr 70** | **V** |
| CardX \| SCB | **`UQB`**: every time, on the day, SMS `UQB <last 12> <slip amount>` → 4545777 | POINTX equal to the slip → **Mon–Fri 10%** (CardX and SCB WEALTH); **Sat–Sun 10% CardX / 20% SCB WEALTH** | 50,000 points a person a month; FAMILY PLUS excluded | 1 Oct 69 – 28 Feb 70 | same as above | **V** |
| **KBank** | **`UQN`**: register once in K PLUS (Missions For You) or SMS `UQN <last 12>` → **4545888** | the tiers are only in the banner (couldn't be read today); repo: ฿100 / 200 / 300 at ฿3,000 / 6,000 / 9,000, ฿600 from ฿12,000; + K Point up to 1,200 a month | ฿600 a person a month, ฿3,000 for the campaign; K Point 1,200 a month, 6,000 for the campaign | 1 Oct 69 – 28 Feb 70 | within 60 days after the campaign ends | **V** text / tiers **R** (repo) |
| KBank exclusions | — | KBank Smart Pay 0% / Smart Pay by Phone; **e-wallet payments (TrueMoney, Rabbit LINE Pay, ShopeePay)**; no extra K Point on LINE POINTS, Titanium Mastercard, business and corporate cards or Fleet Card | — | — | — | **V** |
| **Krungsri** | **`UNQ`**: register once, on the day, in UCHOOSE or SMS `UNQ <16 digits>` → **081-927-9999** | ฿150 per whole ฿3,000 a slip; ฿10,000+ a slip → **8% (฿800) on Krungsri JCB Platinum / Siam Takashimaya JCB**, **7% (฿700) on other Krungsri cards** | ฿800 a month / ฿4,000 for the campaign (JCB); ฿700 / ฿3,500 (others), per primary account (supplements pooled) | page text gives no end date; hub 28 Feb 70 | within 30 days after month-end | **V** |
| Krungsri points | UCHOOSE redemption | 500 points → ฿50, 1,000 → ฿100, 5,000 → ฿500 (10%) | 500,000 points a day | 1 Jan – **31 Dec 69** | next day | **V**; "not combinable" sits in this box |
| Krungsri JCB Platinum 3× | none | 3× points, no minimum, at UNIQLO (to 28 Feb 70), ISSEY MIYAKE, COMME des GARÇONS, LOFT, MATSUKIYO, NITORI, TSURUHA, UFM FUJI SUPER | 400 bonus points a month per primary account | 1 Oct 69 – 31 Dec 70 | within 5 days of posting | **V**; **the JCB Ultimate 5× line (from 21 Oct, in October's read) is no longer on UNIQLO's page**. Ask the Krungsri researcher whether it still runs |
| **KTC JCB ×2 / ×3 / ×5** | none | monthly spend per card at UNIQLO, MUJI, COMME des GARÇONS, ISSEY MIYAKE, BEAMS: ฿3,000–9,999 ×2 · ฿10,000–99,999 ×3 · ฿100,000–300,000 ×5 | 48,000 bonus points / ฿300,000 a person a month | 1 Jul – **31 Dec 69 (ends this month)** | within 60 days of the period's last day | **V** |
| **KTC points → cashback** | **`UNQ`**: SMS `UNQ <16 digits>` → **0613845000**, or `ktc.promo/uniqlo2026`, on the day of spending (the first successful registration counts) | the tiers are in the banner only (repo: 13% / 16% / 18% at ฿3,000 / 5,000 / 8,000 a slip); slips can't be split | — ; ROP, KTC CASH BACK, Red Cross, corporate and government cards excluded | 1 Oct 69 – 28 Feb 70 | within 60 days of month-end | **V** text / tiers **R** (repo) |
| **ttb** | the codes are in the banner (repo: **`UQCB`** cashback, register once; **`UQBP`** points, SMS every time) | tiered cashback per slip from ฿3,000 ("ตามขั้น (ดังตาราง)", tiers as per the table, which is in the banner; repo: ฿150 per ฿3,000, ฿800 from ฿12,000); points: every 1,000 ttb rewards plus → **12%** on slips ≥ ฿3,000 | ฿800 a person a month, ฿4,000 for the campaign (primary and supplements pooled; credited to the primary card with the highest spend); points 12,000 a month / 60,000 for the campaign | 1 Oct 69 – 28 Feb 70 | within 60 days after each month | **V** text / tiers **R**. **ttb reserve infinite is enrolled automatically** (new detail) |
| **UOB** | **`UNO`**: **every time**, on the day, SMS `UNO <last 12>` → **4545111** or TMRW Rewards+; **UOB Reserve and Infinite join without registering** (new detail) | ฿150 per whole ฿3,000 a slip, or ฿800 from ฿12,000 | ฿800 a month; ฿4,000 a customer for the campaign (all cards, primary and supplements) | in the banner (repo: 1 Oct 69 – 28 Feb 70) | within 60 days after the campaign ends | **V** text |
| UOB Top Spender | (same `UNO` registration) | top 5 UOB spenders at UNIQLO (≥ ฿10,000 for the campaign) → 20-inch luggage (฿6,800) | 1 a person | campaign | prizes shipped within 60 days | **V** |
| UOB points | **`PPF`**: every time, SMS `PPF <last 12> <slip amount>` → 4545111 | slip **≥ ฿500**; points equal to the net slip → **13%** (Reserve, Infinite, Zenith) / **10%** (other UOB cards) at participating fashion brands | 50,000 points a month; **excluded cards: supplements, UOB One, UOB Simple, UOB Lazada, UOB Makro, TMRW, CrisFlyer, ROP** | — | within 60 days of the month | **V** |
| UOB exclusions | — | branches **in a department store**, UOB LADY LUXE PAY, cancelled spend; "ไม่สามารถใช้ร่วมกับรายการส่งเสริมการขายอื่นๆ ได้" (not combinable with other promotions) | — | — | — | **V** |

---

# 4. Wallets at these merchants, at AIS and at fuel stations

## 4.1 TrueMoney
- **Promotion list** (https://www.truemoney.com/promotion/, via r.jina.ai): **unchanged since November**. **V**.
  - **Makro**: the four entries in §1.3; Makro_THT ×2 is still listed although it ended 30 Sep.
  - **Lotus's**: 0% for 36 months plus up to ฿4,000 back, to 31 Dec; My Lotus's members get Coins ×2, to 31 Jan 70; first payment → 50 Lotus's Coins, to 31 Jan 70.
  - **Referral and Mission**: both to 31 Dec.
  - **No entry** for Shell, PTT, Bangchak, Caltex, PT, UNIQLO, Shopee or AIS.
- **"เติมเงินเข้าทรูมันนี่ ใช้บัตรเครดิตเติมเงินเข้าวอลเล็ทได้แล้ว"** (top up the wallet with a credit card) is listed **"1 ธ.ค. 69 - เป็นต้นไป"** (from 1 Dec 69). The page (`/a/redirect-fundin/`) was published **7 Jan 2026** and has no terms. That date is probably a typo for 68, so this is a standing feature, not a December launch. **U**. Note for the bank researchers: most cards exclude e-wallet top-ups from rewards.
- **Linked Visa → any PromptPay shop QR** (`TMN*PROMPTPAY30`): standing, Visa only, no minimum, no fee (November's read). Not re-read today.
- **Bill payment in TrueMoney**: "ฟรีค่าธรรมเนียมทุกบิลกว่า 70 บิล" (no fee on 70+ billers), paid from the wallet or a linked bank account, not a card. https://www.truemoney.com/bill/. **V**. AIS isn't named on that page.
- **Pay Next 3% round 4 and the Makro installment offers end 31 Dec** (§1.3). No 2027 round is posted.

## 4.2 ShopeePay / SPayLater
- At Makro (§1.4), on Shopee (§2.4). No ShopeePay or SPayLater offer found at UNIQLO, Shell, PTT, Bangchak, Caltex, PT or AIS. **U** (ShopeePay's in-app deals can't be read; `shopeepay.co.th/marketing` was an empty shell in November).

## 4.3 LINE Pay / Rabbit LINE Pay
- **Promotions page** (https://pay-th.line.me/portal/th/about/promotions): still **"ไม่พบโพสต์"** (no posts). **V**.
- **New wallet limits from 30 Nov 69** (notice dated 26 Nov 69, https://pay-th.line.me/portal/th/customer/notice). **V**.
  - **Thai general users**: payments, top-ups, transfers, receipts and withdrawals together ≤ **฿30,000 a day**. **Payments ≤ ฿50,000 a month**. Top-up, transfer, receipt and withdrawal ≤ **฿50,000 a month**. Wallet balance ≤ **฿50,000** at any time.
  - **Foreign users**: ฿25,000 a day and ฿25,000 a month; balance ≤ ฿5,000.
  - Users already approved for higher limits keep them.
  - **The limits apply only to payments from the LINE Pay Wallet balance, "ไม่รวมถึงธุรกรรมที่ชำระด้วยบัตรเครดิตหรือบัตรเดบิต"** (not to payments charged to a linked credit or debit card). Monthly limits reset on the 1st.
  - Household angle: AEON Rabbit's 5% on LINE Pay and KBank's LINE POINTS through LINE Pay are card-funded, so these caps don't bind them (**R**).

## 4.4 Pao Tang (เป๋าตัง)
- Pao Tang's G-Wallet carried the government 60/40 scheme, which **ended 30 Nov** (§5). No other Pao Tang promotion at these merchants was found. **U** (Pao Tang's own promotion pages weren't searched beyond the scheme site).

## 4.5 Grab PayLater
- **No Thai PayLater page**: `https://www.grab.com/th/pay/paylater/` → 404. **V**.
- GrabPay "You can use GrabPay to pay for Grab services [Food, Mart, Transport, Express and Subscriptions]" with linked cards or the GrabPay Wallet (top up from K PLUS, SCB Easy, Krungthai NEXT, Krungsri). https://www.grab.com/th/en/consumer/finance/pay/. **V**.
- **Reading (R)**: Grab's wallet and pay-later can't pay at Makro, UNIQLO, Shopee, fuel stations or AIS. Grab PayLater isn't offered in Thailand as far as Grab's site shows.

---

# 5. Government schemes in December 2026

- **ไทยช่วยไทย พลัส (60/40) (เพิ่มเติม)** ("Thais help Thais plus", additional round):
  - **Ended Mon 30 Nov 69.** The official site (https://www.ไทยช่วยไทยพลัส.th/home, via r.jina.ai) still shows only that round: confirm rights 1–15 Oct; use 1 Oct – 30 Nov, 06:00–23:00 (food delivery 06:00–21:00). **No December phase is posted.** **V**.
  - News: no cabinet decision on a further phase was found. The government's own count: ฿175,000 million over 4 months for 39 million people. The Oct–Nov extension was a ฿1,000 state share under the 2569 borrowing decree. **T** (thansettakij / infoquest via web search).
- **Eligible shops**: non-juristic operators, small juristic persons with revenue ≤ ฿1.8M, non-juristic ธงฟ้า (Blue Flag) shops, and community-enterprise shops. **Makro, GO Wholesale, UNIQLO, Shopee, and Shell / PTT / Bangchak / Caltex / PT forecourts were not eligible.** **R**.
- **Easy E-Receipt / ช้อปดีมีคืน** ("shop well, get money back", the tax-deductible shopping schemes) **for 2027**: **no announcement found** on 1 Dec. **T**.
  - The last round was Easy E-Receipt 2.0, 16 Jan – 28 Feb 2025, deductions up to ฿50,000 (฿30,000 general + ฿20,000 community / OTOP).
  - Bangkok Biznews reported in 2026 that the Finance Ministry wouldn't continue it in early 2026.
  - If a 2027 round comes, it would most likely be approved in December for January–February. Whether Makro or UNIQLO would qualify (both are VAT-registered companies; UNIQLO's FAQ has a tax-invoice category) is **U**: neither's e-tax invoicing was checked.

---

# 6. What ends in December / what's announced for January

**Ends in December**
- **Makro / Makro PRO**:
  - Red Day: 1 Dec.
  - Pro Brand Boost and Father's Day hampers: 6 Dec.
  - Makro Mail 25: 8 Dec.
  - TVs → 2,000 points: 13 Dec.
  - New-customer ฿100 / ฿1,000: 31 Dec.
  - **Expiring PRO Points: use by 31 Dec.**
- **Makro PRO bank and wallet tiles ending 31 Dec**: UOB Makro `UMK26`; CardX `HY1` / `HYP` / `HY2`; KTC 13%; First Choice NW4; GSB; ShopeePay (T&C said 31 Oct); TrueMoney's first payment, whole basket, Pay Next 3% round 4 and Pay Next Extra 0% + cashback.
- **Shopee**:
  - 12.12: collect from 9 Dec, use 11–12 Dec.
  - Payday about 25 Dec (not announced).
  - Shopee Rewards half-year resets after 31 Dec.
  - Coins received in **September expire 31 Dec**.
- **UNIQLO**:
  - Thank You Festival: **3 Dec**.
  - 12.12 (dates not yet published).
  - **KTC JCB ×2 / ×3 / ×5: 31 Dec.**
  - Krungsri points → 10% (UCHOOSE): 31 Dec.
- **TrueMoney**: Referral and Mission (31 Dec).
- **Government**: 60/40 ended 30 Nov; nothing in December.

**Runs into 2027**
- Bangkok Bank `BNYB` at Makro PRO: to 28 Feb 70.
- The 0% plans on Makro PRO: First Choice, CardX, KTC, to 31 Jan 70.
- Seasonal hampers: to 15 Jan 70.
- UNIQLO bank campaigns (`UNO`, `UNQ` ×2, `UQN`, `UQCB` / `UQBP`, `UQC` / `UQB`, `PPF`): to 28 Feb 70. Krungsri JCB Platinum 3× at UNIQLO: to 28 Feb 70.
- TrueMoney × Lotus's Coins ×2 and the first-payment 50 Coins: to 31 Jan 70.
- UNIQLO's ANA draw results: 25 Dec 69.

**Announced for January**
- Nothing on 1 Dec from Makro, Shopee, UNIQLO, TrueMoney or the government. Expect a Makro PRO "2027 - Q1" hub, a new First Choice / CardX / UOB Makro round, and Shopee 1.1.

---

# 7. Not found / couldn't read

- **Makro**: the 12.12 / year-end payment offer (if any; nothing on 1 Dec); whether a member "Instant Discount" returns; the Club partner perk values; referral T&C (login); whether the ShopeePay ฿200 code works in December; UnionPay QR acceptance at Makro.
- **TrueMoney**: whether Pay Next 3% round 4 still has rights (the header says full); any 2027 round.
- **Shopee**: the 12.12 voucher caps and minimums, the 25% Coins cap, the partner-code hub, December Payday. Shopee publishes **no bank-code calendar** in any readable source (the store listings and the Help Center have none). The `shopee.co.th/m/*` captcha is still up.
- **UNIQLO**: the banner-only tiers (KBank `UQN`, KTC `UNQ`, ttb `UQCB`, UOB period), because `im.uniqlo.com` returns 403 from the Hong Kong egress. The payment FAQ (r.jina.ai failed 5 times). The 12.12 2026 dates. The number of ANA tickets. Whether the pillow's ฿3,500 is counted before or after coupons. Whether Krungsri JCB Ultimate 5× still runs.
- **Wallets**: ShopeePay's and Pao Tang's in-app deals; TrueMoney's ฿30 Visa-PromptPay first-scan offer.
- **Government**: any December cabinet decision (none found); Easy E-Receipt 2027.

---

## Lineage for campaigns.md

Page letters: **M** Makro · **G** GO Wholesale · **S** Shopee · **T** The 1 · **U** UNIQLO · **F** Shell · **P** PTT · **B** AIS Bill Payment · **D** Bangchak · **X** Caltex · **Q** PT.

| Campaign | Issuer | Pays | Dec 2026 | Pages | Chain |
|---|---|---|---|---|---|
| Makro PRO partnership hub "2026 - Q4" (`fp/partnership`) | Makro | index of 12 bank / wallet tiles | unchanged; 7 tiles end 31 Dec | M | → expect "2027 - Q1" |
| UOB Makro `UMK26` Gold Mission | UOB (UOB Makro) | branches ฿150 / 800 / 2,500 a month; Makro PRO ฿150 / 500 / 1,200 a slip; other categories ฿300; +฿1,000 voucher | **ends 31 Dec** | M | → ? |
| CardX `HY1` / `HYP` / `HY2` | CardX | ฿40 / 200 / 720 a slip; +฿3,000 at ฿300k; POINTX 12% / 14% | **ends 31 Dec** | M G | → ? |
| KTC supermarket points → 13% (`ktc.promo/supermarketY26`) | KTC | 13% for points | **ends 31 Dec** | M | → ? |
| First Choice NW4 (Makro only via TrueMoney) | First Choice | ฿50 at ฿5k, 2% per ฿10k; ฿2,000 a month | **ends 31 Dec** | M | NW3 → NW4 → ? |
| GSB ช้อปซูเปอร์คุ้ม | GSB | ฿40 / 150 / 450 a slip; ฿450 a month | **ends 31 Dec** | M | → ? |
| Bangkok Bank `BNYB` | Bangkok Bank | points → 12 / 15 / 18% | continues to 28 Feb 70 | M | BSUP → BNYB |
| ShopeePay at Makro | ShopeePay | ฿200 off ฿3,000 / 5% off ฿500 | tile to 31 Dec; T&C still 1–31 Oct | M | — |
| Makro new-customer "ลดทันที 100" | Makro | ฿100 off a first app order ≥ ฿1,000 | 1–31 Dec (monthly round) | M | Nov round → Dec round |
| Makro member Instant Discount | Makro | ฿280 off ฿17,000 (Nov) | none on 1 Dec | M | 1–4 Nov → ? |
| Makro TVs → 2,000 PRO Points | Makro | 2,000 points on participating TVs (Makro PRO) | 26 Nov – 13 Dec | M | — |
| Makro PRO Point expiry | Makro | — | points expiring must be used by 31 Dec | M | — |
| Makro Seasonal Hamper / Father's Day hampers | Makro | price | 9 Oct – 15 Jan / 1–6 Dec | M | — |
| TrueMoney Pay Next 3% round 4 | TrueMoney | 3%, ฿100 a round | **ends 31 Dec** ("full" header) | M | round 3 → 4 → ? |
| Pay Next / Extra whole basket 48 months · Pay Next Extra 0% + ฿4,200 · first payment 50 PRO Points | TrueMoney / Makro | installments, cashback, points | **all end 31 Dec** | M | → ? |
| TrueMoney Coins at Makro | TrueMoney | 1 Coin per ฿20; Makro's PromptPay QR joins no promotion | standing (new to the vault) | M | — |
| Shopee 11.11 → **12.12 ลดใหญ่วันเกิด** | Shopee | 33% off 3 items (Xtra), ฿12 gold every 2 h, free shipping ฿0 | **collect 9 Dec, use 11–12 Dec** | S | 11.11 → 12.12 → 1.1 |
| Shopee Payday | Shopee | platform codes | not announced (≈ 25 Dec) | S | — |
| Shopee Coins expiry rule | Shopee | Coins expire at the end of the 3rd month | standing (new to the vault) | S | — |
| UNIQLO Thank You Festival | UNIQLO | fleece pillow per ฿3,500 (≤ 4); ANA ticket draw ≥ ฿3,500; Thank You prices | 27 Nov – **3 Dec** | U | Arigato 2025 (21 Nov – 4 Dec) → this |
| UNIQLO 12.12 | UNIQLO | 2025: C&C gift at ≥ ฿3,000 | not published on 1 Dec | U | 12–18 Dec 2025 → ? |
| CardX `UQC` / `UQB` on UNIQLO's page | CardX | ฿120 per ฿3,000, ฿700 at ฿10k; POINTX 10% (20% SCB WEALTH weekends) | to 28 Feb 70 | U | Q3 `UQC` / `UQB` → Oct–Feb |
| KTC JCB ×2 / ×3 / ×5 (UNIQLO, MUJI …) | KTC | bonus points | **ends 31 Dec** | U | → ? |
| Krungsri JCB Ultimate 5× at UNIQLO | Krungsri Card | 5×, 1,600 a month | **gone from UNIQLO's page** | U | ? |
| `UNO` / `UNQ` (Krungsri) / `UNQ` (KTC) / `UQN` / `UQCB` · `UQBP` / `PPF` | UOB, Krungsri, KTC, KBank, ttb | per-slip cashback; points → 10–13% | continue to 28 Feb 70 | U | — |
| LINE Pay Wallet limits | LINE Pay | ฿50k a month payments, ฿50k balance (wallet balance only) | from 30 Nov 69 | S B | — |
| ไทยช่วยไทยพลัส 60/40 (เพิ่มเติม) | government | 60% state share | ended 30 Nov; nothing for Dec | M G U S F P D X Q | → none announced |
| Easy E-Receipt | government | tax deduction | no 2027 round announced (**T**) | M U | 2.0 (Jan–Feb 2025) → ? |

---

## New site tricks for research-methods.md

- **Shopee campaign dates come from Google Play, not the App Store, this month.**
  - The App Store description (`itunes.apple.com/lookup?id=959841453&country=th`) dropped its campaign text in v3.87.10. Its six screenshots are still 12.12 mock-ups: swap `392x696bb` for `780x1688bb` (images come out 780×1387).
  - The **Google Play page** (`play.google.com/store/apps/details?id=com.shopee.th&hl=th&gl=TH`, plain curl) carries the 12.12 collect and use dates in its `data-g-id="description"` block and in the page `<title>`.
- **Shopee Help Center API**: the article JSON is flat. The text is in `content` (HTML), not under `data`. Article links inside it give the next IDs: the Coins expiry rule is article 80760.
- **Makro PRO flexi pages** (`/th/fp/<handle>`) keep their components in `props.pageProps._flexiPage.components`. Only the homepage uses `dehydratedState`.
  - Banner names carry the dates ("Makro Red Day (25 Nov - 1 Dec 26)").
  - An unknown handle answers either 404 or **307 → `/th/404`**. Probe a few with `curl -o /dev/null -w "%{http_code}"`, one at a time with `-m 40`: a batch of ~20 timed out the 2-minute tool limit.
  - Makro's CDN `date:` header shows the server's clock (GMT). At 00:10 Bangkok on the 1st the new month's pages weren't published, so **re-check Makro and UNIQLO later in the day**.
- **UNIQLO via r.jina.ai** still works one request at a time. The first try often returns the 378-byte "Access Denied", and the second (after 10–12 s) succeeds.
  - A curl timeout leaves no file; the retry loop should treat a missing file as a failure.
  - **`im.uniqlo.com` images return 403** to curl from the Hong Kong egress, and wsrv.nl returns 404 for them. Banner-only tiers need another egress or the user's screenshot.
  - The UNIQLO FAQ (`faq-th.uniqlo.com`) failed 5 times through r.jina.ai today.
  - Old event pages (`special-feature/12-12`) keep **last year's** content until UNIQLO republishes them. Check the year in the page title.
- **The household's ledgers identify store descriptors.** UNIQLO Central Chiangmai (Fa Ham, ex-Festival) posts as `UNIQLO-C.FESTIVAL CHIANGM…`, which leaves `UNIQLO-CENTRAL CHIANGMA…` as the likely Airport store. `UNIQLO THAILAND CO.,LT Pathum Wan` is the likely online-order shape. Map `card_ids` with `lib.cards.card_titles_by_id(lib.holders.resolve_holder(<name>).cards_ds)`.
- **truemoney.com retail pages** (`/makro-retail/`, via r.jina.ai) hold standing rules the promotion list doesn't show: the Coins rate, and which QR counts for promotions.
- **LINE Pay's notice board** (`pay-th.line.me/portal/th/customer/notice`, via r.jina.ai) carries wallet-limit and terms changes, while the promotions page stays empty.
- **grab.com/th** redirects `/th/pay/` to `/th/en/consumer/finance/pay/`. `/th/pay/paylater/` is a 404, so Grab has no Thai PayLater page.
