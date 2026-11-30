---
tags: [catalogue-research, 2026-12]
researched: 2026-12-01
---

> **Research snapshot**: the five fuel brands themselves — Shell, PTT (OR), Caltex, PT (PTG Energy) and Bangchak (with BSRC, ex-Esso) — their operators, payment methods, slip descriptors, loyalty programmes, own promotions, partner deals and prices. December 2026 research, read on **2026-12-01** from the official pages, for the December 2026 [[../../databases/promotion-catalogues|Promotion Catalogues]] pages Shell (F), PTT (P), Bangchak (D), **Caltex (X, new)** and **PT (Q, new)**. Hub: [[../index|catalogue research]] · lineage: [[../campaigns|campaigns]] · methods: [[../research-methods|research methods]]. Last month: [[../2026-11/fuel-stations|Shell and PTT]] and [[../2026-11/bangchak|Bangchak]] (merchant side).
> Bank-card fuel campaigns are the `fuel-banks` researcher's report; this file notes only the bank deals the brands advertise themselves. The raw dumps stayed in the session's scratchpad; every figure keeps its source URL. Nobody's points balance is recorded here (private).

# Fuel stations — the brands' side, December 2026

Labels: **V** verified on the official page today · **R** my reading of official terms · **T** third-party only · **U** unverified.

## Headline changes vs November

1. **Caltex is a new page — and its loyalty changed completely.** Caltex Rewards closed on 31 Jul 2026; the new **Kebdao (เก็บดาว)** app launched in October (**1 star a litre, 8 stars = ฿1**, i.e. ฿0.125/L). **The 1 × Caltex ended 30 Nov** with no successor. Old Caltex Rewards points earned in 2024 **expire 31 Dec 2026**. §3.3
2. **Caltex's operator changes on 1 Dec**: Star Fuels Marketing (SPRC's subsidiary, which bought Chevron's Thai fuel business in Jan 2024) transfers its whole business to **SPRC** on 30 Nov. Not Chevron (Thailand). §3.1
3. **`GENSTATION CO.,LTD` confirmed as a Caltex dealer** — บจก. เจนสเตชั่น, Chom Thong, Chiang Mai, on Caltex's own station list. §3.1
4. **PT is a new page**: PTG Energy, ≈ 2,269 stations; **Max Card** earns 1 Max Point a litre (burn value unpublished); **Max Card Plus ฿599 a year** gives ฿0.50/L on 100–200 L a month. Nuta's one PT slip is `PT.(82K)BANGPHRA 1 CHONBURI` — a descriptor the vault's petrol matcher (`looks_petrol`) doesn't catch. §4
5. **Shell**: V-Power Club litre discounts **extended to 31 Dec**; new GO+ offers to 31 Dec (new-member 2×, V-Power 3×, FuelSave Diesel ฿30 coupon). §1.3
6. **PTT**: pttor.com was down throughout this research; from blueplus.com — **wallet first payment ≥ ฿300 → ฿100 (to 15 Dec)**, new-member ฿20 coupon, Blue Day Friday ×2 to 25 Dec, X99 × Coca-Cola; **PTT stations take PromptPay** (OR's coupon terms); the **blueplus+ fuel earn table** found (1 pt/L standard gasoline, 1 per 4 L diesel). **Self Serve ฿1/L: no round after 31 Oct found.** §2
7. **Prices fell ≈ ฿4/L in November** on regular grades (G95 ฿41.54 → ฿37.44, E20 ฿33.50 → ฿29.60, Diesel ฿42.54 → ฿39.34 in Bangkok); premium grades didn't move. §1.5, §5.5
8. **Bangchak**: Green Miles earn found (1 pt/L gasohol, 100 = ฿20); member drink gift at ≥ ฿1,200 runs to 31 Jan; ฿1/L member day was 13 Nov (ended); refinery fire on 26 Nov. §5

## 0. The household at the pump (ledgers, read-only, to 30 Nov 2026)

`fetch-transactions` with `name_contains` `SHELL`, `PTT`, `CALTEX`, `GENSTATION`, `PT `, `PTG`, `BANGCHAK`, `BSRC`, `ESSO` (plus `SUSCO`, `PETRO`, `OIL`, `ENERGY`, `STATION`, `MAX`) across the three ledgers; card IDs mapped with `lib.cards.card_titles_by_id`. 160 fuel-related rows, Mar 2025 – 28 Nov 2026 (the `PT ` search also returns `TMN*PROMPTPAY30` and LINE MAN rows, dropped).

| Brand | Holder · card (slips, median fill) | Descriptors seen |
|---|---|---|
| **Shell** | Baiboon: KTC UnionPay (8, ฿485), First Choice (7, ฿170), UOB World (4), UOB Premier (3), Krungsri JCB (1, ฿1,600) | `SHELL 0583F CO THONG T…`, `0583S`, `0589F`, `0892F CO SIRIWANI`, `1270F CO THONGPA LAMPHUN`, `1271L CO THONGTH`, `0732F CO RUNGROJ (SE)NONGKHAI`, `2209F DO BILLION`, **`2292F DO FORTY NINE`** |
| **PTT** | Nuta: First Choice (35, ฿500), UOB One (1). Baiboon: First Choice (10, ฿230), UOB Premier (4), UOB One (1). Takumi: KTC Digital VISA (2) | `PTTST.C BANGSAEN CHONBURI`, `PTTST.D DEEJAI SERVICE CHONBURI` (15), `PTTST.D TIDA MAHANAKOR`, **`PTTST.D ANG HIN ENERGY CHONBURI`** (new, 24 Nov), `PTTRM_CB BANGPRA`; Chiang Mai `PTTST.C CHIANG MAI UNIV`, `PTTST.C MAEWANG`, `PTTRM_CM THAMMASART`, `PTTST.D SUKHUM SERVICE`; trips `PTTST.D KORBCHAI PETROL PHITSANULOK`, `PTTST.D A & S OIL LAMPANG`, `PTTST.D SAWANGSAWAI SE TRAD`, `PTTST.C VIBHAVADI BANGKOK`. One typo'd `PPTSC.C CHIANG MAI UNI`. |
| **Caltex** | Baiboon: **ttb so smart ฿1,400.10, 28 Nov 2026** — the household's first Caltex slip | **`GENSTATION CO.,LTD CHIANGMAI TH`** — a Caltex dealer billing under its company name, no brand in the string (user, 2026-11-30; `lib.promotions.looks_petrol` and `TTBCaltexPromotion` match it since commit `5e95caa`). Bank-side Shell/Caltex credits appear as `CB-025 SHELL-CALTEX NOV 2025` (UOB World). |
| **PT** (PTG) | Nuta: **CardX JCB ฿750.20, 22 Nov 2025** — the only PT slip | **`PT.(82K)BANGPHRA 1 CHONBURI THA`** — `82K` is most likely PTG's site code; Bang Phra (Sriracha) is next to Bang Saen. **R** |
| **Bangchak / BSRC** | Baiboon: KTC UnionPay (14, ฿470), ttb so smart (8, ฿680), UOB Premier (8), First Choice (7), Krungsri JCB (5, ฿970). Takumi: KTC UnionPay (6, ฿940), Krungsri Lady (3), ttb so smart (1, ฿600.60) | as in [[../2026-11/bangchak]] §0, plus new in November: `BANGCHAK-S G G 2023 CHIANGMAI`, `BANGCHAK BGN-RATCHEANGS` (earlier `…RATCHEANG`), `BANGCHAK BGN-CHANGPHUEAK(…`, `BSRC-SDA-WAT CHET YOT` (spelling variant); older ones not listed last month: `BSRC-CHAROENSAP 369 LTD` (May 2026), `BSRC-PUTTER POWER` (Jun 2025) |

**November evidence** (label **R**):
- **UnionPay QR 6% at a Shell DO station**: Baiboon's KTC UnionPay `SHELL 2292F DO FORTY NINE` **฿1,410 on 6 Nov** (= ฿1,500 × 0.94; or ฿1,470 − ฿60 if the ฿60 slip cap applied — ambiguous). October's `SHELL 0732F CO RUNGROJ` ฿629.80 = ฿670 × 0.94 is unambiguous.
- **UnionPay QR at BSRC**: Takumi's `BSRC-SDA-WAT CHET YOT` ฿940 on 1 Nov (฿1,000 × 0.94, the ฿60 cap) and ฿517 on 9 Nov (฿550 × 0.94).
- **ttb BCG / CTG minimum ฿600**: Takumi filled ฿600.60 at Bangchak (17 Nov) for BCG; Baiboon's ฿1,400.10 at the Caltex dealer counts for CTG (Bureau `2026M11 — CTG cb 3%`, ฿18).
- Fill sizes keep moving up to campaign floors: Baiboon's larger Shell and PTT slips in Oct–Nov were ฿1,110–1,600 (First Choice, KTC UnionPay, Krungsri JCB) beside small top-ups (฿140 PTT); Nuta's PTT slips ฿500 (and ฿840 once).

---

# 1. Shell (เชลล์) — page F

## 1.1 Who runs the stations; descriptors

Unchanged from [[../2026-11/fuel-stations]] §1.1: Shell Thailand (บริษัท เชลล์แห่งประเทศไทย จำกัด) brands the stations; **CO** (Company Owned, run by a retailer under Shell's MBA programme) and dealer stations (**DO** in the descriptor, **R**). Descriptor pattern `SHELL <site no.><letter> <CO|DO> <name> <city> TH`. No new Shell site since November's report; November's only Shell slip was at `SHELL 2292F DO FORTY NINE` (a DO site; Baiboon ฿1,410 on KTC UnionPay, 6 Nov). **R**

## 1.2 How Shell takes money

- **Cards**: Visa, Mastercard, JCB, UnionPay go through at CO and DO stations (ledger). **R**
- **UnionPay QR 6%**: works at CO **and DO** Shell stations — `0732F CO` ฿629.80 = ฿670 × 0.94 (3 Oct) and `2292F DO` ฿1,410 (6 Nov; see §0). **R**
- **Shell GO+ points as payment**: redeemed as fuel discounts in the Shell Asia app; in-app fuel *payment* is still "Available in Malaysia & Singapore" only (App Store id1539429518, v2.0.6 of 30 Oct 2026). **V**
- **Shell Plus Package** (bought on Shell Plus Official, **Shopee** `shell_official_shop`, Lazada, TikTok) — §1.4. **V**
- **Shell Gift Card** (Bangkok Bank prepaid, ฿300–50,000), **Shell Card / Fleet** for businesses. **V** (unchanged pages, last modified 10 Nov)
- **PromptPay / TrueMoney / ShopeePay at Shell**: still **not found** on any Shell page.

## 1.3 Shell GO+ — loyalty (Shell Asia app)

- Earn by phone number or the GO+ QR at fuel, Shell Select, Shell Café / Deli Café and Helix Plus. Sign-up bonus **100 points (= ฿20)**, 1 Jul – 31 Dec 69 → **1 point = ฿0.20**. Birthday 100 points. https://www.shell.co.th/th_th/customer/shell-go-plus.html (model JSON, last modified 19 Nov 2026) · **V**
- **Base earn rate: per litre, not per baht.** Not on today's pages, but Shell's own 2021 GO+ press release gives the "normal" rates in its footnotes: **FuelSave Gasohol E20 1 point a litre, V-Power Gasohol 95 2 points a litre, V-Power Diesel 2 points per 4 litres** (FuelSave 95/91 and FuelSave Diesel not stated). At ฿0.20 a point that is **฿0.20/L on E20 (0.68%)** and ฿0.40/L on V-Power 95 (0.77%), the same scale as PTT's blueplus+. **R** (official but from 2021) · https://www.shell.co.th/en_th/about-us/news-and-publications/media-releases/press-releases-2021/shell-go-launches-exclusive-triple-point-promotion-and-welcomes-new-members.html
  - Help-centre snippets (search engine, not readable here) add: earn on fills of 1 L or more, **≤ 300 L a day and ≤ ฿4,000 a day per member number**. **T**
- **New GO+ offers listed today (all end 31 Dec 69)** · **V**:

| Offer | Period | Mechanic | Caps | Fits a ฿500 fill? |
|---|---|---|---|---|
| **New member 2× points** | tile 1 Oct – 31 Dec 69; terms: **sign up 1 Nov – 31 Dec 69** | any Shell fuel **≥ ฿500 a receipt (net of other discounts)** within **15 days of signing up** → GO+ points × 2, no per-receipt cap | **1 right per member**; app members only; Fleet Card excluded | yes, once |
| **V-Power 3× points** | tile 1 Oct – 31 Dec; terms 1 Nov – 31 Dec 69 | **V-Power Gasohol 95 ≥ ฿1,200** or **V-Power Diesel ≥ ฿1,500** a receipt (net) → × 3, no per-receipt cap | **5 rights a month per product per member** | no |
| **FuelSave Diesel 200 L → ฿30 coupon** | 1 Nov – 31 Dec 69 (tile says 1 Oct) | every 200 L of FuelSave Diesel accumulated (B20 excluded) → ฿30 coupon in My Card, valid **15 days**, ≥ 1 L a receipt, 1 coupon a receipt; unlimited rounds | not with other discounts; Fleet Card and staff-partner members excluded | n/a (diesel) |
| "ปลดล็อกส่วนลดเติมน้ำมันเชลล์ วี-เพาเวอร์ 100 บาท*" banner | undated | GO+ members unlock ฿100 off V-Power | terms not shown | **U** |

The app tile dates (1 Oct) and the T&C dates (1 Nov) differ; read the T&C: a sign-up from 1 Nov counts for the 2× offer.

### Shell V-Power Club (inside GO+), cycle 1 Jul 2026 – 25 Jun 2027

- **The per-litre discounts were extended to 31 Dec 69.** The page's deal banner now reads: Gold **฿0.40/L**, Champion **฿1/L**, from the first litre, V-Power any grade **≥ ฿1,000 a receipt**, **5 rights a member a month**, "ตั้งแต่ 1 ก.ค. 2569 – 31 ธ.ค. 2569" (page modified 15 Nov; last month the banner said 31 Oct). The tier table below it still says 31 Aug 69. **V** · https://www.shell.co.th/th_th/customer/shell-go-plus/shell-vpower-club.html
- Tiers by V-Power litres in the cycle: Silver 1–499 L, Gold 500–999 L, Champion 1,000 L+. Lubricant 5 / 7 / 10% and Champion's Siam Paragon parking to 31 Dec 69; birthday 2× / 3× V-Power points to 30 Jun 70. **V**
- Irrelevant to the household's fills (V-Power only, ฿1,000 minimum).

## 1.4 Shell's own December offers

| Offer | Period | Mechanic | Fits a ฿500 fill? | Source · conf. |
|---|---|---|---|---|
| **Biker deals (GO+ app)**: V-Power Gasohol 95 **≥ ฿100 × 5 fills → 100 points (฿20 fuel discount)** | 1 Jul – **31 Dec 69** | max 5 rights a member a month; not combinable with other discounts; Fleet / special programmes excluded | yes, but V-Power only | https://www.shell.co.th/th_th/customer/service-stations/biker-deals.html (modified 10 Nov) · **V** |
| Biker deals: Shell Café iced lemon tea 16 oz ฿39 (10 a month); Shell Advance oil change ฿500 → 5% off, ฿900 → free oil | 1 Jul – 31 Dec 69 | accumulated | — | same · **V** |
| **Shell Plus Package** ฿299 / ฿599 / ฿1,699 (online: Shell Plus Official, Shopee, Lazada, TikTok) | on sale since 23 Sep 69; each pack valid **6 months** from purchase; no end of sale stated | ฿299: 2 × ฿50 FuelSave Gasohol vouchers (≥ ฿100 a fill, before promo discounts), **FuelSave Gasohol −฿0.50/L, 50 L a month**, ฿20 off Shell Café drinks (30 a month), Select water ฿45 a pack (2 a day), synthetic oil 5% (2 a month), other fluids 20% (2 a month), free 12-point check ×2. ฿599: one ฿100 FuelSave voucher (≥ ฿500), FuelSave Gasohol −฿0.50/L **200 L a month**, FuelSave Diesel −฿0.20/L 200 L a month, the rest as ฿299. ฿1,699: 5 × ฿100 V-Power vouchers (≥ ฿500), V-Power 95 −฿1/L and V-Power Diesel −฿0.50/L (200 L a month each), 3 free drinks a month. Not combinable with other promotions (system applies the best), **combinable with loyalty vouchers**; one package per GO+ account at a time; Fleet excluded; call 02 657 9888 | **yes** — ฿299 = ฿100 in vouchers + ≈ ฿12.50 a month at 25 L | https://www.shell.co.th/th_th/customer/shell-plus-package.html (modified 19 Oct) · **V** |
| **Shell Café combo**: buy a drink → bakery at a special price (e.g. donut ฿29, croissant ฿39) | 15 Oct 69 – **15 Jan 70** | in store only | — | `…/offers-and-competitions/shell-cafe-promotion.html` (modified 3 Nov) · **V** |
| Shell Café, GO+ members: chocolate drinks ฿59 (normally ฿70), 10 a month | 1 Oct – **31 Dec 69** | in store only | — | same · **V** |
| **Shell Café "23rd"**: second drink ฿23 on the 23rd (**Wed 23 Dec**) | 1 Oct 69 – 30 Sep 70 | 1 per receipt; second ≤ first; listed menu | — | same · **V** |
| Shell Café delivery | standing | GrabFood, LINE MAN | — | same · **V** |
| Shell Select | standing | no promotion on the page | — | `select.html` · **V** |

- **No New Year fuel deal** is on shell.co.th today (the offers hub was modified 2 Nov and lists only the pages above). **V** (site read) · Last year's equivalents aren't archived on the site.
- **Partner / bank deals Shell advertises itself**: none on shell.co.th (no bank page in the 2026 page list). Shell's bank campaigns (UOB `SPW109` Shell/Caltex, Central The 1 `SE12`, KTC) are for the `fuel-banks` researcher. **V**

## 1.5 Shell prices today (Bangkok list, effective 26 Nov 2026)

From the price spreadsheet on https://www.shell.co.th/th_th/customer/fuels-and-lubricants/fuels/fuel-price.html (`fuel-price-update-thailand.xlsx`; history `thailand-data-historic.xlsx`, last row 26 Nov 2026) · **V**

| Product | ฿/L today | 29 Oct (last report) |
|---|---|---|
| FuelSave Gasohol E20 | **29.60** | 33.70 |
| FuelSave Gasohol 91 | 37.57 | 41.67 |
| FuelSave Gasohol 95 | **37.94** | 42.04 |
| V-Power Gasohol 95 | 51.84 | 51.84 |
| FuelSave Diesel | 39.34 | 42.54 |
| Diesel B20 | 32.90 | 33.50 |
| V-Power Diesel | 51.84 | 51.84 |

Shell changed prices on eight days in November (6, 11, 17, 18, 19, 20, 25 and 26 Nov in the history file), all cuts: Gasohol 95 −฿4.10, E20 −฿4.10 in a month. V-Power was not cut, so its premium over FuelSave 95 grew to **฿13.90/L**.


---

# 2. PTT Station (OR — บริษัท ปตท. น้ำมันและการค้าปลีก จำกัด (มหาชน)) — page P

## 2.1 Who runs the stations; descriptors

Unchanged from [[../2026-11/fuel-stations]] §2.1: OR's brand; dealer stations (`PTTST.D <dealer>`), company stations (`PTTST.C <place>`) and stations or shops billed by **PTT Retail Management** (`PTTRM_<province code> <station>`). **R**. New dealer in the ledger: **`PTTST.D ANG HIN ENERGY CHONBURI`** (Ang Sila, near Bang Saen; Nuta, ฿500 on First Choice, 24 Nov). Nuta's November PTT fills: `PTTST.C BANGSAEN` ฿840 (6 Nov) and ฿500 (17 Nov), Ang Hin ฿500; Baiboon's `PTTST.C CHIANG MAI UNIV` ฿1,110 (31 Oct) and ฿140 (5 Nov), all First Choice.
- **Matcher note**: `lib.promotions.looks_petrol` matches `PTTST` and `PTT ` (with a space), so **`PTTRM_…` rows** (`PTTRM_CM THAMMASART`, `PTTRM_CB BANGPRA`) and the typo'd `PPTSC.C CHIANG MAI UNI` are not seen as petrol. Whether a `PTTRM_` slip is fuel or a shop is itself unclear. **R** (code read; for the user)

## 2.2 How PTT Station takes money

- **Cards**: Visa, Mastercard (ledger). UnionPay at PTT: still no ledger evidence; **not found**.
- **PromptPay: yes.** OR's own coupon terms say the balance can be paid "ร่วมกับ **เงินสด, Credit/Debit Card, blueplus+ wallet, หรือ พร้อมเพย์**" (new-member ฿20 coupon, item 12). **V** · https://www.blueplus.com/news-and-promotion/promotion/detail?id=7bb13944-27ed-4404-826a-f065aa60386d
- **blueplus+ wallet** = "blueplus+ wallet **Powered by KBank**" in the blueplus+ app: top up, or pay through a **credit card linked to the wallet**; earns blueplus+ points (1 per ฿50). Formerly xplORe wallet / Blue CONNECT. **V** (wallet ฿100 promotion terms)
- **Self Serve in the blueplus+ app** (order and pay in the app at self-serve pumps). The app's own description (v6.2.4, 23 Nov 2026) still advertises "บริการเติมเอง เติมเอง **ลดเลย** คุ้มกว่า". **V** (App Store) — but see §2.4 for the ฿1/L.
- Fleet Card, Fill & Go+, บัตร บจน. (prepaid / corporate cards) are excluded from most promotions. **V**

## 2.3 blueplus+ — loyalty

- One programme for PTT Station, Café Amazon, Jiffy, FIT Auto, PTT Lubricants, EV Station PluZ, Pearly Tea, found & found and others; earn by phone number; redeem with phone + Blue Code. Points last 3 years. Call centre 1365. **V** (last month, unchanged)
- **Fuel earn table — found this month** (in the Blue Day ×2 terms) · **V** · https://www.blueplus.com/news-and-promotion/promotion/detail?id=ac8b8810-84f9-46b7-a8d8-b5c9a8c6bd65

| Fuel | Base points | Value at ฿0.20 a point |
|---|---|---|
| Benzine / gasohol, standard grade (G95, G91, E20, E85) | **1 point per litre** | **฿0.20 a litre** (≈ 0.53% of ฿37.44 G95, 0.68% of ฿29.60 E20) |
| Premium gasohol (Super Power GSH95, Super PowerX 99) | 2 points per litre | ฿0.40 a litre |
| Diesel, standard (Diesel, B20) | **1 point per 4 litres** | ฿0.05 a litre |
| Premium diesel (Super PowerX Diesel) | 1 point per litre | ฿0.20 a litre |

- **Burn**: **100 points = ฿20 off fuel at PTT Station** (minimum-redemption adjustment, 1 Apr 67 – **31 Dec 69**; check for a 2027 renewal). **V**
- Other earn rates unchanged (Café Amazon, Jiffy, etc. 1 per ฿20; wallet 1 per ฿50). **V** (last month)

## 2.4 OR's own December offers at PTT Station

pttor.com returned a **maintenance page (HTTP 403 from CloudFront) throughout this research** (curl, r.jina.ai, headless); the list below comes from blueplus.com (headless, `__NEXT_DATA__` + detail pages) and the press.

| Offer | Period | Mechanic | Caps / quota | Fits the household? | Source · conf. |
|---|---|---|---|---|---|
| **New member / first app login: ฿20 fuel coupon on a ≥ ฿500 fill** | sign up 1 Nov – **31 Dec 69**; coupon usable to **31 Jan 70** | coupon in "คูปองของฉัน" within 72 h; tell the attendant before filling; any fuel ≥ ฿500 | 1 per person; 150,000 in total (100,000 first logins, 50,000 new members); 1 coupon a receipt; not with other promotions; **not at Self Serve**; balance payable by cash, card, wallet or PromptPay; can be combined with a points redemption | **yes** for anyone who has never logged in to the blueplus+ (ex-xplORe) app — 4% on ฿500 | blueplus `7bb13944…` · **V** |
| **WELCOME BEUS BUS**: new member / first login → 2 × ฿10 Café Amazon coupons (≥ ฿60 net) | 25 Nov – 31 Dec 69 (list says 1–31 Dec); coupons to 31 Jan 70 | 1 coupon a receipt; not with delivery, pre-order or own-cup discount | 15,000 a week, 90,000 in total | café only | blueplus `44916149…` · **V** |
| **Blue Day ศุกร์สมูทททท ×2**: every **Friday**, any fuel **≥ ฿1,000 a receipt (net)** → points × 2 (base + 1× bonus) | 24 Jul – **Fri 25 Dec 69** (December Fridays: 4, 11, 18, 25) | no registration; tell your blueplus+ number; bonus ≤ 1,250 points; bonus doesn't count to tier points | — | no (฿1,000) — worth ≈ ฿5–6 on a ฿1,000 G95 fill | blueplus `ac8b8810…` · **V** |
| **Smooth Bag e-stamps** (standard grade ≥ ฿1,000 → 1 stamp; 5 → bag coupon) | stamps ended **30 Nov**; redeem to **15 Dec 69** | mission in the app | while stocks last | no | blueplus `205f897d…` · **V** |
| **blueplus+ wallet: ฿100 back on the first wallet payment ≥ ฿300** at an OR shop (PTT Station, Café Amazon, FIT Auto, Jiffy, Pearly Tea, found & found) or in the app | 15 Oct – **15 Dec 69** | top-up **or a credit card linked to the wallet**; credited to the wallet within 24 h; **not at Self Serve** | **5,000 a month, 10,000 in total**; first-time wallet users only (never used xplORe wallet / Blue CONNECT) | **yes** — ฿100 on a ฿300+ fill, once | blueplus `1d4562cc…` · **V** |
| **Café Amazon on the 15th**: wallet (top-up only, not a linked card) ≥ ฿100 → ฿40 back | **15 Dec 69 only** (Nov–Dec rounds) | 1 a person a month; 15,000 a month | — | café | blueplus `95846ea8…` · **V** |
| **Season of Giving**: buy coupons ≥ ฿180 in the app's shop and send them as a gift → ฿10 shop code (used 15 Jan – 28 Feb 70 on ≥ ฿100) | 1–31 Dec 69 | 1 per member; 1,000 in total | — | marginal | blueplus `2bdb63d1…` · **V** |
| **E20 "Green Travel with Biofuel ปี 4"**: register in the app, then Gasohol E20 ≥ ฿500 a receipt → **100 points (฿20)** | 1 Sep – **31 Dec 69** | **once per member** | — | yes, once (Nuta, Baiboon if they fill E20) | naewna, 1 Sep 69 (OR press release) · **T** |
| **Grab driver-partners**: first blueplus+ login via the Grab Driver app → ฿20 off a ≥ ฿100 fill | 15 Aug – 31 Dec 69; coupon to 15 Jan 70 | 15,000 in total, 1 a person | — | no (drivers only) | same · **T** |
| **PTT Station × Coca-Cola**: blueplus+ members, **Super PowerX 99 ≥ ฿1,200 a receipt → free Coke Zero Zero** | 1 Nov – **31 Dec 69** | participating stations | while stocks last | no | https://www.matichon.co.th/publicize/news_5961275 (PR) · **T** |
| Big vehicles ≥ 150 L → free long-sleeve T-shirt (blueplus+) | 1 Nov – 31 Dec 69 | not at Self Serve; not with blueplus fuel coupons | — | no | pttor.com (read 1 Nov) · **V** (Nov) |
| PTT Station × TOYOTA blue points ×3 (new Toyota owners, ≥ ฿600) | use 5 Nov 69 – **31 Jan 70** | ≤ 200 points a month | — | no | toyota.co.th · **V** (Nov) |
| **Self Serve ฿1/L** | last confirmed round **ended 31 Oct 69** | — | — | ? | **U** — no November or December round found in the press; pttor.com down; the app still advertises a self-serve discount without a figure |
| **K Point → 20% credit** at OR shops (KBank's) | 16 Apr – 31 Dec 69 | bank side (KBank researcher) | — | Takumi's KBank cards | blueplus list · **V** (title) |
| **CardX sign-up via blueplus+ → up to 3,000 points** | 1 Oct – 31 Dec 69 | new CardX cards applied through the blueplus+ app | — | — | blueplus list · **V** (title) |

- **Recent pattern** (for "coming next month"): OR ran Self Serve ฿1/L month by month (Aug, Sep, Oct 2026) and two-day "ลด 1 บาท/ลิตร" days for blueplus members (thaipublica, Aug 2026, **T**). No New Year 2027 PTT fuel offer is announced yet. **U**

## 2.5 PTT prices

OR's price service (`orapiweb.pttor.com/oilservice/OilPrice.asmx`) returned the same maintenance page today, so **OR's own prices weren't read**. Bangchak's API (same Bangkok structure, effective **26 Nov 69 05:00**) and Caltex's page (same date) agree on the regular grades: **Gasohol 95 ฿37.44, Gasohol 91 ฿37.07, E20 ฿29.60, Diesel ฿39.34, B20 ฿32.90**. PTT's normally match those to the satang; Shell's FuelSave 95 is ฿0.50 dearer (37.94). Kapook's daily table (third-party, **T**, https://gasprice.kapook.com/gasprice.php) gives PTT's full list: Gasohol 95 37.44, Gasohol 91 37.07, E20 29.60, E85 30.63, **Super Power GSH95 47.05**, Benzine 95 46.93, **Super PowerX 99 49.05**, **premium diesel 49.05**, Diesel 39.34, B20 32.90, NGV 21.00. Chiang Mai / Chonburi provincial prices: **not read** (last month Chiang Mai ran ≈ ฿0.70 above Bangkok, Chonburi ≈ ฿0.02). **R**


---

# 3. Caltex (คาลเท็กซ์) — page X (new)

## 3.1 Who runs the stations; descriptor

- **Not Chevron (Thailand) any more.** Star Petroleum Refining PCL (**SPRC**, บริษัท สตาร์ ปิโตรเลียม รีไฟน์นิ่ง จำกัด (มหาชน), the Map Ta Phut refinery) bought Chevron's Thai fuel-marketing business on **3 Jan 2024** (≈ ฿5.56 bn) and marketed Caltex through its subsidiary **Star Fuels Marketing Co., Ltd. (SFL, บริษัท สตาร์ ฟูเอลส์ มาร์เก็ตติ้ง จำกัด)**, under a brand licence; SPRC is itself majority-owned by Chevron. **T** (thestandard.co, pptvhd36, marketeeronline, 2024)
- **From 1 Dec 2026 SPRC itself is the counterparty.** SFL's notice of **25 Nov 2026**: SFL transfers its entire business to its parent SPRC on **30 Nov 2026**; from **1 Dec 2026** SPRC takes over every Kebdao member agreement (contact `SFLmarketing@sprc.co.th`). **V** · https://www.caltex.com/th/th/caltex-kebdao/notification-transfer.html
  - So December slips may show a new merchant legal name on tax invoices; card-network descriptors at dealer stations are the dealer's own. **R**
- **Dealers run most stations.** Caltex's own "Pay Day" list (30 Sep 2026) names 482 participating stations by operator company — almost all dealers (`บจก. …`, `หจก. …`), including several branches of **บริษัท เพียวพลังงานไทย จำกัด**. **V** · https://www.caltex.com/th/th/motorists/rewards-and-offers/promotions/caltexpayday.html
- **The household's Caltex station**: **`GENSTATION CO.,LTD CHIANGMAI TH` = บจก. เจนสเตชั่น, 140 หมู่ 13 ต.ข่วงเปา อ.จอมทอง จ.เชียงใหม่** (Chom Thong district, south-west of the city) — row 1 of the Pay Day list (18.45112, 98.74057). This confirms the user's note (2026-11-30). **V**
  - Descriptor pattern: **the dealer's company name, no brand** (`GENSTATION CO.,LTD`). A card campaign that matches "CALTEX" in the descriptor would miss it; ttb's `CTG` decides by its own merchant list (unconfirmed for this dealer until `CB CALTEX NOV26` posts; [[../../promotions/ttb-2026]]). **R**
  - Bank-side Shell/Caltex credits print as `CB-025 SHELL-CALTEX NOV 2025` (UOB World, Jan 2026). **V** (ledger)

## 3.2 How Caltex takes money

- **Cards**: credit cards go through (ttb so smart at GENSTATION, ledger); the bank campaigns Caltex advertises are KTC, ttb and UOB cards. **UnionPay, PromptPay, wallets: not found** on caltex.com. **U**
- **Caltex StarCash** — Caltex's own prepaid fuel card (also a gift card; corporate designs), ordered on 02-081-4123. **V** · https://www.caltex.com/th/motorists/rewards-and-offers/caltex-starcash.html
- **Caltex StarCard** — fleet card for businesses; excluded from most promotions. **V**
- **The 1 points as a discount** — **ended 30 Nov 2026** (§3.3). **Kebdao stars** as a discount from Oct 2026 (§3.3).

## 3.3 Loyalty: Kebdao (เก็บดาว) replaces Caltex Rewards; The 1 tie-up ends

| Programme | Status | Earn | Burn | Source · conf. |
|---|---|---|---|---|
| **Caltex Rewards** (old) | earning and redeeming **stopped 31 Jul 2026**; frozen 1 Aug – 30 Sep; balances move to Kebdao when the member signs up. **Points expire 3 calendar years after the fill: points earned in 2024 expire 31 Dec 2026** — sign up to Kebdao and use them in December | — | — | https://www.caltex.com/th/th/caltex-rewards/2026-announcement.html · **V** |
| **Kebdao (เก็บดาว)** — new, launched **Oct 2026**; app "Kebdao" (App Store id6760739039, seller Star Fuels Marketing, v1.0.4 of 21 Oct) or LINE `@Caltex`; register with a mobile number (OTP); tell the number or show the member QR **before paying** | live | **1 star per litre** of fuel (special rates per campaign); caps **200 L a transaction, 2 transactions a day, 1,000 L a month** | **8 stars = ฿1** (1 star = ฿0.125) → **฿0.125 a litre**, ≈ 0.33% of ฿37.44 G95, 0.42% of ฿29.60 E20; fuel discounts, coupons, rewards in the app; stars last **3 calendar years** | https://www.caltex.com/th/th/caltex-kebdao/faqs.html · **V** |
| **The 1 at Caltex** ("เติมปั๊บรับคะแนนทุกลิตร กับเดอะวัน") | **1 Jan 2023 – 30 Nov 2026 — ended**; no successor posted | was 1 The 1 point a litre (≤ 100 L a time, 2 a day, 400 L a month), 5 points per ฿25 of engine oil | was 800 The 1 points = ฿100 off at the pump | https://www.caltex.com/th/th/motorists/rewards-and-offers/the-1-card.html · **V** |

- Customer service: **02-078-3555**, 08:00–20:00 daily; `thcsc@sprc.co.th`. **V**
- Kebdao's master terms allow **paid membership tiers** ("Paid Membership") — none launched yet. **V** (terms, `caltex-kebdao/terms-and-conditions1.html`)

## 3.4 Caltex's own December offers

| Offer | Period | Mechanic | Fits the household? | Source · conf. |
|---|---|---|---|---|
| **Kebdao members: free เติมสุข water 1.5 L per ฿1,000** a receipt (net of discounts), up to 6 bottles a receipt | 1 Nov – **31 Dec 69**, while stocks last | tell the registered number; not with other promotions; StarCard excluded; engine oil excluded; participating stations | a ฿1,000+ fill (Baiboon's ฿1,400 at GENSTATION would earn 1 bottle) | https://www.caltex.com/th/th/motorists/rewards-and-offers/promotions/2610-kebdaowaterpromo.html · **V** |
| Kebdao × Loso concert draw (fill ≥ ฿1,200, Facebook entry) | 10–18 Nov 69 | ended | — | `2611-caltex-sekloso.html` · **V** (ended) |
| Caltex Pay Day ฿0.30/L off, all fuels, no registration | **30 Sep 69 only** (one day) | ended; no November or December Pay Day posted | — | `caltexpayday.html` · **V** (ended) |
| Last year's **"Year End Mega Sale" (Caltex Super Save), up to ฿90 off** | 15 Oct 2025 – 31 Jan 2026 | **no 2026–27 round posted** | — | `2604-caltexsupersave.html` · **V** (old) |

The promotions hub today lists four tiles only: KTC, Kebdao water, ttb, UOB. **V** (headless) · https://www.caltex.com/th/th/motorists/rewards-and-offers/promotions.html

## 3.5 Bank deals Caltex advertises itself (detail for the `fuel-banks` researcher)

| Bank · code | Period | Mechanic (from Caltex's copy) | Conf. |
|---|---|---|---|
| **KTC `CT`** | 1 Feb – **31 Dec 69** | slip **≥ ฿900**, redeem KTC FOREVER points equal to the spend → **15% credit**, unlimited; register once, SMS **`CT <16 digits>` → 0613845000** or ktc.co.th/caltex; credit within 60 days after each month; satang rounded up. Not ROP, Cash Back, Blood Centre, Visa Corporate, PROUD, government cards | **V** (`2603-ktccashback.html`) |
| **ttb `CTG`** | 1 Jul – **31 Dec 69** | slip **≥ ฿600** → **3% ≤ ฿18 a slip, 4 a month (฿72)**; **5% ≤ ฿30 (฿120 a month)** for a primary holder with a ttb DRIVE car loan or ttb home loan in good standing; register once in ttb touch or SMS **`CTG <last 12 digits>` → 4899777** (reserve infinite automatic); supplements pool into the primary (registered cards only); "highest slip per round" wording; credit within 60 days after the month; counted by posted date | **V** (`2603-ttb-cashback.html`) |
| **UOB `USC` / `SCP`** (`SPW109`) | 1 Feb 2026 – **31 Jan 2027** | per whole **฿800** a slip: ต่อ 1 cash back **10%** (Reserve / Infinite / PRVI Miles with ≥ ฿50,000 other spend a month), **3%** (Zenith, Premier, KrisFlyer World Elite), **2%** (Lady Solitaire, KrisFlyer World, **World**), **1%** (other UOB cards); fuel counted ≤ **฿3,200 per customer a month**; SMS **`USC <last 12>` → 4545111** once, or Reward+ in UOB TMRW; ต่อ 2 points → up to **15%** (Reserve / Infinite / PRVI Miles only), SMS **`SCP <last 12> <amount>`** every time, the same day. Royal Orchid Plus, Grab, Lazada, Mercedes cards excluded | **V** (`2603-uobcashback.html`) |
| Bangkok Bank Gas Cash Rebate (Bangchak + Caltex) | 1 Dec 2025 – **30 Nov 2026** — **ended** | 2 / 3 / 10% per whole ฿800 | **V** (tile on the home page still up) |

## 3.6 Caltex prices today (Bangkok, effective 26 Nov 2026 05:00)

From https://www.caltex.com/th/th/motorists/products-and-services/fuel-prices.html · **V**

| Product | ฿/L |
|---|---|
| Gold 95 Techron (premium benzine) | 46.91 |
| Gasohol 95 Techron | **37.44** |
| Gasohol 91 Techron | 37.07 |
| Gasohol E20 | **29.60** |
| Diesel Techron D | 39.34 |
| Power Diesel Techron D | 49.05 |
| Diesel B20 | 32.90 |

Regular grades equal PTT's and Bangchak's; Gold 95 is ฿4.93 below Shell V-Power 95.

## 3.7 Caltex in Chiang Mai and Bang Saen

- **Chiang Mai**: 8 stations in the Pay Day list — GENSTATION (Chom Thong), M Energy 2020 (San Kamphaeng), ส.สายปายปิโตรเลียม (Mae Taeng), Chiang Mai Tin-Tungsten (San Sai), **Nopparat Petroleum (387 Mahidol Rd, Nong Hoi, city)** and its Doi Lo branch, Siriwarothai Place (San Pa Tong), Pure Thai Energy branch 52 (Mae Ai); plus Nopparat's Pa Sang branch in Lamphun. The Mahidol Road station is the one in town. **V** (list) / count is of participating stations only.
- **Chonburi**: 41 stations in the list; near Bang Saen: **หจก. นาจอมทอง แก๊ส, 641/2 Sukhumvit, ต.เหมือง อ.เมืองชลบุรี** (≈ 4 km south of Bang Saen beach), Pure Thai Energy branch 120 (Nong Khang Khok, Mueang), **เต็กย้ง ทรัพย์รุ่งโรจน์, 67/12 Moo 11 Bang Phra, Si Racha**, and several in Mueang Chonburi and Ban Bueng. **V** (list)


---

# 4. PT (พีที, PTG Energy) — page Q (new)

## 4.1 Who runs the stations; descriptor

- **PTG Energy PCL** (บริษัท พีทีจี เอ็นเนอยี จำกัด (มหาชน), SET: PTG) brands and supplies the **PT** stations; operations include company stations and franchises ("สมัครแฟรนไชส์", "เช่าสถานีบริการ" on its site), plus LPG stations, Max Mart, Punthai coffee, Coffee World, Autobacs, Subway. **V** (ptgenergy.co.th menus, Wayback 2026 captures)
- About **2,269 PT stations** against a 2026 target of 2,309; PTG slowed new openings in Q4 2026. **T** (infoquest, Q3/2026 results coverage)
- Corporate fleet credit cards (`PT MAX FLEET CARD`) are issued through **KBank and Krungthai** for juristic persons; the sales contact is บจก. ปิโตรเลียมไทยคอร์ปอเรชั่น (PTC, PTG's station subsidiary). **V** (Wayback, `Products/IndexBankCard`, Mar 2026)
- **Descriptor** in the household's ledger: **`PT.(82K)BANGPHRA 1 CHONBURI THA`** — Nuta, **CardX JCB ฿750.20, 22 Nov 2025**, the only PT slip. Pattern `PT.(<site code>)<station name> <province>`; `82K` reads as a site code. A matcher on `PT ` (with a space) misses it, and `PT.` also prefixes nothing else in the ledgers. **R**
- **Caution for scripts**: `lib.promotions.looks_petrol` lists `PTTST`, `PTT `, `BCP`, `BANGCHAK`, `BSRC`, `ESSO`, `SHELL`, `CALTEX`, `GENSTATION` — **not `PT.(`**, so a PT slip on ttb so smart would wrongly take the 1%. **R** (code read; for the user to decide)

## 4.2 How PT takes money

- **Cards**: CardX JCB went through at Bang Phra (ledger). Other networks: **not found** on PTG's pages. **U**
- **Max Me Wallet** (กระเป๋าเงินอิเล็กทรอนิกส์) in the **Max Me** app (Max Card Co., Ltd., App Store id1619914039, v3.0.8 of 5 Nov 2026): pay at PT, **pre-order fuel online ("สั่งน้ำมันล่วงหน้า") and pay with Max Me Wallet at 80+ stations**, pre-order coffee and Max Mart, bill payment, top-ups, loans. **V** · https://www.maxme.co.th/Oil.html, https://www.maxme.co.th/MaxMe.html
- **PT fuel e-vouchers** sold through partners (e.g. Grab driver vouchers: ฿900 = 6 × ฿150; ฿3,000 = 6 × ฿500 + a ฿60 Punthai drink; one code a receipt, whole value used, 45 days; all PT stations except five franchise branches). **V** · https://www.grab.com/th/ptgvoucher/
- **PromptPay / UnionPay QR / TrueMoney at PT: not found.**

## 4.3 Max Card (แมกซ์ การ์ด) — loyalty

- **Free Max Card** (green card; "Max Card Premier" on the site), sign up in the **Max Me** app, **LINE @PTStation**, at any PT fuel / LPG station or at Punthai, Coffee World, Autobacs, Max Mart. Run by **Max Card Co., Ltd.** (บริษัท แมกซ์ การ์ด จำกัด), CW Tower A fl. 33, Ratchadaphisek; call **1614**. PTG claims **25 million+** Max Card members. **V** (Wayback `Products/IndexMembershipCard`, Mar 2026; maxme.co.th) / member count **T** (prachachat, 21 Oct 2025)
- **Earn (Max Point)** · **V** · https://www.maxme.co.th/Earn-MaxPoint.html

| Where | Rate |
|---|---|
| **PT fuel** | **1 point per litre** |
| PT LPG (from 1 Oct 2025) | 1 point per 2 litres |
| PT Maxnitron engine oil | 1 per ฿10 |
| PT cooking gas | 1 per kg |
| Max Mart, Punthai, Coffee World, Autobacs | 1 per ฿20 |

  Points last 3 years (expire 31 Dec of the third calendar year). Prestige gold cards stopped earning on 31 Dec 2024.
- **Burn**: Max Point → PT fuel discounts of **฿50 / ฿100 / ฿200 / ฿500**, Punthai ฿10 / ฿50, Max Mart ฿10 / ฿50, partner rewards. **The points price of each discount is not on the site** (the reward tiles are images with only the baht value; the listing still carries 2022 dates). **Not found** — so the value of a Max Point is unknown. https://www.maxme.co.th/PTGPrivileges.html · **V** (list)
- **Transfers in** (Max Me app) · **V** · https://www.maxme.co.th/Point-Transfer.html

| From | Rate | Notes |
|---|---|---|
| **Krungsri First Choice** points | 1,200 → 800 Max Point | min 1,200, steps of 1,200, ≤ 500,000 a primary card a day |
| **Krungsri credit card** points | 1,200 → 800 | — |
| **KTC FOREVER** | 450 → 300 | — |
| **UOB Rewards** (UOB LINE Connect) | 200 → 100 | posts within 3 working days |
| AIS Points | 75 → 250 | 75–300 a time, ≤ 300 a month |
| J Point 600 → 350 · MAAI 15 → 10 · POINTX 400 → 250 · Sawasdee 600 → 400 | (both directions for some) | — |

- **Max Card Plus / Max Card Plus EV** — paid annual card, **฿599 a year**, valid 12 months; bought at maxcardonline.com, in Max Me, at stations. Since **1 Nov 2025** the member picks benefits worth up to **฿13,000 a card year** ("choose your way"): **฿0.50/L off fuel or LPG, 100–200 L a month**; ฿15 off Punthai drinks (20–50 a month); Max Mart buy-1-get-1 (2–6 a month); ฿50 off a PT cooking-gas swap (4–12 a year); partner coupons (Grab ฿50, Lazada ฿50, McDonald's, Mister Donut, car wash, Laundrybar, Whoscall, Thaivivat insurance); fixed perks (Coffee World / Pleased ฿50 off 5 a month, Subway 50% 5 a month, Autobacs, Fortune hotels, Ldc dental). EV card adds ฿50 off EleX by EGAT charging 2 a month. **T** (prachachat, 21 Oct 2025) / maxcardonline.com's own pages render the package builder but not the terms text **U**
  - The ฿0.50/L is worth **฿6.70 on a ฿500 G95 fill** (13.4 L); at 100 L a month it repays ฿599 in a year only with ≈ 100 L a month. **R**
  - Songkran 2026: the discount was raised to ฿0.60/L for 10–19 Apr 2026 (PTG press, **T**). No December / New Year boost posted.

## 4.4 PT's own December offers

- **None found.** maxcardonline.com's promotion page says **"ไม่มีข้อมูล"** (no data) today (headless) · **V**. ptgenergy.co.th blocks this machine (Cloudflare 403 to curl, headless Chrome, r.jina.ai and WebFetch), so its "ข่าวสารและโปรโมชั่น" couldn't be read; the press shows only station-opening promos (e.g. Lam Luk Ka / Thap Ma 3, 10–16 Oct 2026: free snack at ≥ ฿900 fuel, energy drink at ≥ ฿4,000, members' Punthai and Max Mart deals). **T**
- Bank deals PT advertises: none found (PTG's site unreadable). Krungsri's **`gas-lover`** (899 Krungsri points → ฿100 e-voucher at Bangchak, **PT**, Susco, Sinopec Susco; to 31 Dec 2026) is the one bank burn that names PT ([[../2026-11/bangchak]] §2.1). **V** (Nov)

## 4.5 PT prices (Bangkok, 26 Nov 2026)

Kapook's daily table (third-party) · **T** · https://gasprice.kapook.com/gasprice.php — Gasohol 95 **37.44**, Gasohol 91 37.07, E20 **29.60**, Benzine 95 47.43, Diesel 39.34, B20 32.90. Same as PTT / Bangchak / Caltex for regular grades. PTG's own price box (home page) couldn't be read.

## 4.6 PT in Chiang Mai and Bang Saen

Google Maps (headless, limited view: about five results a search) · **T**
- **Bang Saen**: **ปั๊มพีที บางพระ1 (น้ำมัน+EV), 641/3 Sukhumvit Rd, Bang Phra** — with Punthai and Max Mart, 06:00 opening — the station behind Nuta's `PT.(82K)BANGPHRA 1` slip. The same search found no PT inside Bang Saen itself (the first hit was PTT Bang Saen).
- **Chiang Mai**: PT เชียงใหม่2 (65/3 Chotana Rd, 24 h, Punthai + Max Mart), PT เชียงใหม่ (fuel + EV), PT เชียงใหม่8 (Pa Daet, fuel + EV, 24 h), PT หางดง7 (fuel + EV, Punthai + Max Mart, 24 h), and another PT on the outskirts. PT names its stations by district and number ("บางพระ1", "หางดง7"), which is what the slip prints.

---

# 5. Bangchak and BSRC (บางจาก) — page D, merchant side

Bank campaigns at Bangchak (Krungsri Bangchak700 / BXP, ttb BCG, Lotus's 3%, KTC, KBank, UnionPay QR) are in the `fuel-banks` report; [[../2026-11/bangchak]] §2 has November's.

## 5.1 Who runs the stations; descriptors

Unchanged ([[../2026-11/bangchak]] §3): `BANGCHAK BGN-<site>` = Bangchak Green Net (subsidiary-run), `BANGCHAK-<dealer>` = dealer station, `BSRC-<dealer>` = ex-Esso station of Bangchak Sriracha PCL (delisted 12 Dec 2025). **R**. New in November: `BANGCHAK-S G G 2023 CHIANGMAI` (dealer, Baiboon ฿1,000 First Choice, 14 Nov), `BANGCHAK BGN-RATCHEANGS` (฿100, 26 Nov), `BANGCHAK BGN-CHANGPHUEAK(CHIANGMAI` (Takumi ttb so smart ฿600.60, 17 Nov — the descriptor now prints the full "CHANGPHUEAK"), `BSRC-SDA-WAT CHET YOT` (spelling variant of `…YOD`).

- **Refinery fire, 26 Nov 2026** at Bangchak's Phra Khanong refinery (four situation reports, condolences on 30 Nov). Bangchak's newsroom says nothing about station supply or prices. **V** (newsroom list, headless)

## 5.2 How Bangchak takes money

Unchanged evidence: Visa / Mastercard / JCB cards, **UnionPay QR with the 6%** at Bangchak and BSRC stations (Takumi's BSRC ฿940 on 1 Nov and ฿517 on 9 Nov = ×0.94), e-wallets named in Lotus's exclusion list. PromptPay not confirmed. **R**

## 5.3 Bangchak Green Miles — loyalty

- **Earn: 1 point per litre of gasohol** (other fuels not stated); **burn: 100 points = ฿20** off fuel, an Inthanin drink or FURiO lubricant at the next visit (the app's standard is 500 → ฿100) → **฿0.20 a litre**, as PTT and Shell. **T** (Bangkok Biz News on Bangchak's 13 Nov campaign) — fills last month's "earn rate not found".
- **"ขึ้นเท่าไหร่ คืนเท่านั้น"**: on the first day of a pump-price rise, members get bonus points worth the rise. The price API's banner today repeats it ("สมาชิกรับคะแนนเพิ่ม! เมื่อเติมน้ำมันในวันแรกที่ปรับราคาขึ้น", branded **"บางจาก พอยท์"**). **V** (`oil-price.bangchak.co.th/ApiOilPrice2/th` `BannerPoint` image)
- App "Bangchak" v4.2.13 (3 Nov 2026). bcpgreenmiles.com still 403 to curl, headless Chrome, r.jina.ai **and WebFetch**. **V**

## 5.4 Bangchak's own offers around December

| Offer | Period | Mechanic | Fits? | Source · conf. |
|---|---|---|---|---|
| **Green Miles: free drink per receipt ≥ ฿1,200** — M-150 with Bangchak diesel, Doikham Light berry drink with gasohol | **21 Oct 2026 – 31 Jan 2027** | one item a receipt, members | ฿1,200 fills | Bangkok Biz News (Bangchak PR, Nov 2026) · **T** |
| Founding-month ฿1/L off all fuels, no minimum, Green Miles members (non-members sign up at the pump) | **13 Nov 69 only** | ended | — | same; sanook · **T** (ended) |
| Green Miles: free 1.5 L water per ฿1,000 | 1–30 Nov 69 | ended | — | same · **T** (ended) |
| Free 100 g dried longan with E20 S EVO or B20 ≥ ฿500 (with the Internal Trade Department) | 26–29 Nov 69, Bangkok and vicinity | ended | — | Bangchak newsroom item 2058 · **V** (ended) |
| **New Year**: none posted. Last year: **฿5/L off Hi Premium, 30 Dec 2025 – 4 Jan 2026**; ฿1/L member days on 20 Aug and 13 Nov 2026 | — | pattern only | — | [[../2026-11/bangchak]] §3 · **U** |

## 5.5 Bangchak prices (Bangkok, effective 26 Nov 2026 05:00)

`https://oil-price.bangchak.co.th/ApiOilPrice2/th` (plain curl) · **V**: Gasohol 95 S EVO **37.44**, Gasohol 91 S EVO 37.07, E20 S EVO **29.60**, E85 S EVO 30.63, **Hi Premium 98 Plus 48.55**, Hi Diesel S 39.34, Hi Premium Diesel Plus 49.05, Diesel B20 32.90 (last month: G95 41.54, E20 33.50, Hi Premium 98 48.55). KTC's ฿100 Hi Premium coupon on a ฿1,000 fill makes Hi Premium ≈ ฿43.70/L — now **฿6.26 dearer than G95** (it was ฿2.16 in November), because premium grades weren't cut. **R**


---

# 6. The brands side by side

## 6.1 What each brand's own programme pays (before any card)

| Brand | Programme · app | Base earn | Point value | ≈ value on ฿500 of G95 (13.4 L) | E20 ฿500 (16.9 L) |
|---|---|---|---|---|---|
| **PTT** | blueplus+ (OR) | 1 pt/L standard gasoline; 2/L premium gasohol; 1 per 4 L diesel | 100 pts = ฿20 at the pump | **฿2.67 (0.53%)** | ฿3.38 (0.68%) |
| **Shell** | Shell GO+ (Shell Asia) | 1 pt/L E20; 2/L V-Power 95; 2 per 4 L V-Power Diesel (2021 footnotes) | 100 pts = ฿20 | G95 rate not published | ฿3.38 (0.68%) |
| **Bangchak** | Green Miles (Bangchak app) | 1 pt/L gasohol | 100 pts = ฿20 (500 = ฿100) | ฿2.67 (0.53%) | ฿3.38 (0.68%) |
| **Caltex** | **Kebdao** (new, Oct 2026) | 1 star/L, ≤ 200 L a fill, 2 fills a day, 1,000 L a month | 8 stars = ฿1 | **฿1.67 (0.33%)** | ฿2.11 (0.42%) |
| **PT** | Max Card (Max Me) | 1 Max Point/L | **not published** | ? | ? |

Paid add-ons that cut the litre price: **Shell Plus Package ฿299** (FuelSave Gasohol −฿0.50/L, 50 L a month, + 2 × ฿50 vouchers) and **PT Max Card Plus ฿599 a year** (−฿0.50/L, 100–200 L a month, within a ฿13,000 benefit budget). At the household's ฿300–800 motorbike/car fills (~25–60 L a month) the Shell pack's two ฿50 vouchers are most of its value; Max Card Plus needs ≈ 100 L a month to repay ฿599 from fuel alone. **R**

## 6.2 One-off welcome offers worth taking in December (brand-funded)

| Offer | Value | Who in the household could use it |
|---|---|---|
| blueplus+ wallet first payment ≥ ฿300 at an OR shop (to 15 Dec; 5,000 a month) | **฿100** | anyone who has never paid by xplORe / Blue CONNECT / blueplus+ wallet — a PTT fill of ≥ ฿300 paid from the wallet (a linked credit card counts) |
| blueplus+ new member / first app login (to 31 Dec, coupon to 31 Jan) | ฿20 on a ≥ ฿500 fill | anyone who never logged in to the app |
| blueplus+ E20 ≥ ฿500 after registering in the app (to 31 Dec, once) | 100 pts = ฿20 | E20 users |
| Shell GO+ new member: 2× points on a ≥ ฿500 fill within 15 days (sign up by 31 Dec) | ≈ ฿3 | marginal |
| Kebdao sign-up (and moving old Caltex Rewards points before the 2024 batch expires on 31 Dec) | the old balance | anyone with Caltex Rewards points |

Whether paying with the blueplus+ wallet still lets a card earn its own fuel campaign depends on the bank's wallet rules (Krungsri's Bangchak terms, for example, exclude e-wallet payments) — the `fuel-banks` researcher's call. **R**

## 6.3 Where each brand is near the household

| Brand | Chiang Mai (Baiboon, Takumi) | Bang Saen (Nuta) | Source |
|---|---|---|---|
| Shell | CO sites 0583 / 0589 "THONG T…", 0892 Siriwani; DO 2209 Billion, 2292 Forty Nine; 1270 / 1271 Lamphun | Khao Lam Rd (two, one opposite Sarasas school, 24 h), Wongsaithong on Sukhumvit (Samet) | ledger · Google Maps **T** |
| PTT | `PTTST.C CHIANG MAI UNIV`, `PTTST.C MAEWANG`, `PTTRM_CM THAMMASART`, `PTTST.D SUKHUM SERVICE` | `PTTST.C BANGSAEN` (Long Hat Bang Saen Rd, 24 h), `PTTST.D DEEJAI SERVICE`, `TIDA MAHANAKOR`, `ANG HIN ENERGY`, `PTTRM_CB BANGPRA` | ledger · Maps |
| Caltex | 8 listed stations incl. **GENSTATION (Chom Thong)** and Nopparat Petroleum (Mahidol Rd, city) | Na Chom Thong Gas (Sukhumvit, Tambon Mueang), Pure Thai Energy branch 120, Tek Yong Sap Rungrot (Bang Phra) | Caltex's Pay Day list **V** |
| PT | เชียงใหม่2 (Chotana Rd), เชียงใหม่8 (Pa Daet), หางดง7, others | **บางพระ1** (641/3 Sukhumvit, Bang Phra) | ledger · Maps **T** |
| Bangchak / BSRC | many (`BGN-CHANGPHUEAK`, `BGN-MAHIDOL`, `BGN-SUPER HIGHWAY`, `PEMPOON`, `BSRC-SDA-WAT CHET YOD` …) | Bangchak Nong Mon (Sukhumvit, 24 h), Petroleum & Friend (Khao Lam Rd) | ledger · Maps **T** |

---

# 7. Ends in December · announced for January 2027

**Ends during December**
- **15 Dec**: blueplus+ wallet ฿100 first payment; Smooth Bag redemption; Café Amazon wallet ฿40 (15 Dec only).
- **25 Dec**: blueplus+ Blue Day Friday ×2 (last Friday).
- **31 Dec**: Shell GO+ new-member 2×, V-Power 3×, FuelSave Diesel ฿30 coupon, V-Power Club ฿0.40 / ฿1 per litre, biker deals, Café chocolate ฿59; blueplus+ new-member ฿20 coupon, WELCOME BEUS BUS, Season of Giving, E20 100 points, Grab-driver coupon, PTT × Coca-Cola X99, big-vehicle T-shirt, CardX sign-up points, KBank K Point 20% at OR; **blueplus+ "100 points = ฿20" burn rule** (dated 1 Apr 67 – 31 Dec 69 — watch for its renewal); Kebdao water; **Caltex Rewards points earned in 2024 expire**; ttb CTG and BCG, KTC `CT` (bank side).
- Already ended on 30 Nov: **The 1 × Caltex** (1 point a litre), Bangkok Bank Gas Cash Rebate, Bangchak water and longan gifts, Smooth Bag stamps.

**Announced for January 2027**
- **27 Jan 2027**: the excise cut on **E20 and B20** (28 Oct 2026 – 27 Jan 2027) ends unless the Cabinet extends it; the government said it would review it then. E20 is ฿7.84 below G95 today (29.60 vs 37.44). **T** (thaipublica, pptvhd36, Oct 2026)
- **15 Jan 2027**: Shell Café combo ends; blueplus+ Grab-driver coupon expires; Season of Giving codes usable 15 Jan – 28 Feb.
- **31 Jan 2027**: blueplus+ ฿20 and Café Amazon welcome coupons expire; PTT × TOYOTA ×3 ends; Bangchak's M-150 / Doikham gift ends; UOB `SPW109` (Shell/Caltex) ends.
- **From 1 Dec 2026**: Caltex's Kebdao contracts move from Star Fuels Marketing to SPRC (no change for members announced).
- Nothing announced yet for New Year fuel discounts at any of the five brands (last year: Bangchak ฿5/L off Hi Premium 30 Dec – 4 Jan; Caltex Super Save to 31 Jan).

---

# 8. Not found / couldn't read

- **pttor.com** (OR's corporate site and its oil-price SOAP service) served a CloudFront **maintenance page (403)** throughout this research (first hours of 1 Dec, Bangkok time) to curl, r.jina.ai and headless Chrome; pttstation.com's promotion page shows "ไม่พบข้อมูล". OR's own December promotion list, the Self Serve ฿1/L status and PTT's provincial prices came from blueplus.com and the press instead.
- **ptgenergy.co.th** (PT) blocks this machine behind Cloudflare (curl, headless, r.jina.ai, WebFetch); Wayback has captures only to July 2026. PT's December promotions, price box, station finder and bank deals: **not read** (stations came from Google Maps instead, §4.6). maxme.co.th and maxcardonline.com read fine.
- **Max Point burn rate** (points per ฿50/100/200/500 PT discount) — not published anywhere read.
- **Shell GO+ current earn table** and help centre (JS widget on `api03.shell.com/bluehorizon`); FuelSave 95/91 and FuelSave Diesel earn rates.
- **bcpgreenmiles.com** — 403 to everything, including WebFetch. Bangchak's December member offers beyond the M-150 / Doikham gift.
- **Facebook pages** (PTT Station, Caltex, Shell, Bangchak, PT) now return the login wall through r.jina.ai.
- Payment methods: PromptPay at Shell, Caltex, PT, Bangchak; UnionPay at PTT, Caltex, PT.
- Whether Self Serve ฿1/L ran in November or runs in December.


---

# 9. Logos for the new covers

| Brand | File | Checked today | Colours |
|---|---|---|---|
| **Caltex** (X) | **`commons:Caltex brand logo.svg`** — the current star-in-circle mark with the "CALTEX" wordmark, horizontal, 300 × 106 SVG, public domain ("Logo of Caltex, brand of Chevron Corp"). PNG thumbnail `https://upload.wikimedia.org/wikipedia/commons/thumb/f/f6/Caltex_brand_logo.svg/960px-Caltex_brand_logo.svg.png` (960 × 340, 32 KB) | file page `https://commons.wikimedia.org/wiki/File:Caltex_brand_logo.svg` 200; SVG 200; 960px PNG 200 and viewed — renders cleanly on transparent | brand red **#ED1B2E**, dark teal **#004C5F** (from the SVG fills); a darker red for the theme ≈ **#B5121F** |
| (not this) | `commons:Caltex logo.png` is the **1936–1947** logo (red star in a black circle) — don't use | — | — |
| **PT** (Q) | **`commons:PTG Energy Logo.svg`** — the PT mark (red italic "PT" inside light-green / green swooshes), 240 × 251 SVG, public domain. PNG `https://upload.wikimedia.org/wikipedia/commons/thumb/5/5e/PTG_Energy_Logo.svg/960px-PTG_Energy_Logo.svg.png` (960 × 1006, 69 KB). Used as the Thai Wikipedia article's logo | file page 200; SVG 200; 960px PNG 200 and viewed — renders cleanly, square-ish, suits a centred cover | green **#00A54F**, light green **#80C342**, red **#ED1D24**; a darker green for the theme ≈ **#007A3A** |
| PT (official alternative) | Max Me's reward tile `https://www.maxme.co.th/WebsiteImages/maxcard_สิทธิประโยชน์/pt100.png` (336 × 336, PT logo on a green tile — has a "฿100" caption, so crop) | 200 | — |

Icons: ⛽ for all five; Caltex ⭐ and PT 🟢 if the pages need to be told apart.


---

## Lineage for campaigns.md

| Campaign | Issuer | Pays | Dec 2026 | Pages | Chain |
|---|---|---|---|---|---|
| Shell GO+ new member 2× (≥ ฿500 within 15 days) · V-Power 3× (≥ ฿1,200 / ฿1,500, 5 a month) · FuelSave Diesel 200 L → ฿30 | Shell | points / coupon | 1 Nov – 31 Dec (tiles say 1 Oct) | F | V-Power Club 2× (Jul–Aug) → these |
| Shell V-Power Club ฿0.40 / ฿1 per litre (Gold / Champion, ≥ ฿1,000, 5 a month) | Shell | per-litre discount | **extended to 31 Dec** (was 31 Oct) | F | Jul–Aug → Oct → Dec |
| Shell biker deals (5 × ฿100 V-Power → 100 pts) · Shell Plus Package ฿299 / ฿599 / ฿1,699 · Shell Café combo / ฿59 / 23rd | Shell | — | biker and café ฿59 to 31 Dec; package on sale; combo to 15 Jan; 23rd to 30 Sep 2027 | F | continue |
| blueplus+ new member ฿20 (≥ ฿500) · WELCOME BEUS BUS 2 × ฿10 Café Amazon | OR | coupon | 1 Nov / 25 Nov – 31 Dec; coupons to 31 Jan | P | new |
| blueplus+ wallet first payment ≥ ฿300 → ฿100 (KBank-powered wallet) | OR × KBank | ฿100 | to **15 Dec**, 5,000 a month | P | — |
| Blue Day ศุกร์สมูท ×2 (Fri, ≥ ฿1,000) | OR | points | to **25 Dec** | P | — |
| Smooth Bag e-stamps | OR | bag | stamps ended 30 Nov, redeem to 15 Dec | P | — |
| E20 Green Travel ปี 4 (≥ ฿500 → 100 pts, once) · Grab-driver ฿20 | OR | points / coupon | to 31 Dec | P | — |
| PTT × Coca-Cola (X99 ≥ ฿1,200 → Coke Zero Zero) | OR | gift | 1 Nov – 31 Dec | P | — |
| Self Serve ฿1/L | OR | per-litre discount | **no round found after 31 Oct** | P | Aug → Sep → Oct → ? |
| blueplus+ 100 pts = ฿20 at PTT Station | OR | burn rule | dated to 31 Dec 2026 | P | renewal due |
| Kebdao (Caltex loyalty, 1 star/L, 8 stars = ฿1) | Caltex (SFL → SPRC from 1 Dec) | stars | launched Oct 2026 | X | Caltex Rewards (closed 31 Jul 2026) → Kebdao |
| Kebdao water 1.5 L per ฿1,000 (≤ 6) | Caltex | gift | 1 Nov – 31 Dec | X | earlier water-promo pages in the sitemap (`0126-`, `2026-`, `2606-`, `2608-waterpromo`, not read) → this, now Kebdao members only |
| The 1 × Caltex (1 pt/L; 800 → ฿100) | The 1 / Caltex | points | **ended 30 Nov**, no successor | X T | — |
| Caltex Pay Day ฿0.30/L | Caltex | discount | 30 Sep only; none since | X | — |
| KTC `CT` (points → 15%, ≥ ฿900) · ttb `CTG` (3% ≤ ฿18 / 5% ≤ ฿30) · UOB `SPW109` `USC` / `SCP` | KTC · ttb · UOB | as advertised by Caltex | to 31 Dec · 31 Dec · 31 Jan 2027 | X | bank side (`fuel-banks`) |
| Max Card Plus ฿599 (choose-your-way, ฿0.50/L 100–200 L a month) | PTG (Max Card) | per-litre discount | standing since 1 Nov 2025; no December boost | Q | fixed package (to Oct 2025) → choose-your-way |
| Max Point (1 pt/L at PT) and transfers (Krungsri 1,200 → 800, KTC 450 → 300, UOB 200 → 100, First Choice 1,200 → 800) | PTG | points | standing | Q | — |
| Bangchak Green Miles drink gift (≥ ฿1,200: M-150 / Doikham) | Bangchak | gift | 21 Oct – 31 Jan 2027 | D | — |
| Bangchak ฿1/L member day | Bangchak | discount | 13 Nov only (ended) | D | 20 Aug → 13 Nov → ? |

## New site tricks for research-methods.md

- **blueplus.com** (OR loyalty): the promotion list is server-rendered into `__NEXT_DATA__` (`props.pageProps.data`, a JSON string holding `promotionId`, dates, titles), but some tiles (Season of Giving, Welcome) are added client-side — take their IDs from the rendered DOM (`id="PROMOTION_LIST_CARD_<UUID>_DESC"`). Detail pages are `/news-and-promotion/promotion/detail?id=<uuid>` and need **headless Chrome** (`--virtual-time-budget` ≈ 12–15 s); the Blue Day ×2 terms carry the **per-litre fuel earn table**. Run Chrome **one or two at a time**: five parallel instances all hung until the alarm.
- **pttor.com** and `orapiweb.pttor.com` returned a CloudFront **maintenance page (403, 711 bytes)** on 1 Dec to every method; Wayback's CDX returned 503. Fall back to blueplus.com, pttstation.com (SPA; its promotion page was empty) and the press (**matichon.co.th reads in headless Chrome**, though curl and WebFetch get 403).
- **caltex.com/th** (Chevron AEM, run by SPRC): plain curl reads every page; the sitemap `https://www.caltex.com/th/sitemap.xml` lists pages with `lastmod` (its `<loc>`s say `chevronlubricants.com/th/th/…`; swap the host to `www.caltex.com`). The promotions hub tiles need headless Chrome. **Promotion pages carry participating-station tables** (`caltexpayday.html`: 482 stations with operator company, address, province, lat/long) — the way to map a dealer's company-name descriptor (`GENSTATION CO.,LTD` = บจก. เจนสเตชั่น) to the Caltex brand.
- **ptgenergy.co.th** (PT): Cloudflare blocks curl, headless Chrome, r.jina.ai and WebFetch from this machine. **www.maxme.co.th** (earn table, point transfers, Max Me services) and **maxcardonline.com** read with plain curl / headless. Wayback has ptgenergy captures to Jul 2026 (`Products/IndexMembershipCard`, `IndexMaxCardPlus`, `IndexBankCard`).
- **Kapook's daily price table** (`https://gasprice.kapook.com/gasprice.php`, plain curl) lists PTT, Bangchak, Shell, Caltex, IRPC, PT, Pure, Susco side by side — the fallback when a brand's own price service is down (PTT and PT this month). Third-party: label **T**.
- **Shell's 2021 press releases** (`/en_th/about-us/news-and-publications/media-releases/…` + `.model.json`) carry the GO+ base earn rates in their footnotes; the help centre is still an unreadable widget. `support.shell.co.th` (old Zendesk) now 301-redirects into that widget.
- **Facebook through r.jina.ai** now lands on the login wall for brand pages (PTT Station, Caltex, Shell, Bangchak) — it worked for small pages in October.
- **App Store search** (`itunes.apple.com/search?term=<brand>&country=th&entity=software`) finds each brand's loyalty app and seller (Kebdao = Star Fuels Marketing; Max Me = Max Card Co.; blueplus+ = OR), and `lookup?id=` gives the description and release date — useful when the programme's own site is blocked.
- **zsh traps in one-liners**: `path=` overwrites `$PATH` (curl and tr vanish), and `set -- $var` doesn't word-split; use other variable names.
