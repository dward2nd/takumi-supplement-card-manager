---
tags: [catalogue-research, promotion]
---

# Campaign lineage — every campaign the catalogue research has met

The payment campaigns found while writing the [[../databases/promotion-catalogues|Promotion Catalogues]] pages, grouped by issuer. Each row gives a campaign's **predecessor → successor** chain, the pages it appears on, and where the household tracks it (a [[../promotions/uob-one-2026|promotion note]] or a [[../concepts/promotion-bureau|Promotion Bureau]] class). Banks renew most campaigns monthly or quarterly under a new code, so each month's research starts here:
- **continues**: check the end date;
- **ended**: look for the successor;
- **not published yet**: look again.

- **Pages**: **M** Makro · **G** GO Wholesale · **S** Shopee · **T** The 1 (Central The 1 in Sep) · **L** Lazada · **K** TikTok Shop. Lazada and TikTok Shop were Sep only. · **H** Sriphat Medical Center · **Y** Yunomori Onsen & Spa (both from Oct 2026) · **E** Thaiticketmajor (event tickets, from 3 Oct 2026) · **A** Apple Products (Apple and its resellers, from 3 Oct 2026) · **U** UNIQLO (from 5 Oct 2026) · **J** Jampha Savemart (แจ่มฟ้า, from 6 Oct 2026) · **C** CMU Tuition (Chiang Mai University's semester fees, page dated Nov 2026, researched 22 Oct 2026). · **F** Shell · **P** PTT (petrol stations, from Nov 2026) · **B** AIS Bill Payment · **D** Bangchak (both from Nov 2026) · **X** Caltex · **Q** PT (PTG Energy's stations; both from Dec 2026) · **Z** Allianz Ayudhya · **I** MUJI · **N** ThaiMart (all three from Jan 2027; the January reports' own tables write MUJI as J and ThaiMart as H).
- **Detail**: each month's research reports: [[2026-10/krungsri-group|Krungsri group]] · [[2026-10/the1|The 1]] · [[2026-10/kbank-cardx-uob-ttb|KBank / CardX / UOB / ttb]] · [[2026-10/ktc-aeon-other-banks-networks|KTC / AEON / other banks / networks]] · [[2026-10/merchants-wallets|merchants and wallets]] · [[2026-10/all-spend|offers that name no merchant]] · hospital and spa (2 Oct): [[2026-10/sriphat|Sriphat]] · [[2026-10/yunomori|Yunomori]] · [[2026-10/health-beauty-spa|health, beauty and spa campaigns]] · [[2026-10/all-spend-hospital-spa|offers that name no merchant, at a hospital and a spa]] · Thaiticketmajor (3 Oct): [[2026-10/thaiticketmajor|the merchant]] · [[2026-10/ticketing-krungsri-ktc-aeon|Krungsri group, KTC, AEON]] · [[2026-10/ticketing-other-banks-networks|other banks and networks]] · [[2026-10/all-spend-ticketing|offers that name no merchant, at a ticket agency]] · UNIQLO (5 Oct): [[2026-10/uniqlo|the merchant]] · [[2026-10/uniqlo-krungsri-ktc-aeon|Krungsri group, KTC, AEON]] · [[2026-10/uniqlo-uob-kbank-ttb-others|UOB, KBank, ttb, CardX, other banks]] · [[2026-10/all-spend-uniqlo|offers that name no merchant, at UNIQLO]] · Jampha (6 Oct): [[2026-10/jampha|the merchant]] · [[2026-10/supermarket-jampha-banks|bank and network campaigns]] · [[2026-10/all-spend-jampha|offers that name no merchant, wallets, card earning]] · CMU tuition (22 Oct): [[2026-10/cmu-tuition|CMU's channels and fees]] · [[2026-10/education-krungsri-ktc-aeon|Krungsri group, KTC, AEON]] · [[2026-10/education-uob-kbank-ttb-others|UOB, KBank, ttb, CardX, other banks]] · [[2026-10/all-spend-tuition|offers that name no merchant, at a tuition payment]]. · **November 2026** (1 Nov): [[2026-11/krungsri-group|Krungsri group]] · [[2026-11/the1|The 1, Central The 1, GO]] · [[2026-11/kbank-cardx-uob-ttb|KBank / CardX / UOB / ttb]] · [[2026-11/ktc-aeon-other-banks-networks|KTC / AEON / other banks / networks]] · [[2026-11/merchants-wallets|merchants and wallets]] · [[2026-11/fuel-stations|Shell and PTT]] · [[2026-11/all-spend|offers that name no merchant, card earning, fuel]] · [[2026-11/ais-bill-payment|AIS bill payment]] · [[2026-11/bangchak|Bangchak]].
- **Figures** are the October terms unless marked; the reports have every tier and source.

## First Choice and XU

| Campaign | Pays | Sep 2026 | Oct 2026 | Pages | Tracked |
|---|---|---|---|---|---|
| NW3 → **NW4** | pooled all-spend ladder: ฿200 per whole ฿10,000 a month | NW3 (+฿500 at ฿200k; supermarket slips > ฿10,000 excluded), ended 30 Sep | NW4, 1 Oct – 31 Dec: cap ฿2,000/month; supermarkets and fuel count up to ฿30,000/month each; MCC 5199 out; ticketing isn't excluded | M G H Y E J C | [[../promotions/first-choice-nw3]] · `nw4.py` |
| ON3 → **ON4** | Shopee / Lazada / TikTok ladder | ON3, ended 30 Sep | ON4, 1 Oct – 31 Dec: new ฿25 step at ฿2,000; +฿610 at ฿150k | S L K | [[../promotions/first-choice-2026h2]] · `on4.py` |
| IS3 → **IS4** | insurance, per slip | IS3, ended 30 Sep | IS4, 1 Oct – 31 Dec | — | `is4.py` |
| DLV3 | delivery ladder (ShopeeFood counts) | 1 Sep – 31 Dec | continues | S | `dlv3.py` |
| TR3 | travel | 1 Sep – 31 Oct | continues | — | — |
| BTS draw (WORLD TOUR 'ARIRANG') | draw rights for Visa slips ≥ ฿1,500 (hospitals count) | 1 Aug – 15 Nov | continues; round 3 counts 1 Oct – 15 Nov. The concert itself is sold on Thaiticketmajor, and a TTM Visa slip ≥ ฿1,500 earns a right like any other (reading) | H E | `bts.py` |
| KFVSEP150/350 → **KFVOCT150/350** → KFVNOV → KFVDEC | Shopee monthly codes: ฿150 off ฿1,200, ฿350 off ฿3,000 | Sep codes | same values; Nov and Dec already listed | S | — |
| XUSEP → **XUOCT** → XUNOV → XUDEC | XU Shopee code: ฿150 off ฿1,000 | Sep code | same | S | — |
| KSCINS09 → **KSCINS10** | Shopee installment code, any Krungsri Consumer card | ฿1,500 off ≥ ฿12,000 (65 codes) | ฿1,400 off ≥ ฿10,000 (83 codes) | S | — |
| REDONL | XU points: 1,000 → ฿180 on an online slip ≥ ฿2,000 | — | 1 Oct – 31 Dec | S | — |
| RSF1 → **RSF2** | First Choice loan-line cards paying with Visa anywhere: 3%, ฿300/month (not the household's card) | RSF1 | RSF2, 1 Oct – 31 Dec | — | — |
| First Choice Makro page | Makro scan-to-pay (UCHOOSE), lucky draw | to 29–30 Sep | **page removed**; Makro now sits under NW4 | M | — |
| U PLAN medical (`epr-hospital`) | 0% for 3 months at 11 public hospitals incl. รพ.มหาราชนครเชียงใหม่ (no points); else from 0.39%/month | running | continues to 31 Dec; whether a Sriphat slip counts is unknown | H | — |
| HOS (hospital installments) | 0% up to 10 months + ฿120–2,400 per installment slip ≥ ฿10,000; Chiang Mai Ram listed | all 2026 | continues | H | — |
| BLUE PLUS `RECB` | health & beauty slip ≥ ฿10,000 → 5,000 points for ฿900 (18%); "private hospitals only" | — | **from November** | H Y | [[../promotions/first-choice-privilege-2026]] |

## Krungsri Card

| Campaign | Pays | Sep 2026 | Oct 2026 | Pages | Tracked |
|---|---|---|---|---|---|
| SUP1 | per slip ฿35 / ฿120 at Makro (UCHOOSE scan) + Makro PRO, GO, Big C, Tops | 1 Aug – 31 Oct | **last month** | M G T | [[../promotions/krungsri-card-2026]] · `sup1.py` |
| SUP2 | ฿700 at ฿60,000 a month (not registered) | 1 Aug – 31 Oct | last month | M G | — |
| ONQ3 | online ladder ฿40 / ฿170 / ฿350 (VISA, JCB, Lady) | 7 Aug – 30 Nov | continues; at Jampha only by paying its PromptPay QR in TrueMoney with Krungsri VISA (unconfirmed) | S L K J C | `onq3.py` |
| NOW 5% online | ฿25 per ฿500 online slip, ฿300/month; QR excluded | standing | continues; a card payment on thaiticketmajor.com counts (reading: the travel exclusion names only travel tickets). **From Nov 2026 no longer at Makro / Makro PRO (MCC 5199 now excluded) or through TrueMoney** (user, 2026-11-06) | M S E C | `krungsri_now.py` |
| PTT2 · EAT | fuel per slip · dining ฿100 + ฿100 | 1 Jul – 31 Oct | last month | T | `ptt2.py` · `eat.py` |
| Bangchak 1% + BC3P → **Bangchak700 1% + BXP** | Bangchak per whole ฿800 → per whole ฿700 | ended 30 Sep | 1 Oct 2026 – 31 May 2027; BXP rounds 1 Oct–31 Jan, 1 Feb–31 May | — | `bangchak.py` · `bxp.py` |
| **LADY'S FASHIONISTA** (Krungsri Lady only) | ฿140 per whole ฿2,000 slip at ZARA, H&M, JASPAL, Pomelo, SEPHORA, EVEANDBOY, Adidas; ฿560/month; no points on what earns it | 1 Jan 2025 – 31 Dec 2026 | continues to 31 Dec | — | `lady_fashionista.py` |
| J Dining → **JOY DINING 3×** | JCB dining ฿30 per ฿1,000 → 3× points, no cashback | ended 30 Sep | 1 Oct 2026 – 31 Dec 2027 | — | `jdining.py` (Sep) |
| KCCPAYDAY / KCCPAYDAYH | Shopee Payday codes | 25–30 Sep | **not published yet** | S | — |
| HALO | Krungsri VISA: ≥ ฿6,000 across dining + supermarket + fuel → Bar B Q Plaza ฿255 | Aug–Oct | last round (Makro excluded); Jampha counts as the supermarket leg (MCC 5411) | G J | — |
| JSU | Krungsri JCB at Tops: ฿100 per slip ≥ ฿1,000 | 1 Aug – 31 Oct | last month | T | — |
| CRD | Central Midnight Sale / Robinson Pay Day: store coupon + card cashback | 23 Sep – 4/5 Oct | ends 4–5 Oct | T | — |
| **HHQ4** | Thai Watsadu / BnB per slip ฿130–4,100 | — | new, 1 Oct – 31 Dec | T | — |
| LOTA / LOTB | Lotus's (outside these pages) | — | from Oct | — | `lotus_exclusive.py` |
| **UNQ** | UNIQLO per slip ฿150 per ฿3,000 to ฿450; from ฿10,000 ฿800 on Krungsri JCB, ฿700 others; cap = the top tier per primary account a month; register once (081-927-9999); no "not combinable" line in its cashback box; Krungsri publishes no page of its own | — | new, 1 Oct 2026 – 28 Feb 2027; registered | U | [[../promotions/uniqlo-2026]] · `uniqlo.py` |
| **J SHOPPING 3×** · JCB Ultimate 5× | Krungsri JCB Platinum 3× at UNIQLO and Japanese brands, ≤ 400 bonus points a month; JCB Ultimate 5× (1,600) from 21 Oct | — | 1 Oct 2026 – 31 Dec 2027; **UNIQLO only to 28 Feb 2027** | U | — |
| **all-plaza** | points → 13% Mon–Thu / 15% Fri–Sun on a slip ≥ ฿1,000 at every plaza-zone shop of Central malls (both Chiang Mai Centrals), USSD `*465*12581*…#` the same day; not online | — | new, 1 Oct – 31 Dec | U | — |
| **JCLD** | Krungsri JCB: 1 Japan-tour draw right per full-pay slip ≥ ฿1,000; register once | — | new, 1 Oct 2026 – 31 Jan 2027 | U | — |
| Points: Online Lover, pay with points, PT26, Makro e-voucher | Shopee codes 899 → ฿100…; points → cashback ฿0.10; 1,100 → ฿100 Makro | all year | continues | M S J | — |
| **MED1 / MED2** | hospital per slip ฿170 (฿15k) … ฿5,500; +฿1,500 at ฿700k | — | new, 1 Oct – 31 Dec; Bangkok hospitals only | H | — |
| **PT26** | points → cashback ฿0.10/pt at medical and personal-care MCCs (8062, 8011, 8099, 7230, 7297, 7298 …), primary cards | all 2026 | continues | H Y | — |
| HOS · Lady light pay | hospital 0% up to 10 months (Chiang Mai Ram, Lanna) · Lady 0% × 4 at 7230/7298 | all 2026 | continue | H Y | — |

## Lotus's

| Campaign | Pays | Sep 2026 | Oct 2026 | Pages | Tracked |
|---|---|---|---|---|---|
| LBS3 | big-ticket ladder incl. Makro (every channel), Thai Watsadu, Power Buy | 1 Sep – 31 Dec | continues | M T | [[../promotions/lotuss-lbs3]] · `lbs3.py` |
| LMK2 | ≥ ฿800,000 of Makro PRO → up to ฿5,000 (first 100) | 1 Sep – 31 Dec | continues | M | — |
| LYY1 | online / delivery ladder (not registered) | 1 Sep – 31 Dec | continues | S L K | — |
| SMP1 · **SMT2** | department stores, fashion (**names UNIQLO**), cosmetics, IT and phone bills, B2S / OfficeMate ladder: ฿70 per ฿3,500 a month … · ฿200 at ≥ ฿2,000 in Oct (first 500, register before spending) | SMP1 1 Sep – 31 Dec | SMT2 new, Oct only; **both registered** before 1 Oct (user, 2026-10-05) | T A U | [[../promotions/lotuss-smp1]] · `lotus_shopping.py` |
| **LAN** | at Lotus's itself (stores, Lotus's Shop Online; no e-wallet) ladder: ฿40 per ฿2,000 a month up to ฿200, or ฿300 per ฿20,000 up to ฿600; highest tier only | — | new, 1 Oct – 31 Dec; **registered** by 2 Oct (user, 2026-10-05). `CB MLO_Promotion …` ฿40 a month (Jul, Aug) may be its Q3 predecessor | — | [[../promotions/lotuss-lan]] · `lotus_store.py` |
| **QRT4** | 10% (≤ ฿10) per ฿100 slip in fashion, department stores, private hospitals / clinics / pharmacies, restaurants, home; Tap & Go ฿10 a month + QR UCHOOSE / TrueMoney ฿40 a month (Lotus's Mastercard) | 1 Jul – 31 Dec; paying (`CB TMN QR QRT4SEP26`) | continues | — | [[../promotions/lotuss-qrt4]] · `lotus_qr.py` |
| **ช้อปฮีลใจ** (`SHJB40`–`SHJB43`) | invited only: 50% of one slip ≥ ฿200, ฿100 a week, at Watsons, UNIQLO, MR.D.I.Y, Grab Delivery, KFC, Sushiro; register every Sunday 10:00, first 800 | — | 4–25 Oct; Nov rounds 1–29 Nov for 3 slips 1–15 Oct | U | — |
| LOTUSCR9 → **LOTUSCR10** → LOTUSCR11 | ShopeeFood ฿60 off ≥ ฿250 | Sep code | Oct code | S | — |
| Shopping-bag promo | ฿70,000 of spend → a suitcase (invited) | 1 Sep – 30 Nov | continues | M | — |
| LHB2 | health, beauty, spa, pets ladder: ฿65 at ฿5,000, ฿130 per ฿9,000 (≤ ฿520), up to ฿3,600; public and private hospitals | 1 Jul – 31 Oct | **last month**; successor not published; **not registered** | H Y | — |
| **LFS4** | ฿200 at ≥ ฿4,000 in the LHB2 categories, first 500, register before spending | — | new, 1–15 Oct; **not registered** | H Y | — |
| Invited Q4 segments (`small-ticket-a/b-q4-26`, `shopplearn`, `matching-merchant`) | per slip / monthly ladders; hospitals excluded, spas not | — | 1 Oct – 31 Dec, invitation only | Y C | — |

## Central The 1 card (Krungsri Consumer)

| Campaign | Pays | Sep 2026 | Oct 2026 | Pages | Tracked |
|---|---|---|---|---|---|
| GWS3 | GO per slip ฿35 / 95 / 400 / 1,800 + 10 points per ฿100 | 1 Aug – 31 Oct | last month | G T | — |
| **Thai Ticket Major** (`thai-ticket-major-202601`) | ฿100 on one slip ≥ ฿100 at thaiticketmajor.com or a stand-alone outlet, per primary account per month; first 1,500 UCHOOSE registrants each month, re-register monthly | all 2026 | continues | E | — |
| **T1 MAGICAL DAY** (CRCT1) | one slip ≥ ฿4,000 → ฿1,000 e-voucher + ฿2,000 pack; ≥ ฿1,000 at Tops/Muji/B2S → ฿200 + ฿500 | announced | 1–13 Oct | G T | — |
| TOPS3 → **TOPS4** | Tops per slip 3–4%; +฿300 for ≥ ฿3,000 every month | TOPS3, ended 30 Sep | TOPS4, 1 Oct – 31 Dec (bonus needs Oct, Nov and Dec) | T | — |
| Tops Care Q3 → Q4 · SuperSports Q3 → Q4 | same terms | ended 30 Sep | 1 Oct – 31 Dec | T | — |
| GO Pick The Deal | ฿65 coupon at ≥ ฿3,500, stickers | 19 Aug – 30 Sep | **ended**, no successor | G T | — |
| CMN3 · RPAY9 | Central Midnight Sale · Robinson Payday: coupon + cashback | 23 Sep – 5 / 4 Oct | ending; no Oct round published yet | T | — |
| Central App Midnight Sale → **Central App Monthly Q4** | ฿150 / ฿500 off, or 10% (REDZ 5%) | to 5 Oct | Q4 new, 1 Oct – 31 Dec | T | — |
| TWD4 (+ UCHOOSE e-coupons) | Thai Watsadu 3% off + daily cashback; ฿200 / ฿100 coupons | 25 Sep – 7 Jan | continues | T | — |
| PWB3 → **PWB4** | Power Buy | to 7 Oct | PWB4 from 8 Oct, **terms not published yet** | T | — |
| **MJT2** · **GG2** · **CGT2** | Muji · good goods · gift-card cashback | — | new, Oct–Dec / to 15 Jan | T | — |
| **B2SN1** · OFMN · CMK2 · BDN · IBR · STC | B2S · OfficeMate · Matsukiyo · buffets · iberry · Starbucks | running | continue; **B2SN1 registered** by 6 Dec (user) | T | [[../promotions/central-the1-b2s]] · `b2s.py` |
| SO-code (Starbucks e-coupon) | ≥ ฿100 at Starbucks in Central malls → ฿100 coupon; new code monthly | not on the Sep page | **SO10** | T | — |
| SE9 → **SE10** | Shell ≥ ฿100 → ฿100, monthly code, first 1,500 | SE9 | SE10 | T | — |
| EAT · CPN dining · PTT · EVT2 · TNL | dining · Central Chiangmai plaza dining · PTT · EV · online ladder | to 31 Oct | last month (CPN has a fresh Oct pool) | T | — |
| ก้าวรับพอยท์ · T1TG2 · Qatar | steps-for-points · Thai Airways · Qatar | — | new, Oct | T | — |
| LUXE upgrade | REDZ → LUXE first year free | to 31 Oct | last month | T | — |
| **HBF** Happy Health & Beauty Fest | hospitals, beauty and spa, monthly: ฿100 at ฿15k … ฿3,500 at ฿250k; QR/e-wallet excluded; Bangkok Hospital Chiang Mai excluded from 1 Sep | 1 Aug – 31 Oct | **last month** (Central The 1 card only) | H Y | — |
| **HP2** Happy Health Together | per slip ≥ ฿15k at named private hospitals (Bangkok Hospital Chiang Mai yes, Sriphat no) | 1 Sep – 31 Dec | continues | H | — |
| U PLAN (`u-plan-202601`) · HOS (`cat-hospital-202605`) | the same 11-public-hospital 0% × 3 · hospital installments + cashback | all 2026 | continue | H | — |

## The 1 membership and GO Wholesale's own

| Campaign | Pays | Sep 2026 | Oct 2026 | Pages | Tracked |
|---|---|---|---|---|---|
| The 1 PAYDAY (GO) | 1,500 points → ฿400 off ≥ ฿4,500 | 25 Sep – 1 Oct | **ended 1 Oct**; Oct round not posted | G T | — |
| Super Wednesday (GO) | 800 points → ฿200 off ≥ ฿2,500, Wednesdays | all year | continues | G T | — |
| The 1 Point Festival | 1,000 points → ฿150; bank-transfer bonus | 1–22 Sep | ended; nothing in Oct | T | — |
| Hug the Earth (GO) | 5 packs of Namthip → +100 points | — | new, 30 Sep – 27 Oct | G T | — |
| Fresh-vegetable coupon (GO) | ≥ ฿300 of listed vegetables → ฿90 | — | 30 Sep – 13 Oct | G | — |
| Stick & Save (GO) | sticker-book discounts | 19 Aug – 30 Sep | **ended** | G | — |
| Run Challenge (Central / Robinson) | 5 km run → ฿300 / ฿400 coupon | — | new, Oct | T | — |

## KBank

| Campaign | Pays | Sep 2026 | Oct 2026 | Pages | Tracked |
|---|---|---|---|---|---|
| ช้อป MAKRO **MKR** (round 1 → round 2) | Makro monthly: ฿100 per ฿10k, cap ฿200 → ฿100 at ฿10k / ฿240 at ฿20k | 1 Aug – 30 Sep, K Scan to Pay in store | 1 Oct – 31 Dec, card swipe counts; **re-register** | M | [[../promotions/kbank-makro]] |
| **Thaiticketmajor** | ฿120 (฿200 on The Wisdom / The Premier) on a slip ≥ ฿200 at thaiticketmajor.com, ticketmaster.co.th or a stand-alone outlet; 1 right a person a month, 1,000 people a month (+250); register in K PLUS from the 1st; silent on supplements | 1 Mar – 31 Dec | continues | E | — |
| Visa × Maroon 5 draw | KBank Visa only: a right per ฿1,000 of any spend; 40 pairs of seats (show 9 Feb 2027); register in K PLUS first | 1 Sep – 31 Oct | **last month** | E | — |
| HYP | supermarkets ฿75 / 300 / 700 / 1,250 a month (not Makro) | 15 Jul – 31 Oct | last month; every MCC 5411/5333 shop, so Jampha counts (physical card only there, 2% fee) | G T J | — |
| Double Day **DBD** | Shopee + Lazada + TikTok on 3 days: ฿70–1,600 (not the KBank Shopee card) | 8–10 Sep | **final round 9–11 Oct** | S L K | — |
| PLUSTINUM Season 3 · monthly e-coupon | ≥ ฿30,000 → Starbucks ฿400 · ≥ ฿10,000 → a ฿200 coupon on the 15th | Aug–Oct | last month (re-register for Oct) | M G H Y J C | — |
| KBank Shopee card | ×5 / ×10 K Point, Coins 1%, 1,000 K Point → ฿150 code | standing | continues | S | — |
| UQN | UNIQLO per slip ฿100 / 200 / 300 at ฿3,000 / 6,000 / 9,000, ฿600 from ฿12,000; +200 / 400 / 600 K Point; no "not combinable" line | — | new, 1 Oct 2026 – 28 Feb 2027; registered on every KBank card 1 Oct | U | [[../promotions/uniqlo-2026]] · `uniqlo.py` |
| **BCB** | K Point → 10% at any shop in participating malls (Central Pattana included; names no shop); SMS every time | 1 Aug – 31 Dec | continues | U | — |
| **BCB** (Supermarket, ACCS260210) | K Point = slip → 10% at any Supermarket-category shop, SMS `BCB <12> <amount>` → 4545888 every time | 1 Mar 2026 – 28 Feb 2027 | continues | J | — |
| **LINE Points on-top** | KBank LINE Points card: +50 points at ฿5k–14,999 a month, +200 at ≥ ฿15k; +800 at ฿80k cumulative (on the card's 1% anywhere) | 1 Sep – 31 Dec | continues | H Y | — |
| HP4 / MHP4 / HL · BD4 | hospital cashback (Bangkok lists) · Bangkok Hospital group installments 0% × 6 + ฿250–3,000 (Bangkok Hospital Chiang Mai) | — | new, 1 Oct – 31 Dec | H | — |
| K PLUS hospital 0% | any MCC 8062 slip ≥ ฿50,000 → 0% for 3 months | — | 1 Oct – 31 Dec | H | — |
| New card `NCCS260871` | ≥ ฿15k / 30k / 80k in 30 days → 5,000 / 12,000 / 45,000 K Point (Nuta only qualifies) | approved from 1 Aug | to 31 Jan 2027 | H | — |

## CardX / SCB

| Campaign | Pays | Sep 2026 | Oct 2026 | Pages | Tracked |
|---|---|---|---|---|---|
| MR1 / MR2 (Makro) and SP1 / SP2 (supermarkets) → **HY1 / HY2 / HYP** | hypermarket per slip ฿40 / 200 / 720 at Makro (store + PRO), GO, Big C, Lotus's; +฿3,000 at ฿300k | MR1 22 Jul – 30 Sep; SP1 1 Jul – 30 Sep | HY1 1 Oct – 31 Dec, cap ฿1,440/month; no QR rule | M G | [[../promotions/cardx-hypermarket]] |
| **Thaiticketmajor `CCTM`** (C6901955) | ฿200 on one slip ≥ ฿1,000 a month across all CardX cards (JCB included), ฿2,400 per campaign; SMS `CCTM` monthly (CardX's box: on the day, with the amount); 120 rights a month per card family | — | new, 1 Oct 2026 – 30 Sep 2027 | E | — |
| **`ERCB` Let's have more fun** (C6901930) | ฿25 per slip ฿2,000–9,999, ฿150 per slip ≥ ฿10,000 at named entertainment merchants incl. Thaiticketmajor and Ticketmelon; 1 slip a day, ฿150/month, ฿600 per campaign; register once; stacking with `CCTM` not stated | — | new, 1 Oct 2026 – 31 Jan 2027 | E | — |
| Ticketmelon event discounts · `TREAT1–5` | In The Mood 10%, The Ghost Halloween 5%, Black Crystal 10%; POINTX 1–5× the slip → 10–50% (฿0.10 a point) at Ticketmelon | — | Oct–Dec; Ticketmelon only | E | — |
| **SU1 / SU2** | supermarkets (Tops, Rimping…) per slip ฿35 / 120 / 520; not GO | — | new, 1 Oct – 31 Dec | T | — |
| **CARDXSAT** · **CXSPM10** | Shopee Saturdays ฿170 off ≥ ฿1,500 · Shopee Mall ฿300 off ≥ ฿2,000 | — | new, Oct–Dec | S | — |
| POINTX online (OSD) | points = slip → 14%; 20% on 9–11 Oct and 25–31 Oct | Jun – Dec | continues; at Thaiticketmajor only through TrueMoney / ShopeePay (named-merchant list) | S E | — |
| PAYDAY (BPD, OXP, PDT/PDL/PDG) | big online slip ฿3,000; POINTX; Tops/Lotus's/Gourmet ฿100 | monthly | continues | S T | — |
| CARDXOCT | ShopeeFood ฿50 off ≥ ฿280 | Sep code | Oct code | S | — |
| **HPB** · `topmain-hospital` · hospital installments | per slip from ฿10k at listed hospitals (Bangkok Hospital Chiang Mai in HPB) | — | new, 1 Oct – 31 Dec | H | — |
| NHP1–NHP5 | POINTX 1–5× the slip → 10–50% at participating MCC 8062 hospitals (฿0.10/pt) | 1 Apr – 31 Dec | continues | H | — |
| UQC / UQB (Jul–Sep: ฿100 per ฿3,000, ฿700 from ฿12,000) → **UQC / UQB** | UNIQLO per slip ฿120 per ฿3,000, **฿700 from ฿10,000**, ฿700 a month per person; register once per card (→ 4545777); paid in two rounds (by 31 Jan / 30 Apr 2027) · UQB POINTX = slip → 10% (SCB WEALTH weekends 20%) | 1 Jul – 30 Sep | new round 1 Oct 2026 – 28 Feb 2027 (`uniqlo-oct26-usc06`); UNIQLO's own CardX page still shows Q3; **Nuta's CardX JCB not registered** | U | [[../promotions/uniqlo-2026]] · `uniqlo.py` (Bureau row from 2026-10-05) |
| **BTP4** เติมเต็มความสวย · BTP1 | POINTX equal to the slip → 10% weekdays / 12% weekends at MCC 5947/5977/7298/7230 · BTP1 10% (terms name 5947 only) | BTP1 6 Jan – 31 Dec | BTP4 new, 1 Oct – 31 Jan | Y | — |
| CDM3 (`cc-mone-…-oct-2026`) | ≥ ฿10k / ฿30k in October → Starbucks ฿200–600, invite-only | — | Oct only | — | — |

## UOB

| Campaign | Pays | Sep 2026 | Oct 2026 | Pages | Tracked |
|---|---|---|---|---|---|
| MPW692 · MPW765 · MPW611 | Makro PRO 37th · Makro PRO 9.9 · Makro i-Plan | ended 29–30 Sep | successor **MPW823** (below); a 10.10 double day is possible, not published | M | — |
| **MPW823** UOB Makro 26th "Gold Mission" `UMK26` | UOB Makro card only. Mission 1: Makro stores, monthly ≥ ฿50k / 150k / 400k → ฿150 / 800 / 2,500 (cap ฿7,500). Mission 2: **Makro PRO app**, per slip ≥ ฿10k / 30k / 60k → ฿150 / 500 / 1,200 (cap ฿3,600). Mission 3: other spend, not MCC 5411, ≥ ฿10k a month → ฿300 (cap ฿900). All three → +฿1,000 Makro voucher. Gold-bar draw, 1 right per ฿1,000. Not combinable | — | new, 1 Oct – 31 Dec (published after the 1 Oct sweep; user, 3 Oct); **registered 3 Oct** | M | [[../promotions/uob-makro-gold-mission]] · `uob_makro.py` |
| EPW538 → **SPW796** | e-commerce / e-wallet ฿100 per ฿5,000, ≤ ฿200/month | EPW538, ended 30 Sep | SPW796, 1 Oct – 31 Dec, SMS `EC` again; a named-app list, so a card payment on a ticket site doesn't count, only through ShopeePay / TrueMoney | S L K E | [[../promotions/uob-epw538]] · `spw796.py` |
| OLQ3 → **OLQ4** | online 0% installments + ฿100–2,000 cashback | ended 30 Sep | OLQ4, 1 Oct – 31 Dec | S | — |
| SPW592 | supermarkets ฿50 / ฿150 a month (SMS `SH` monthly; not registered) | 1 Jul – 31 Dec | continues | G T | [[../promotions/uob-spw592]] |
| UOBSUN | Shopee Sundays ฿300 off ≥ ฿2,500 | 5 Jul – 27 Dec | continues | S | — |
| Double Day DPW673 | ≥ ฿65,000 on marketplaces in 3 days → a suitcase | — | 9–11 Oct (then 10–12 Nov, 11–13 Dec) | S | — |
| UOB One 1% · 10%/5% · UOB World ×5 · UOB Makro ×2 on the 16th | standing card benefits; a Makro store paid **through TrueMoney** (`TMN MAKRO`) earns UOB One's 1% (reconciled; nothing from 2027, [[../promotions/uob-one-2027]]) and probably UOB World's e-wallet ×5 | standing | continue; UOB World's ×5 follows the network's e-commerce flag, so thaiticketmajor.com earns it (Takumi's 2025 rows are ×5) | M G S H Y E | [[../promotions/uob-one-2026]] · [[../promotions/uob-world-points]] |
| **UOB Premier 5% supermarkets** (`PRS`) | Tops, Central Food Hall, Gourmet, Home Fresh Mart, Villa, Foodland: 5% per slip ≥ ฿800, in store, ฿500/month; ×4 points at department stores | all 2026 | continues; **not registered**, since the household rarely shops at those stores (user, 2026-10-01) | T | — |
| CEN · Central instant discount · RBS | Central / Robinson cashback and points | to 5 Oct / all year | continue | T | — |
| UNO · **PPF** | UNIQLO per slip ฿150 per ฿3,000 to ฿450, ฿800 from ฿12,000, ฿800 a month per cardholder (household pooled); SMS **every time**; excludes branches inside a department store (no list published; both Chiang Mai stores are mall units); the only UNIQLO campaign whose cashback says "not combinable"; on UNIQLO's site only, not in UOB's JSON · PPF points = slip → 10% (primary World / Premier only) | — | new, 1 Oct 2026 – 28 Feb 2027 | U | [[../promotions/uniqlo-2026]] · `uniqlo.py` |
| FD4 | food delivery | — | from Oct | — | — |
| **OPW806** HHP / UH | HHP ฿300 per ฿30k slip at Bangkok hospitals · UH: points equal to the slip → 10% at any MCC 8062 hospital, primary cards only (not UOB One/Makro, no supplements) | — | new, 1 Oct – 31 Dec | H | — |
| Ticketmelon `TPW642` | T.O.P PRE-STUDIO 15%, In The Mood 10%; UOB Rewards → Ticketmelon e-voucher at ฿0.10 a point; not Thaiticketmajor | — | 1 Oct – 31 Dec | E | — |
| UOB LIVE pre-sales | Ink Waruntorn, K-LIVE, Tiffany Young, Zara Larsson, So Ji Sub … | closed by 24 Sep | none open in Oct | E | — |
| HOS26 (HPW354) · HPW585 | hospital installments + cashback, round 2 (Bangkok and eastern lists) | Jul – Sep round | Oct – Dec round | — | — |
| UOB One / World new-card Q4 | ≥ ฿5,000 in 60 days → ฿2,000 (with Cash Plus); on the card pages | applications 1 Jul – 30 Sep | **new round 1 Oct – 31 Dec**; nobody in the household qualifies | — | — |

## ttb

| Campaign | Pays | Sep 2026 | Oct 2026 | Pages | Tracked |
|---|---|---|---|---|---|
| BMG → **BGO** | hypermarket per slip ฿50 / 100 / 450 / 1,500, ฿1,500 per campaign | BMG 1 Jul – 30 Sep (Big C, GO, **Makro PRO**) | BGO 1 Oct – 31 Dec: Big C and GO only | M G | [[../promotions/ttb-2026]] · `ttb_shopping.py` |
| **SPM** · **MUJC** | supermarkets (Tops, Rimping) · MUJI | — | new, Oct–Dec | T | `ttb_shopping.py` |
| UQCB · UQBP | UNIQLO per slip as UNO, ฿800 a month per person; register once, **every card number used** (supplements too) · UQBP points → 12% (so smart earns none) | — | new, 1 Oct 2026 – 28 Feb 2027 | U | [[../promotions/uniqlo-2026]] · `uniqlo.py` |
| TTBSEP → **TTBOCT** | Shopee ฿200 off ≥ ฿2,000 | Sep code | Oct code | S | — |
| **TTBPREM10** · **10TTBPREM** | Shopee Premium ฿650 off ≥ ฿2,500 · ฿1,800 off ≥ ฿6,000 on 10 Oct | — | new | S | — |
| so smart 1% · CTG · BCG | standing 1% (฿2,000 a cycle) · Caltex / Bangchak fuel | standing / Jul – Dec | continue | M G S H Y | [[../promotions/ttb-2026]] |
| Central / Robinson Fri–Sun gift cards | ฿5,000 → ฿500 GC · ฿3,000 → ฿300 | — | new, 2 Oct – 27 Dec | T | — |
| ttb Disney 5× · ttb all free Disney debit 1% online | supermarkets / dining / online 5× (≈ 2%) · online 1% (2% on double days) | standing | continue | M G S | — |
| ttb so smart welcome | first ttb card: ≥ ฿15,000 in 30 days → ฿500 + 1% | approved 1 Jul – 31 Oct | last month | M G | — |
| **HST** · so goood hospitals | per slip ฿200 (฿20k) … ฿6,500 at BDMS/Bumrungrad/Phyathai/Samitivej/MedPark · any hospital slip ≥ ฿1,000 → 0% × 3 (loses the 1%) | so goood from 1 Sep | HST new, 1 Oct – 31 Dec | H | — |

## KTC

| Campaign | Pays | Sep 2026 | Oct 2026 | Pages | Tracked |
|---|---|---|---|---|---|
| Supermarket points 13% | points = slip → 13%; Makro only via KTC Mobile scan or TrueMoney | 1 Aug – 31 Dec | continues | M G | [[../promotions/ktc-forever]] |
| VISA Scan to Pay | 3 slips ≥ ฿1,000 at GO etc. → ฿150 | 1 Aug – 31 Dec | continues | G | — |
| KTC09 → **KTC10** (+ `KTC10H`, new `KTC10HH`) | Shopee monthly codes | Sep codes | Oct codes | S | — |
| KTC JCB ×2 / ×3 / ×5 | UNIQLO, MUJI, CdG, ISSEY MIYAKE, BEAMS monthly spend per card ฿3k / 10k / 100k; JCB Ultimate adds nothing | 1 Jul – 31 Dec | continues | U | [[../promotions/uniqlo-2026]] |
| **UNQ (KTC)** points → cashback | UNIQLO slip ≥ ฿3,000 / 5,000 / 8,000 → 13% / 16% / 18% for points = slip; SMS `UNQ <16>#<amount>` → 061-384-5000 every slip (same letters as Krungsri's, other number); 20% top tier on 11.11 / Arigato / 12.12 in 2025 | — | new, 1 Oct 2026 – 28 Feb 2027 | U | [[../promotions/uniqlo-2026]] |
| **KTCUPI10** / **KTCUPI10H** | KTC UnionPay Shopee: ฿200 off ≥ ฿1,200 five times a month; ฿1,000 off ≥ ฿8,000 | — | new, 1 Oct 2026 – 31 Jan 2027 | S | — |
| **KTC VISA Mall** · KTCPREM10 · KTCAP10 | ฿500 off ≥ ฿3,300 · Shopee Premium ฿650 · Apple ฿4,000 | — | new, Oct–Dec | S | — |
| KTCWED · KTC Mall · KTCPAYDAY · installment ฿1,400 | weekly / monthly Shopee codes | all year | continue | S | — |
| Shopee points codes | 899 → ฿100; ฿300 tier at 1,599 points (Sep special); 3,499 → ฿500 | Sep special | **special ended** | S | — |
| Central Midnight / Robinson Payday points | 13% any day, 16–18% Fri–Sun | to 4–5 Oct | ending | T | — |
| KTC JCB ×2 / ×3 / ×5 | Central / Robinson monthly spend | 1 Aug – 31 Oct | last month | T | — |
| UnionPay QR 6% | ≤ ฿60 per slip, ฿300/month per card; monthly offers | Sep pool gone 12 Sep | Oct offer 260723112620 live (80% left on 2 Oct; works at CMU's CMEx, unconfirmed at Sriphat and Yunomori); not at Thaiticketmajor (no UnionPay QR); the only credit-card QR Jampha takes (user, 6 Oct); pool 34% left on 6 Oct 18:47 | M G H Y J | [[../promotions/unionpay-qr]] |
| **Concert-platform installments** (`concert-event-installment`) | slip ≥ ฿3,000 at All Ticket, Eventpop, THAITICKETMAJOR, The Concert, Ticketmaster, Ticketmelon: points = 25% of the slip → 0% × 4, or points = the slip → 0% × 4 + 10% back (฿0.10 a point); register the same day | all 2026 | continues | E | — |
| Ticketmelon discounts · Ticketmelon points codes · Ticketmelon new-card ฿200 | T.O.P PRE-STUDIO 15% (1–24 Oct), MAMA In the Mood 10%, Black Crystal 10%; 900 pts → ฿100 … 10,000 → ฿1,400 | — | Oct; Ticketmelon only, not TTM | E | — |
| Public-hospital installments (MKTHO-1399) | 0.69%/month × 10 at 12 government hospitals incl. **ศูนย์ศรีพัฒน์** (first 3 months' interest back; no points) | all 2026 | continues | H | — |
| HOH / HOP · points → 0% · MED2 · HOS | points → 10% at any MCC 8062/8021/8071 (13% at listed) · points 20/30/50% → 0% × 3/6/10 · per-slip cashback at 100 private hospitals (Bangkok Hospital Chiang Mai, Chiang Mai Ram, McCormick) · installment cashback | all 2026 / MED2 from 1 Oct | continue; MED2 new, 1 Oct – 31 Jan | H | — |
| **Wellness Max** BWC / BWP · Health Level Up `ACC` · `beautywellness` BWF | 0.5% instead of points or points → 13% at MCC 5698/7230/7297/7298/8011/8099 · e-coupons from ฿50k of health spend · 0% + ฿220–7,100 per installment slip | 1 Jul – 31 Dec; BWF from 1 Oct | continue | H Y | — |
| **Yunomori e-coupons** | 1 point + ฿1,950 = Onsen + Aromatherapy 90 (−21%); five points + cash options | 13 May – 31 Dec | continues | Y | — |
| Let's Relax 10% · Onsen @ Moncham | 1-point e-coupon · 10% off rooms at the Mae Rim onsen | 16 Mar – 31 Dec · 1 Sep – 31 Mar | continue | Y | — |
| **JFM** (Jampha Savemart) · Jampha Shopping Mall Lamphun | KTC points = slip → 10% (฿0.10, par) at every Jampha Savemart branch, SMS `JFM <16>#<amount>` → 0613845000 every slip, no cap · 10% off with points at the Lamphun mall only, no registration | 1 Mar – 31 Dec | continue; whether a UnionPay QR slip counts for JFM is unverified | J | — |

## AEON

| Campaign | Pays | Sep 2026 | Oct 2026 | Pages | Tracked |
|---|---|---|---|---|---|
| AEON World 5% | supermarkets incl. Makro PRO and Tops (not GO), ฿500 a cycle | 1 Apr 2026 – 31 Jan 2027 | continues | M T | [[../promotions/aeon-2026]] · `aeon_world.py` |
| NTW1 | pooled categories ฿120 / ฿340 a cycle (GO and Makro PRO count) | 11 Jul 2026 – 10 Mar 2027 | continues | M G | `ntw1.py` |
| AEONSEP → **AEONOCT** | Shopee ฿180 off ≥ ฿1,099, twice a month | Sep code | Oct code; **the campaign ends 31 Oct** | S | — |
| AEONTHU | Shopee Thursdays ฿150 off ≥ ฿1,000 | 2 Jul – 29 Oct | last month | S | — |
| **AEON Next Gen 5% online** (all online) | ≤ ฿50 a transaction, ≤ ฿1,000 a cycle; needs ≥ ฿500 of Scan To Pay in the cycle | standing | continues; Takumi's card is open but **unused since Nov 2025**, because the Scan To Pay qualifier and ฿50 cap make it hard to use (user, 2026-10-01) | M S | — |
| AEON Visa Platinum 3% | listed supermarkets incl. Makro PRO and Tops, ฿300 a cycle | 1 Apr 2026 – 31 Jan 2027 | continues | M T | — |
| Central / Robinson per cycle | ฿100–1,000 a cycle | 11 Jun 2026 – 10 Mar 2027 | continues | T | — |
| **365 วัน** | previous month's spend ≥ ฿1,000 / 2,000 / 3,000 → MK ฿100 / + McDonald's / + Dairy Queen; principal cards only, no category exclusion | 1 Sep – 28 Feb | continues | H | — |
| Oasis Spa 30% | all AEON cards, four 2-hour treatments, Chiang Mai Nimman and Lanna branches | — | 1 Sep 2026 – 31 Jul 2027 | Y | — |
| No points at hospitals | every AEON card withholds points at MCC 8062, 9399, 9405, 5912 (from 11 Nov 2025) | standing | continues | H | — |
| NEW4 → (none) | new-card offer | ended 30 Sep | **no successor** on 2 Oct | — | — |
| **ช้อปปุ๊บ รับปั๊บ** (Jampha, Lamphun) | any AEON card, a day's spend at 3 Lamphun Jampha locations ≥ ฿1,200 → tumbler (฿299), ≥ ฿4,500 → Anello backpack (฿2,490); claim at AEON Big C Lamphun the same day; 900 / 120 for the whole campaign | 15 Aug – 31 Oct | last month | J | — |

## Other banks

| Campaign | Pays | Sep 2026 | Oct 2026 | Pages | Tracked |
|---|---|---|---|---|---|
| Bangkok Bank BSUP | supermarket points 13% / 15% incl. Makro (not GO) | 1 Aug – 31 Oct | last month | M | — |
| Bangkok Bank Online Delight | points = slip → 12–17% online (Shopee confirmed in Oct) | 1 Jul 2026 – 30 Jun 2027 | continues | S | — |
| **Bangkok Bank UnionPay** (all spend) | 2% on ≥ ฿2,000 a month, anywhere except China; ฿1,000/month (at ฿50,000), ฿12,000 per programme; no registration | 1 Jul 2026 – 30 Jun 2027 | continues; Makro PRO and Shopee take UnionPay, Makro's in-store QR doesn't | M S (G T unconfirmed) | — |
| Bangkok Bank Titanium (all spend) | per cycle 0.5% to ฿25,000 … 2% only above ฿200,000; supermarkets count to ฿20,000 | standing | continues | — | — |
| Bangkok Bank AirAsia / M Visa welcome | new to BBL: ฿100 per ฿5,000 in 60 days (≤ ฿200) / a suitcase at ≥ ฿10,000 | Aug 2026 – Jul 2027 / Jul – Dec 2026 | continue | — | — |
| GSB Makro PRO per slip | ฿40 / 150 / 450 | all 2026 | continues | M | — |
| GSBTUE · GSBPAYDAY · **Online Festival** | Shopee Tuesdays · payday · online 2% ladder | GSBPAYDAY 25–30 Sep | Online Festival new 1 Oct – 31 Dec; payday not published yet | S | — |
| Bangkok International Festival of Dance & Music | 15% (Pinnacle, Infinite, Platinum Leader, M LEGEND/LUXE) or 10% (other BBL cards, Be1st debit) off shows booked on Thaiticketmajor; 20% early bird ended 24 Jun | 25 Jun – 17 Oct | ends 17 Oct | E | — |
| Bangkok Bank hospital year-round (regional) | discounts + 12% points redemption at Chiang Mai Ram, Klai Mor, Chiangmai Hospital, Lanna | all 2026 | continues | H | — |
| GSB `hospital69` · Welcome No.5 | 0% × 6 at MCC 8062/7298 … · ≥ ฿5,555 in 55 days → a suitcase | all 2026 / to 31 Dec | continue | H Y | — |
| GSB `GSPD` | points → 13% at tenant shops of Fashion Island, Terminal 21 and Future Park / Zpell (no Chiang Mai mall) | — | Oct (period not re-read) | U | — |

## Card networks

| Campaign | Pays | Sep 2026 | Oct 2026 | Pages | Tracked |
|---|---|---|---|---|---|
| Mastercard × Shopee · × Shopee Mall | ฿80 off ≥ ฿800 · ฿225 off ≥ ฿1,500 (Platinum and above) | to 31 Dec | continue | S | — |
| Mastercard Friday (Central Retail) | ฿100 coupon on ≥ ฿1,000, every Friday | 2 Jan – 25 Dec | continues | G T | — |
| Mastercard × Central Midnight Sale | ≥ ฿30,000 → ฿1,500 gift card | to 5 Oct | ending | T | — |
| Visa × Central Retail | tap ≥ ฿5,000 across 2 stores → ฿500 coupon | 21 Aug – 31 Oct | last month | G T | — |
| UnionPay 3% phone-wallet (NFC, `260226111820`) | 3%, ≤ ฿100 a transaction, ฿600 a month | 1 Mar – 31 Dec | continues; October's pool read **0%** on 2 Oct | H Y | — |
| JCB Japan Season 3 | one draw right per slip ≥ ฿1,000 on a registered JCB (KBank, Krungsri, KTC, CardX, AEON) | — | new, 1 Oct 2026 – 31 Jan 2027 | H Y | — |
| **UnionPay Leading Hospitals 5%** (`260807112707`) | ≤ ฿2,000 a slip, 2 per card, 1,000 nationwide; card swipe/tap only; Sriphat not listed (Chiang Mai: Central Chiangmai Memorial, Chiangmai Hospital, Klai Mor, Chiangmai Medical Center, Lanna) | 1 Sep – 31 Dec | continues (85% left on 2 Oct) | H | — |
| JCB `YUNOMORI26` | JCB Ultimate: free Onsen Day Pass with a massage ≥ ฿1,000 | all 2026 | continues; **Takumi's KTC JCB is a JCB Ultimate** (user, 2026-10-02) | Y | — |
| Visa Signature spa 50% | once a year at Let's Relax / Health Land / Oasis, ≥ ฿50k on the card in 60 days | all 2026 | continues; **Takumi's KTC Digital VISA is a Visa Signature** (user, 2026-10-02) | Y | — |

## Wallets, Makro's own, Shopee's own, government

| Campaign | Pays | Sep 2026 | Oct 2026 | Pages | Tracked |
|---|---|---|---|---|---|
| TrueMoney Pay Next / Pay Next Extra 3% | 3% per bill, ฿100 per round | round 3 Jul–Sep (full) | **round 4**, 1 Oct – 31 Dec | M | — |
| **TrueMoney × Visa PromptPay** | a linked **Visa** credit card pays any PromptPay shop QR, no minimum, no fee; ฿30 back on the first such scan ≥ ฿100 (third-party); limits unpublished. Lets First Choice (NW4), Krungsri VISA (ONQ3) and KBank PLUSTINUM pay Jampha without its 2% card fee; the slip posts as `TMN*PROMPTPAY30` | published 9 Sep | continues; ฿30 offer to 31 Dec | J | — |
| **ShopeePay × Thaiticketmajor** | ฿300 coupon on ≥ ฿5,000 paid by ShopeePay QR; 5,000 coupons a month; collect at `shopee.co.th/m/Thaiticketmajor` | — | new, 1 Oct – 31 Dec | E | — |
| SCB LET'S Mastercard debit × Thaiticketmajor | ฿100 on ≥ ฿500, SMS `DBTM` monthly, 350 a month (not the household's) | — | new, 1 Oct 2026 – 30 Sep 2027 | E | — |
| Makro_THT (TrueMoney ×2 PRO Points) | extra points | 1 Jul – 30 Sep | **ended**, no successor | M | — |
| Makro 37th anniversary | stamps, missions, lucky draw | 22 Jul – 29 Sep | ended; draw 15 Oct, results 20 Oct | M | — |
| Makro referral · new-customer pack | ≤ 30 points per friend · ฿100 off ฿1,000 first order | — | new, Oct / Oct–Dec | M | — |
| Makro Club | 1% in points (paid membership) | since Dec 2025 | continues | M | — |
| Shopee 9.9 → **10.10** | platform codes, Xtra 30%, BOGO, free shipping | 9.9 | collect 7 Oct, use 9–12 Oct | S | — |
| Shopee Payday | platform codes | 23–30 Sep | **not published yet** | S | — |
| ไทยช่วยไทยพลัส 60/40 → (เพิ่มเติม) | state pays 60%, ≤ ฿200/day, ฿1,000 per person | phase 1 | extra phase 1 Oct – 30 Nov; Makro / GO not eligible | M G | — |

## Sriphat's and Yunomori's own

| Campaign | Pays | Sep 2026 | Oct 2026 | Pages | Tracked |
|---|---|---|---|---|---|
| Sriphat health check-up 2569 | P.1 Gold ฿3,900 … P.6 Diamond Lady ฿21,900 | to 31 Dec | continues (prices from the Jun 2026 Wayback capture) | H | — |
| Sriphat RSV for children (Nirsevimab) | price not found | 12 Jun – 31 Oct | **last month** | H | — |
| YU Privilege Club | free; 1 point per ฿25 (≈ 4%); Silver 20% off spa ≥ 90 min, 50% off a Day Pass in the birth month | from 25 Aug | continues | Y | — |
| Yunomori Off-peak Exclusive | ฿1,190 Day Pass + ZenThai 60 or Foot 90, Mon–Fri 10:00–16:00 | from 9 Sep | **ends 31 Oct** | Y | — |
| Yunomori Rainy Reset | ฿3,590 packages | 10 Aug – 30 Sep | **ended**, no successor | Y | — |
| Yunomori Day Pass voucher ฿620 · ×10 ฿5,500 | 4.6% · 15% off the ฿650 walk-in price | standing | continue | Y | — |

## Thaiticketmajor's own

| Campaign | Pays | Sep 2026 | Oct 2026 | Pages | Tracked |
|---|---|---|---|---|---|
| Fees | ฿30 issuance per ticket (฿50 with a plastic ticket) + **3% processing** on cards, wallets and PromptPay QR (0.5% K Pay Plus / BBL iBanking on some shows); none refunded | standing | continues | E | — |
| TTM CARD | ฿30 fee → 150 points; 5,000 points → ฿100 voucher (≈ ฿3 a ticket); online sign-up suspended, Bangkok outlets only | standing | continues | E | — |
| REMASTER CONCERT discounts | 15% off with a Dena UHT receipt or for Carrier members (show 10 Oct) | from 24 Jul | ends 10 Oct | E | — |
| Card pre-sales on TTM | Mastercard Presale (5SOS, BABYMONSTER, LANY, Joji, Milli, Fujii Kaze; several World / World Elite only), KBank Visa (The Weeknd), Bangkok Bank no-fee discount (Moulin Rouge, to 27 Sep) | all past | **none open or announced** on 3 Oct; BLUE 25th has a Mastercard Presale (14–15 Oct) and a UOB Mastercard Presale (15 Oct) on ticketmaster.co.th, terms unread | E | — |
| Fujii Kaze PREMA (26 Dec) | cancelled; refunds | — | refund window to 31 Oct | E | — |

## Apple products (page A, from 3 Oct 2026)

From [[2026-10/apple-krungsri-ktc-aeon]], [[2026-10/apple-uob]] and [[2026-10/all-spend-apple]]. Most are iPhone 18 launch deals on installment slips; next year's iPhone launch (Sep 2027) is where to look for their successors. Kept in its own table because it arrived after the issuer tables were laid out.

| Campaign | Issuer | Pays | Period | Predecessor → successor |
|---|---|---|---|---|
| **NP18** | Krungsri Card, First Choice, Lotus's | iPhone 18 installment at Studio7/BaNANA/iStudio/.life: ฿700–2,400 per slip from ฿30,000, cap ฿10,000; First Choice ฿400–1,800 on > 10 months; 20-month plans pay nothing | 12 Sep 69 – 28 Feb 70 | new (iPhone 18) |
| **MB18** | same | iPhone 18 installment at AIS/True/dtac/TG/Jaymart/JIB/IT City: ฿500–2,400 from ฿25,000; Advice ฿800–2,600 and JIB ฿500–2,500 to 31 Oct | 11/12 Sep 69 – 28 Feb 70 | new |
| **IPN** | same | Apple Store / apple.com installment: ฿700–2,400 from ฿30,000; register before | 12 Sep – 31 Dec 69 | new |
| **ST18 / TN18** · **CT18** | same · First Choice | trade-in ฿888 · First Choice Studio7/BaNANA 20-month trade-in ฿3,112, first 300 | 12 Sep 69 – 28 Feb 70 | new |
| iPhone points burns | Krungsri Card, First Choice | 18% at Studio7/BaNANA/iStudio/.life; 15% at Apple/AIS/True/Advice/JIB/IT City; 12% Power Buy/Mall | 18% to 31 Oct → 10% 1–30 Nov → 15% again 1 Dec–31 Jan (Apple) | new |
| **NPB1** (iPhone) | Krungsri Card, First Choice, Lotus's | Power Buy 5% off + cashback on 6-month 0% only | iPhone 12 Sep–31 Oct; store-wide 3 Sep–31 Jan | already listed (T) |
| **KCC9AP10 → KCC9AP11 → KCC9AP12** | Krungsri Card | Shopee Apple stores ฿4,000 off ≥ ฿40,000, full pay, 100/month | Oct → Nov → Dec | new |
| **KSCAP10 → KSCAP11 → KSCAP12** | First Choice | Shopee Apple stores ฿4,000 off ≥ ฿40,000, installment, 111/month | Oct → Nov → Dec | new |
| **KCC9NPIH / KCC9NPIL**, **KSC9NPIH / KSC9NPIL** | Krungsri Card · group | Shopee iPhone 18 Pro/Pro Max ฿5,000 (20) / ฿3,500 (100) ≥ ฿35,000; full pay · installment | 12 Sep – 31 Oct | already in [[krungsri-group]] §3.3; ends 31 Oct |
| Lazada iPhone 18 | Krungsri Consumer group | ฿5,000 off ≥ ฿30,000 installment at iStudio stores | 11/12 Sep – 31 Oct | new |
| **MTC3** · First Choice Mobile IT | Krungsri Card · First Choice | Mobile/IT/camera installments ฿100–700 (Krungsri), cap ฿14,000; 0% up to 24 months (First Choice) | 1 Sep 69 – 28 Feb 70 | new |
| `pwd-iphone18-202609` | Central The 1 card | iPhone 18 Pro at Power Buy: points burn 15% (REDZ), 5% off on installment, PWB cashback, 4 pts/฿50 | 12 Sep – 31 Oct | already listed (T) |
| **PWB3 → PWB4** | Central The 1 card | Power Buy cashback ฿140–6,600 per installment slip | PWB3 9 Jul–7 Oct → PWB4 from 8 Oct, **not published** | already listed (T) |
| `pwd-redeem-point-202609` | Central The 1 card | Power Buy points 15% Fri–Sun / 12.5% Mon–Thu, **excludes iPhone 18** | 11 Sep – 1 Nov | already listed (T); note the exclusion |
| `cpn-x3-202308` | Central The 1 card | The 1 points on Apple products at iStudio by copperwired / DOTLife in Central malls | 1 Oct 68 – 31 Dec 69 | continues |
| **SMP1** (mobile/IT) | Lotus's | ฿70/3,500 · ฿450/25,000 · ฿2,600 at 150,000 full pay at Com7, Banana, I-Studio, JIB, Advice, IT City …; not registered | 1 Sep – 31 Dec | already listed (T); add A |
| **IP** (`iphone2026`) | KTC | iPhone 18 installment: 1–6% cashback (KTC VISA at Advice 6%) + points 18–30%; 3 slips/member | 12 Sep – 31 Oct | new (2025's iPhone 17 page is its predecessor, by the leftover text) |
| **APO** (`applestore`) · **ITO** (`studio7-istudio`) | KTC | points 13% / 15% at Apple Store/apple.com · at Studio7/iStudio/dotlife (+0% 6 months) | 1 Jul – 31 Dec 69 | `applestore-1` / `studio7-istudio-1` (1 Jan–30 Jun) → these |
| **IT / ITO** (`itinstore`) | KTC | Advice, BaNANA (Apple online only), IT City, JIB: ฿150–1,000 on ≥ 6-month installments, cap ฿24,000; points 13–15% | 1 Oct – 31 Dec 69 | Jul–Sep pages of the same slugs → these |
| **ITF** | KTC | IT City Tech Playground at Central Westgate: ฿190–2,400, points 20% | 30 Sep – 13 Oct | new, one-off |
| **TEL / TO** (`telco-operators`) | KTC | AIS/TRUE/DTAC points 13/15%, 0% up to 10 months | 1 Jul 69 – 31 Jan 70 | `telco-operators-3` (Jan–Jun) → this |
| **KTCAP10 → KTCAP11 → KTCAP12** | KTC | Shopee Apple stores ฿4,000 off ≥ ฿40,000; 300 codes for Oct–Dec | Oct → Nov → Dec | already listed (S) |
| KTC9NPI | KTC | Shopee iPhone ฿3,500 off ≥ ฿35,000 | to 31 Oct | **fully claimed** |
| AEON iPhone 18 0% (`iphone18-*`), `apple-2026` | AEON | 0% 6/10 months on credit cards; no cashback | 12 Sep 69 – 28 Feb 70; Apple at Studio7 1 Jul–28 Feb | new |
| **Lazada iPhone 18 (UOB)** `lpw784` | UOB | ฿5,000 off ≥ ฿30,000 full pay at the four iStudio stores on Lazada; 1 per card account; 100 rights for non-Lazada UOB cards | 12 Sep – 31 Oct | new |
| **IP18** (`ipw703` / `ipw805`) | UOB | iPhone 18 in store, 0% 10 months: 1.7–4.5% by shop (8% Reserve/Infinite); Power Buy 5% off instead; ฿12,000/person | 12 Sep – 31 Oct | new |
| **PPW723** · **PPW753** | UOB | Power Buy iPhone: 5% off on 6/10 months + ฿150–3,200 per slip, points 12.5% · store-wide 0% 24 months to ฿44,000 | 12 Sep – 31 Oct · 8 Oct – 6 Jan | PPW753 succeeds the Q3 Power Buy page (`ipw539`) |
| **OIP18** (`ipw696`) · `ipw720` | UOB | online iPhone 1–3% on 10 months (฿6,000/person), points 12% (`18PRO`) · Apple Store 1% ≥ ฿30,000 + points 12% (`18BPO`) | 12 Sep – 31 Dec | new |
| **SPW738** · **CPW741** | UOB | Studio7 / BaNANA online codes `CS8UOB250/500/1K5` (฿250 / 500 / 1,500 at ฿10k / 25k / 50k) | 1 Sep – 31 Dec | new |
| `10KTCINS` / `10SPKTCVH` / `10SPKTCH` · `10TTBINS` | KTC · ttb | Shopee 10.10: ฿3,500 off ≥ ฿25k installment · ฿2,800 off ≥ ฿21k · ฿1,000 off ≥ ฿7,500 · ttb ฿3,750 off ≥ ฿25k installment (40 codes) | 10 Oct | KTC's 10.10 page exists after all (6–12 Oct) |
| T1 MAGICAL DAY XL Pack `CRCT1` | Central The 1 card | one slip ≥ ฿4,000 at Central Retail incl. Power Buy → ฿1,000 Magic e-Voucher + ฿2,000 pack; first 2,500 | 1–13 Oct | already in [[2026-10/the1]] |
| **SMT2** | Lotus's | ≥ ฿2,000 in SMP1's categories → ฿200 once; register before; first 500 | 1–31 Oct | new |

### Apple products — KBank, CardX, ttb, wallets, networks (added 3 Oct, second pass)

From [[2026-10/apple-kbank-cardx-ttb]] and [[2026-10/apple-wallets-networks-welcome]].

| Code | Issuer | Pays | Period | Predecessor → successor |
|---|---|---|---|---|
| `TI7` / `NI7` (`electronic-com7-iphone18-installment`) | KBank | iPhone 18 Pro at Studio7 / BaNANA / Kingkong, 0% 10 mo, ≥ ฿30k: ฿4,000 with trade-in (500 rights) / ฿2,000 (1,700 + 100 online) | 12 Sep 69 – 31 Jan 70 (trade-in ฿4,000 from 1 Oct) | `TIC` (trade-in ฿5,000, 12–30 Sep) → `TI7` |
| `NIC` / `NIS` / `NIU` (`electronic-istudio-iphone18-installment`) | KBank | iPhone 18 Pro at iStudio by Copperwired / SPVi / UFicon, ≥ ฿30k: ฿2,000 (550 / 400 / 250 rights) | 12 Sep 69 – 31 Jan 70 | — |
| `NIP` (`electronic-iphone18-installment`) | KBank | iPhone 18 Pro, 0% 10 mo, 3% at AIS, True/dtac, IT City, JIB, Jaymart, TG Fone; 2% Advice; online `AO18`/`DO18`/`TO18` 3% cap ฿1,000 | 12 Sep 69 – 31 Jan 70 (Advice to 31 Dec) | — |
| `AV4`, `BN4`, `JB4`, `JM4`, `SC4`, `TGF`, IT City | KBank | IT shops 0% 10 mo, ฿150–1,300 a slip, **Apple excluded** | 1 Oct – 31 Dec 69 | probably the Q3 `…3` codes (not checked) |
| `ET3` (`electronic-chiangmai-siamtv`) | KBank | Siam TV, ฿300 / 700 / 1,100 on ฿10k / 20k / 30k | 1 Aug – 31 Oct 69 | — |
| `PWB3` (`electronic-powerbuy-installment`) | KBank | Power Buy, ฿150–3,000 a slip, 400 rights | 1 Aug – 31 Oct 69 | → ? |
| `DBD` (Double Day) | KBank | Shopee / Lazada / TikTok on 9–11 Oct, ฿70–1,600 | 7 Aug – 11 Oct 69 | — |
| PLUSTINUM "ยิ่งใช้ยิ่งพลัสชัวร์" Season 3 (NCCS260972, ACCS260887) | KBank | ฿400 Starbucks per ≥ ฿30k month, 2 Coral Lounge passes at ฿150k | 1 Aug – 31 Oct 69 | earlier seasons not checked → ? |
| `IPF` / `IPN` / `IPT` (`it-new-iphone-sep26`) | CardX | iPhone 18 Pro / Duo, 0% 10 mo, 3% in store / 2% online at Com7, iStudio, Advice, JIB, IT City | 12 Sep – 31 Oct 69 | → ? |
| `NIP` / `OIP` (`telco-new-iphone-sep26`) | CardX | iPhone 18 Pro / Duo, 4% in store (5% WEALTH), 3% online at AIS, True, dtac, Jaymart, tg | 12 Sep – 30 Nov 69 | — |
| `RN` + 5% (`pwb-new-iphone-oct26`) | CardX | Power Buy iPhone 18 Pro 5% off on 0% 10 mo | 12 Sep – 31 Oct 69 | cashback part = Rainy Delight (ended 30 Sep) |
| `CE` (`electronic-ss-greeting-oct26`) | CardX | Power Buy / Power Mall, ฿220–4,200 a slip, cap ฿42k | 1 Oct – 31 Dec 69 | Electronic Rainy Delight 2026 (1 Jun – 30 Sep) → `CE` |
| `YN` / `PX` (`electronic-yearend-oct26`) | CardX | appliance/IT dealers and department stores, ฿180–4,200 a slip | 1 Oct – 31 Dec 69 | Electronic Green Season 2026 (1 Jun – 30 Sep) → `YN` |
| `NA4` / `NC4` / `RKA6` / `RP1` | CardX | non-18-Pro Apple and IT at Com7/iStudio (1–1.8%), Advice/JIB/IT City (฿250–1,800), operator shops (1–2.5%; other iPhones 1.5–3%) | 1 Oct – 31 Dec 69 (`RKA6`, `RP1` to 31 Jan 70) | — |
| `CRX9NPIH` / `CRX9NPIL` | CardX | Shopee iPhone 18 Pro ฿5,000 / ฿3,500 off ≥ ฿35k | 12 Sep – 31 Oct 69 | **used up** by 3 Oct |
| `RIPA`, `RIPC`, `RIPV`, `RIPT`, `RIPP`, `RIPI`, `RIPJ`, `RIPK`, `RIPS`, `RIPG`, `RIPU` (`ip18*-sep26`) | ttb | iPhone 18, 0% ≤ 10 mo, ≥ ฿30k: Advice 6%, Com7 4–5%, AIS/True 3–4%, others 3%; cap ฿3,000 per shop group | 12 Sep – 31 Dec 69 (higher rates to 31 Oct) | → Nov–Dec 3% |
| `COME`, `COPT`, `TRIP`, `AISI` | ttb | shop-group 0% pages, ฿150–1,800 a slip | 1 Oct 69 – 31 Jan 70 (`TRIP`, `AISI` to 31 Dec) | new Q4 pages |
| `ITOP` (`itgadgetnw-aug26`) | ttb | IT shops, ฿200–1,300 a slip | 1 Aug – 31 Oct 69 | → ? |
| `QAPP` (`applestore-aug26`) | ttb | Apple Store / online, ฿250–1,300 a slip | 1 Aug – 31 Oct 69 | → ? |
| `IPBW` (`pwb-jul26`) | ttb | Power Buy, ฿200–3,200 a slip | 9 Jul – 7 Oct 69 | → ? (not listed yet) |
| `10TTBINS` | ttb | Shopee ฿3,750 off ≥ ฿25k on 0% ≤ 10 mo, 40 rights | 10 Oct 69 | — |
| `10SPTTBPH` / `10SPTTB` | ttb | Shopee ฿220 / ฿350 off | 7–9 / 10 Oct 69 | — |
| `PWB4` | Central The 1 | Power Buy cashback from 8 Oct | from 8 Oct 69 | `pwd-store-202607` / `pwd-iphone18-202609` cashback (to 7 Oct) → `PWB4` (**not published 3 Oct**) |

New or changed rows, October 2026:
- **TrueMoney PayNext Extra iPhone** (Ascend Nano): 12 Sep – 30 Nov 69. 0% up to 36 months (Advice), 24 (iStudio ×3), 15 (True/dtac, IT City, Jaymart, TG), 10 (JIB). Cashback tiers 400 / 800 / 1,200 / 1,600 / 5,000 (Advice 400 / 800 / 1,300 / 1,800 / 6,000) at ฿20k / 30k / 40k / 50k / 100k a transaction; 4,670 rights. 99-coin coupon ฿1,000 (True ฿1,500) at ≥ ฿50,000. **Predecessor**: the iPhone 17 page "0% สูงสุด 24 เดือน … 1 ก.ค. 69 – 30 ก.ย. 69" at the same URL `redirect-iphone`, and Advice `it-paynext-extra-promotion-01` (1 Jul – 30 Sep, ended).
- **SPayLater at AIS**: 0% 12 months, 15 Sep – 31 Dec 69. **Umay+ at AIS**: 0% 10 months, 13 Jul – 31 Dec 69.
- **UnionPay**: Lazada ฿360 ≥ ฿2,000 (`260827112802`, 1 Sep 69 – 28 Feb 70, 1,670 a month); QR 6% October `260723112620` (≤ ฿60 a slip, ≤ ฿300 a month; Nov `…621`, Dec `…622`, Jan `…623`); NFC 3% `260226111820` (to 31 Dec); Global Online 5% `260727112642` (16 Aug – 31 Dec); overseas 10% `260925112958` (1 Oct 69 – 1 Jun 70, ICBC/BOC/KKP cards only).
- **JCB**: Lazada first-link 20% ≤ ฿200 (`LAZADANew/95754`), King Power Online ฿300 (`KingpowerQ4/95748`, Q4).
- Welcome offers: KBank `NCCS260871` (to 31 Jan 70), ttb so smart / so fast / absolute / Disney / Global House (approved by 31 Oct 69), Krungsri Card website (1 Oct 69 – 31 Jan 70, new this quarter), Lotus's (applied by 30 Nov), GSB Welcome No.5 (applied by 31 Dec), CardX `C6902030` (1 Oct – 31 Dec), UOB Q4 (1 Oct – 31 Dec), KTC JCB GrabFood (1 Sep – 31 Dec).

#### From the Com7 in-store posters (Studio7 / BaNANA / BKK / Kingkong, 1–31 Oct 69; the user's screenshots, 3 Oct)

| Campaign | Issuer | Pays at Com7 shops | Period | Note |
|---|---|---|---|---|
| **ISQ4** | UOB | Apple and IT on 0% 6 / 10 months: ฿150–1,000 per slip, plus GrabFood ฿500 at ≥ ฿50,000; points 12% instant. iPhone 18 and Duo excluded | 1 Oct – 31 Dec | new |
| **MTC4** (Krungsri Card, Central The 1, HomePro, First Choice) | Krungsri group | ฿100–700 on 3-month-plus plans (First Choice 24 months ฿150–800); points +15% | 1 Sep 69 – 28 Feb 70 | Krungsri Card's code was read as `MTC3` on its site |
| **BN4** · **IT** | KBank · KTC | IT-shop installment cashback: **Apple excluded** at Com7 shops; points burns only (K Point 12% `COM`, KTC 13 / 15%) | Oct – Dec | confirms [[2026-10/apple-kbank-cardx-ttb]] |
| **NA4** · **FXP** | CardX | 1.0 / 1.5 / 1.8% on 0% 10 months (iPhone 18 Pro / Duo excluded), POINTX ×1–×6 → 10–60% · FLEX / SPEEDY CASH Starbucks ฿300–2,000 | 1 Oct – 31 Dec | |
| POINTX QR points-back | SCB / CardX | pay with POINTX by PromptPay QR in SCB Easy → 20 / 30 / 50% of the week's points back each Friday | 15 Oct – 31 Dec | new |


## CMU tuition (page C, from 22 Oct 2026)

From [[2026-10/cmu-tuition]], [[2026-10/education-krungsri-ktc-aeon]], [[2026-10/education-uob-kbank-ttb-others]] and [[2026-10/all-spend-tuition]]. CMU charges every card **2.1% online and 0.9% at the Finance Division counter**, with no bank exempt, and the Thai QR in its registration system is free. So a campaign only helps when it pays more than the fee, and the tuition programmes below mostly sell installments rather than money back. Most are defined by education MCCs (8211–8299), so a CMU slip posted as government (9399) would lose them. The next payment windows are **5–9 Jul 2027** (semester 1/2570) and late Nov 2027; look for successors then.

| Campaign | Issuer | Pays | Period | Predecessor → successor |
|---|---|---|---|---|
| **ED1** (`education-202608`) | Central The 1 | per full-pay slip "in the education category anywhere in Thailand": ฿150 at ฿20,000, **฿700 at ฿60,000–149,999**, ฿2,500 at ฿150,000, ฿6,000 at ฿250,000; ≤ ฿6,000 a month; register once (SMS `ED1 <16 digits>` → 081-278-2222); a 0% conversion voids it | 1 Aug – 31 Dec 69 | the page still shows 2025's dates; Central The 1's own 0% × 4 tuition plan ran 1 May – 31 Jul 69 (ended) |
| Krungsri 0% × 4 on tuition (`family-with-kids-4-months`) | Krungsri Card (Visa / Mastercard Platinum only) | 0% × 4 at MCC 8211 / 8220 / 8241 / 8244, ≤ ฿100,000 a conversion, in UCHOOSE ≥ 3 days before the statement date; no points | spend 1 Apr – 31 Dec 69 | — |
| U PLAN "0% สั่งได้ทุกอย่าง" (`epr-0-3month`) | First Choice | 0% × 3 on any slip ≥ ฿500 (≥ ฿3,000 combined), by 20:00 on the statement date; no points, NW4 kept | standing | — |
| `education-tuitionfee-promotion` (`ED` · K PLUS 0% × 3) | KBank | K Point equal to the slip → 10% (฿0.10 a point), SMS `ED <last 12 digits> <amount>` → 4545888 each time; 0% × 3 in K PLUS on education slips **≥ ฿100,000**, no K Point | 1 Jun 69 – 28 Feb 70 | `education-interschool` (16 Oct 69 – 31 Jan 70) repeats both and adds international-school cashback |
| so goood special rate (`sogooodspecialrate-jun26`) | ttb | 0% × 3, or 0.59% a month × 6 / 10, on education, hospital and insurance slips ≥ ฿1,000 (supplements too), in ttb touch; the slip loses so smart's 1% | spend 1 Sep – 31 Dec 69 | `edu-sogoood-may26` (11 named schools, CMU not one) |
| `MTFED-1436` (`E12`) | KTC | points → 12% (SMS `E12 <16 digits>#<points>` → 0613845000, one card per member for the campaign) or 0.69% a month × 3 / 6 / 10 by KTC PHONE, at "participating institutions" — **no list published, CMU named nowhere** | 15 Jan – 31 Dec 69 | `MTFED-0043` "education-15-cashback" (H2 2025) |
| "เบาใจเรื่องค่าเทอม" (`tuition-installment-jun26-ipc10`) | CardX / SCB | **free card fee**, 0% up to 10 months, cashback ≤ ฿18,000, points → 15% at participating schools and universities; banner logos are Bangkok institutions only, the list pages return 404 | 1 Apr 69 – 31 Mar 70 | — |
| `IPW887` | UOB | card fee waived at 54 international schools and SIIT | to Dec 69 (page slug) | — |
| Lotus's invited Q4 (`small-ticket-a/b-q4-26`, `shopping-shopplearn-a/b-q426`) | Lotus's | ฿1,250 on a slip ≥ ฿50,000 · ฿600 per ฿50,000 a month; **no education or government exclusion**; invitation shows only in UCHOOSE | 1 Oct – 31 Dec | listed under Lotus's above |
| TrueMoney × Visa PromptPay | TrueMoney | a linked Visa pays any PromptPay QR with no fee (`TMN*PROMPTPAY30`), so First Choice keeps NW4 on CMU's free QR; whether it takes CMU's bill-payment QR and ฿60,000+ is untested | standing | — |

## November 2026 (researched 1 Nov)

What changed on 1 Nov, from the [[2026-11/krungsri-group|November reports]]; each report's own lineage table has every row. The issuer tables above still carry the October terms. Read this section first next month, then those tables.

### Points at Makro stopped on most cards

Krungsri Card and First Choice (from 1 Nov), Central The 1 (1 Nov), ttb (points and so smart's 1%, 3 Nov), KBank K Point (current terms), KTC VISA (since 1 Sep). Cash campaigns aren't touched. NW4's exclusion line now reads "MCC 5199 อาทิ Makro และ Makro PRO", and Makro PRO's copy of NW4 says Makro counts only through a card linked in TrueMoney at a branch. Settle it from UCHOOSE's NW4 eligible list for October.

### Successors and new campaigns

| Campaign | Issuer | Pays | Nov 2026 | Pages | Chain |
|---|---|---|---|---|---|
| **SU1 / SU2** | Krungsri Card | GO (+ app) and Tops per slip ฿30 / 110 / 250, ฿250 a month; ฿500 at ฿50,000 (first 1,200) | 1 Nov – 31 Jan; terms on GO's site only; no Makro | G T | SUP1 / SUP2 → SU1 / SU2 (CardX also has SU1 / SU2) |
| **CRC** | Krungsri Card | ฿2,000 at ฿10,000 in Central Retail stores incl. GO, Tops; SMS only, first 2,200 | 1–30 Nov | G T | Nov 2025 CRC (฿800) → CRC |
| GOH | Krungsri Card | GO hampers ฿100 / ฿400 | 28 Oct – 5 Jan | G | — |
| **PaySave II** (`SAVE`) | Krungsri Card, Lotus's, Central The 1 (separate registrations) | PTT 5% on ≥ ฿1,000 (≤ ฿100 a month); dining 10% on ≥ ฿1,000; travel 3%; +฿500 | 1 Nov – 28 Feb | P T | PTT2, EAT, Central The 1 `PTT` → PaySave II |
| HALO · JSU | Krungsri Card | — | ended, no successor | G T | — |
| `KCCNOV26L/–/M/H`, `KCC170FRI`, `KCCSPMALL11` | Krungsri Card | Shopee ฿150 / 1,400 … ฿3,800 / 38,000 | new monthly page | S | — |
| `11SPKFVPH` / `11SPKFV` · `KFVNOV150/350` · `KSCINS11` · `KCC9AP11` / `KSCAP11` · `LOTUSCR11` | First Choice, Krungsri, Lotus's | Shopee 11.11 and monthly | Nov; `LOTUSCR` ends 30 Nov | S | → DEC codes |
| ONQ3 | Krungsri Card | online ladder | last month, no ONQ4 | S | — |
| Lotus's ดีต่อใจ (`CDP11`, `CRS11`, **`CGS11` fuel**) | Lotus's (invited) | ฿100 on one ≥ ฿500 slip per category | Nov round, register monthly | T F P | monthly |
| Lotus's coins at fuel | Lotus's | — | **none from 1 Dec** | F P | — |
| LOTA / LOTB → **LOA / LOB** | Krungsri Card | Lotus's stores | 1 Nov – 31 Jan | — | LOTA → LOA |
| SMT2 → **SMT3** | Lotus's | ฿200 once at ≥ ฿2,000 in SMP1's categories; first 500; UCHOOSE only, before spending | 11–30 Nov (posted 11 Nov, after this research); **registered** | T | SMT2 → SMT3 |
| GWS3 → **GWS4** · **GWSE** · **GWNY** | Central The 1 | GO per slip; +฿300 at ฿50,000; hampers | GWS4 to 31 Jan; GWSE to 24 Nov | G T | GWS3 → GWS4 |
| SE10 → **SE11** · SO10 → **SO11** | Central The 1 | Shell ฿100 on ≥ ฿100 · Starbucks ฿100 coupon; first 1,500 a month | Dec: SE12 / SO12 | F T | monthly |
| EVT2 → **EVT3** · TNL → **TYE** | Central The 1 | EV charging (EV Station PluZ counts) · online ladder (Makro excluded) | to 28 Feb | P S T | — |
| **CDS79**, **RPAY10**, **RBS1**, Central App 11.11, **CPN Year End**, **Super Burn Day**, PWB4 | Central The 1 | department stores, malls, points burn 20% / 13% | Nov | T | CMN3 / RPAY9 → these |
| GO Super Burn Weekend · 3rd-anniversary coupons | GO (The 1 members) | ฿0.20–0.25 a point | to 27 Dec / 10–24 Nov | G T | (missed in Oct) |
| Caltex × The 1 | The 1 | 1 point a litre; 800 → ฿100 | **ends 30 Nov** | T | — |
| Visa × Central Retail ฿500 | Visa | — | ended, no successor | G T | — |
| HYP → **TSU** | KBank | supermarkets ฿75 / 300 / 700 / 1,250 a month; Makro out; `TSU` → 4545888 | 1 Nov – 28 Feb | G T | HYP → TSU |
| PLUSTINUM Season 3 | KBank | — | ended, no Season 4 (monthly e-coupon continues) | M G | — |
| **DBD** | KBank | Shopee / Lazada / TikTok / LINE MAN ฿70–1,250 | 10–12 Nov, 11–13 Dec | S | DBD Aug–Oct → Nov–Dec |
| BLUE card `BCC` | KBank (not held) | K Point → 20% at PTT | to 31 Dec | P | — |
| HY1 / **HYP full** · **OEC** · OSD · `CXSPM11` · ShopeeFood | CardX | HYP rights full; OEC monthly ladder (missed in Oct); OSD 20% on 10–12, 25–30 Nov; no ShopeeFood code | Nov | M G S | CARDXOCT → none |
| Makro PRO double day | UOB (UOB Makro) | ฿100 / ฿220 per slip | 10.10 was MPW838; 11.11 not published on 1 Nov | M | MPW765 → MPW838 → ? |
| MPW827 · MPW841 | UOB | Makro i-Plan (interest) · hampers | Q4 | M | MPW611 → MPW827 |
| **SPW109** (`USC` / `SCP`) | UOB | Shell / Caltex 1 / 2 / 3% per whole ฿800; points 8% | 1 Feb 2026 – 31 Jan 2027 (not catalogued before) | F | SPW371 (2025) → SPW109 |
| **YPW847** (`NL`) | UOB | points → 15% at Shopee / Lazada / TikTok, slip ≥ ฿1,000; World / Premier | 1 Nov – 31 Dec | S | — |
| ttb so smart 1% at Makro | ttb | — | **excluded from 3 Nov** (Makro PRO unstated) | M | — |
| `TTBNOV` · `TTBPREM11` · **`11TTBPREM`** | ttb | Shopee ฿200 / 2,000 · ฿650 / 2,500 · ฿1,800 / 6,000 (11 Nov) | Nov | S | → DEC |
| **KTC × PTT** (`PTT` 3% ≥ ฿1,000 · JCB ฿45 e-coupon ≥ ฿900 · **`PTP` points → 15%**) | KTC | PTT Station | 1 Nov – 28 Feb | P | Jul–Oct round (13% points only at ≥ ฿1,000) → this |
| `KTC11` / `11H` / `11HH`, `KTCUPI11` / `11H`, `KTCPREM11`, **`11KTCPREM`**, 1,599-point ฿300 code | KTC | Shopee | Nov | S | KTC10 → KTC11 |
| KTC JCB ×2 / ×3 / ×5 (Central, Robinson) | KTC | points | renewed 1 Nov – 31 Jan | T | — |
| KTC supermarket points cap | KTC | ฿20,000 per MCC per card a month at 5310 / 5333 / 5411 / 5499 | **from 1 Dec** | M G | — |
| **AEON "แม็คโคร"** (`makro-2026`) | AEON | Makro stores 1.2% on ≥ ฿5,000 slips, ฿350 a cycle, +฿1,400 at ฿300,000; no Makro PRO | 11 Oct 2026 – 10 Apr 2027 (missed in Oct) | M | — |
| AEONOCT → **AEONNOV** | AEON | Shopee ฿180 / 1,099 twice a month | new campaign 1 Nov – 28 Feb | S | → AEONDEC |
| AEON YEAR END 2027 | AEON | ฿800 Magic Gift Card at CPN tenants | 30 Oct – 3 Jan | T | — |
| BSUP → (none) · **BNYB** | Bangkok Bank | BNYB points → 12 / 15 / 18% at supermarkets (on Makro PRO's page) | 1 Nov – 28 Feb | M | BSUP → BNYB (reading) |
| UnionPay QR `260723112620` → **`…621`** | UnionPay (KTC UnionPay) | 6%, ≤ ฿60 a slip, ≤ ฿300 a card a month | Nov; works at some Shell stations (ledger) | F (P ?) | monthly |
| Makro PRO partnership hub · Instant Discount · ShopeePay | Makro | ฿280 off ฿17,000 (1–4 Nov); ShopeePay ฿200 / ฿3,000 (dates conflict) | Nov | M | — |
| Shopee 11.11 | Shopee | collect from 8 Nov, use 10–13 Nov | Nov | S | — |
| Shell V-Power Club litre discounts · biker deal · Shell Plus Package | Shell | ended 31 Oct · 5 fills → 100 points · ฿299 / ฿599 / ฿1,699 packs | Nov | F | — |
| Self Serve ฿1/L · blueplus+ wallet ฿100 · Smooth Bag | OR (PTT) | ended 31 Oct (check the app) · first wallet payment ≥ ฿300 · stamps on ≥ ฿1,000 | Nov | P | — |
| ไทยช่วยไทยพลัส 60/40 (เพิ่มเติม) | government | — | ends 30 Nov; no Makro, GO, Shell, PTT | M G F P | — |

### AIS Bill Payment (page B, from 1 Nov 2026)

From [[2026-11/ais-bill-payment]]. A monthly bill, so per-slip campaigns rarely apply; what pays is a card's online rate and points burns.

| Campaign | Issuer | Pays on an AIS bill | Period | Chain |
|---|---|---|---|---|
| Krungsri NOW 5% online | Krungsri Card | ฿25 per whole ฿500 a slip in myAIS; ≤ ฿300 a month per account, **shared with Shopee** (Makro PRO until Oct 2026; no longer counts from Nov) | 2026 | card benefit |
| KTC `BIL` (`ais-pointredemption`) | KTC | 399 points → ฿50 per bill ≥ ฿399 (myAIS or AIS Shop); `BIL` → 061-384-5000 | 1 Jul 2026 – 31 Mar 2027 | `ais-pointredemption-1` (Jan–Jun 2026) → this |
| KBank Smart Bill Pay `ACCS260499` | KBank | ฿100 per new auto-debit provider (AIS, AIS Fibre …) after 3 debits, ≤ ฿900 | apply 1 Oct – 31 Dec 2026 | — |
| AEON Next Gen 5% online | AEON | ≤ ฿50 a transaction (AEON Rabbit's LINE Pay 5% excludes mobile-operator bills, user 2026-11-01) | standing | card benefit |
| Lotus's SMP1 | Lotus's | phone bills a named category; ฿70 per ฿3,500 of category spend | to 31 Dec | — |
| CardX first card (`dacq-q42026-1stcard1500stb`) | CardX | Starbucks ฿1,000 for an AIS auto-debit (new CardX customers) | approved by 31 Dec | — |
| CLICX × AIS Points ×10 · AIS × SCB CardX `PTE1` / `PTE5` | CLICX · CardX | — | ended 31 Aug 2026 · ran Jul–Sep 2025 | → none |
| KBank LINE Points through LINE Pay | KBank | 3% per whole ฿1,000 of the month's LINE Pay spend to ฿10,000, then 5%, ≤ 400 LINE POINTS a month; AIS bills through LINE Pay earn it (user, 2026-11-01). A direct card payment earns nothing (MCC 4814 / 7399) | standing | — |

### Bangchak (page D, from 1 Nov 2026)

From [[2026-11/bangchak]]. Nothing at Bangchak ended on 31 Oct. BSRC (Bangchak Sriracha, ex-Esso) slips count for Krungsri and ttb. Each campaign rewards a different fill size: Krungsri per whole ฿700, ttb from ฿600, Lotus's up to ฿700, KTC from ฿900, Bangkok Bank per whole ฿800.

| Campaign | Issuer | Pays | Nov 2026 | Chain |
|---|---|---|---|---|
| Bangchak700 (card "1%") + `BXP` / `BXS` | Krungsri Card | ฿7 + ฿17.50 per whole ฿700 (Platinum; Signature 3% + 2%) | to 31 May 2027; BXP round 2 from 1 Feb needs registering again | Bangchak 1% (฿8 / ฿800) + BC3P → these |
| `BCG` | ttb | 3% of a ≥ ฿600 slip, ≤ ฿18, 4 a month | to 31 Dec | — |
| Bangchak 3% | Lotus's | ≤ ฿700 a slip, 3 a cycle (≤ ฿63); slip must name Bangchak | 2026 | — |
| `BC` points → 15% · KTC JCB ฿45 e-coupon · Hi Premium coupons (spend ฿1,200; 9 points) | KTC | ≥ ฿900 a slip; coupons for Hi Premium ≥ ฿1,000 | to 31 Dec (9-point coupon to 28 Feb 2027) | JCB 4% (Jul–Sep, **T**) → 5% |
| Points at Bangchak | KBank | 1,000 K Point = ฿100, or 10% for points | to 31 Dec | — |
| Gas Cash Rebate (Bangchak, Caltex) | Bangkok Bank | 2 / 3 / 10% per whole ฿800, 6 a cycle, no UnionPay | **ends 30 Nov**, no successor posted | — |
| `gas-lover` · `bangchak-points` | Krungsri Card | 899 points → ฿100 e-voucher · 1,000 → 500 Green Miles | 2026 | — |
| UnionPay QR 6% | UnionPay (KTC UnionPay) | Bangchak and BSRC stations take it (ledger) | Nov offer `…621` | monthly |
| Green Miles anniversary 500 → ฿120 | Bangchak | — | ended 31 Oct; standard 500 → ฿100 | — |

## December 2026 (researched 1 Dec)

This is what changed on 1 Dec, drawn from the [[2026-12/krungsri-group|December reports]]. Each report's own lineage table has every row. Read this section first next month, then the November section, then those tables. Two new pages joined this month: **X** Caltex and **Q** PT. They share the fuel research: [[2026-12/fuel-banks]] covers every issuer's fuel campaigns and [[2026-12/fuel-stations]] the brands themselves.

### The Q4 set ends 31 Dec, and almost nothing is posted for January

These campaigns are in their last month, and none has a published successor as of 1 Dec:
- First Choice: NW4, ON4 and DLV3.
- Lotus's: LBS3, LMK2 and SMP1.
- Krungsri Card: the NOW 5% 2026 terms, PT26 and EVD2.
- KBank: MKR, DBD (last window 11–13 Dec), Smart Bill Pay sign-ups, and the LINE POINTS on-top.
- CardX: HY1 / HY2 / HYP, SU1, OSD, the CXSPM / Mall codes, and SNW.
- UOB: UMK26 (UOB Makro), SPW796, SPW592, YPW847, MPW827 and CEN. (The UOB One 2026 cashback terms were on this list until the user found the 2027 PDF the same day: see below.)
- ttb: BGO, SPM, MUJC, CTG and BCG.
- KTC: the 13% supermarket points, VISA Scan to Pay, its Shopee codes, JCB ×2 / ×3 / ×5 at UNIQLO and MUJI, and its Bangchak and Caltex offers.
- GSB: the supermarket per-slip offer and the Shopee campaigns.
- Others: Mastercard × Shopee, Central The 1's SE / SO 2026 programmes and TOPS4, TrueMoney Pay Next round 4, and Makro's Q4 partner tiles.

Look for their successors on 1 Jan.

**Found the same day (user, 1 Dec): UOB One 2027** (27CA93; PDF dated 25 Nov 2026, linked from the card page). For spend posted from 1 Jan 2027:
- **Rates:** 10% → 3% and 5% → 2%. The 1% base is unchanged.
- **No cashback at all** on TrueMoney Wallet, public transport and tolls other than BTS/MRT, government services, or Makro PRO and Makro stores (MCC 5199, any channel).

The research reports missed it: the card page lists the new exclusions only as a notice under the 2026 benefits. See [[../promotions/uob-one-2027]]. The December pages that said no 2027 terms were out (AIS, GO Wholesale, Makro, PTT, UNIQLO) were corrected the same day (user). January's pages should rank UOB One accordingly. Paid through UOB One, Makro PRO, `TMN MAKRO`, any other `TMN …` payment and SRT fares earn nothing.

### New, successors, and corrections

| Campaign | Issuer | Pays | Dec 2026 | Pages | Chain |
|---|---|---|---|---|---|
| **T1 MILLION THANKS** `INS1`/`INS2` · `OUT1`/`OUT2` · `TROP`/`TPOT` | Central The 1 | +800 / 4,800 / 18,000 points at ฿10k / 30k / 75k a month in Central Retail (GO counts; ≥ 2 of 13 groups); +800 / 3,600 / 12,000 outside (dining, beauty, fuel **except PTT Station**, fuel ≤ ฿10k); draws. Only slips ≥ ฿500 count; first 20,000 a month | new, 1 Dec – 31 Jan | T G F X Q D | last year's ×20 year-end → this |
| SE11 → **SE12** · SO11 → **SO12** | Central The 1 | Shell ฿100 on ≥ ฿100 · Starbucks coupon | last month of the 2026 programmes | F T | 2027 not published |
| CDS79 / RBS1 → **CBFD** · **RPAYB** | Central The 1 | Black Friday per slip at Central / Robinson | 25 Nov – 7 Dec | T | — |
| Caltex × The 1 → **Kebdao (เก็บดาว)** | Caltex | The 1 tie-up ended; Caltex's own app: 1 star a litre, 8 stars → ฿1 (third-party only) | The 1 ended 30 Nov | T X | — |
| **SMT4** | Lotus's | ฿200 once at ≥ ฿2,000 in SMP1's categories (myAIS bills, fashion incl. UNIQLO, dept stores); first 500; UCHOOSE only, before spending | 12–31 Dec | B T U | SMT2 → SMT3 → SMT4 |
| **Lotus's fuel Tap & Go 3%** | Lotus's | Beyond 3% (Reward 2%) on contactless taps, ≤ ฿700 a slip, 4 a cycle (฿84), Bangchak + PT + PTT pooled | new, 1 Dec 2026 – 31 Dec 2027 | D Q P | Bangchak 3% (ended 30 Nov) → this |
| Lotus's coins at fuel | Lotus's | — | **none from 1 Dec**, every station | F P D X Q | — |
| ดีต่อใจ `CDP12` / `CRS12` / **`CGS12`** · ช้อปฮีลใจ `SHJB49`–`52` | Lotus's (invited) | ฿100 per category · 50% ≤ ฿100 a week (UNIQLO counts) | Dec round | T F P D X Q U | `…11` → `…12` |
| **PaySave II, First Choice copy** | First Choice | PTT 5% on ≥ ฿1,000, ≤ ฿100 a month; `SAVE` → 081-256-3333 | 1 Nov – 28 Feb (**missed in Nov**, which said First Choice was out) | P | PTT2 → PaySave II |
| Krungsri SU1 / SU2 | Krungsri Card | per slip ฿30 / 110 / 250 | Krungsri's own page now lists Big C and Gourmet Market too; UCHOOSE only | G T | — |
| CRC | Krungsri Card | ฿2,000 at ฿10,000 in Central Retail | **ended 30 Nov, no December round** | G T | — |
| CRD Black Friday | Krungsri Card | ฿100–2,000 per slip at Central / Robinson | 25 Nov – 7 Dec | T | CRD → this |
| **Points → statement credit ฿0.10** | Krungsri Card | 1,000 points = ฿100 (normally ฿80), any merchant | 1 Sep 2026 – 14 Jan 2027 (**missed in Oct–Nov**) | M S B (all) | — |
| **`axtra-club`** · Lotus's `AXMLPM10` · CardX `AXT` · UOB `UMH1` · ttb `AXMP6H2W` | Krungsri, Lotus's, CardX, UOB, ttb | Axtra Club (Happitat, Bangkok) points burns, % back, and AxtraMall codes | new, from 16–20 Nov | M | all-plaza → axtra-club (reading) |
| Shopee December: `KCCDEC26…`, `KCCPREM12` / `12KCCPREM`, `12SPKFVPH` / `12SPKFV` (฿300, down from ฿350), `KFVDEC…`, `TTBDEC` / `TTBPREM12` / `12TTBPREM`, `KTC12…` / `KTCUPI12` / `12KTCPREM`, `AEONDEC`, **`AEONTHU`** (Thursdays, missed in Nov), `CARDXDEC` (ShopeeFood, exists after all) | every issuer | monthly and 12.12 codes | 12.12: collect 9 Dec, use 11–12 Dec | S | `…11` → `…12` |
| ONQ3 · `LOTUSCR` | Krungsri Card · Lotus's | — | ended 30 Nov, no successor | S | — |
| **KBank, no earning at Makro, 7-Eleven, TrueMoney, MCC 5199** | KBank | K Point, LINE POINTS and cashback withheld on every KBank card | **from 1 Dec** (19 Oct notice) | M S B | — |
| KBank Central gift cards · K PLUS QR count | KBank | ฿100–1,800 GC per slip (Visa only) · ฿30–60 a month for QR card payments | new, to 28 Feb | T · M G | — |
| **CardX JCB `SD`** | CardX (JCB Platinum: Nuta's CardX JCB) | ฿200 a month for a ≥ ฿1,000 supermarket slip (5199 and 5411 count) plus a ≥ ฿1,000 dining slip | 1 Nov – 31 Jan (**missed in Nov**) | M G T | — |
| CardX `ESB` / `ECT` recurring | CardX | ฿200 e-voucher for a new auto-debit (AIS included) | sign up by 31 Dec (**missed in Nov**) | B | — |
| CardX `GAS` | CardX | POINTX = slip → 10% at any fuel station | to 31 Dec (**missed in Nov**: category renamed) | F P D X Q | — |
| **ttb "รูดครบ รับคุ้ม 20 30 40"** | ttb | ฿200 / 600 / 1,600 for 20 / 30 / 40 slips of ≥ ฿800 | new, 1 Dec – 31 Jan | all | — |
| ttb Shell GO+ new member | ttb | ฿50 on V-Power ≥ ฿1,200, ×2 | new, 1 Dec – 31 Jan | F | — |
| **KTC × Shell** `SH` + V-Power ฿45 coupon | KTC | points → 15% / ฿45 coupon from ฿1,200 a slip | new, 1 Dec – 31 May 2027 | F | 2025 SHP / SHC → none in 2026 → this |
| KTC × Caltex ฿30 coupon · KTC × PT `PTG` | KTC | ฿30 coupon (use ≥ ฿1,300) · points → 15% at ≥ ฿800 | to 31 Dec · to 28 Feb | X · Q | — |
| KTC `MKTHM-1099` · Mastercard × Central ฿1,500 GC | KTC · Mastercard | 2,499 points → ฿500 at Tops · ≥ ฿30,000 slip → ฿1,500 | to 31 Jan · 25 Nov – 7 Dec | T | — |
| KTC supermarket points cap | KTC | ≤ ฿20,000 per MCC per card a month at 5310 / 5333 / 5411 / 5499 | from 1 Dec | M G | — |
| BSUP → **`BNYB`** | Bangkok Bank | points = slip → 12 / 15 / 18% at Makro, Makro PRO, Tops (not GO); principal cards only | 1 Nov – 28 Feb | M T | BSUP → BNYB |
| BBL `BCPN` · GSB `GCPN` | Bangkok Bank · GSB | points → 10–17% at CPN tenants | to 3 Jan | T | — |
| BBL Gas Cash Rebate | Bangkok Bank | — | **ended 30 Nov, no successor** | D X | — |
| KBank BLUE PTT ladder | KBank (BLUE, not held) | ≤ ฿160 a month | new, 1 Dec – 28 Feb | P | — |
| UOB `CPW747` Caltex Friday Surprise | UOB | ≥ ฿1,000 fill + 1,000 points → ฿500 Star CASH, 4 Bangkok stations | round 3 on 25 Dec | X | — |
| UnionPay QR `…621` → **`…622`** | UnionPay (KTC UnionPay) | 6%, ≤ ฿60 a slip, ฿300 a card a month | Nov pool ran out 9 Nov; Dec 99.95% left on 1 Dec; ICBC's list names Central, Tops, UNIQLO, Bangchak, Shell | T U F D | → `…623` Jan |
| Shopee 12.12 · UNIQLO Thank You Festival · Makro "ลดทันที 100" | merchants | collect 9 Dec / use 11–12 Dec · pillow per ฿3,500 (27 Nov – 3 Dec) · ฿100 off a first app order | Dec | S · U · M | 11.11 → 12.12 |
| ไทยช่วยไทยพลัส 60/40 | government | — | ended 30 Nov, nothing announced | all | → none |

### The fuel brands' own (Shell, PTT, Caltex, PT, Bangchak)

From [[2026-12/fuel-stations]]. Its lineage table has every row.

| Campaign | Issuer | Pays | Dec 2026 | Pages | Chain |
|---|---|---|---|---|---|
| Shell V-Power Club ฿0.40 / ฿1 a litre (Gold / Champion, ≥ ฿1,000, 5 a month) | Shell | per-litre discount | **extended to 31 Dec** | F | Jul–Aug → Oct → Dec |
| Shell GO+ new member 2× · V-Power 3× (≥ ฿1,200 / ฿1,500) | Shell | points | to 31 Dec | F | V-Power Club 2× → these |
| blueplus+ wallet first payment ≥ ฿300 → ฿100 · new member ฿20 · Blue Day Friday ×2 (≥ ฿1,000) | OR (PTT) | ฿100 · coupon · points | to 15 Dec · 31 Dec · 25 Dec | P | — |
| Self Serve ฿1/L | OR | — | no round found after 31 Oct | P | → ? |
| **Kebdao (เก็บดาว)** | Caltex (Star Fuels Marketing; SPRC from 1 Dec) | 1 star a litre, 8 stars = ฿1; water per ฿1,000 to 31 Dec | launched Oct 2026 | X | Caltex Rewards (closed 31 Jul) → Kebdao |
| The 1 × Caltex | The 1 / Caltex | 1 point a litre, 800 → ฿100 | **ended 30 Nov**, no successor | X T | — |
| Max Card / Max Card Plus (฿599 a year, ฿0.50/L) · Max Point transfers | PTG (PT) | points, per-litre discount | standing | Q | — |
| Green Miles drink at ≥ ฿1,200 | Bangchak | gift | 21 Oct – 31 Jan | D | — |

- **`GENSTATION CO.,LTD` (บจก. เจนสเตชั่น, Chom Thong) is on Caltex's own station list** (`caltexpayday.html`). That confirms the user's reading (30 Nov) that it is a Caltex dealer.
- **`looks_petrol` misses two of Nuta's descriptors**: `PT.(82K)BANGPHRA 1` (a PT station) and `PTTRM_…`. This was noted on 1 Dec and the code isn't changed yet.

### Corrections to November

- **First Choice has its own PaySave II** (PTT 5%). November's report and the PTT page said First Choice was left out.
- **ttb's Shopee Premium minimums** are ฿2,000 (`TTBPREM12`) and ฿5,000 (`12TTBPREM`). November's report had ฿2,500 and ฿6,000.
- **Several campaigns ran in November without being catalogued**: CardX `SD`, `ESB` / `ECT` and `GAS`, AEON's `AEONTHU`, First Choice's PaySave II, and Krungsri's ฿0.10 points cash-out.

## January 2027 (researched 1 Jan)

This is what changed on 1 Jan, drawn from the [[2027-01/krungsri-group|January reports]]. Each report's own lineage table has every row. Read this section first next month, then those tables. Three new pages joined: **Z** Allianz Ayudhya ([[2027-01/allianz-ayudhya]]), **I** MUJI ([[2027-01/uniqlo-muji]]) and **N** ThaiMart ([[2027-01/thaimart]]).

### Ended 31 Dec, with no successor found on 1 Jan

- **Krungsri Card:** `PT26` and its Max Point, Green Miles, Max Card Plus and Kebdao transfers (pages gone), and `FASHIONISTA` on Lady.
- **Lotus's:** `LMK2`, `SMT4`.
- **KBank:** `DBD`, and `BCC` on BLUE.
- **CardX:** `HY1` / `HY2` / `HYP`, `GAS`, `SNW`, `ESB` / `ECT`, `AXT`.
- **UOB:** `UMK26` (UOB Makro), `SPW796`, `CPW747`, and the insurance offers (quarterly in 2026, so look again). UOB's campaign index was still the 24 Dec version.
- **ttb:** `CTG` (Caltex).
- **KTC:** VISA Scan to Pay, `CT` and the ฿30 coupon at Caltex, and JCB ×2 / ×3 / ×5 at the Japanese brands (UNIQLO, MUJI).
- **AEON:** `AEONTHU`, and AEON × Mastercard Mall.
- **Others:** UnionPay's MRT 15%, JCB × MUJI (coupons usable to 31 Jan), GSB's supermarket, Shopee and MUJI offers, TrueMoney Pay Next 3%, ShopeePay ฿200 at Makro PRO, and Mastercard Friday at GO.
- **AIS:** the points-transfer bonuses.

**Not published yet, look again:** Krungsri NOW's 2027 terms (its page still showed 2026's), blueplus+'s 2027 redemption rate, and Shopee's 1.1 terms.

### New, successors, and corrections

| Campaign | Issuer | Pays | Jan 2027 | Pages | Chain |
|---|---|---|---|---|---|
| **`NW1`** | First Choice | ฿50 at ฿5,000; ฿200 per whole ฿10,000 a month, ≤ ฿2,000; fuel ≤ ฿30,000; Makro excluded | 1 Jan – 31 Mar; may be enrolled automatically from NW4 | G T U I H B F P D X Q | NW3 → NW4 → NW1 ([[../promotions/first-choice-2027h1]], `nw1.py`) |
| **`ON1`** | First Choice, XU | marketplaces: ฿60 per ฿4,000; ฿280 per ฿15,000; ≤ ฿2,500 | 1 Jan – 31 Mar; Thaimart not named | S | ON4 → ON1 |
| **`DLV1`** | First Choice | delivery: ฿25 / 70 / 200, ≤ ฿400 | 1 Jan – 30 Apr | — | DLV3 → DLV1 |
| **`IS1`** · **`INCA`** · **`IR1`** · **`OTH` / `MTL`** | First Choice, XU · Krungsri Card · Central The 1 · KBank | insurance, per slip: 0.8–1% · ฿60 per ฿10,000 · ฿100–5,000 from ฿25,000 · ฿60–4,000 | to 31 Mar · 31 Mar · 30 Apr · 31 Mar | Z | IS4 → IS1 · H2 deal → INCA · 2026 → IR1 · Aug–Dec → OTH |
| **`SUR1`** | Lotus's | insurance: ฿100 per ฿9,000 a slip, ≤ ฿3,300 a month | 1 Nov 2026 – 28 Feb (**first recorded**) | Z | — |
| `RECB`, insurance category | First Choice BLUE PLUS | 5,000 points → ฿1,000 on a slip ≥ ฿10,000 | to 31 Mar | Z | health and beauty (Nov) → insurance too |
| **`BBINS`** | Bangkok Bank (Visa, Mastercard) | points → 13 / 15 / 18% on any insurance | 1 Oct – 31 Jan (**missed before**) | Z | Feb–Sep → Oct–Jan |
| **`SMA1`** | Lotus's | 3% a slip (฿15 / 30 / 60 / 150), ≤ ฿150 a month; My AIS, UNIQLO | 1 Jan – 30 Apr | B U T | SMP1 → SMA1 |
| **`BSL1`** | Lotus's | Makro: ฿80 per ฿5,000 … ฿4,000 at ฿350,000 | 1 Jan – 30 Apr | M | LBS2 → LBS3 → BSL1 |
| **`LYL1`** · **`LNY`** · **`QT1`** | Lotus's | marketplaces ฿40 / 65 / 400 · Lotus's own stores ฿40 per ฿2,000 · ฿10 a slip | to 30 Apr · 28 Feb · 30 Jun | S · — · T U | LYY1 → LYL1 · LAN → LNY (**registered**, user, 2027-01-02; [[../promotions/lotuss-lan]], `lotus_store.py`) · QRT4 → QT1 (**joined**, user, 2027-01-02; no TrueMoney; [[../promotions/lotuss-qrt4]], `lotus_qr.py`) |
| `DPM1` / `DRS1` / **`DGS1`** · `HJB1`–`HJB5` | Lotus's (invited) | ฿100 on one slip ≥ ฿500 per category · ฿100 on ≥ ฿200, Sundays | January round | F P D X Q T · U | `…12` → `…1` · `SHJB49`–`52` → `HJB1`–`5` |
| **`JCM`** | Krungsri JCB | 5% once the month has **three** slips ≥ ฿1,200 (≥ ฿3,600), ≤ ฿180 a month | 1 Dec – 31 Jan (first recorded) | S T | — |
| Points → credit at ฿0.10 | Krungsri Card · First Choice | 1,000 = ฿100 | Krungsri to **14 Jan**, then ฿80 · First Choice renewed to 31 Dec 2027 | all | — |
| `KCCPAYDAY` / `KCCPAYDAYH` · `KCCJAN27…` · `KFVJAN150/350` | Krungsri · First Choice | Shopee codes; Payday ฿300 / ฿800 | Payday 25–31 Jan | S | monthly |
| **`SL1`–`SL12`** | Central The 1 | Shell ฿100 on one slip ≥ **฿500** a month; first 1,500 | all 2027, a new code each month | F T | SE12 (≥ ฿100) → SL1 |
| **`SK1`–`SK12`** · `STB` | Central The 1 | Starbucks coupon on ≥ **฿500** · 6% on ≥ ฿1,000 | all 2027 · 30 Apr | T | SO12 → SK1 |
| **`TOPS1`** / **`TOPSR`** · **`MJ1`** · **`OFM1`** | Central The 1 | Tops ฿30 / 170 / 600 a slip · MUJI ฿50 / 150 / 400 + 5% off · OfficeMate | 31 Mar · 30 Jun · 30 Jun | T I | TOPS4 → TOPS1 · MJT2 → MJ1 · OFMN → OFM1 |
| **`B2SC`** | Central The 1 | B2S ฿30 a month + ฿100 per ฿3,500, ≤ ฿3,000 in all | 1 Jan – 30 Jun | T | B2SN1 → B2SC (**`lib/bureau/b2s.py` still codes B2SN1**) |
| **`CDS80`** · **`RBSA1`** | Central The 1 | Central / Robinson per slip, ≤ ฿2,500 | 5–20 Jan | T | CTG2 → CDS80 · RBS2 → RBSA1 |
| **`HT1`** · **`TR1`–`TR12`** | Central The 1 | hospitals ฿160–5,500 · Thaiticketmajor ฿100 on ≥ ฿500 | 30 Apr · all 2027 | T E | 2026 → these |
| `INS2` / `OUT2` / `TPOT` | Central The 1 | T1 MILLION, second and last round | to 31 Jan | T G I F X D | `INS1` / `OUT1` / `TROP` → these |
| **`MKR`** | KBank | Makro ฿100 at ฿10,000 / ฿240 at ฿20,000 a month | 1 Jan – 30 Apr, **register again** | M | MKR (to 31 Dec) → MKR |
| LINE POINTS on Shopee and other marketplaces | KBank | +90 points per slip ≥ ฿1,000, ≤ 270 a month | 1 Jan – 30 Jun | S | on-top 50 / 200 / 800 → this |
| `CD` / `CP` · point ช่วย pay | KBank | K Point = slip → 12% (15% on JCB) | 30 Jun · 31 Dec | T I U G | `BCB` 10% → `CD` / `CP` |
| PLUSTINUM Season 4 · e-coupon · **JCB "ไฮ่!"** | KBank | ฿30,000 → Starbucks ฿400 · ฿10,000 → one coupon · ฿5,000 → ฿100, five slips ≥ ฿400 → ฿65 | 31 Mar · 31 Dec · 30 Jun | all | Season 3 → 4 · H2 2026 → 2027 · first tracked |
| Smart Bill Pay | KBank | ฿100 a provider, ≤ ฿900 | 1 Jan – 31 Mar | B | Q4 round → Q1 round |
| **`OSD`** | CardX | POINTX = slip → 14%, or 20% on 8–10 and 25–31 Jan | renewed, 1 Jan – 30 Jun | B S N | Jun–Dec → `OSD` |
| `FSC` · `DVR` | CardX | fashion ฿100–2,500 a slip, MUJI named · delivery ฿30–600 | to 31 Jan (**missed in Nov–Dec**) | I · S | — |
| **`SH`** (SPW953) | UOB (not UOB Makro) | supermarkets, GO included: ฿50 at ฿4,000 / ฿150 at ฿10,000 a month | 1 Jan – 30 Jun | G T | SPW592 → SPW953 |
| UOB One 2027 | UOB | 3% / 2% / 1%; nothing on TrueMoney, Makro, transport other than BTS/MRT | by posting date | all | 10 / 5 / 1% → this |
| **`GBC`** · **`BSU`** · **`SPU`** · **`MUCB`** / `MUBP` · `LTC` | ttb | Bangchak 3% · GO ฿50–1,500 · Tops ฿25–500 · MUJI ฿40–500 · Lotus's ฿50–2,000 | 30 Jun · the rest 31 Mar | D · G · T · I · — | `BCG` → `GBC` · `BGO` → `BSU` · `SPM` → `SPU` · `MUJC` → `MUCB` |
| Supermarket points → 13% | KTC | ≤ 30,000 points a month | extended to 15 Feb | M G | same page, new date |
| `FSS` / `FSF` | KTC | MUJI: points → 18% Fri–Sun / 13% | to 31 Jan (first recorded) | I | — |
| `KTC01` · **`KTCPAYDAY`** · `KTCUPI01` | KTC | Shopee ฿180/1,400 · ฿500/3,300 · UnionPay ฿200/1,200 | Payday 25–31 Jan | S | `KTC12` → · ฿300/2,000 → ฿500/3,300 |
| KTC × Bangchak `BC` + JCB ฿45 | KTC | points → 12% (was 15%) · ฿45 on ≥ ฿900 | 1 Jan – 30 Jun | D | 2026 → this; Hi Premium coupon dropped |
| `AEONJAN` · AEON World 5% | AEON | Shopee ฿180/1,099 · 5%, ≤ ฿500 a cycle | Jan · the page runs to 31 Jan only | S · M T | monthly · → ? |
| UnionPay QR `…622` → **`…623`** | UnionPay (KTC UnionPay) | 6%, ≤ ฿60 a slip, ฿300 a card a month | January is the last listed month | F D T | → ? Feb |
| **CLICX Pay with Points** | AIS | 4 AIS Points = ฿1 on the bill | 28 Aug 2026 – 31 Aug 2027 (**first recorded**) | B | — |
| ช้อปร้อยลุ้นล้าน | Thaimart | one draw entry per whole ฿100; ฿10,000 and ฿1,000,000 in gold | 1 Jan – 16 Apr, five rounds | N | free shipping ended 31 Dec |

### The fuel brands' own

From [[2027-01/fuel-stations]].

| Campaign | Issuer | Pays | Jan 2027 | Pages | Chain |
|---|---|---|---|---|---|
| ฿1/L New Year cut | OR (PTT) | six standard grades, no membership | 30 Dec – 3 Jan | P | Self Serve ฿1/L → this |
| **The 1 × Caltex** | The 1 / Caltex | 1 point a litre; **1,000 → ฿100** | 1 Dec 2026 – 31 Dec 2027 | X T | 800 → ฿100 (to 30 Nov) → this |
| **The 1 × Bangchak** | The 1 / Bangchak | 1 point a litre gasohol, 1 per 4 L diesel | 1 Jan – 31 Dec 2027 | D T | not in earlier reports |
| V-Power Club ฿0.40 / ฿1 a litre · E20 ×2 | Shell | per-litre discount · points | 31 Mar · 31 Jan | F | Dec → Mar |
| Kebdao water per ฿1,000 | Caltex | gift | extended to 31 Mar | X | Nov–Dec → Mar |
| Green Miles diesel ×2 · new member 100 points | Bangchak | points | 31 Dec 2027 · 30 Jun | D | — |

### Corrections to December

- **The 1 × Caltex didn't end.** Caltex renewed it on 1 Dec at the same address, now 1,000 points for ฿100. December's reports and pages said it had ended with no successor.
- **`BBINS`, `SUR1`, `FSC` and `DVR` were running before January** without being catalogued.
- **`JCM` pays per month, not per slip**: three slips of ≥ ฿1,200 are needed before anything is paid. January's first draft of [[2027-01/krungsri-group]] had it as ฿60 a slip.
