---
tags: [catalogue-research, 2026-12]
researched: 2026-12-01
---

> **Research snapshot**: KBank, CardX / SCB, UOB and ttb at Makro (stores + Makro PRO), GO Wholesale, Shopee, Central Retail / Tops / The 1, UNIQLO and AIS bills — December 2026 research. Read on **2026-12-01** from the official pages, for the December 2026 [[../../databases/promotion-catalogues|Promotion Catalogues]] pages (Makro, GO Wholesale, Shopee, The 1, UNIQLO, AIS Bill Payment). Fuel campaigns (Shell, PTT, Caltex, PT, Bangchak) are in the fuel researchers' reports; offers that name no merchant are in the all-spend report. Hub: [[../index|catalogue research]] · lineage: [[../campaigns|campaigns]] · methods: [[../research-methods|research methods]].
> The raw dumps it mentions stayed in the session's scratchpad and weren't kept; every figure keeps its source URL. Nobody's points balance is recorded here (private).

# KBank, CardX / SCB, UOB and ttb — December 2026 (ธ.ค. 69)

Read 2026-12-01, 00:05–01:00 ICT, from the issuers' own pages and Makro PRO's copies of them. No Notion reads or writes.

**How the sources were read**

- **UOB**: `data-promotion.json` (714 items; 36 in scope live in December) and each page's `.json` twin.
- **KBank**: headless Chrome with a desktop agent; the full list from `GetAllMainCcCampaign` (242 campaigns). T&C text from the saved `outerHTML`.
- **CardX**: headless Chrome. The catalogue `/th-TH/credit-card/promotion` now has **34 pages** (408 tiles), paged with `button[aria-label="Next page"]`; detail pages' `innerText`. Makro PRO's static page carries HY1's full terms too.
- **ttb**: headless Chrome, `__NEXT_DATA__`, no warm-up needed; the shopping listing has 89 items (12 pages).

Confidence labels: **V** verified on the official page today · **R** my reading of official terms · **T** third-party only · **U** unverified.

December dates: **Saturdays** 5, 12, 19, 26 · **Sundays** 6, 13, 20, 27 · **12.12 = Saturday**; 11–13 Dec = Fri–Sun · **16 Dec = Wednesday** (UOB Makro ×2 day) · Payday 25–31 Dec · **25 Dec = Friday** · public holidays 5 Dec (Sat), 10 Dec (Thu), 31 Dec (Thu).

Household cards in scope: KBank PLUSTINUM / LINE Points / Shopee / JCB (Takumi's; Baiboon uses the JCB), UOB One (all three), World, Premier, Makro (Takumi's accounts), ttb so smart (Takumi + Baiboon's supplement), CardX JCB (Nuta's supplement) and, **new since November, CardX UP2ME** (Takumi's own, Mastercard `5414 96…`, first statement 5 Nov).

---

## 1. Headline changes vs November

| # | What | Nov 2026 | Dec 2026 |
|---|---|---|---|
| 1 | **Q4 merchant campaigns end 31 Dec** | running | **Final month** for KBank `MKR`; CardX `HY1` / `SU1` / `OSD` / `CARDXSAT` / Shopee Mall; UOB `UMK26` / `SPW796` / `SPW592` / `YPW847` / `UOBSUN` (27 Dec); ttb `BGO` / `SPM` / `MUJC` / `TTBDEC` / Shopee Premium. **No January successor is published by any of the four issuers** (1 Dec) |
| 2 | **KBank Central gift cards** (new) | — | **25 Nov 2026 – 28 Feb 2027**: per slip ฿3,000 / 15,000 / 30,000 / 50,000 → Central gift card ฿100 / 500 / 1,000 / 1,800; ≤ ฿1,800 a month, ฿7,200 a person; **KBank Visa only**; Tops and Central Food Hall excluded (§5.2) |
| 3 | **KBank K PLUS QR count** (new) | — | **1 Dec 2026 – 28 Feb 2027**: pay ≥ ฿100 by K PLUS "QR บัตรเครดิต" 5–10 / 11–15 / 16–20 / > 20 times a month → ฿30 / 40 / 50 / 60; +฿30 for 5+ scans in each of the 3 months; ≤ ฿210. Register in K PLUS (from 27 Nov). K Scan to Pay at Makro counts for `MKR` too (§2.1) |
| 4 | **KBank `DBD`** | window 10–12 Nov | **last window 11–13 Dec** (Fri–Sun), unchanged ladder; no 2027 round listed |
| 5 | **CardX JCB Super & Dining `SD`** (missed in Nov) | ran from 1 Nov | **1 Nov 2026 – 31 Jan 2027, CardX JCB Platinum only** (Nuta's card): a supermarket/hypermarket slip ≥ ฿1,000 **(MCC list includes 5199 = Makro and 5411 = GO, Tops)** + a dining/delivery slip ≥ ฿1,000 in the same month → **฿200 a card a month**, ฿600 |
| 6 | **CardX ShopeeFood** | "no November page" | the page exists, **1 Nov 2026 – 31 Jan 2027**: `CARDXDEC` ฿50 off ≥ ฿280 (`CARDXNOV`, `CARDXJAN`; `CARDXNEW` ฿50 off ≥ ฿200, once) |
| 7 | **CardX Mega Wonder `SNW`** (missed in Nov) | ran from 1 Nov | 1 Nov – 31 Dec: Starbucks e-coupon ฿100 per slip ฿3,000–9,999, ฿500 from ฿10,000, at dine-in restaurants, **department stores (MCC 5311: Central, Robinson)** and **fashion MCCs (5651 etc., so UNIQLO very likely)**; ≤ ฿500 a month, ฿1,000 a person |
| 8 | **CardX PAYDAY online** `BPD` / `OXP` | pages 404 | **pages render again (V)**: `BPD` ฿3,000 on one Shopee/Lazada/TikTok/TrueMoney slip ≥ ฿150,000 on the 25th–month end (100 rights); `OXP` +2,000 POINTX at ≥ ฿20,000 (500 rights); register from the 25th, 00:00. Both end 31 Dec |
| 9 | **AXTRA Club (Happitat, Bangkok)** (new) | — | CardX `AXT` 1% on slips ≥ ฿5,000, ≤ ฿800; UOB `UMH1` ฿100 per whole ฿10,000 a slip, ≤ ฿600 (APW946). Both 20 Nov – 31 Dec, Bangkok only |
| 10 | **UOB Makro PRO double day** | 11.11 not published on 1 Nov | **No 11.11 or 12.12 edition is in UOB's JSON** (1 Dec); even 10.10's MPW838 row has been dropped. Look again ~9–11 Dec |
| 11 | **UOB `UNO` on UOB's own site** | only on UNIQLO's site | UOB now lists it (**UPW795**, 1 Oct 2026 – 28 Feb 2027), same terms |
| 12 | **ttb Shopee codes** | `TTBNOV`, `TTBPREM11` (฿650), `11TTBPREM` | **`TTBDEC`** ฿200 / ฿2,000 · **`TTBPREM12`** ฿650 off ≥ **฿2,000** · **`12TTBPREM` ฿1,800 off ≥ ฿5,000, 12 Dec only** (20 rights). The page now prints ฿2,000 and ฿5,000 minimums; November's report had ฿2,500 and ฿6,000 |
| 13 | **ttb new small codes** | — | Central App ฿400 off ≥ ฿4,000, **2–15 Dec**, 100 rights · **AxtraMall** `AXMP6H2W` ฿400 off ≥ ฿4,000, 16 Nov – 31 Jan, 125 rights |
| 14 | Unchanged, re-read | — | KBank `TSU`, `UQN`, PLUSTINUM e-coupon, LINE Points on-top, Smart Bill Pay; CardX `OEC`, `UQC`, `HYP` (still full); UOB `UMK26`, `CEN`; ttb so smart Makro exclusion (Makro PRO still not named), `UQCB` |

---

## 2. Makro (แม็คโคร): stores and Makro PRO

Statement strings: stores `MAKRO_…`; Makro PRO `HTTPS://WWW.MAKRO.PRO/` or `WWW.MAKRO.PRO`; through TrueMoney `TMN MAKRO`. KBank's own MKR text calls Makro and Makro PRO "MCC 5199".

### 2.1 KBank: "ช้อปเยอะคุ้มกว่า ที่ MAKRO" `MKR` (ACCS261217) · **final month** · **V**

Unchanged from November and **ends 31 Dec 2026**; no successor in KBank's 242-campaign list on 1 Dec.

| ต่อ | Monthly spend | Pays | Cap |
|---|---|---|---|
| 1 | ≥ ฿10,000 | ฿100 | ฿240/month, ฿720 campaign |
| 1 | ≥ ฿20,000 | ฿240 | |
| 2 | each ฿300,000 (spend after registering) | +฿1,500 | ฿3,000/month, ฿9,000 campaign |
| 3 | K Point = slip | 10% (`BCB <12> <amount>` → 4545888 each time, after the purchase) | no minimum, no limit |

- **Channel**: Makro stores by KBank card or K Scan to Pay (K PLUS), and Makro PRO online; full-amount spend per calendar month.
- **Registration**: once (K PLUS or `MKR <12>` → **4545888**) by 31 Dec. The household registered every KBank card in October.
- **Excluded**: Smart Pay 0% / Smart Pay By Phone, liquor department, gift cards, redemption goods, tenant shops, Makro via Shopee / Lazada / TikTok, e-wallets (Rabbit LINE Pay, ShopeePay; so `TMN MAKRO` too). The LINE POINTS card forfeits LINE POINTS on counted spend. Cards: all KBank except business, juristic, Fleet, ThaiBev. ต่อ 3 excludes LINE POINTS, Titanium, Xpress Cash, Fleet.
- **Smart Pay 0% × 3** in K PLUS on a Makro / Makro PRO slip ≥ ฿50,000 (≥ ฿16,666.67 a month), at least 3 business days before the statement date; the slip still counts for ต่อ 1–3 at its full amount but earns no K Point.
- **Crediting**: ต่อ 1–2 within 60 days after 31 Dec; ต่อ 3 within 7 days after the campaign ends.
- <https://www.kasikornbank.com/th/promotion/creditcard/pages/shopping-makro.aspx>
- **K PLUS QR count campaign** (new, 1 Dec 2026 – 28 Feb 2027, §1 row 3) also counts a K Scan to Pay credit-card payment at Makro (≥ ฿100), and the same slip still counts for MKR. Visa and Mastercard KBank cards only; principal and supplement. <https://www.kasikornbank.com/th/promotion/creditcard/pages/shopping-scantopay.aspx> · **V**
- **KBank `TSU` (§3.1) still excludes "MAKRO และ MAKRO PRO (MCC 5199)"**, so from 1 Jan 2027 KBank has no Makro campaign unless MKR is renewed.

### 2.2 UOB · **V** (unless marked)

**UOB Makro 26th "Gold Mission" `UMK26`** (MPW823, ref 26BB69) — **final month**, unchanged (JSON re-read):

| Mission | What counts | Pays | Cap (campaign) |
|---|---|---|---|
| 1 | Makro stores, monthly total | ฿150 at ฿50,000–149,999 · ฿800 at ฿150,000–399,999 · ฿2,500 from ฿400,000 | ฿7,500 |
| 2 | **Makro PRO app**, per slip | ฿150 at ฿10,000–29,999 · ฿500 at ฿30,000–59,999 · ฿1,200 from ฿60,000 | ฿3,600 |
| 3 | other spend ("หมวดอื่นๆ", as the bank defines it), monthly | ฿300 from ฿10,000 | ฿900 |
| bonus | all three missions done at least once over the campaign | ฿1,000 Makro voucher | 1 |
| draw | every ฿1,000 on the card, 1 Oct – 31 Dec | gold bars 4 / 2 / 1 baht, Makro vouchers ฿10,000 ×7, ฿5,000 ×10, ฿3,000 ×10; **draw 16 Mar 2027** | 1 prize a person |

UOB Makro card only; principal + supplements pool; ฿12,000 cashback cap across missions; "ไม่สามารถใช้ร่วมกับรายการส่งเสริมการขายอื่นๆ ได้"; credit (and voucher by post) within 60 days after 31 Dec to the principal card. Registered (`UMK26 <12>` → **4545111**, 3 Oct). December is the last chance to finish a mission for the ฿1,000 voucher. <https://www.uob.co.th/personal/credit-cards/promotions/shopping-lifestyle/makro-26th-mpw823-1226.page>

**Makro PRO double day (UOB Makro card)** — **not published** for 11.11 or 12.12. UOB's JSON on 1 Dec lists 3.3, 4.4, 6.6, 7.7, 8.8, 9.9 pages but no longer lists 10.10's MPW838, which November's research read (9–12 Oct: ฿100 at ฿6,000 / ฿220 at ฿12,000 a slip, `MP101` / `MP102` → 4545111, 250 rights each). Whether an 11.11 round ran is unknown (**U**). Look again around 9–11 Dec. Makro PRO's partnership hub (`/th/fp/partnership`) shows only UOB's UMK26 grid banner and a "Pay via UOB" product carousel with no products.

**MPW827 "ผ่อนสบาย ทั้งรถเข็น"** (Makro i-Plan, any UOB card, stores): interest-bearing 0.70% / 0.50% a month for 4 / 6 / 10 months; **ends 31 Dec** (index). <https://www.uob.co.th/personal/credit-cards/promotions/shopping-lifestyle/makro-mpw827-1226.page>

**MPW841 Makro Hamper (Season's Greeting 2027)**, 9 Oct 2026 – **5 Jan 2027**: hampers by i-Plan at participating Makro branches → per slip ฿5,000 / 15,000 / 30,000 → ฿120 / 500 / 1,200 on UOB Makro (cap ฿4,800) or ฿100 / 400 / 1,000 on other UOB cards (cap ฿4,000); `MH27 <12>` → 4545111. Hampers only. (index **V**, terms from November)

**APW946 "ยิ่งช้อป ยิ่งได้ … Axtra Club Happitat"** (ref 26BB98, **20 Nov – 31 Dec**, rendered headless; no JSON twin): every UOB card except business, **Axtra Club Happitat branch only** (Bangkok) → **฿100 per whole ฿10,000 a slip**, ≤ ฿600 per card account (principal + supplements) for the campaign; register once `UMH1 <12>` → **4545111**; excludes cigarettes, alcohol, infant formula, medicines; "not combinable"; credit to the principal within 60 days. <https://www.uob.co.th/personal/credit-cards/promotions/shopping-lifestyle/axtra-club-happitat-apw946-1226.page>

**UOB Makro card standing benefits** (not re-read; November **V**): 1 point per ฿100 in stores, per ฿25 on Makro PRO and elsewhere; **×2 on the 16th** (`MMID <12>` once) — **16 Dec is a Wednesday**; Pay with Points at Makro.

**UOB One / UOB World at Makro** (November **V**): both cards exclude Makro stores from their 1% / points; SPW796 excludes TrueMoney at Makro, so `TMN MAKRO` earns no SPW796.

### 2.3 CardX · **V**

**`HY1` hypermarkets** (C6902056, "คุ้มยกแพ็ก รับคืนแรง ที่ไฮเปอร์มาร์เก็ต") — **final month**, unchanged:

| Per slip (full amount) | Cashback |
|---|---|
| ฿3,000 – 9,999 | ฿40 |
| ฿10,000 – 29,999 | ฿200 |
| ≥ ฿30,000 | ฿720 |

- Stores: Big C (all formats), GO WHOLESALE, Lotus's, **Makro**; online: Big C Online, Freshket, GO WHOLESALE APP, Lotus's online, **Makro PRO**. 1 Oct – 31 Dec.
- Cap ฿1,440 a person a month, ฿4,320 for the campaign, all cards (CardX FLEX loan card included). Register once: app/web or `HY1 <12>` → **4545777**. Registered on Nuta's CardX JCB; **Takumi's new CardX UP2ME isn't**.
- **`HYP` ฿3,000 at ฿300,000: "สิทธิ์เต็มแล้ว"** (still full).
- **`HY2`**: POINTX = slip → **12% Mon–Thu / 14% Fri–Sun**, ≤ 50,000 points a month and 150,000 a campaign; `HY2 <12> <amount>` each time.
- Excludes every instalment type, ShopeePay, Rabbit LINE Pay, business use. 0% × 4 on slips ≥ ฿2,000 forfeits the cashback.
- Credit within 60 days after 31 Dec. <https://www.cardx.co.th/th-TH/credit-card/promotion/top-hypermarket-oct26-usc02> · Makro PRO's copy: <https://www.makro.pro/th/static/cardx-scb-wealth-cashback-14-percent-makropro>

**CardX JCB "Super & Dining Surprise" `SD`** (new to the vault) · **V**

- **1 Nov 2026 – 31 Jan 2027**, **CardX JCB Platinum only** (old SCB JCB Platinum faces too): Nuta's card.
- In one calendar month: a **supermarket/hypermarket slip ≥ ฿1,000** (MCC 5300, 5310, 5331, 5411, 5422, 5451, 5499, 9751, **5199**) **and** a **restaurant / food-delivery slip ≥ ฿1,000** (MCC 5441, 5462, 5811–5814, 5921, 4121, 5331, 5999; hotel restaurants out) → **฿200 a card a month**, ≤ ฿600 for the campaign.
- Thai baht, in Thailand, full amount; no instalments.
- **Register before spending**: app/web or `SD <12>` → **4545777**.
- Credit within 90 days after 31 Jan 2027.
- KBank calls Makro MCC 5199, so a Makro or Makro PRO slip should count as the supermarket half (**R**); a GO or Tops slip (5411) certainly does.
- <https://www.cardx.co.th/th-TH/credit-card/promotion/jcb-super-dining-nov26-plc14>

**CardX `AXT` AXTRA Club** (20 Nov – 31 Dec): 1% on full-amount slips ≥ ฿5,000 at Axtra Club, **Happitat branch only**; ≤ ฿800 a person; register once (`AXT <12>` → 4545777); excludes instalments, TrueMoney, ShopeePay, Rabbit LINE Pay; credit within 60 days; "not combinable". Bangkok only. <https://www.cardx.co.th/th-TH/credit-card/promotion/axtra-club-nov26-usc02>

**CardX JCB "ลุ้นเปย์ ไป JAPAN Season 3" `JC`** (to 31 Jan 2027, CardX JCB Platinum): each slip ≥ ฿1,000 = 1 draw right. (index **V**)

**CardX `OEC`** (§4.2) excludes Makro.

### 2.4 ttb · **V**

- **ttb so smart 1% still excludes Makro**: the card page's Thai list reads "รายการใช้จ่ายผ่าน Makro", unchanged, between TrueMoney Wallet and foreign merchants in baht. **Makro PRO is still not named** (**U** whether the app is out). <https://www.ttbbank.com/th/personal/credit-cards/card-type/ttb-so-smart>
- **`BGO`** (final month) covers Big C and GO only.
- **AxtraMall** (new; CP Axtra's marketplace app, not Makro PRO): code **`AXMP6H2W`** ฿400 off ≥ ฿4,000 on "AXTRA"-tagged Mall items (not Mart by Lotus's or AGlobal), full amount, 1 per user, **125 rights for the whole campaign**, 16 Nov 2026 – 31 Jan 2027; excludes infant formula, oil, rice, gold, vouchers. Plus so goood 0% × 3 on ≥ ฿1,000 (loses the 1%). <https://www.ttbbank.com/th/promotion/credit-card/shopping/axtramall-nov26>
- So **no ttb money at Makro** in December.

### 2.5 Coming next month (Makro)

Ends 31 Dec: KBank MKR, CardX HY1 / HY2, UOB UMK26 and MPW827, CardX and UOB Axtra Club. Ends 5 Jan: UOB hamper MPW841. Runs on: CardX JCB `SD` and `JC` (31 Jan), ttb AxtraMall code (31 Jan), KBank QR count (28 Feb). **Announced for January: nothing** from these four issuers.

---

## 3. GO Wholesale (โก โฮลเซลล์, `CFW-<BRANCH> …`)

### 3.1 KBank `TSU` "ช้อป Supermarket ทุกจังหวัดทั่วไทย" · **continuing to 28 Feb 2027** · **V**

| ต่อ | Monthly spend (registered card) | Pays |
|---|---|---|
| 1 | ฿5,000 – 14,999 | ฿75 |
| 1 | ฿15,000 – 29,999 | ฿300 |
| 1 | ฿30,000 – 49,999 | ฿700 |
| 1 | ≥ ฿50,000 | ฿1,250 |
| 2 | ≥ ฿300,000 | +฿3,000 |
| 3 | K Point = slip | 10% (`BCB <12> <amount>`, each time, same day) |

- Every MCC 5411 / 5333 shop, online and QR Credit Card Scan to Pay included; GO and Tops count, Makro / Makro PRO don't.
- Caps: ต่อ 1 ฿1,250 a person a month, **฿5,000 for the campaign**; ต่อ 2 ฿3,000 a month, ฿12,000.
- Register once by 28 Feb (K PLUS or `TSU <12>` → **4545888**). Not registered by the household as far as the vault records.
- Excluded: Smart Pay, liquor, gift cards, tenant shops, Shopee / Lazada / TikTok, e-wallets. Credit within 60 days after 28 Feb 2027 (ต่อ 3: 60 business days).
- <https://www.kasikornbank.com/th/promotion/creditcard/pages/shopping-supermarket.aspx>

### 3.2 KBank: other

- **GO Wholesale Smart Pay 0% × 3** (slip ≥ ฿1,500): ends **31 Dec** (index). <https://www.kasikornbank.com/th/promotion/creditcard/pages/shopping-go-wholesale-installment.aspx>
- **PLUSTINUM monthly e-coupon** (PLUSTINUM, Visa Platinum (old), Mastercard Platinum): ≥ ฿10,000 full-amount spend in a calendar month, all the person's cards together, principal and supplement counted apart → claim one e-coupon in K PLUS **on the 15th of the next month, 09:00–23:59**, first come: BBQ Plaza ฿100 (4,000) · Starbucks ฿200 (3,000) · BBQ Plaza ฿200 (2,000) · SF ฿260 (1,000). **November spend → claim 15 Dec.** The rights are dated "to 31 Dec 2569"; whether December spend still gets a 15 Jan claim isn't stated (**U**). <https://www.kasikornbank.com/th/promotion/creditcard/pages/plustinum-event.aspx> · **V**
- **K PLUS QR count** (§2.1) counts K Scan to Pay at GO.

### 3.3 CardX · **V**

- **`HY1`** (§2.3): GO in store and GO WHOLESALE APP; **shared monthly quota with Makro**; final month.
- **CardX JCB `SD`** (§2.3): a GO slip ≥ ฿1,000 is the supermarket half.
- **PAYDAY supermarket** (`PDL` / `PDG` / `PDT`) doesn't include GO.

### 3.4 UOB `SPW592` "ช้อปซูเปอร์ ยิ่งจ่าย ยิ่งคุ้ม" · **final month** · **V** (index)

฿50 at ฿4,000–9,999 / ฿150 from ฿10,000 a month (cap ฿150/month, ฿900 campaign) at GO (in store and online), Tops, Rimping, Big C, Lotus's …; no Makro; every UOB card except UOB Makro, pooled. **`SH <12>` → 4545111 every month, before spending**; not registered by the household. <https://www.uob.co.th/personal/credit-cards/promotions/shopping-lifestyle/super-spw592-1226.page>

### 3.5 ttb `BGO` hypermarkets · **final month** · **V**

| Per slip | BGO |
|---|---|
| ฿3,000 – 4,999 | ฿50 |
| ฿5,000 – 19,999 | ฿100 |
| ฿20,000 – 99,999 | ฿450 |
| ≥ ฿100,000 | ฿1,500 |

Big C and GO Wholesale, in store and online; **฿1,500 a person for the whole campaign**, principal + supplements pooled (registered cards only); e-wallets excluded; register once `BGO <12>` → **4899777** (household registered); credit within 60 days after 31 Dec; disputes within 90 days. Stacks with so smart's 1% at GO (GO isn't excluded). Plus so goood 0% × 3 on ≥ ฿1,000 (loses the 1%). <https://www.ttbbank.com/th/promotion/credit-card/shopping/hypermarket-oct26>

### 3.6 Coming next month (GO)

Ends 31 Dec: CardX HY1, UOB SPW592, ttb BGO, KBank GO 0%, PLUSTINUM e-coupon. Continues: KBank TSU and supermarket `BCB` (28 Feb), KBank QR count (28 Feb), CardX JCB SD (31 Jan). **No January successor announced.**

---

## 4. Shopee

### 4.1 KBank · **V**

- **Double Day Double Deal `DBD`** (ACCS260929), **last window 11, 12, 13 Dec (Fri–Sun)**:

  | Cumulative in the window | Cashback |
  |---|---|
  | ฿5,000 – 14,999 | ฿70 |
  | ฿15,000 – 29,999 | ฿220 |
  | ฿30,000 – 69,999 | ฿500 |
  | ≥ ฿70,000 | ฿1,250 |

  - Shopee, Lazada, TikTok, LINE MAN, and LINE Pay at those; Smart Pay 0% counts at the full amount. Excludes ShopeeFood, Shopee Utilities, insurance, utilities, TikTok Ads, non-Thai sellers, TrueMoney.
  - ฿1,250 a person a month, ฿2,500 for the round (10 Nov – 13 Dec), credited within 60 days after 13 Dec to the card with the highest spend.
  - **Not the KBank-Shopee card**; not business / juristic / Xpress Cash / Fleet.
  - Register by 13 Dec (K PLUS or `DBD <12>` → **4545888**); earlier DBD registrants are in.
  - <https://www.kasikornbank.com/th/promotion/creditcard/pages/shopping-online-double-day.aspx>
- **KBank-Shopee card** (standing; page headline re-read: "K Point สูงสุด X10 + 1% Shopee Coins"; detail from November **V**).
- **LINE POINTS on-top** (KBank LINE Points card, ends **31 Dec**): +50 at ฿5,000–14,999 / +200 at ≥ ฿15,000 a month (≤ 800), plus **+800 bonus at ≥ ฿80,000 cumulative** over 1 Sep – 31 Dec (≤ 1,600 in all). Counts spend that earns the normal 1% plus insurance, fuel and supermarket spend; **doesn't count spend that earned the 5% (LINE MAN, LINE Pay)**. Register once in K PLUS. <https://www.kasikornbank.com/th/promotion/creditcard/pages/linepoints-promotion.aspx>
- **No KBank 12.12 Shopee code** in the 242-campaign list.

### 4.2 CardX / SCB · **V**

- **`CARDXSAT` "Shopee Every Saturday"**: ฿170 off ≥ ฿1,500 (before discounts, excluding shipping), 1 per order per card account per day, **100 rights per Saturday from 00:00**; December Saturdays **5, 12 (12.12), 19, 26**; **last day 26 Dec**. <https://www.cardx.co.th/th-TH/credit-card/promotion/shopee-oct26-onc05>
- **Shopee Mall**: all CardX cards **`CXSPM12`** ฿300 off ≥ ฿2,000 (1 a person a month, 400 rights a month); Mastercard cards only ("เฉพาะบัตรเครดิต Mastercard") **`MCSPMALL12`** ฿225 off ≥ ฿1,500 (1 a month). Ends 31 Dec. Takumi's CardX UP2ME is a Mastercard (tier unknown, so `MCSPMALL12` is **R**). <https://www.cardx.co.th/th-TH/credit-card/promotion/shopee-mall-oct26-onc05>
- **`OEC` online + wallet ladder** (1 Oct 2026 – 31 Jan 2027), **round 2 = 1 Dec – 31 Jan**:

  | Monthly total (all registered cards) | Cashback |
  |---|---|
  | ฿5,000 – 19,999 | ฿70 |
  | ฿20,000 – 59,999 | ฿300 |
  | ฿60,000 – 99,999 | ฿1,000 |
  | ≥ ฿100,000 | ฿1,800 |

  - Shopee, Lazada, TikTok Shop, LINE Shopping, Amaze; wallets Google Pay, LINE Pay, ShopeePay, TrueMoney. Excludes wallet top-ups, Lotus's, Makro, delivery apps.
  - ฿1,800 a month, ฿7,200 a campaign; **register every month: `OEC <12>` → 4545777, opens the 1st at 00:00, 1,000 rights a month** (so 1 Dec and 1 Jan).
  - Credit within 60 days after each round (round 1 Oct–Nov; round 2 Dec–Jan) to the card used last.
  - <https://www.cardx.co.th/th-TH/credit-card/promotion/e-commerce-cb-oct26-onc05>
- **POINTX online `OSD`**: POINTX = slip → **14%**; **20% on 11–13 Dec (12.12) and 25–31 Dec (Payday)**; 5,000 points a person a day; `OSD <12> <amount>` → 4545777 each time, same day; credit within 90 days after round 3 (1 Nov – 31 Dec). Shopee, Lazada, TikTok, LINE Shopping, RS Mall, Topvalue; delivery apps; LINE Pay / TrueMoney / ShopeePay purchases (not top-ups); streaming; OTAs. **Ends 31 Dec.** <https://www.cardx.co.th/th-TH/credit-card/promotion/thematic-day-jun26-onc05>
- **PAYDAY online** (25 Apr – 31 Dec; **V** this month): **`BPD`** ฿3,000 on one slip ≥ ฿150,000 at Shopee / Lazada / TikTok / TrueMoney (purchases) during 25th–month end, 1 a person a month, **100 rights a month**; **`OXP`** +2,000 POINTX at ≥ ฿20,000 cumulative during 25th–month end (Shopee, Lazada, TikTok, LINE Shopping; ShopeePay / TrueMoney / LINE Pay **including top-ups**; no delivery apps), **500 rights a month**. Register each month from the 25th, 00:00 (`BPD` / `OXP <12>` → 4545777). December window **25–31 Dec**. <https://www.cardx.co.th/th-TH/credit-card/promotion/high-value-interspnd-apr26-onc05> · <https://www.cardx.co.th/th-TH/credit-card/promotion/mix-payday-apr26-onc05>
- **0% instalments** (to 31 Dec): Shopee 3 / 6 / 10 months at ฿1,500 / ฿3,000 / ฿5,000 a slip (participating shops and items). <https://www.cardx.co.th/th-TH/credit-card/promotion/e-commerce-ipp0-jan26-onc05>
- **ShopeeFood** (1 Nov 2026 – 31 Jan 2027): `CARDXDEC` ฿50 off food ≥ ฿280 (existing users), `CARDXNEW` ฿50 off ≥ ฿200 (new, once); "not combinable". <https://www.cardx.co.th/th-TH/credit-card/promotion/shopee-food-nov26-onc05>

### 4.3 UOB · **V**

- **`SPW796` "ช้อปออนไลน์ คุ้มทุกคลิก"** — **final month**: ฿100 per whole ฿5,000 a month, ฿200 a month, ฿600 a campaign; Shopee, Lazada, TikTok, LINE Shopping, Central App, King Power, ShopeePay, TrueMoney (partner stores, not Makro), LINE Pay; pooled into Takumi's account; `EC <12>` → 4545111 once (registered). <https://www.uob.co.th/personal/credit-cards/promotions/shopping-lifestyle/shopping-online-spw796-1226.page>
- **`YPW847` "ช้อปออนไลน์ คุ้มส่งท้ายปี" `NL`** — **final month**: UOB Rewards points = slip → **15%** at Lazada / Shopee / TikTok, slip ≥ ฿1,000; ≤ 5,000 points a cardholder a month (≤ ฿750); `NL <12> <amount>` → 4545111 **every time, on the purchase day**; **excludes UOB One and UOB Makro** (World and Premier qualify). <https://www.uob.co.th/personal/credit-cards/promotions/shopping-lifestyle/year-end-online-shopping-ypw847-1226.page>
- **`UOBSUN`** (SPW558): ฿300 off ≥ ฿2,500 a slip **every Sunday**, 50 rights per Sunday from 00:00; December Sundays **6, 13, 20, 27**; **last day 27 Dec**. <https://www.uob.co.th/personal/credit-cards/promotions/shopping-lifestyle/shopee-code-spw558-1226.page>
- **Double Day Happy Deal** (DPW673), **last window 11–13 Dec**: ≥ ฿65,000 on marketplaces in the window → Snoopy 20" trolley (฿6,800), 1 per cardholder, **first 100 to register**, register **after** spending, within the window: `DAY <12>` → 4545111. <https://www.uob.co.th/personal/credit-cards/promotions/shopping-lifestyle/doubleday-campaign-dpw673-1226.page>
- **Shopee Mall × Mastercard** (SPW846, to 31 Dec): Mastercard's ฿225 off ≥ ฿1,500 at Shopee Mall once a month (Thai Platinum / Titanium / World / World Select / World Elite; UOB One and World are `5432…` Mastercard). UOB doesn't print the code; CardX's page gives **`MCSPMALL12`** for December (**R**). <https://www.uob.co.th/personal/credit-cards/promotions/shopping-lifestyle/shopee-mall-x-mastercard-spw846-1226.page>
- **`OLQ4`** (IPW756): 0% up to 10 months online + ฿100–2,000 per instalment slip ≥ ฿10,000; **ends 31 Dec**. <https://www.uob.co.th/personal/credit-cards/promotions/ipp/ipponline-ipw756-1226.page>
- **Double Day 12.12 IPP** (`ipp/double-day.page`): **still the 11.11 content** on 1 Dec (DD11: 0% up to 10 months, ฿300 / 450 / 600 / 1,400 / 2,500 per instalment slip ฿10k / 20k / 30k / 50k / 100k on 6+ months, `DD11` → 4545111). A 12.12 update is likely around 10 Dec (10.10 and 11.11 were posted 1 day before). **U**.
- **UOB World ×5** online (first ฿20,000 a cycle, then ×2) — standing, November **V**.

### 4.4 ttb · **V**

| Code | Discount | Min. order | Window | Rights |
|---|---|---|---|---|
| **`TTBDEC`** | ฿200 | ฿2,000 after shipping and all discounts | 1–31 Dec | 1 per card number per month; 412 a month |
| **`TTBPREM12`** | ฿650 | ฿2,000 (Shopee Premium items; full amount or 0% pay plan ≤ 10 months) | 1–31 Dec | 1 per card per order; 150 a month |
| **`12TTBPREM`** | ฿1,800 | ฿5,000 (Shopee Premium) | **12 Dec only** | **20 that day** |

All ttb credit cards, principal and supplement; "not combinable" (`TTBDEC`). Both pages **end 31 Dec**. <https://www.ttbbank.com/th/promotion/credit-card/shopping/shopee-alwayson-jul26> · <https://www.ttbbank.com/th/promotion/credit-card/shopping/shopping-shopeepremium-oct26>

- ttb Disney card only (not held): Shopee ฿250 codes (monthly to 30 Apr 2027; Payday 25–31 Dec).
- ttb so smart 1% applies at Shopee (cap ฿2,000 a cycle; TrueMoney excluded).

### 4.5 12.12 at a glance (these four issuers)

| Issuer | 12.12 item | Household card |
|---|---|---|
| KBank | `DBD` ladder 11–13 Dec (฿70–1,250) | PLUSTINUM, JCB, LINE Points (not KBank-Shopee) |
| CardX | POINTX **20%** (`OSD`) 11–13 Dec; `CARDXSAT` ฿170 on Sat 12 Dec; `OEC` monthly | Nuta's CardX JCB, Takumi's CardX UP2ME |
| UOB | trolley ≥ ฿65,000 (`DAY`, 11–13 Dec); `NL` 15% (World/Premier); `UOBSUN` Sun 13 Dec; 12.12 IPP not yet posted | One, World, Premier |
| ttb | **`12TTBPREM` ฿1,800 / ฿5,000, 12 Dec only** | so smart |

### 4.6 Coming next month (Shopee)

Ends in December: KBank DBD (13 Dec), CardX CARDXSAT (26 Dec), UOB UOBSUN (27 Dec), and on 31 Dec CardX OSD / Shopee Mall / PAYDAY online / 0%, UOB SPW796 / YPW847 / SPW846 / OLQ4, ttb TTBDEC / Shopee Premium, KBank LINE Points on-top. Runs into January: CardX `OEC` (register 1 Jan), ShopeeFood `CARDXJAN`. **No January Shopee code or online ladder announced yet.**

---

## 5. The 1 / Central Retail (Tops, Central, Robinson)

### 5.1 Tops / supermarkets

- **KBank `TSU`** (§3.1) counts Tops (MCC 5411), shared with GO.
- **KBank "Tops of Happiness 2027"** (10 Nov 2026 – 5 Jan 2027; FAQ says 15 Jan): **KBank Visa** cards, Tops / Tops Food Hall / Tops Fine Food **hampers** → Tops gift voucher ฿300 / 900 / 2,000 / 4,200 / 9,000 / 25,000 at ฿10k / 30k / 50k / 100k / 200k / 500k a receipt; ≤ ฿25,000 a receipt, ฿50,000 per The 1 number; no registration; claim at the branch the same day; 19 Bangkok-area branches excluded. <https://www.kasikornbank.com/th/promotion/creditcard/pages/visa-supermarket-tops.aspx> · **V**
- **CardX `SU1`** — **final month**: per slip ฿1,500–3,999 → ฿35 · ฿4,000–14,999 → ฿120 · ≥ ฿15,000 → ฿520; ฿1,040 a month, ฿3,120 a campaign; Big Song, Dear Tummy, Don Don Donki, Flying Tiger, Golden Place, Gourmet Market, Lemon Farm, Mitsukoshi Depachika, **Rimping**, Sentosa, **Tops, Tops Daily**, Villa Market; Tops online, Villa online; excludes instalments, ShopeePay, Rabbit LINE Pay, **QR Payment credit card**; `SU1 <12>` → 4545777. `SU2` POINTX 13% Mon–Thu / **17% Fri–Sun** (≤ 60,000 points a campaign). <https://www.cardx.co.th/th-TH/credit-card/promotion/supermarket-ntw-oct26-usc02> · **V**
- **CardX PAYDAY supermarket** (to 31 Dec): ฿100 on a slip ≥ ฿1,500 at **Tops (`PDT`)**, Lotus's (`PDL`), Gourmet Market (`PDG`) during **25–31 Dec**; register each month from the 25th, 00:00 (500 rights per store); ≤ ฿300 a month, ฿2,400 a campaign. <https://www.cardx.co.th/th-TH/credit-card/promotion/payday-supermarket-may26-usc02> · **V**
- **CardX Tops 0% × 3** (30 Oct 2026 – 31 Jan 2027): slip ≥ ฿1,500 at Tops (not Tops online), at the counter. <https://www.cardx.co.th/th-TH/credit-card/promotion/tops-feb26-usc02> · **V**
- **CardX JCB `SD`** (§2.3): a Tops slip ≥ ฿1,000 is the supermarket half.
- **UOB `SPW592`** (§3.4): Tops, Rimping; monthly `SH`; not registered.
- **UOB Premier 5% `PRS`**: not in UOB's JSON; card page not re-read (**U**); not registered by the household.
- **ttb `SPM`** — **final month**: per slip ฿1,000–4,999 → ฿20 · ฿5,000–14,999 → ฿120 · ≥ ฿15,000 → ฿500; **฿1,000 a person for the campaign**; Dear Tummy, Donki, Foodland, Golden Place, Gourmet Market, Mitsukoshi, **Rimping**, Super Cheap, **Tops**, Villa Market, No Brand; Freshket, Tops Online; `SPM <12>` → 4899777. <https://www.ttbbank.com/th/promotion/credit-card/shopping/supermarket-oct26> · **V**
- **ttb Tops page** (to 31 Dec): SPM plus **`TORP`** points → 10% (12% ttb reserve) on Tops slips ≥ ฿1,000, per 1,000 points, ≤ 50,000 points a primary account (ttb so smart earns no points: N/A), plus so goood 0% × 3. <https://www.ttbbank.com/th/promotion/credit-card/shopping/tops-oct26> · **V**
- **ttb Dear Tummy hampers** (ICONSIAM, 6 Nov 2026 – 3 Jan 2027): SPM's ladder on hamper slips. Bangkok only.

### 5.2 Central / Robinson department stores and Central malls

- **KBank "ช้อปที่ Central"** (new, **25 Nov 2026 – 28 Feb 2027**) · **V**

  | Per slip (one receipt) | Central gift card | Rights a month (all branches) |
  |---|---|---|
  | ≥ ฿3,000 | ฿100 | 700 |
  | ≥ ฿15,000 | ฿500 | 200 |
  | ≥ ฿30,000 | ฿1,000 | 150 |
  | ≥ ฿50,000 | ฿1,800 | 100 |

  - ≤ ฿1,800 a person a month, ฿7,200 for the campaign; 1 right per card number a month; claim at Customer Service the same day with ID card, card and receipt (one box says Central Chidlom; the T&C say any Central).
  - **KBank Visa cards only** (the T&C exclude every KBank Mastercard, UnionPay and JCB), although the page header says "all KBank cards".
  - Excluded: Central Online, Supersports, Power Buy, B2S, Baan & Beyond, **Tops Market, Tops Super, Central Food Hall**, liquor, medicine, gift cards, tenant shops, Smart Pay, e-wallets.
  - <https://www.kasikornbank.com/th/promotion/creditcard/pages/shopping-central.aspx>
- **KBank** K Point → 12% (15% Wisdom/Premier) at Central and Robinson: ends **31 Dec** (index). KBank `BCB` 10% at shops in participating malls (incl. Central Pattana): ends **31 Dec**. <https://www.kasikornbank.com/th/promotion/creditcard/pages/shopping-complex.aspx> · **V**
- **CardX**: **PAYDAY Central–Robinson** ฿200 gift voucher on a slip ≥ ฿3,000, **25–31 Dec**, same-day claim (Central 1,000 / Robinson 550 rights a month) · **Mega Wonder `SNW`** Starbucks ฿100 / ฿500 at department stores (§1 row 7; delivered by 28 Feb 2027 for December spend) · **Black Friday** (25 Nov – 7 Dec): POINTX 1–5× the slip → 10–50% off at Central · **"ช้อปห้างฯ ส่งท้ายปี"** points → up to 22% off (25 Nov – 31 Dec). <https://www.cardx.co.th/th-TH/credit-card/promotion/central-robinson-payday-apr26-usc06> · **V**
- **UOB**: **Central Black Friday `CEN`** (CPW910, **25 Nov – 7 Dec**): ฿100 per whole ฿4,000 a slip (≤ ฿600), points → 12% off (15% Premier, Reserve, Infinite, Mercedes, Lady; UOB One excluded); register once before paying `CEN <12>` → 4545111. **Central Beauty Bonus 15%** (CPW826, to 14 Jan 2027, Beauty Gallery). Central Instant Discount (CPW077) to 31 Dec. <https://www.uob.co.th/personal/credit-cards/promotions/shopping-lifestyle/central-black-friday-cpw910-1226.page> · **V**
- **ttb**: Central ฿5,000 → ฿500 GC (≤ ฿1,000 a person) / Robinson ฿3,000 → ฿300 GC, **Fridays–Sundays to 27 Dec**, same-day claim · **CPN Magic Gift Card** (Central malls) to **3 Jan 2027** · **Central App** ฿400 off ≥ ฿4,000, **2–15 Dec**, 100 rights · **ttb rewards plus → The 1**: 1,300 / 1,500 / 2,000 points → 800 The 1 points by card tier, at Central's Customer Service, **ends 31 Dec** (N/A for so smart). <https://www.ttbbank.com/th/promotion/credit-card/shopping/central-oct26> · <https://www.ttbbank.com/th/promotion/credit-card/shopping/centralapp-dec26> · <https://www.ttbbank.com/th/promotion/credit-card/shopping/the1-jan26> · **V**

### 5.3 Coming next month (The 1)

Ends in December: UOB CEN (7 Dec), CardX Black Friday (7 Dec), ttb Central App (15 Dec), ttb Central / Robinson GC (27 Dec); on 31 Dec CardX SU1 / PAYDAY / SNW, ttb SPM / Tops / The 1 transfer, UOB SPW592, KBank department-store points and mall `BCB`. Into January: ttb CPN (3 Jan), Dear Tummy (3 Jan), KBank Tops hampers (5 Jan), UOB Central Beauty (14 Jan), CardX Tops 0% (31 Jan); KBank Central GC and `TSU` to 28 Feb. **No January successor for SU1 / SPM / SPW592 announced.**

---

## 6. UNIQLO

Last researched in October ([[../2026-10/uniqlo-uob-kbank-ttb-others]]). All four issuers' UNIQLO campaigns run **1 Oct 2026 – 28 Feb 2027**, re-read today and unchanged. The household's Bureau declarations are in `scripts/python/lib/bureau/uniqlo.py`; reading in [[../../promotions/uniqlo-2026]].

| Code | Issuer | Per slip | Monthly cap | Campaign cap | Register | Conf. |
|---|---|---|---|---|---|---|
| **UNO** | UOB | ฿150 per whole ฿3,000 (≤ ฿450); ฿800 from ฿12,000 | ฿800 per primary cardholder (principal + supplements pooled) | ฿4,000 | SMS `UNO <12>` → 4545111 or Rewards+, **every time, within the day** | V |
| **UQN** | KBank | ฿100 / 200 / 300 at ฿3,000 / 6,000 / 9,000 (+200 / 400 / 600 K Point); ฿600 from ฿12,000 | ฿600 + 1,200 points a person | ฿3,000 + 6,000 points | once, before spending: K PLUS or `UQN <12>` → 4545888 | V |
| **UQCB** | ttb | ฿150 per ฿3,000 (≤ ฿450); ฿800 from ฿12,000 | ฿800 a person | ฿4,000 | once: ttb touch or `UQCB <12>` → 4899777; every card number used | V |
| **UQC** | CardX | ฿120 per whole ฿3,000; **฿700 from ฿10,000** | ฿700 a person | ฿3,500 | once: app/web or `UQC <12>` → 4545777 | V |

- **UOB now lists `UNO` on its own site**: UPW795 "UNIQLO (Oct'26 – Feb'27)", published 6 Oct, ref `26UC75`. Same terms as UNIQLO's copy: excludes "สาขาที่อยู่ใน department store" and UOB Lady Luxe Pay; "ไม่สามารถใช้ร่วมกับรายการส่งเสริมการขายอื่นๆ ได้"; Top Spender (5 suitcases, ≥ ฿10,000); credit within 60 days after 28 Feb 2027. <https://www.uob.co.th/personal/credit-cards/promotions/shopping-lifestyle/uniqlo-upw795-0227.page>
- **Points halves**: UOB `PPF` 10% (13% Reserve / Infinite / Zenith; primary World / Premier only, slip ≥ ฿500, ≤ 50,000 points a month; `PPF <12> <amount>` each time) · CardX `UQB` POINTX 10% (20% SCB WEALTH at weekends; `UQB <12> <amount>` each time; ≤ 50,000 a month) · ttb `UQBP` 12% (N/A for so smart) · KBank `BCB` 10% at shops in Central Pattana malls (both Chiang Mai stores; **ends 31 Dec**).
- **CardX crediting** in two rounds: spend 1 Oct – 30 Nov by 31 Jan 2027; spend 1 Dec – 28 Feb by 30 Apr 2027.
- **CardX Mega Wonder `SNW`** (to 31 Dec): fashion MCCs 5137 … 5651 … 5699 → a UNIQLO slip of ฿3,000–9,999 adds a ฿100 Starbucks e-coupon, ≥ ฿10,000 a ฿500 one (≤ ฿500 a month). UNIQLO's MCC isn't published, but it's a clothing store, so **R**. No "not combinable" line on SNW or UQC.
- **Coming next**: nothing ends in December except KBank `BCB` and CardX `SNW`; all four cashback campaigns run to 28 Feb 2027. No UNIQLO-specific 12.12 bank offer found.

---

## 7. AIS bill payment

What these four issuers offer for an AIS / AIS Fibre bill in December. Read with [[../2026-11/ais-bill-payment]].

- **KBank Smart Bill Pay** (ACCS260499) · **last month to apply** · **V**: bind a KBank card (not KBank JCB or UnionPay) as the auto-debit for AIS and/or AIS Fibre in K PLUS or at 02-888-8888 **by 31 Dec** → **฿100 per provider** after 3 consecutive successful debits, ≤ ฿900 a person; only providers never bound before or cancelled ≥ 6 months ago; switching cards on an existing binding doesn't count. Credit within 60 days after the month of the third debit. ต่อ 2 (a ฿200 LINE MAN voucher) is for MEA / PEA / MWA only. <https://www.kasikornbank.com/th/personal/promotion/creditcard/pages/smartbillpay.aspx>
- **CardX recurring billing `ESB` / `ECT`** (1 Jul – 31 Dec 2026) · **V**: bind a CardX card (not SCB WEALTH) as the auto-debit for **AIS or AIS Fibre** (or MEA, MWA, True, 3BB, dtac, streaming, or card-on-file at Lazada / LINE Pay / Shopee / TikTok / TrueMoney / Grab / LINE MAN / Robinhood) → **one ฿200 e-voucher a person** (Starbucks `ESB` or Central `ECT`, SMS `<code> <12>` → 4545777, or app/web, on the day of binding). The first debit must fall in the binding month or the next, then 3 consecutive bills. A December binding pays the e-voucher in POINTX **by June 2027**. Only for a holder who never bound that provider to a CardX card (or cancelled before 1 Jan 2026). **Takumi's CardX UP2ME (new in November) fits** if he moves the AIS bill to it (**R**). <https://www.cardx.co.th/th-TH/credit-card/promotion/cc-recurring-jul-2026>
- **CardX `OEC`** counts LINE Pay and TrueMoney *payments* (top-ups excluded), so an AIS bill paid through LINE Pay with a CardX card should count toward the monthly ladder (**R**, as in November). **CardX `OSD`** also lists LINE Pay / TrueMoney / ShopeePay purchases: an AIS bill paid in LINE Pay with a CardX card, plus POINTX equal to the bill, → 14% (20% on 11–13 and 25–31 Dec) (**R**).
- **KBank K PLUS QR count** excludes MCC 4814 and utilities, so an AIS bill paid by K PLUS QR doesn't count. **V**
- **KBank LINE Points card through LINE Pay**: 3% per whole ฿1,000 of the month's LINE Pay spend to ฿10,000, then 5%, ≤ 400 LINE POINTS a month (household reading, user 2026-11-01; card page headline "สูงสุด 5%" re-read) · **R**. That spend doesn't count for the LINE Points on-top (§4.1).
- **UOB**: SPW796 excludes bill payments; UOB Rewards → AIS Points bonus (APW642) **ends 31 Dec** (rates not read). UOB World ×5 on AIS rows flagged e-commerce (standing, November R).
- **ttb so smart** 1% (telecom not excluded; November R).

---

## 8. What ends in December / what's announced for January

**Ends in December** (in scope):
- **7 Dec**: UOB `CEN` Central Black Friday; CardX Central Black Friday.
- **13 Dec**: KBank `DBD` (last window 11–13 Dec); UOB Double Day trolley (11–13 Dec).
- **15 Dec**: ttb Central App code.
- **26–27 Dec**: CardX `CARDXSAT` (26 Dec); UOB `UOBSUN` (27 Dec); ttb Central / Robinson gift cards (27 Dec).
- **31 Dec**: KBank `MKR`, GO 0%, PLUSTINUM e-coupon rights, LINE Points on-top, Smart Bill Pay applications, department-store and mall `BCB` points; CardX `HY1` / `HY2`, `SU1` / `SU2`, PAYDAY (supermarket, Central–Robinson, online `BPD` / `OXP`), `OSD`, Shopee Mall, Shopee 0%, `SNW`, `AXT`, recurring billing; UOB `UMK26`, `MPW827`, `SPW796`, `SPW592`, `YPW847`, `SPW846`, `OLQ4`, Axtra Club, AIS Points bonus; ttb `BGO`, `SPM`, `MUJC`, Tops `TORP`, `TTBDEC`, Shopee Premium, The 1 transfer.

**Running into 2027**: KBank `TSU` and supermarket `BCB` (28 Feb), Central gift cards (28 Feb), K PLUS QR count (28 Feb), `UQN` (28 Feb), Tops hampers (5 Jan); CardX `OEC` (31 Jan), JCB `SD` and `JC` (31 Jan), ShopeeFood (31 Jan), Tops 0% (31 Jan), `UQC` (28 Feb); UOB `MPW841` hampers (5 Jan), Central Beauty (14 Jan), `UNO` (28 Feb); ttb CPN (3 Jan), AxtraMall (31 Jan), `UQCB` (28 Feb).

**Announced for January 2027**: **nothing new** in scope. No successor for KBank MKR, CardX HY1 / SU1 / OSD, UOB UMK26 / SPW796 / SPW592 / YPW847 or ttb BGO / SPM / Shopee codes is published by the four issuers on 1 Dec. KBank's list has no item starting in January; UOB's JSON has none in scope; ttb's shopping listing has none.

## 9. Not found / couldn't read

1. **UOB Makro PRO double day** (11.11, 12.12): not in `data-promotion.json`; 10.10's MPW838 row has gone too. Makro PRO's hub shows no UOB double-day banner.
2. **UOB Double Day 12.12 IPP**: `ipp/double-day.page` still carries 11.11 (DD11) on 1 Dec.
3. **What "Axtra Club" is**: CardX and UOB both name only its Happitat branch (Bangkok); whether it's a Makro format isn't stated on either page.
4. **UOB Premier `PRS`** and the UOB Makro / One / World card pages: not re-read this month.
5. **ttb so smart at Makro PRO**: still not stated on any page.
6. **KBank PLUSTINUM e-coupon for December spend** (a 15 Jan claim): the page dates its rights to 31 Dec and says nothing about January.
7. **KBank card networks**: the Central gift-card campaign is Visa-only; which of the household's KBank cards (PLUSTINUM, LINE Points, Shopee) are Visa isn't recorded in the vault (**U**).
8. **January successors** for every Q4 campaign: none published.
9. **CardX's December tiles**: two catalogue crawls (00:15 and 00:24) returned the same 408 tiles, without three dated 1 Dec that detail pages' "related" box already shows ("ผูกบัตรจ่าย Online ทั้ง Delivery & Streaming", 1 Dec – 31 Jan; "ดีลสุดอลัง ช้อปส่งท้ายปี ที่ศูนย์การค้าชั้นนำ", 1 Dec – 8 Jan; Grab dine-in, 1–31 Dec). Not read; the mall one may matter for The 1 and UNIQLO.

## Lineage for campaigns.md

| Campaign | Issuer | Pays | Dec 2026 | Pages | Chain |
|---|---|---|---|---|---|
| **MKR** | KBank | ฿100 / ฿240 at ฿10k / ฿20k a month; +฿1,500 per ฿300k; K Point 10% | **final month**; no successor | M | round 1 (Aug–Sep) → round 2 (Oct–Dec) → none yet |
| **TSU** | KBank | ฿75 / 300 / 700 / 1,250 at ฿5k–50k a month at MCC 5411/5333; no Makro | continues to 28 Feb 2027 | G T | HYP → TSU |
| **Central gift cards** (`shopping-central`) | KBank (Visa only) | ฿100 / 500 / 1,000 / 1,800 GC at ฿3k / 15k / 30k / 50k a slip; ≤ ฿7,200 | **new**, 25 Nov 2026 – 28 Feb 2027 | T | — |
| **K PLUS QR count** (`shopping-scantopay`) | KBank | ฿30–60 a month by number of ≥ ฿100 QR-card payments; +฿30; ≤ ฿210 | **new**, 1 Dec 2026 – 28 Feb 2027 | M G | — |
| Tops of Happiness 2027 | KBank (Visa) | Tops GC ฿300–25,000 on hamper receipts | 10 Nov 2026 – 5 Jan 2027 | T | — |
| DBD | KBank | ฿70–1,250 in a 3-day window | **last window 11–13 Dec** | S | DBD (Aug–Oct) → DBD (Nov–Dec) → ? |
| PLUSTINUM e-coupon | KBank | ≥ ฿10k → e-coupon on the 15th | rights dated to 31 Dec | M G S | — |
| LINE POINTS on-top | KBank | +50 / +200 a month, +800 at ฿80k | ends 31 Dec | S B | — |
| Smart Bill Pay | KBank | ฿100 per new auto-debit, ≤ ฿900 | apply by 31 Dec | B | — |
| UQN | KBank | UNIQLO ฿100–600 a slip + K Point | continues to 28 Feb 2027 | U | — |
| HY1 / HY2 / HYP | CardX | ฿40 / 200 / 720 a slip; POINTX 12% / 14%; HYP full | **final month** | M G | MR1 / SP1 → HY1 → ? |
| **JCB Super & Dining `SD`** | CardX (JCB Platinum) | ฿200 a card a month for a ≥ ฿1,000 supermarket (incl. 5199, 5411) + ≥ ฿1,000 dining slip; ≤ ฿600 | 1 Nov 2026 – 31 Jan 2027 (missed in Nov) | M G T | — |
| **AXT** Axtra Club | CardX | 1% on ≥ ฿5,000, ≤ ฿800; Happitat only | 20 Nov – 31 Dec (new) | M | — |
| SU1 / SU2 · PAYDAY `PDT` · Tops 0% | CardX | ฿35 / 120 / 520 a slip · ฿100 at ฿1,500 on 25th–end · 0% × 3 | SU1 final month; Tops 0% to 31 Jan | T | — |
| **SNW** Mega Wonder | CardX | Starbucks ฿100 / ฿500 at ฿3k / ฿10k a slip (dine-in, dept stores, fashion) | 1 Nov – 31 Dec (missed in Nov) | T U | — |
| OEC | CardX | ฿70 / 300 / 1,000 / 1,800 a month online + wallets | round 2 Dec–Jan; register 1 Dec, 1 Jan | S B | — |
| OSD | CardX | POINTX → 14%, 20% on 11–13 and 25–31 Dec | ends 31 Dec | S B | — |
| CARDXSAT · CXSPM12 / MCSPMALL12 | CardX | ฿170 / ฿1,500 Saturdays · ฿300 / ฿2,000 · ฿225 / ฿1,500 | last Saturday 26 Dec; Mall codes end 31 Dec | S | CXSPM11 → CXSPM12 |
| PAYDAY online BPD / OXP | CardX | ฿3,000 on a ฿150k slip · +2,000 POINTX at ฿20k, 25th–end | pages back (V); end 31 Dec | S | — |
| ShopeeFood | CardX | ฿50 off ≥ ฿280 | **CARDXDEC** (page 1 Nov – 31 Jan) | S | CARDXOCT → CARDXNOV → CARDXDEC → CARDXJAN |
| Recurring billing `ESB` / `ECT` | CardX | ฿200 e-voucher for a new auto-debit (AIS included) | apply by 31 Dec | B | — |
| UQC / UQB | CardX | UNIQLO ฿120 per ฿3k, ฿700 from ฿10k; POINTX 10% | to 28 Feb 2027 | U | — |
| UMK26 | UOB (UOB Makro) | missions 1–3, +฿1,000 voucher, gold draw 16 Mar 2027 | **final month** | M | MPW692 / MPW765 → MPW823 → ? |
| Makro PRO double day | UOB (UOB Makro) | ฿100 / ฿220 a slip | **12.12 not published**; MPW838 row dropped from the JSON | M | MPW765 (9.9) → MPW838 (10.10) → ? |
| MPW827 · MPW841 | UOB | Makro i-Plan · hampers | MPW827 ends 31 Dec; MPW841 5 Jan | M | MPW611 → MPW827 → ? |
| **APW946** `UMH1` Axtra Club | UOB | ฿100 per ฿10,000 a slip, ≤ ฿600; Happitat only | 20 Nov – 31 Dec (new) | M | — |
| SPW796 · YPW847 · SPW846 · OLQ4 | UOB | ฿100 per ฿5k online · points 15% · Mastercard ฿225 · 0% + cashback | **final month** | S | EPW538 → SPW796 → ? |
| UOBSUN · DPW673 | UOB | ฿300 / ฿2,500 Sundays · trolley at ฿65k | last 27 Dec · last window 11–13 Dec | S | — |
| Double Day IPP (`double-day.page`) | UOB | 0% + ฿300–2,500 per instalment slip | 11.11 = `DD11`; 12.12 not posted | S | DD10 → DD11 → ? |
| SPW592 | UOB | ฿50 / ฿150 a month supermarkets | **final month** | G T | — |
| **UNO** / PPF (UPW795) | UOB | UNIQLO ฿150 per ฿3k, ฿800 from ฿12k | now on UOB's site; to 28 Feb 2027 | U | — |
| CEN Central Black Friday (CPW910) | UOB | ฿100 per ฿4,000 slip (≤ ฿600); points 12–15% | 25 Nov – 7 Dec | T | CEN (Oct) → CEN Black Friday |
| BGO · SPM · MUJC | ttb | hypermarket / supermarket / MUJI ladders | **final month** | G T | BMG → BGO → ? |
| ttb so smart 1% at Makro | ttb | — | still excluded; Makro PRO unstated | M | — |
| TTBDEC · TTBPREM12 · **12TTBPREM** | ttb | ฿200 / ฿2,000 · ฿650 / ฿2,000 · ฿1,800 / ฿5,000 (12 Dec) | December codes; pages end 31 Dec | S | TTBNOV → TTBDEC → ? |
| AxtraMall `AXMP6H2W` | ttb | ฿400 off ≥ ฿4,000, 125 rights | 16 Nov 2026 – 31 Jan 2027 (new) | M | — |
| Central App (`centralapp-dec26`) | ttb | ฿400 off ≥ ฿4,000, 100 rights | 2–15 Dec | T | Central App 11.11 (1–13 Nov) → this |
| Central / Robinson GC · CPN · The 1 transfer | ttb | ฿500 / ฿5k · ฿300 / ฿3k Fri–Sun · Magic GC · points → The 1 | GC to 27 Dec; CPN 3 Jan; transfer 31 Dec | T | — |

## New site tricks for research-methods.md

- **CardX's catalogue grew to 34 pages** (408 tiles on 1 Dec). Page with `button[aria-label="Next page"]` (click until it's disabled; it's on both the mobile and desktop layouts, so click the visible one) and read each `article`'s `h3` and date `span`. The numbered buttons only show 1–3 and the last page, so clicking numbers stops at page 3.
- **CardX's catalogue listing lags its "related" box**: crawls at 00:15 and 00:24 on 1 Dec missed three tiles dated 1 Dec that the detail pages' "โปรโมชันอื่นที่น่าสนใจ" box already listed. That box's tiles aren't `<a>` links (client-side navigation), so their slugs can't be scraped; re-crawl the catalogue later in the day.
- **The first CardX detail page in a fresh Chrome often renders empty** (`document.body` null at 15 s): give the first navigation ≈ 25 s.
- **Makro PRO's static pages carry banks' full terms** (`/th/static/cardx-scb-wealth-cashback-14-percent-makropro` = CardX HY1 / HYP / HY2), readable with plain curl in `__NEXT_DATA__` (`description` fields). The partnership hub lists every bank banner with its dates in the banner `name` ("Partnership - SCB CardX (1 Oct - 31 Dec 26)").
- **UOB drops ended pages from `data-promotion.json`** unevenly: the 10.10 Makro PRO row (MPW838) is gone while 3.3–9.9 remain. Don't read a missing row as "never ran".
- **UOB pages can land on UOB's site after the merchant's**: `UNO` (UNIQLO's site from 1 Oct) appeared in UOB's JSON as UPW795 on 6 Oct.
- **KBank pages can contradict themselves on cards**: "ช้อปที่ Central" says all KBank cards in the header and Visa only in the T&C. Read the T&C's "บัตรเครดิตกสิกรไทยที่ร่วมรายการ" line last.
- **KBank card product pages** (`/th/personal/creditcard/pages/kbank-linepoints.aspx`, `kbank-shopee.aspx`) render their benefit tables client-side; only the JSON-LD headline survives in the saved HTML. `linepoints.aspx` (without `kbank-`) is a 404.
- **ttb**: no warm-up needed again on 1 Dec; ≈ 13 s a page was enough. The card page's exclusion list is in `__NEXT_DATA__`, not in `innerText` (collapsed).
