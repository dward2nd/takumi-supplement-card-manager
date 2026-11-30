---
tags: [catalogue-research, 2026-12]
researched: 2026-12-01
---

> **Research snapshot**: The 1 membership, the Central The 1 credit card, GO Wholesale's own deals and the network offers at Central Retail — December 2026 research. Read on **2026-12-01** from the official pages, for the December 2026 [[../../databases/promotion-catalogues|Promotion Catalogues]] pages (The 1, GO Wholesale, Makro, Shopee, UNIQLO, Shell, PTT, Caltex, PT, Bangchak, AIS Bill Payment). Hub: [[../index|catalogue research]] · lineage: [[../campaigns|campaigns]] · methods: [[../research-methods|research methods]] · last month: [[../2026-11/the1|November]].
> The raw dumps it mentions stayed in the session's scratchpad and weren't kept; every figure keeps its source URL. Nobody's points balance is recorded here (private).

# The 1 — December 2026 (ธ.ค. 69): membership, Central The 1 card, GO Wholesale, networks at Central Retail

Researcher: `the1`. Read 1 Dec 2026, ≈ 00:05–01:30 Bangkok time.

- **Card list**: `POST https://www.centralthe1card.com/gcspromotion` returned **191 promotions** (184 on 1 Nov; the code `SALA-Resorts-and-Spas-202506` is used twice). Each page is `https://www.centralthe1card.com/promotion?modalId=<code>`. Tier tables and SMS codes were read from the posters (`/getattachment/<guid>/…webp`).
- **GO Wholesale**: the WordPress list `/wp-json/wp/v2/promotions` (**250 items**, 240 on 1 Nov) and `/wp-json/wp/v2/e-catalogs`, both fetched from inside headless Chrome; `/store-location/` rendered headless.
- **Membership**: the1.co.th (the Nuxt bundle changed: `40c7dd4.js` is gone, the earn text now sits in `7095bb3.js` and reads the same), the banner JSON, Caltex's The 1 page, Thai web search.
- **Networks**: Visa Thailand's perks API (in-page fetch, 69 offers), UnionPay's Thai offer list. **Mastercard Priceless** was still on its maintenance page, **JCB**'s list didn't connect, and **central.co.th** redirected to a maintenance page (`ma.central.co.th`).

**Confidence labels**: **V** verified on the official page today · **R** my reading of official terms · **T** third-party only · **U** unverified.

**Central The 1 card registration**: SMS `<CODE> <16-digit card number>` to **081-278-2222**, or free in **UCHOOSE** (keyword given per item). Every code counts spend only **after** the confirmation SMS arrives. Supplement spend (Baiboon's REDZ supplement, and the friends' `[บัตรหลัก]` rows on Takumi's card) pools with Takumi's primary account, and cashback and bonus points land on the primary.

**Household fit**: REDZ (Mastercard) is Takumi's primary plus Baiboon's supplement; Nuta holds no Central The 1 card. The household's REDZ slips in late November (Chiang Mai cafés and restaurants, Tops, B2S, ฿25–393 each) are mostly **under ฿500**, the floor for T1 MILLION THANKS (§3.2). GO Wholesale's branches: **Chiang Mai** (ST2, 201 หมู่ 7 ต.สุเทพ อ.เมืองเชียงใหม่, 052-079-553), **Amata** (ST3, Chonburi, 033-265-255), South Pattaya (ST4) … and the new **Wang Hin** (ST15, 491 ถนนลาดพร้าววังหิน, Lat Phrao, Bangkok, 02-078-8015). Source: `centralfoodwholesale.co.th/store-location/` **V**.

---

## 1. Headline changes vs November

**New for December**
1. **T1 MILLION THANKS** (`t1-million-202612`, 1 Dec 2026 – 31 Jan 2027), the card's "1 million cards" year-end campaign, in two parts registered separately and again each month:
   - **Draw**: 1 right per ฿500 a slip; December's prize is 1,000,000 Royal Orchid Plus miles (`TROP`), January's 1,000,000 The 1 points (`TPOT`).
   - **Bonus points, monthly ladders, first 20,000 registrations a month**: **`INS1`** for Central Retail incl. **GO Wholesale** (+800 / 4,800 / 18,000 points at ฿10k / 30k / 75k a month across ≥ 2 store groups) and **`OUT1`** for restaurants, beauty & spa and **fuel stations except PTT Station** (+800 / 3,600 / 12,000 across ≥ 2 of the 3 categories; fuel counted up to ฿10,000 a month). §3.2. **Register today**: the 20,000 quotas open at 00:00 on the 1st.
2. **Central Black Friday `CBFD`** and **Robinson Black Friday `RPAYB`** (25 Nov – **7 Dec**): store coupon plus card cashback per slip (Central ฿100 / 350 / 1,200 / 2,500 at ฿3k / 10k / 30k / 50k; Robinson ฿50 / 300 / 800 / 2,500 at ฿2k / 10k / 20k / 50k). §3.3.
3. **GO Wholesale Wang Hin opening** (Bangkok only, 27 Nov – 13 Dec): Central The 1 card +฿100 in e-coupons on a ≥ ฿1,500 slip (twice); **any Thai Mastercard** GO voucher ฿100 / 300 / 1,500 at ฿2k / 4k / 15k (130 vouchers in all); The 1 burn 800 → ฿150 off ≥ ฿2,000 (to 31 Dec, Wang Hin only). §4.1.
4. **Power Buy points burn** renewed (`pwb-redeem-202611`, 6 Nov 2026 – 31 Jan 2027): Fri–Sun 20% (5,000 points → ฿1,000 off per ฿5,000 slip), Apple 15%, Mon–Thu 12.5%. §2.2.
5. **Central Embassy / Chidlom Season of Giving** (10 Nov – 4 Jan, Bangkok dining: `CE2`, `PL26`), **Central Beauty Bonus** (1 Nov – 14 Jan), **LUXE upgrade** round (1 Nov – 31 Jan), **Tops Prime Plus** 50% off (Dec, LUXE/Black only). Niche; listed in §3.6.

**Monthly codes rolled**
- **SE11 → SE12** (Shell ฿100 on one slip ≥ ฿100, first 1,500 a month) — the **last** month of the 2026 programme (1 Jan – 31 Dec 2026). **V** poster.
- **SO11 → SO12** (Starbucks / Boost ฿100 e-coupon, first 1,500 a month) — also the last month. **V** poster.

**Ended in November**
- **Krungsri × Central Retail `CRC`** (฿2,000 at ฿10,000, 1–30 Nov): no December round on GO's site today.
- **GWSE** (24 Nov), **RBS1** Robinson Season of Giving (24 Nov), Central App 11.11 (13 Nov), CDS79 (2 Nov), CMG The Biggest Sale (19–29 Nov), Dyson (30 Nov), GrabFood Mega Sale code (30 Nov).
- GO: 3rd-anniversary coupons (24 Nov), **Extra Point** 800 points at ฿8,000 (13–22 Nov), **The 1 GO FOOD ×2** fruit (1–30 Nov), **The 1 PAYDAY** November round (**23–30 Nov**, not 25 Nov – 1 Dec as guessed last month).
- **Caltex × The 1** (earn 1 point a litre; burn 800 → ฿100): Caltex's page still reads "VALID FROM: 1 January 2023 to 30 November 2026" and shows no renewal. Caltex launched its **own** programme, **เก็บดาว** (Kebdao app), on 19 Oct 2026: 1 star a litre, 8 stars → ฿1 off fuel (**T**, Naewna). No other fuel brand is a The 1 partner. §2.4.

**Continuing, unchanged**: GWS4 (to 31 Jan), GWNY hampers (to 5 Jan), PaySave II / EVT3 / TYE (to 28 Feb), CPN Year End (to 3 Jan), Super Burn Day (to 31 Dec), TOPS4 (to 31 Dec), Central App Monthly Q4 (to 31 Dec), Mastercard Friday (to **25 Dec**), GO Super Wednesday and Super Burn Weekend (to 27 Dec), PWB4 (to 6 Jan), TWD4 (to 7 Jan), CGT2 / Robinson Gift Card (to 15 Jan).

**T1 Invite** (Takumi's invitation-only ฿200 per whole ฿10,000, ≤ ฿400, 16 Nov – 15 Jan; `lib/bureau/central_invite.py`): **still not on any public page**. Not in the 191-item card list (full-text search for its wording and ladder), not on GO's site, not in a Thai web search. Its code stays unknown. **V** (absence)

---

## 2. The 1 membership (no Central The 1 card needed)

### 2.1 Earn and point value — unchanged

the1.co.th now ships a new bundle (`7095bb3.js`; `40c7dd4.js` returns 404), but its earn text reads the same as October's and November's: **1 point per ฿25** at Central, Robinson, Tops, Muji, B2S, SuperSports, Matsukiyo, CMG; **1 per ฿50** at Power Buy, Thai Watsadu, OfficeMate; **1 per ฿100 at GO** (member number linked to The 1, store and GO app). Standard burn **800 points = ฿100** (฿0.125 a point), from the app's "คูปองเงินสด The 1" text ("แลกเริ่มต้นที่ 800 คะแนน = 100 บาท"). **R**

Home banners (`/master/banner/json/th/banner.json`): Welcome coupons ฿2,000 on first app login, The 1 Exclusive upgrade, card-points transfer to The 1, Starbucks e-coupon for 800 points, Major ticket 1,290, SF ticket 1,490 — evergreen. **V**

### 2.2 Point burns in December

| Burn | Rate | ฿ a point | Where / who | Period | Limits | Conf. |
|---|---|---|---|---|---|---|
| **GO Super Wednesday** | 800 → ฿200 off a receipt ≥ ฿2,500 | **0.25** | GO, any member linked to The 1 | **Wednesdays 2, 9, 16, 23 Dec** (programme 7 Jan – 27 Dec; claim Wed, use Wed–Sun) | 300 rights a round, 1 per member | V GO `the1-super-wednesday` |
| **GO Super Burn Weekend** | 1,000 → ฿200 off ≥ ฿2,500 | 0.20 | GO member | Fri–Sun, 4 Sep – **27 Dec** | 300 a round, 1 per member | V GO WordPress `the1-super-burn-weekend` (modified 28 Sep) |
| **GO Wang Hin opening** | 800 → ฿150 off ≥ ฿2,000 | 0.1875 | **GO Wang Hin (Bangkok) only** | 27 Nov – 31 Dec | 8,000 rights; ≤ 4 coupons a member; 1 a receipt | V GO `the1-gopwanghin` |
| GO The 1 Exclusive coupon | ฿300 off ≥ ฿12,000 (no points) | — | The 1 Exclusive only | all 2026 | 1,000 a month | V GO `the1-exclusive` |
| GO The 1 PAYDAY | 1,500 → ฿400 off ≥ ฿4,500 | 0.267 | GO member, all branches | Nov round **23–30 Nov** ended; **December round not posted** | 1,000 rights, 1 per member | V (Nov) |
| **Central & Robinson Super Burn Day** (card) | points = purchase → **20% off Sat–Sun, 13% other days**; 800–10,000 points a slip | **0.20 / 0.13** | **Central The 1 card only**, Central and Robinson stores incl. KIS, UCHOOSE QR; not Chat & Shop (2C2P), Robinson LIVE, Central App, Muji, gift cards, Central Embassy / U-Tapao / Village | 1 Nov – **31 Dec** | balance paid with the card; not with another card points-burn offer | V `?modalId=cen-rbs-202611` |
| **Power Buy redeem** (card, renewed) | Fri–Sun in store: **5,000 points → ฿1,000 off per ฿5,000 slip (20%)**, 2 rights per member for the campaign (≤ ฿2,000), 1,200 in all; **Apple** 5,000 → ฿750 (15%), 10 rights (≤ ฿7,500), 1,500 in all; **Mon–Thu 12.5%** (points = purchase) | 0.20 / 0.15 / 0.125 | T1 card, primary only, Power Buy stores (not online or Power Buy events) | **6 Nov 2026 – 31 Jan 2027** | only one card points-burn offer at a time | V `?modalId=pwb-redeem-202611` |
| SuperSports redeem (card) | points = purchase → 13–18% | 0.13–0.18 | T1 card | to 31 Dec | | V `ssp-202610` |
| OfficeMate redeem (card) | 12.5% | 0.125 | T1 primary | to 31 Dec | | V `ofm-store-online-202605` |
| ~~Caltex at the pump~~ | 800 → ฿100 off fuel | 0.125 | — | **ended 30 Nov** | | V caltex.com (end date) |

**Takeaway**: GO's Wednesday burn (800 → ฿200, ฿0.25 a point) is the best December burn for the household's points; Super Burn Day pays ฿0.20 on Central / Robinson weekend slips. Last year GO ran a New Year burn (1,000 → ฿200 off ≥ ฿2,500, 1–8 Jan 2026, `the1-new-year`) after Super Wednesday ended; expect a January equivalent (**U**).

### 2.3 Member deals (no card)

- **GO fresh-vegetable coupon** (25 Nov – **8 Dec**): ≥ ฿300 of listed vegetables per receipt → ฿90 coupon; **14 per member** over the round. **V** GO `fresh-vegetable-coupon`.
- **GO e-catalogue "Season of GIVING 2027"** (bi-weekly, 25 Nov – 8 Dec) and the hamper catalogue (28 Oct – 5 Jan); **"เครื่องปรุง ราคาสุดคุ้ม"** seasoning prices (25 Nov – 22 Dec); **Wang Hin one-day deals** (27–30 Nov) and 7-day opening prices (27 Nov – 3 Dec). Prices, not payment offers. **V**
- **The 1 Exclusive "Extra Point Day"** (card + The 1 Exclusive status, register in the The 1 APP each month, to 31 Dec): ×4 points per ฿25 at Central Retail incl. GO, + ×2 on one chosen day a month (≤ 500 extra points a month, 4,000 rights a month). **V** `?modalId=extra-point-day-202605`. Whether Takumi has The 1 Exclusive status is unknown here.
- **No member-wide December point event** (Point Festival, 12.12 double points, bank-transfer bonus) was found. The 1 Point Festival 2026 ran in September (**T**, Marketeer / Marketing Oops). The app's own feed isn't public. **U**
- **AIS**: AIS Points ↔ The 1 transfers in the myAIS and The 1 apps exist per a mitihoon.com article (**T**, undated; Cloudflare blocked the page). No December AIS × The 1 offer found. The AIS shop at Central Mahachai is the only AIS store on T1 MILLION's plaza-shop list.

### 2.4 Fuel partners: Caltex, Shell, PTT, Bangchak, PT

- **Caltex × The 1 ended 30 Nov 2026** (caltex.com still prints "VALID FROM: 1 January 2023 to 30 November 2026" with no renewal; Caltex's rewards hub lists only Promotions, The 1 and StarCash). **V**
- Its **successor is Caltex's own loyalty app, "เก็บดาว" (Kebdao)**, launched 19 Oct 2026: **1 star per litre; 8 stars → ฿1 off fuel**; stars also buy coupons and partner rewards; existing members sign up with the same phone number and "transfer eligible points". Caltex: 700,000+ members, 530+ stations, target 1.5 million members by 2030. **T** (Naewna, 19 Oct 2026). Whether The 1 points can move into Kebdao isn't stated. For the Caltex (X) page.
- the1.co.th still names Caltex as a The 1 BIZ partner and success story (stale marketing text). **V**
- **Shell, PTT, Bangchak, PT**: no The 1 tie found (the1.co.th bundle, Thai search). On the **card** side: Shell has SE12 (§3.4), PTT Station has PaySave II and is **excluded** from T1 MILLION's fuel category; Shell, Caltex, Bangchak and PT stations all count toward T1 MILLION `OUT1`. **R**

---

## 3. Central The 1 credit card (General Card Services / Krungsri Consumer)

### 3.1 GO Wholesale (card)

| Item | Mechanic | Caps | Register | Period | Conf. |
|---|---|---|---|---|---|
| **GWS4** | per slip, in store and GO app, full pay and installments after discounts: **฿3,000–7,499 → ฿35; ฿7,500–29,999 → ฿95; ฿30,000–119,999 → ฿400; every ฿120,000 → ฿1,800** | ฿9,000 a slip per primary account a month; **฿27,000 a campaign** | **`GWS4` → 081-278-2222** or UCHOOSE, by the spend day | 1 Nov 2026 – **31 Jan 2027** (GO's title still says "1 ม.ค. 2570"; body and card site 31 Jan) | V `?modalId=go-wholesale-202611`; GO `t1-cashback-27000-nov26` |
| **T1 points at GO** | **10 points per ฿100 a slip** = 9 from the card (supplement's go to the primary's The 1) + 1 from the GO member number | — | — | ongoing (GO page `the1-creditcard-point` says to 31 Dec 2026) | V |
| **T1 MILLION `INS1`** | GO and GO online are store group 5 of 13; needs ≥ 2 groups in the month, slips ≥ ฿500 | +800 / 4,800 / 18,000 points at ฿10k / 30k / 75k a month | **`INS1`** (Dec) / `INS2` (Jan), first 20,000 a month | 1 Dec 2026 – 31 Jan 2027 | V §3.2; GO re-post `t1-million-promotion-dec26` |
| **GWNY** (New Year baskets) | per slip, only hampers / chicken essence / bird's nest: ฿3,000–5,999 → GO ฿200 off + **฿40**; ฿6,000–9,999 → ฿500 + **฿100**; ฿10,000–29,999 → ฿1,100 + **฿200**; ฿30,000–59,999 → ฿3,900 + **฿700**; ≥ ฿60,000 → ฿9,000 + **฿1,600** | card cashback ≤ ฿8,000 per primary account, within 60 days after the end | **`GWNY`** → 081-278-2222 / UCHOOSE | 28 Oct 2026 – **5 Jan 2027** | V `?modalId=go-wholesale-new-202610` |
| **Wang Hin opening** (`gop-new-store-202611`) | GWS4's ladder **plus ฿100 in e-coupons** (GO ฿50 + card ฿50) on a slip ≥ ฿1,500, collected in GO online | **2 coupons per primary account** over the round | GWS4 for the cashback; coupon terms on GO's page | **27 Nov – 13 Dec**, **GO Wang Hin only** | V poster + GO `ct1-gop-gws-wanghin` |
| 0% for 3 months | participating items, ≥ ฿1,500 a slip | | | ongoing | V |
| Card sign-up | GO e-coupons up to ฿5,500 | | | 1 Nov 2026 – 31 Jan 2027 | V GO `signup-ct1-gws-nov26` (new applicants only) |

- **Exclusions (GWS4 / GWNY / Wang Hin)**: tenant shops, restaurants, mail order, commercial buying, non-EDC transactions, **every e-wallet**. No "not combinable" line in any of them, nor in T1 MILLION. **R**
- **Crediting**: GWS4 within 7 days of the merchant's billing (shown on the next statement). **V**
- **GWSE ended 24 Nov.** Last year GO ran a last-week bonus (`the1-last7days-dec25`, 25–31 Dec 2025: +฿5,000 per ฿500,000 accumulated, code `GO7`) and a ×20 points campaign (`the1xcrc-yearend-dec25`); nothing like either is posted for December 2026 yet. **V** (absence) / pattern **U**.

### 3.2 T1 MILLION THANKS (`t1-million-202612`, new, 1 Dec 2026 – 31 Jan 2027)

"ฉลองล้านบัตร … CELEBRATE THE MILLION". Cards: REDZ, LUXE, Black, The Black. **V** `?modalId=t1-million-202612` (T&C text + poster `T1MillionThanks_Online-T1_DM1024px-(1).webp`); GO re-post `t1-million-promotion-dec26`.

**Part 1 — monthly draw** (primary card registers; supplement spend counts for the primary's rights):
- **1 right per ฿500 a slip** after all discounts, rounded down (฿536 → 1 right); a slip **≥ ฿50,000 gets +500 rights** (×5). ≤ 10,000 rights per primary account a month. Any merchant, full pay and installments except 3-month split pay. Each month's spend counts for that month's draw only (by transaction date; the merchant must bill within 15 days after the month).
- **December**: register **`TROP <16 digits>` → 081-278-2222**, or UCHOOSE search **`THANKS`**, from 00:00 on 1 Dec, **no registration limit**. Prizes: 1 × **1,000,000 Royal Orchid Plus miles** (valued ฿1.2 million), 50 × 10,000 miles (฿12,000 each). The winner must be (or become) an ROP member under the primary cardholder's name.
- **January**: **`TPOT <16>`** → 081-278-2222 / UCHOOSE `THANKS`, from 1 Jan: 1 × **1,000,000 The 1 points** (฿125,000), 50 × 10,000 points (฿1,250).
- New cardholders approved 1 Dec – 31 Jan with ≥ 1 transaction: +500 rights, no registration.
- Winners announced by **15 Mar 2027** (website, Facebook, SMS/email); confirm by 31 Mar; prizes by 20 Apr 2027. 5% withholding tax on prizes ≥ ฿1,000, charged to the card account. Draw licence 2612/2569 (Nonthaburi).

**Part 2 — bonus points, no draw** (monthly; slips **≥ ฿500**, full pay and installments except 3-month split pay; supplement spend pools with the primary; points to the primary **within 10 days after each month**, only for billed transactions):

| Monthly spend in the group | **Central Retail** — register **`INS1`** (Dec) / **`INS2`** (Jan) | **Outside Central** — register **`OUT1`** (Dec) / **`OUT2`** (Jan) |
|---|---|---|
| Needs | ≥ **2 of 13** store groups in the month | ≥ **2 of 3** categories in the month |
| ฿10,000–29,999 | **+800 points** (≈ up to ×6 with the card's own points) | **+800** (≈ ×3) |
| ฿30,000–74,999 | **+4,800** (≈ ×8) | **+3,600** (≈ ×4) |
| ≥ ฿75,000 | **+18,000** (≈ ×10) | **+12,000** (≈ ×5) |
| Quota | first **20,000** successful registrations a month | first **20,000** a month |

- **SMS**: `INS1 <16 digits>` / `OUT1 <16 digits>` → **081-278-2222**, or UCHOOSE search `INS` / `OUT`. Registration opens **00:00 on the 1st of each month**; the two groups and the two months are registered separately.
- **Central Retail's 13 groups**: (1) Central dept stores, Central App, Chat & Shop 1425, Facebook, Personal Shopper; (2) Robinson incl. Chat & Shop, Facebook Live; (3) SuperSports + CRC Sports brands; (4) Tops, Tops Daily, Food Hall, Fine Food, Tops Care, Tops Vita, Matsukiyo, Tops Online, PET 'N ME; (5) **GO Wholesale + GO online**; (6) Thai Watsadu, BnB Home (+ online); (7) Auto1; (8) Muji; (9) Power Buy incl. events and online; (10) OfficeMate (+ online, 1281); (11) B2S (+ online); (12) CMG plaza brands (Paul Smith, Polo Ralph Lauren, Armani Exchange, MLB, Calvin Klein, Tommy Hilfiger, G2000, Guess, John Henry, Wrangler, Lee, Skechers, Outlet24); (13) The 1 shops in Central-mall plaza zones (4-page list `g13.pdf`; includes shops at Central Chiangmai, Central Festival Chiangmai and Central Chiangmai Airport; **UNIQLO is not on it**). UCHOOSE QR counts; gift cards and other wallets don't.
- **Outside Central's 3 categories** (as Mastercard codes the merchant): restaurants **MCC 5812, 5813, 5814, 5811, 5462** except hotel restaurants; beauty & spa **MCC 7297, 7230, 7298, 7299, 7273, 8351, 5977, 8011** except CMG plaza shops; **fuel stations taking part, except PTT Station**, fuel counted **up to ฿10,000 a month**.
- **Value at ฿0.125 a point**: +800 ≈ ฿100 on ฿10,000 (1%); +4,800 ≈ ฿600 on ฿30,000 (2%); +18,000 ≈ ฿2,250 on ฿75,000 (3%); OUT +3,600 ≈ ฿450 on ฿30,000 (1.5%); +12,000 ≈ ฿1,500 on ฿75,000 (2%). At GO's ฿0.25 Wednesday burn, double these. **R**
- **Fuel (for the Shell, Caltex, Bangchak and PT pages)**: a REDZ fill at those stations counts toward `OUT1` (≤ ฿10,000 a month), but only with spend in restaurants or beauty in the same month, and only from ฿10,000 in total. PTT Station doesn't count. Which stations "take part" isn't listed. **R**

### 3.3 Department stores, malls, Tops (Chiang Mai: Central Chiangmai, Central Festival Chiangmai, Central Chiangmai Airport + Robinson)

- **Central Black Friday `CBFD`** (**25 Nov – 7 Dec**, all Central stores, Chat & Shop, Central Live; card + Central The 1 First Choice):
  - Per day, store coupon on participating goods: ฿3,000 → ฿100; ฿10,000 → ฿700; ฿30,000 → ฿2,400; ฿50,000 → ฿5,000 (The 1 Exclusive ฿5,500).
  - **Card cashback per slip**: **฿3,000 → ฿100; ฿10,000 → ฿350; ฿30,000 → ฿1,200; ≥ ฿50,000 → ฿2,500**. ≤ ฿2,500 a slip, ≤ ฿25,000 per primary account; credited within 3 days of billing.
  - LUXE / Black / The Black only: +฿2,000 once at a ≥ ฿50,000 slip.
  - Register **`CBFD <16>` → 081-278-2222** (First Choice → 061-404-5555) or UCHOOSE, on the spend day. Full pay only for the credit card (no 0% plans); excludes Central Embassy, U-Tapao, Village, Central App, Muji, gift cards, other wallets. **V** `?modalId=cen-black-friday-202611` (poster + T&C)
- **Robinson Black Friday `RPAYB`** (**25 Nov – 7 Dec**, all Robinson incl. Chat & Shop, Robinson LIVE):
  - Store coupon per day ฿100 / 600 / 1,700 / 5,000 + **card cashback per slip ฿2,000 → ฿50; ฿10,000 → ฿300; ฿20,000 → ฿800; ≥ ฿50,000 → ฿2,500**. ≤ ฿2,500 a slip, ≤ ฿25,000 an account; credited within 3 days of billing.
  - 27–29 Nov only: +5,000 + 5,000 points on a ≥ ฿10,000 slip (400 rights) — over.
  - Register **`RPAYB <16>` → 081-278-2222** (First Choice 061-404-5555) or UCHOOSE, on the day. **V** `?modalId=rbs-black-friday-202611`
- **CPN Year End** continues (30 Oct 2026 – **3 Jan 2027**, plaza zone of every Central mall incl. the three Chiang Mai ones): per slip ฿5,000–9,999 → ฿100; ฿10,000–49,999 → ฿300; ≥ ฿50,000 → ฿2,000, full pay; register receipt + slip + card at the mall counter **the same day**; supplements get their own quota. Excludes Central Retail shops, CMG and REV plaza brands, gold, gift cards, e-wallets, Atome/Pace, app payments; "choose one promotion if several overlap". **UNIQLO isn't excluded**, so a ≥ ฿5,000 UNIQLO slip in a Central mall's plaza zone should qualify (for the UNIQLO page). **V** `?modalId=cpn-year-202610` / **R** (UNIQLO)
- **CPN plaza ×3 (REDZ; ×4 LUXE/Black)** continues to 31 Dec, ≤ ฿300,000 a month. **V** `cpn-x3-202308`
- **TOPS4** continues to **31 Dec** (its ฿300 bonus needs ≥ ฿3,000 in each of Oct, Nov and Dec). **Central App Monthly Q4** to 31 Dec. **V**
- **Season of Giving, Central Embassy / Chidlom** (10 Nov 2026 – 4 Jan 2027, Bangkok): Embassy restaurants ฿100 / ฿400 dining voucher at ฿2,000 / 5,000 a slip + T1 card ฿200 cashback (600 rights a month), UCHOOSE `CE2`; Public Lane & Public Market ฿100 at ≥ ฿1,000 (500 a month), `PL26`; Sat–Sun ≥ ฿3,000 a day → ฿300 Central gift card. **V** poster `season-of-giving-202611`; the Embassy and Chidlom items (`ce-season-of-giving-202611`, `chidlom-season-202612`) are listed with the same dates, posters not read
- No **Robinson Payday** or Central Midnight Sale round for December yet; RPAY10 (Oct) and RBS1 (Nov) are gone. **V** (absence)

### 3.4 Fuel and EV — for the Shell, PTT, Caltex, PT and Bangchak pages

| Item | Mechanic | Caps | Register | Period | Conf. |
|---|---|---|---|---|---|
| **SE12 — Shell** | full-pay fuel slip **≥ ฿100 at any Shell station** (Mastercard fuel category) **→ ฿100** cashback; slips can't be added up | **1 slip per primary account a month**; **first 1,500 successful registrants a month**; counts only after the confirmation | **`SE12 <16>` → 081-278-2222**, or UCHOOSE search **`SHL`**; opens **1 Dec** | **December 2026** — the programme runs 1 Jan – **31 Dec 2026**; a 2027 programme isn't published | V `?modalId=shell-2026` (poster lists SE1–SE12) |
| **PaySave II — PTT Station** | **5% on a fill ≥ ฿1,000** | **฿50 a slip a day, ฿100 a month** | once, UCHOOSE `SAVE` (T&C also says SMS, no number) | 1 Nov 2026 – 28 Feb 2027 | V `?modalId=ksc-202610` (unchanged) |
| PaySave II — part 2 | ฿500 a month at ≥ ฿50,000 across ≥ 2 PaySave categories (PTT counts ≤ ฿10,000) | ฿2,000 a campaign | same | same | V |
| **T1 MILLION `OUT1`** | fuel at participating stations **except PTT Station**, ≤ ฿10,000 a month, + restaurants / beauty: +800 / 3,600 / 12,000 points at ฿10k / 30k / 75k | first 20,000 registrations a month | `OUT1 <16>` → 081-278-2222 | Dec (`OUT2` Jan) | V §3.2 |
| **EVT3 — EV charging** | MCC 5552 or EA Anywhere, Elexa, evolt, **EV Station PluZ**, ONION, Sharge: ฿1,000–1,999 → ฿50; ฿2,000–2,999 → ฿100; ≥ ฿3,000 → ฿150 a month | ฿600 a campaign | `EVT3` → 081-278-2222 / UCHOOSE | 1 Nov 2026 – 28 Feb 2027 | V `?modalId=ev-station-202611` |
| REDZ base points at fuel | 1 per ฿25; petrol MCCs counted to ฿50,000 a month | | | | R (Oct REDZ terms) |

- Nothing names **Caltex, Bangchak or PT** on the card site; they enter only through T1 MILLION's fuel category. **V** (full-text search)
- **The household's fills (฿450–800) don't reach PaySave II's ฿1,000**; SE12 pays ฿100 on any fill ≥ ฿100 if registered among the first 1,500.

### 3.5 Shopee, Makro, UNIQLO, AIS (card)

- **Shopee**: no Central The 1 promotion; "Shopee" appears only in exclusions (ShopeePay) across the 191 items. **V**
- **TYE** online ladder continues (1 Nov 2026 – 28 Feb 2027): ≥ 5 shops a month; ฿15,000–49,999 → ฿100; ฿50,000–99,999 → ฿350; ฿100,000–199,999 → ฿850; ≥ ฿200,000 → ฿2,000; ≤ ฿2,000 a month, ฿8,000 a campaign; credited within 90 days. Excludes installments, foreign currency, gold, insurance, transit except Grab, 7-11, TrueMoney Lotus's/Makro, **Makro online and QR at Makro**, MCC 6540 top-ups, easyBills, every Central Group channel, travel, beauty & spa, **fuel**. Register **`TYE` → 081-278-2222**. Whether Shopee counts as a participating online shop isn't stated. **V** `?modalId=shop-t1-202611` / **U** (Shopee)
- **Makro**: nothing for the card (and no REDZ points at Makro since 1 Nov). **V**
- **UNIQLO**: no card promotion; CPN Year End's plaza-zone ฿100 / 300 / 2,000 should apply (§3.3, **R**). Not in T1 MILLION's group-13 list. **V**
- **AIS**: no card promotion. **V**

### 3.6 Other card items (brief)

- **Mastercard Friday** continues to **25 Dec** (§5). **Starbucks SO12**: ≥ ฿100 at participating Starbucks / Boost (incl. Central Chiangmai and Chiang Mai Airport) → ฿100 e-coupon, first 1,500 a month, `SO12 <16>` → 081-278-2222 or UCHOOSE `SBO`; last month of the 2026 programme. **V** `?modalId=starbucks-boot-juice-bar-202601`
- **PWB4** Power Buy (to 6 Jan), **TWD4** Thai Watsadu (to 7 Jan), **CGT2** / Robinson Gift Card Big Bonus (to 15 Jan; codes only on posters), **Central Beauty Bonus** (1 Nov – 14 Jan), **Robinson Beauty** (to 14 Jan), **LUXE upgrade** (1 Nov – 31 Jan), **Tops Prime Plus** 50% off the 6- and 12-month packages (Dec, LUXE/Black/The Black only), **43rd Moto Expo** (1–13 Dec), Thai Watsadu / Auto1 Rangsit openings (to 6 Dec), Phyathai Health Festival (24 Nov – 13 Dec), Emirates (18 Nov – 28 Feb). **V** (dates from today's list)
- **Ending 31 Dec**: TOPS4, Central App Monthly Q4, Super Burn Day, Extra Point Day, SuperSports Q4, OfficeMate, B2S, Matsukiyo, Muji, good goods, Grab, iberry, LINE MAN, Thai Ticket Major, Shell, Starbucks, CPN plaza ×3. **V**

---

## 4. GO Wholesale (page **G**)

### 4.1 GO's own and The 1 member items

- **Burns**: Super Wednesday 800 → ฿200 (Wed 2, 9, 16, 23 Dec), Super Burn Weekend 1,000 → ฿200 (to 27 Dec), Exclusive ฿300, Wang Hin 800 → ฿150 (Wang Hin only), **PAYDAY not posted for December** (Nov ran 23–30 Nov). See §2.2. **V**
- **Fresh-vegetable ฿90 coupon** to 8 Dec (14 per member); bi-weekly catalogue 25 Nov – 8 Dec; seasonings to 22 Dec. **V**
- **Wang Hin opening, any Thai Mastercard** (credit, debit or prepaid; `mastercard-gop-gws-wanghin`, 27 Nov – 13 Dec, **Wang Hin store only**): per slip ฿2,000–3,999 → **GO voucher ฿100**; ฿4,000–14,999 → **฿300**; ≥ ฿15,000 → **฿1,500**. 1 right per cardholder for the campaign; **130 vouchers in all** (100 × ฿100, 25 × ฿300, 5 × ฿1,500), first come; claim at the customer-service desk the same day with the card and slip. **V** GO page.
- Members earn 1 point per ฿100 in store and in the GO app. **V**

### 4.2 Central The 1 card at GO

See §3.1: **GWS4**, **10 points per ฿100**, **T1 MILLION `INS1`** (GO is one of the 13 groups), **GWNY** hampers, Wang Hin +฿100, Mastercard Friday (REDZ is a Mastercard).

### 4.3 Bank promotions GO re-posts (cross-check for the bank researchers)

GO's bank hub (`/promotion/partnership-banking/`, modified 26 Nov) links these; **no new December bank campaign is posted yet** (on 1 Nov GO had Krungsri and KBank's November campaigns up before the banks).

| Bank / code | Mechanic at GO | Caps | Register | Period | Conf. |
|---|---|---|---|---|---|
| **Krungsri SU1** (GO + GO app + Tops) | per slip ฿1,500–4,999 → ฿30; ฿5,000–11,999 → ฿110; ≥ ฿12,000 → ฿250 | ฿250 a month per primary account | UCHOOSE (once) | 1 Nov 2026 – 31 Jan 2027 | V GO `kcc-cashback-nov26` (continues) |
| **Krungsri SU2** | ≥ ฿50,000 a month → ฿500 | first 1,200 a month | UCHOOSE | same | V |
| Krungsri **GOH** (hampers) | ≥ ฿10,000 → ฿100 (50 rights); ≥ ฿30,000 → ฿400 (50 rights) | | UCHOOSE `GOH` | 28 Oct 2026 – 5 Jan 2027 | V GO `kcc-hamper-oct26`; also krungsricard.com `go-wholesale-hamper` |
| Krungsri **CRC** | ≥ ฿10,000 at Central Retail stores → ฿2,000 | first 2,200 | SMS `CRC` → 081-927-9999 | **ended 30 Nov**; no December round on GO or krungsricard.com | V (absence) |
| **KBank TSU** | supermarkets monthly ฿5,000–14,999 → ฿75; ฿15,000–29,999 → ฿300; ฿30,000–49,999 → ฿700; ≥ ฿50,000 → ฿1,250; Makro/Makro PRO out | ฿1,250 a month, ฿5,000 a campaign | `TSU <last 12>` → 4545888 / K PLUS | 1 Nov 2026 – 28 Feb 2027 | V GO `kbank-cashback-nov26` (continues) |
| KBank 0% 3 months | appliances and household goods | | | 1 Jul – **31 Dec** | V GO `kbank-installment0-jul26` |
| **CardX HY1** (SCB CardX, SCB WEALTH by CardX) | supermarkets / hypermarkets per slip ฿3,000–9,999 → ฿40; ฿10,000–29,999 → ฿200; ≥ ฿30,000 → ฿720 | ฿1,440 a month, ฿4,320 a person | once: CardX App/web or **`HY1 <last 12>` → 4545777** (CardX FLEX: `FHY`) | 1 Oct – **31 Dec** | V GO `scb-cashback-oct26`; credited within 60 days after the end |
| **ttb BGO** | hypermarkets, per-slip ladder from ฿3,000 (table in GO's image `ttb-table-1.png`) | ฿1,500 a person (all cards) | once: ttb touch or **`BGO <last 12>` → 4899777** (Reserve Infinite automatic) | 1 Oct – **31 Dec** | V GO `ttb-cashback-oct26`; e-wallets excluded; within 60 days after the end |
| UOB **SPW592** | up to ฿900 at supermarkets | | | 1 Jul – **31 Dec** | V (GO list; household not registered) |
| AEON **NTW1** | up to ฿340 a cycle | | | 11 Jul 2026 – 10 Mar 2027 | V GO `aeon-cashback-jul26` |
| KTC points → 13% cashback | | | | 1 Aug – **31 Dec** | V GO `ktc-cashredeem13-aug26` |
| KTC points → 0% 3 months | | | | 16 Feb 2026 – 31 Jan 2027 | V GO `ktc-installment0-feb26` |
| Visa × CRC ฿500 · KTC Visa ฿750 | — | | | ended 31 Oct (still linked from GO's hub) | V |

### 4.4 GO effective rates with REDZ in December (point value ฿0.125; ฿0.25 at a Wednesday burn)

| Slip | GWS4 | Card + member points (10 / ฿100) | Total | + INS1 if the month's Central Retail spend reaches the step in ≥ 2 groups |
|---|---|---|---|---|
| ฿3,000 | ฿35 (1.17%) | 300 ≈ ฿37.5 (1.25%) | ≈ 2.4% | — (below ฿10,000) |
| ฿10,000 | ฿95 (0.95%) | 1,000 ≈ ฿125 | ≈ 2.2% | +800 ≈ ฿100 → ≈ 3.2% |
| ฿30,000 | ฿400 (1.33%) | 3,000 ≈ ฿375 | ≈ 2.6% | +4,800 ≈ ฿600 → ≈ 4.6% |

Plus **Mastercard Friday ฿100** on any slip ≥ ฿1,000 (Fridays 4, 11, 18, 25 Dec; 1 per GO member number), and a draw right per ฿500 under `TROP`. At the ฿0.25 burn, the points columns double. **R**

---

## 5. Card networks at Central Retail

| Offer | Mechanic | Period | Status | Conf. |
|---|---|---|---|---|
| **Central Retail × Mastercard Friday** | ฿100 e-coupon from the The 1 app (Central App code PMC261) on ≥ ฿1,000 after store discounts, paid in full with any Thai-issued Mastercard; use the same Friday 08:00–22:00; 1 a week in weeks 1 and 4–5, 2 a week in weeks 2–3; 3,350 / 5,230 coupons a week; name must match the The 1 account; **1 per GO member number** at GO | 2 Jan – **25 Dec 2026**; **Dec Fridays 4, 11, 18, 25** | last month | V `?modalId=cen-retail-202601` |
| **Mastercard at GO Wang Hin** | GO voucher ฿100 / 300 / 1,500 at ฿2k / 4k / 15k a slip, 130 in all | 27 Nov – 13 Dec | new, Bangkok only | V §4.1 |
| Visa × Central Retail | — | — | **no offer**: Visa's perks API lists 69 offers today, none at Central Retail, Tops, GO, Makro, Shopee, UNIQLO, AIS or a fuel brand | V |
| UnionPay | no Central Retail offer in UnionPay's Thai list (17 items). New since November: **"Get 10% Off With UnionPay QR Code or WeChat Pay QR Code Payments"** at Thai local e-wallets (`261120113179`, for the networks researcher). The QR 6% items now listed are `260723112622` / `…623` (Nov was `…621`). Whether Central Retail stores accept UnionPay QR is still unconfirmed | | — | V (list) / U (acceptance) |
| JCB | list didn't connect (curl `000`) | | not read | — |
| Mastercard Priceless | still the maintenance page | | not read | — |

**Household Mastercards for Friday**: REDZ, KTC Mastercard, AEON World Mastercard, Krungsri Lady, Krungsri NOW, UOB One / UOB World (`5432…`).

---

## 6. What needs registering today (1 Dec) and first-N quotas

| Code | Card | Where | Quota | How |
|---|---|---|---|---|
| **INS1** | REDZ | Central Retail incl. GO, Tops (≥ 2 groups) | **first 20,000 a month**, opened 00:00 today | `INS1 <16>` → 081-278-2222 / UCHOOSE `INS` |
| **OUT1** | REDZ | restaurants, beauty, fuel except PTT Station (≥ 2 categories) | **first 20,000 a month** | `OUT1 <16>` → 081-278-2222 / UCHOOSE `OUT` |
| **TROP** | REDZ (primary) | any merchant, ≥ ฿500 slips → ROP-miles draw | none | `TROP <16>` → 081-278-2222 / UCHOOSE `THANKS` |
| **SE12** | REDZ | Shell | **first 1,500 a month** | `SE12 <16>` → 081-278-2222 / UCHOOSE `SHL` |
| **SO12** | REDZ | Starbucks / Boost | **first 1,500 a month** | `SO12 <16>` → 081-278-2222 / UCHOOSE `SBO` |
| CBFD · RPAYB | REDZ | Central · Robinson (to 7 Dec) | none | on the spend day, 081-278-2222 |
| GWS4 · GWNY · PaySave II · EVT3 · TYE | REDZ | already registered in Nov if used (once per campaign) | — | — |
| GO Super Wednesday | The 1 member | GO | 300 a round | The 1 app, Wednesdays 2/9/16/23 Dec |

---

## 7. What ends in December / announced for January

- **Ends in December**: Wang Hin opening (13 Dec) · Black Friday CBFD / RPAYB (7 Dec) · fresh-veg coupon (8 Dec) · Moto Expo, Phyathai (13 Dec) · **Mastercard Friday (25 Dec)** · GO Super Wednesday and Super Burn Weekend (27 Dec) · **31 Dec**: Shell SE-programme, Starbucks SO-programme, TOPS4 (+฿300 bonus), Central App Monthly Q4, Super Burn Day, Extra Point Day, CPN plaza ×3, SuperSports / OfficeMate / B2S / Matsukiyo / Muji / good goods, KBank 0% at GO, CardX HY1, ttb BGO, UOB SPW592, KTC 13% at GO; Wang Hin The 1 burn.
- **Announced for January**: T1 MILLION continues with **`INS2` / `OUT2`** (first 20,000 each, from 00:00 on 1 Jan) and **`TPOT`** (1,000,000 The 1 points draw). GWNY and Krungsri GOH end **5 Jan**, CPN Year End **3 Jan**, Season of Giving **4 Jan**, PWB4 6 Jan, TWD4 7 Jan, Central / Robinson Beauty 14 Jan, CGT2 / Robinson Gift Card and **T1 Invite 15 Jan**, GWS4 / Krungsri SU1–SU2 / LUXE upgrade / Power Buy redeem **31 Jan**; PaySave II, EVT3, TYE, KBank TSU 28 Feb.
- **Not yet published**: a **2027 Shell** programme (SE1 for January) and **2027 Starbucks** programme; GO's December PAYDAY; any GO year-end card bonus like last year's `GO7` (25–31 Dec 2025); a Robinson Payday / Central sale for mid-December; any December Krungsri × Central Retail round.

---

## 8. Not found / couldn't read

1. **GO The 1 PAYDAY for December** — not posted (rounds: 25 Sep – 1 Oct, 25–31 Oct, 23–30 Nov). By pattern, ≈ 23–31 Dec. **U**
2. **The 1 member-wide December event** — none found; the app's content isn't public. Tried the1.co.th (banner JSON, new bundle), Thai search. **U**
3. **Caltex × The 1 renewal** — none; the Caltex side moved to **เก็บดาว** (news only, **T**). Whether The 1 points transfer to Kebdao isn't stated.
4. **T1 Invite** — still invitation-only; no public page or code.
5. **central.co.th** redirected to a maintenance page (`ma.central.co.th`), so Robinson / Central store-side December events weren't read from the merchant.
6. **Mastercard Priceless** (maintenance) and **JCB** (no connection) — unread.
7. Which **fuel stations "take part"** in T1 MILLION's fuel category; whether **TYE counts Shopee**; whether Central Retail stores accept **UnionPay QR**.
8. **PaySave II SMS number** (T&C says SMS, prints none); **CGT2 / Robinson Gift Card** and **Central Beauty Bonus** codes (posters not read).
9. **AIS Points ↔ The 1** transfer rate — only a Cloudflare-blocked mitihoon.com article. **T/U**

---

## Lineage for campaigns.md

Pages: **M** Makro · **G** GO Wholesale · **S** Shopee · **T** The 1 · **U** UNIQLO · **F** Shell · **P** PTT · **B** AIS Bill Payment · **D** Bangchak · **X** Caltex · **Q** PT.

| Campaign | Issuer | Pays | Dec 2026 | Pages | Chain |
|---|---|---|---|---|---|
| **T1 MILLION THANKS** (`t1-million-202612`) — **`INS1`/`INS2`** | Central The 1 | Central Retail incl. GO, ≥ 2 of 13 groups, slips ≥ ฿500: +800 / 4,800 / 18,000 points at ฿10k / 30k / 75k a month; first 20,000 a month | new, 1 Dec 2026 – 31 Jan 2027 | G T | — (last year: `the1xcrc-yearend-dec25` ×20 points) |
| T1 MILLION — **`OUT1`/`OUT2`** | Central The 1 | restaurants, beauty, fuel except PTT Station (fuel ≤ ฿10k a month), ≥ 2 of 3: +800 / 3,600 / 12,000 | same | T F X Q D | — |
| T1 MILLION — **`TROP`** / **`TPOT`** draw | Central The 1 | 1 right per ฿500 slip (+500 at ≥ ฿50k): 1M ROP miles (Dec), 1M The 1 points (Jan) | same | T | — |
| GWS4 | Central The 1 | GO per slip ฿35 / 95 / 400 / 1,800 + 10 pts / ฿100 | continues to 31 Jan | G T | GWS3 → GWS4 |
| GWSE | Central The 1 | GO +฿300 at ฿50,000 | **ended 24 Nov** | G T | — |
| GWNY | Central The 1 | GO hampers ฿40–1,600 per slip | continues to 5 Jan | G T | — |
| **GO Wang Hin opening** (`gop-new-store-202611`) | Central The 1 | GWS4 + ฿100 e-coupons on ≥ ฿1,500 (2 per account) | new, 27 Nov – 13 Dec, Wang Hin only | G | — |
| **Mastercard × GO Wang Hin** | Mastercard | GO voucher ฿100 / 300 / 1,500 at ฿2k / 4k / 15k; 130 in all | new, 27 Nov – 13 Dec | G | — |
| SE11 → **SE12** | Central The 1 | Shell ฿100 on ≥ ฿100, first 1,500 | last month of the 2026 programme | F T | monthly; 2027 not published |
| SO11 → **SO12** | Central The 1 | Starbucks / Boost ฿100 e-coupon, first 1,500 | last month | T | monthly |
| PaySave II (`ksc-202610`) | Central The 1 | PTT Station 5% at ≥ ฿1,000 (฿100 a month) | continues to 28 Feb | P T | PTT + EAT → PaySave II |
| EVT3 · TYE | Central The 1 | EV ฿50–150 a month · online ladder ฿100–2,000 | continue to 28 Feb | P S T | — |
| CDS79 / RBS1 → **CBFD**, **RPAYB** | Central The 1 | Black Friday: Central ฿100 / 350 / 1,200 / 2,500; Robinson ฿50 / 300 / 800 / 2,500 per slip | new, 25 Nov – 7 Dec | T | RBS1 (2–24 Nov) → Black Friday |
| CPN Year End | Central The 1 | plaza zone ฿100 / 300 / 2,000 per slip (UNIQLO not excluded) | continues to 3 Jan | T U | — |
| Super Burn Day (`cen-rbs-202611`) | Central The 1 | points burn 20% Sat–Sun, 13% other days | continues to 31 Dec | T | — |
| Power Buy redeem → **`pwb-redeem-202611`** | Central The 1 | Fri–Sun 20% (5,000 → ฿1,000), Apple 15%, Mon–Thu 12.5% | renewed 6 Nov 2026 – 31 Jan 2027 | T | `pwd-redeem-point-202609` (ended 1 Nov) → this |
| Season of Giving (Embassy / Chidlom) `CE2`, `PL26` | Central The 1 | Bangkok dining ฿100–600 | new, 10 Nov – 4 Jan | T | — |
| TOPS4 · Central App Monthly Q4 | Central The 1 | Tops 3–4% + ฿300 · ฿150 / 500 off | **last month** (31 Dec) | T | — |
| Mastercard Friday | Mastercard | ฿100 coupon on ≥ ฿1,000 | **ends 25 Dec** | G T | yearly (2027 not published) |
| The 1 PAYDAY (GO) | GO / The 1 | 1,500 → ฿400 at ≥ ฿4,500 | Nov round 23–30 Nov; Dec not posted | G T | monthly |
| Super Wednesday · Super Burn Weekend (GO) | GO / The 1 | 800 → ฿200 · 1,000 → ฿200 at ≥ ฿2,500 | to 27 Dec | G T | last year → New Year burn 1–8 Jan |
| **The 1 Wang Hin burn** | GO / The 1 | 800 → ฿150 at ≥ ฿2,000, Wang Hin only | new, 27 Nov – 31 Dec | G | — |
| 3rd-anniversary coupons · Extra Point · GO FOOD ×2 (GO) | GO / The 1 | — | **ended** 24 / 22 / 30 Nov | G T | — |
| Fresh-vegetable coupon (GO) | GO | ฿90 on ≥ ฿300 | 25 Nov – 8 Dec | G | round to round |
| Caltex × The 1 → **เก็บดาว** | Caltex | The 1: 1 pt a litre, 800 → ฿100 · Kebdao: 1 star a litre, 8 stars → ฿1 | The 1 **ended 30 Nov**; Kebdao since 19 Oct (**T**) | T X | Caltex × The 1 → Kebdao |
| Krungsri **CRC** | Krungsri Card | ฿2,000 at ฿10,000 in Central Retail | **ended 30 Nov**, no Dec round | G T | — |
| Krungsri SU1 / SU2 · GOH · KBank TSU | Krungsri, KBank | GO per slip / monthly | continue (31 Jan / 5 Jan / 28 Feb) | G T | — |
| CardX HY1 · ttb BGO · UOB SPW592 · KTC 13% | CardX, ttb, UOB, KTC | GO / supermarkets | **last month** (31 Dec) | G | — |
| UnionPay e-wallet QR 10% (`261120113179`) | UnionPay | 10% with UnionPay QR or WeChat Pay QR at Thai local e-wallets | new (from the list; terms not read) | — | for the networks researcher |
| Visa × Central Retail | Visa | — | none | G T | ended 31 Oct |

## New site tricks for research-methods.md

- **centralthe1card.com**: the `gcspromotion` list now has **191** items; one `promotionCode` is reused for two different promotions (`SALA-Resorts-and-Spas-202506`), so key on code **and** dates. Codes for multi-part campaigns are only in the T&C text, not the poster (T1 MILLION's `INS1` / `OUT1` / `TROP` / `TPOT`): grep the condition HTML for `พิมพ์|รหัสลงทะเบียน`. A campaign's attachment PDF (`/getattachment/<guid>/g13.pdf`) holds its merchant list; `pdftotext -layout` reads it.
- **Download posters with Python, not a zsh loop**: in zsh a loop variable named `path` overwrites `$PATH` and every command fails with "command not found".
- **GO Wholesale's WordPress** also exposes `/wp-json/wp/v2/types`: besides `promotions` there are `e-catalogs` (catalogue pages, images only), `highlight` and `landingpage`. Fetch them in-page from `/promotion/` in headless Chrome; Cloudflare let the in-page fetches through on the first try. GO's bank hub `/promotion/partnership-banking/` (`[vc_single_image … link=…]` shortcodes) lists every bank campaign GO currently re-posts.
- **the1.co.th** changed its Nuxt bundle names (the earn text moved from `40c7dd4.js` to `7095bb3.js`): find the bundles from the home page's `_nuxt/*.js` links rather than a remembered name.
- **Visa perks API**: an in-page `fetch('/offers/api/portal/portal/perks/', {method:'POST', …})` from `www.visa.co.th/th_TH/visa-offers-and-perks/` returned all 69 offers without capturing the page's own request.
- **caltex.com** reads with plain curl; each offer page prints "VALID FROM: … to …", a quick way to confirm an end date.
- **central.co.th** was redirecting to `ma.central.co.th` (maintenance) on 1 Dec, for r.jina.ai too; its sitemap returns a Cloudflare 307.
- **JCB**'s `ajax.json` didn't connect (curl `000`) and **Mastercard Priceless** was still on maintenance, as in November.
