---
tags: [catalogue-research, 2026-12]
researched: 2026-12-01
---

> **Research snapshot**: every issuer's, network's and wallet's campaigns at the five fuel brands — **Shell, PTT (PTT Station / OR), Caltex, PT (PTG Energy) and Bangchak (with BSRC, ex-Esso)** — December 2026 research. Read on **2026-12-01** from the official pages, for the December 2026 [[../../databases/promotion-catalogues|Promotion Catalogues]] pages Shell (F), PTT (P), Bangchak (D), Caltex (X, new) and PT (Q, new). Hub: [[../index|catalogue research]] · lineage: [[../campaigns|campaigns]] · methods: [[../research-methods|research methods]]. Last month: [[../2026-11/bangchak]] and the fuel sections of [[../2026-11/krungsri-group]], [[../2026-11/kbank-cardx-uob-ttb]], [[../2026-11/ktc-aeon-other-banks-networks]], [[../2026-11/all-spend]], [[../2026-11/the1]].
> The raw dumps it mentions stayed in the session's scratchpad and weren't kept; every figure keeps its source URL. Nobody's points balance is recorded here (private). The Central The 1 card's fuel deals (`SE12` at Shell, its PaySave II copy) are in the `the1` report; the stations' own programmes (Shell GO+, blueplus+, Green Miles, Caltex Kebdao / The 1, PT Max Card) are in the `fuel-stations` report.

Labels: **V** verified on the official page today · **R** my reading of official terms · **T** third-party only · **U** unverified.

Page letters: **F** Shell · **P** PTT · **D** Bangchak · **X** Caltex · **Q** PT.

## 0. The household at the pumps (ledgers, read-only, 2026-12-01)

A throwaway script queried the three Transactions DBs for `SHELL`, `PTT`, `CALTEX`, `GENSTATION`, `BANGCHAK`, `BSRC`, `PTG`, `PT `, `SUSCO` and mapped `card_ids` with `lib.cards.card_titles_by_id` (283 rows, Mar 2025 – 28 Nov 2026).

| Holder · where | Brand · cards (rows over the whole ledger, Mar 2025 – Nov 2026, credit lines included) | Fill sizes (Dec 2025 – Nov 2026) |
|---|---|---|
| **Baiboon** · Chiang Mai, Lamphun, trips | **Bangchak / BSRC**: KTC UnionPay 14, Krungsri JCB 9, ttb so smart 9, UOB Premier 8, First Choice 7, UOB World 2, UOB One 1. **Shell**: First Choice 8, KTC UnionPay 8, UOB World 6, UOB Premier 3, Krungsri JCB 1. **PTT**: First Choice 10, UOB Premier 3, UOB World 2, UOB One 1. **Caltex**: ttb so smart 1 | Bangchak 31 fills, median ฿470 (฿90–1,350); Shell 16, median ฿273 (฿60–1,600; some are `…S` shop slips); PTT 12, median ฿150 (฿19–1,110) |
| **Takumi** · Chiang Mai | **Bangchak / BSRC**: KTC UnionPay (฿940 on the 1st of Aug–Nov = ฿1,000 less 6%; ฿517 = ฿550 less 6% on 9 Nov), Krungsri Lady ฿700–800 (Bangchak700), ttb so smart ฿600.60 (BCG, 17 Nov). **PTT**: KTC Digital VISA (2 rows, Mar–Apr 2025) | 10 fills, median ฿800 |
| **Nuta** · Bang Saen | **PTT**: **First Choice** 37 (NW4 2% rows), UOB One 1 (×0). **PT**: CardX JCB `PT.(82K)BANGPHRA 1 CHONBURI THA` ฿750.20 (22 Nov 2025, 30 points) | 36 fills, **฿500 almost every time** (฿300–980) |

**Descriptors** (household evidence, **R**):
- Shell: `SHELL <site><F|S|L> <CO|DO> <name> <city> TH` — `0583F/0583S/0589F CO THONG T…`, `0892F CO SIRIWANI…`, `2292F DO FORTY NINE…` (Chiang Mai), `0732F CO RUNGROJ… NONGKHAI`.
- PTT: `PTTST.C <place>` (company), `PTTST.D <dealer>` (dealer), `PTTRM_<prov> <site>`; Nuta's new `PTTST.D ANG HIN ENERGY CHONBURI TH` (24 Nov).
- **Caltex: `GENSTATION CO.,LTD CHIANGMAI TH`** — a Caltex dealer billing under its company name (user, 30 Nov 2026), no brand in the descriptor. Baiboon's ฿1,400.10 on ttb so smart (28 Nov) is the first Caltex row; whether ttb's CTG and Lotus's/KTC name-based matching recognise it is **unconfirmed** until a `CB CALTEX …` credit posts.
- **PT: `PT.(<code>)<site> <city> THA`** (Nuta's `PT.(82K)BANGPHRA 1`). Lotus's matches its fuel cash by station name, so a dealer-named slip is a risk there too.
- Bangchak: `BANGCHAK BGN-<site>`, `BANGCHAK-<dealer>`, `BSRC-<dealer>` (new in Nov: `BANGCHAK-S G G 2023`, `BANGCHAK BGN-RATCHEANGS`).

**What the ledger proves this month** (label **R**):

| Fact | Rows |
|---|---|
| **UnionPay QR 6% works at a Shell dealer (`DO`) station too**, not only at company stations | `SHELL 2292F DO FORTY NINECHIANGMAI TH` ฿1,410 on KTC UnionPay (6 Nov); `docs/promotions/unionpay-qr.md` counts it at the ฿60 cap. Earlier: `0732F CO` ฿629.80 (= ฿670 × 0.94, 3 Oct), `1270F CO` ฿470. |
| **November's UnionPay QR pool ran out on 9 Nov**, a day earlier than October's (10 Oct) and three days earlier than September's (12 Sep) | Takumi's `BSRC-SDA-WAT CHET YOD` ฿517 on 9 Nov was the month's last discounted slip (`unionpay-qr.md`). |
| **Krungsri JCB earns normal points at Shell** (only Bangchak is frozen) | Baiboon's `SHELL 0732F` ฿1,600 (18 Oct) = 64 points on the 5 Nov statement; the ×0 was removed on 29 Nov after /audit-rewards. So Krungsri VISA/JCB/Lady earn 1 pt/฿25 at Shell, PTT, Caltex and PT. |
| ttb BCG credits about seven weeks after the month | `CB BANGCHAK OCT26` −฿18 on 19 Nov (Oct), `SEP26` on 19 Oct. |
| Nuta's PTT slips sit just under every ฿1,000 floor | 35 of 36 fills are ฿300–860; one ฿980. |

### Promotion Bureau, December (scratchpad `bureau-2026-12.json`, read 00:02 on 1 Dec)

| Bureau row | Period | Spent | Cap | **Left** |
|---|---|---|---|---|
| `2026M12 — Bangchak700 Krungsri JCB / Lady / VISA cb 1%` | cycle 5 Nov – 4 Dec | ฿0 each | ฿21 each | **฿21 each** (three ฿700 slips by 4 Dec) |
| `2026M12 — BBL UnionPay cb 2%` | 1–31 Dec | ฿0 | ฿1,000 | ฿1,000 (fuel counts) |
| `2026M12 — UOB World ×5` | 25 Nov – 24 Dec | ฿514 | — | (UOB earns nothing at fuel) |

No December rows exist yet for BXP, ttb BCG/CTG or UnionPay QR …1346/…2310 (created as each month starts). The December UnionPay QR offer `260723112622` had **99.95% of its pool left** at ≈ 00:20 on 1 Dec (`flushProcess`, `totalCount` 10,000). **V**

## 1. Headline changes vs November

1. **Lotus's Bangchak 3% ended 30 Nov → new "Tap & Go" fuel 3% from 1 Dec 2026 to 31 Dec 2027 at Bangchak, PT and PTT Station** — contactless taps only, ≤ ฿700 a slip, **4 slips a cycle** (was 3), **≤ ฿84 a cycle** on Beyond (Rewards 2%, ≤ ฿56). Inserting, swiping, UCHOOSE scan-to-pay and e-wallets don't count. §2.3
2. **KTC × Shell is back (new, 1 Dec 2026 – 31 May 2027)**: points → 15% on a slip ≥ ฿1,200 (`SH`), and a ฿45 Shell V-Power e-coupon for every ≥ ฿1,200 slip (5,000 a month). Both need ฿1,200, above the household's fills. §2.1
3. **KTC × Caltex adds a ฿30 e-coupon** (15 Nov – 31 Dec; earn on ≥ ฿900, spend on ≥ ฿1,300), next to the `CT` points 15% (to 31 Dec). §2.1
4. **ttb × Shell (new)**: ฿50 Shell V-Power e-coupon for **new Shell GO+ members** on ≥ ฿1,200, twice per member, 5,000 rights, 1 Dec – 31 Jan, claimed in ttb touch. §2.5
5. **KBank BLUE (PTT co-brand) adds a cashback ladder (new, 1 Dec – 28 Feb)**: 1/1/1/2/3% on the first five ≥ ฿1,000 PTT slips, doubled with ≥ ฿4,000 other spend, ≤ ฿160 a month (`ACCS261168`, K PLUS). BLUE only; not held. §2.6
6. **First Choice has its own Krungsri PaySave II copy** (PTT 5% on ≥ ฿1,000, ≤ ฿50 a slip-day, ≤ ฿100 a month; `SAVE` → 081-256-3333 or UCHOOSE), 1 Nov – 28 Feb. Last month's report said First Choice wasn't eligible; it is. §2.2
7. **Lotus's ดีต่อใจ fuel December round `CGS12`** (invited): ฿100 on one ≥ ฿500 fuel slip (MCC 5541), first 2,000 registrants from 10:00 today. §2.3
8. **Bangkok Bank's Gas Cash Rebate (Bangchak, Caltex) ended 30 Nov with no successor** in its 261-item feed. §2.8
9. **Lotus's coins stop at fuel (MCC 5541/5542) from 1 Dec** (notice of 25 Oct). §2.3
10. **Ending 31 Dec with no successor posted yet**: ttb `BCG` / `CTG`, KTC's Bangchak trio and Caltex points, KBank's Bangchak points and BLUE `BCC` 20%, Krungsri's Caltex Kebdao coupon and its 2026 points programmes (`gas-lover`, `bangchak-points`, `pt-max-point`, `max-card-plus`, PT26), First Choice NW4, UOB Caltex Friday Surprise (last round 25 Dec).

## 2. Campaigns by issuer

Brand columns: ✓ the campaign pays there · — it doesn't. "Slip" = one sales slip, never added up unless said.

### 2.1 KTC — eight fuel pages at the five brands

Read with curl from the fuel category https://www.ktc.co.th/promotion/auto-gas-ev/gas-station-ev-charger (slugs `shell-vpower`, `caltex`, `ptg`, `ptt-station-cashback`, `bangchak-x-jcb`, `bangchak-e-coupon`, `max-card-plus`, `pt-max-card-plus`, plus Susco/EV pages out of scope). The Bangchak and PTT sub-pages of last month (`bangchak-cashback`, `bangchak-jcb`, `bangchak-e-coupon-hi-premium`, `ptt-cashback`, `ptt-jcb-cashback`, `ptt-point-cashback`) now return KTC's "not found" page; their terms live on the hubs `bangchak-x-jcb` and `ptt-station-cashback`, unchanged. Every registration SMS goes to **0613845000**. KTC counts points and cashback at MCC 5541/5542 on at most **฿30,000 per card a month** (from 1 Apr 2026). **V**

| Campaign · brand | Cards | Mechanic | Minimum (net, one slip) | Caps | Registration | Period · crediting |
|---|---|---|---|---|---|---|
| **Shell `SH` points → 15%** (new) · F | every KTC card with KTC FOREVER points (not ROP, Cash Back, Blood Centre, Visa Corporate, government, PROUD) | each 100 points → ฿15, up to the slip; satang rounded up | **฿1,200**, MCC 5541/5542 | none stated; per card | once: SMS **`SH <16 digits>`**, or the web form, on or before the day; confirmation SMS needed | **1 Dec 2026 – 31 May 2027** · within 60 days after each calendar month |
| **Shell V-Power ฿45 e-coupon** (new) · F | all KTC credit cards (not Visa Corporate, government, PROUD) | every qualifying slip earns a code in KTC Mobile (valid 7 days) → enter it in the **Shell Asia** app ("ใช้รหัสคูปองพิเศษ") within 7 days → **฿45 off a later V-Power fill ≥ ฿1,200** paid by KTC card, Shell GO+ members, 1 coupon a slip, valid 30 days | **฿1,200** to earn; **V-Power ≥ ฿1,200** to use | **5,000 a month, 30,000 over the campaign** | none; KTC Mobile; Shell GO+ number at the pump; not with other discounts (system picks the best) | 1 Dec 2026 – 31 May 2027 |
| **Caltex `CT` points → 15%** · X | KTC FOREVER cards (not ROP, Cash Back, Blood Centre, Visa Corporate, PROUD, government) | points **equal to the slip** → 15% credit; no redemption cap | **฿900** | none | once: SMS **`CT <16 digits>`** or https://www.ktc.co.th/caltex | 1 Feb – **31 Dec 2026** · within 60 days after the month |
| **Caltex ฿30 e-coupon** (new since 15 Nov) · X | all KTC credit cards (not Visa Corporate, government, PROUD) | each ≥ ฿900 slip earns a ฿30 coupon in KTC Mobile; spend it on a **Caltex fill ≥ ฿1,300**, Kebdao member, balance paid by KTC | ฿900 to earn; ฿1,300 to use | **50,000 over the campaign** | none; KTC Mobile before the fill; no screenshots | **15 Nov – 31 Dec 2026**; coupons expire 31 Dec |
| **PT `PTG` points → 15%** · Q | KTC FOREVER cards (as `SH`) | each 100 points → ฿15, up to the slip | **฿800** | none | once: SMS **`PTG <16 digits>`** | **1 Nov 2026 – 28 Feb 2027** · within 60 days after the month |
| **PT ฿49 Max Card Plus e-coupon** · Q | all KTC credit cards (not Cash Back, Blood Centre, Visa Corporate, government, PROUD) | each ≥ ฿800 PT slip earns a code (valid 7 days) for ฿49 off a **Max Card Plus / Max Card Plus EV** bought at www.maxcardonline.com; card collected at PT / Punthai / Max Mart / Autobacs by 31 Mar 2027 | ฿800 | **10,000 a month, 40,000 total** | none; KTC Mobile | 1 Nov 2026 – 28 Feb 2027 |
| **PTT 3% (`PTT`)** · P | KTC VISA, MASTERCARD, **UNIONPAY** (not JCB) | 3% → ฿30 | **฿1,000** | **2 slips a card a month (฿60), ฿240 a card over the campaign; first 35,000 cards** that register and spend; **no KTC points on those slips** | once: SMS **`PTT <16 digits>`**, before or on the day | **1 Nov 2026 – 28 Feb 2027** · within 60 days after the month |
| **PTT × KTC JCB ฿45 e-coupon** · P | KTC JCB | ฿45 credit coupon per slip, tap it in KTC Mobile within its validity, credited within 5 working days | **฿900** | **10,000 a month, 40,000 total**; no per-card limit stated | none; KTC Mobile **before** the fill; only stations whose EDC takes JCB | 1 Nov 2026 – 28 Feb 2027 |
| **PTT `PTP` points → 15%** · P | KTC FOREVER cards | each 100 points → ฿15 on every ฿100 of the slip | ฿100 | none | once: SMS **`PTP <16 digits>`**; re-register even if registered for an earlier round | 1 Nov 2026 – 28 Feb 2027 |
| **Bangchak `BC` points → 15%** · D | KTC FOREVER cards | each 100 points → ฿15 | **฿900**, MCC 5541 | none | once: SMS **`BC <16 digits>`** | 1 Oct – **31 Dec 2026** · within 60 days |
| **Bangchak × KTC JCB ฿45 e-coupon** · D | KTC JCB | ฿45 credit coupon per slip | **฿900** | **8,000 a month, 24,000 total**; the banner says **"สิทธิ์เดือนพฤศจิกายน เต็มจำนวนแล้ว"** (November's ran out) — December has a new 8,000 | none; KTC Mobile before the fill; JCB-capable EDC | 1 Oct – **31 Dec 2026** |
| **Bangchak Hi Premium ฿100 coupon (spend)** · D | all KTC credit cards | ฿100 Hi Premium coupon per slip, for a **Hi Premium fill ≥ ฿1,000**; accept within 10 days | **฿1,200** | 40,000 a month, 120,000 total | none; KTC Mobile | 1 Oct – **31 Dec 2026** |
| **Bangchak Hi Premium coupon for 9 points** · D | KTC FOREVER cards | **9 points → ฿100 off** a Hi Premium fill ≥ ฿1,000; balance by KTC card; 7-day coupon | ฿1,000 Hi Premium | none | redeem in KTC Mobile | 15 May 2026 – **28 Feb 2027** |
| **Max Card Plus for points** · Q | KTC FOREVER cards | PT's ฿599 Max Card Plus for **4,499 points**, or **฿250 + 2,299 points**, KTC Mobile | — | — | KTC Mobile | 1 Jan – **31 Dec 2026**; also **0% × 3 months** on Max Card Plus (to 31 Dec) |

- **Stacking**: no KTC page says its fuel offers exclude each other, except the PTT 3% (no points on those slips) and the Shell coupon ("not with other discount promotions"). A ฿1,000 PTT slip on KTC UnionPay can take the 3% (฿30) **or** be burned at 15% — whether `PTT` and `PTP` both apply to one slip isn't stated. **U**
- **The household**: Takumi holds KTC Digital VISA, Mastercard, JCB and UnionPay; Baiboon a KTC UnionPay supplement (…2310). Every KTC fuel cash offer needs **฿800–1,200 a slip**, so none pays a ฿300–700 fill. The points burns are worth **฿0.15 a point** against KTC's usual ฿0.10 — the gain over cashing points elsewhere is 5% of the slip, paid in points the household has already earned. **R**
- **KTC JCB "ลุ้นเปย์ ไป JAPAN Season 3" (`JLD`)**, 1 Oct 2026 – 31 Jan 2027 (KTC JCB slips ≥ ฿1,000 → draw rights), is advertised on the Bangchak hub; it isn't fuel-specific. **V** (Nov) 
- URLs: …/gas-station-ev-charger/shell-vpower · …/caltex · …/ptg · …/ptt-station-cashback · …/bangchak-x-jcb · …/bangchak-e-coupon · …/max-card-plus · …/pt-max-card-plus (all under https://www.ktc.co.th/promotion/auto-gas-ev/).

### 2.2 Krungsri Card and First Choice (Krungsri Consumer)

Krungsri's listing JSON (595 items, saved by the Krungsri researcher at 00:06 today) holds **no new fuel campaign**; every fuel item is November's. **V**

| Campaign · brand | Cards | Mechanic | Minimum | Caps | Registration | Period · crediting |
|---|---|---|---|---|---|---|
| **Bangchak700 (card benefit, "1%")** · D | Platinum group: Krungsri VISA / Mastercard / **JCB Platinum**, **Lady Titanium**, HomePro Visa, AIA Visa, Doctor Card | **฿7 per whole ฿700** a slip (Signature group: 3% = ฿21) | ฿700 | fuel counted ≤ ฿2,100 per primary account per cycle → **≤ ฿21 a cycle** (Signature ≤ ฿3,500 → ฿105) | none | 1 Oct 2026 – **31 May 2027** · same cycle, `BANGCHAK SPECIAL DISCOUNT OF 1 %` the next day |
| **`BXP` / `BXS` (ต่อ 2)** · D | BXP: Platinum group (Visa, Mastercard, JCB); BXS: Signature group incl. JCB Ultimate (Visa, JCB) | BXP **฿17.50 per whole ฿700** (2.5%); BXS ฿14 (2%) | ฿700 | BXP **≤ ฿52.50 a month**, BXS ≤ ฿42, per primary account (supplements pooled) | UCHOOSE only, search `BXP` / `BXS`, **once per round: round 1 = 1 Oct 2026 – 31 Jan 2027, round 2 = 1 Feb – 31 May 2027 (register again)** | within 30 days after each month |
| **PaySave II — เติมเซฟ** · P | every Krungsri Card (VISA, JCB, Lady, **NOW**, JCB Ultimate …) | **5% on a PTT Station fill ≥ ฿1,000** | ฿1,000 | **฿50 a slip a day, ฿100 a month** per primary account; part 2 bonus ฿500 a month at ≥ ฿50,000 across ≥ 2 legs (PTT counted ≤ ฿10,000) | once: UCHOOSE `SAVE`, or SMS **`SAVE <16 digits>` → 081-927-9999** | **1 Nov 2026 – 28 Feb 2027** · within 30 days after the month |
| **PaySave II, First Choice copy** (missed in November) · P | **First Choice Visa Platinum and XU digital** (Visa network only) | the same 5% ≥ ฿1,000 | ฿1,000 | ฿50 a slip a day, ฿100 a month; PTT counted ≤ ฿10,000 a month toward the ฿500 bonus | once: UCHOOSE `SAVE`, or SMS **`SAVE <16 digits>` → 081-256-3333** | 1 Nov 2026 – 28 Feb 2027 · within 30 days |
| **Caltex Kebdao e-coupon ("แจกโค้ด")** · X | all Krungsri cards incl. JCB Platinum, NOW, AIA, HomePro, Siam Takashimaya — **primary cards only** | ฿30 coupon in UCHOOSE (no points), for a Caltex fill **≥ ฿1,300** after discount; Kebdao member; balance by Krungsri card | ฿1,300 | **6 coupons per person (all cards) over the campaign; 10,000 in total; coupon lives 6 hours** after it's claimed | claim in UCHOOSE | 10 Oct – **31 Dec 2026** |
| `gas-lover` · D Q | all Krungsri cards incl. NOW | **899 points → ฿100 fuel e-voucher** at Bangchak, PT, Susco, Sinopec Susco (UCHOOSE → คะแนนสะสม → สินค้าและบัตรกำนัล; 30 days) ≈ ฿0.111 a point | — | — | UCHOOSE | 1 Jan – **31 Dec 2026** |
| `bangchak-points` · D | Krungsri cards | 1,000 points → 500 Bangchak (Green Miles) points | — | ≤ 500,000 a day | UCHOOSE / Bangchak app | to **31 Dec 2026** |
| `pt-max-point` · Q | Krungsri cards | 1,000 points → 400 PT Max Point | — | — | UCHOOSE | 1 Apr – **31 Dec 2026** |
| `max-card-plus` · Q | Krungsri cards | Max Card Plus (฿599) for points, "เซฟพอยต์ 25%" | — | — | UCHOOSE | to **31 Dec 2026** |
| `point-cashback` (PT26) · F P X Q (not D) | Krungsri cards (not Central The 1 / Lotus's) | points → statement credit at ฿0.10 a point for MCC 5541/5542 spend in the same month | — | ≤ 500,000 pts a day | UCHOOSE | to **31 Dec 2026** |
| `shell-cafe` · F | Krungsri cards | 499 points (normally 800) → one Shell Café drink ≤ ฿80 | — | — | UCHOOSE → คูปอง | 1 Jul 2026 – 30 Jun 2027 |

- **Bangchak700 / BXP rules** (re-read today): per slip, whole ฿700 steps, slips never add up; Visa/Mastercard/JCB full payments only; **no points** on these slips; excludes LPG, e-wallet payments, Krungsri Consumer installments; NOW, Siam Takashimaya (non-Finesse), corporate, TCC, HomePro Corporate excluded; **"ไม่สามารถใช้ร่วมกับรายการส่งเสริมการขายอื่นๆ ได้"**. BSRC slips count (ledger). **V** · https://www.krungsricard.com/th/promotion/bangchak
- **PaySave II** (all copies): excludes e-wallet payments, food aggregators, installments, foreign currency; **not combinable with other promotions** — on First Choice that probably means a PaySave PTT slip doesn't also feed NW4 (**R**). https://www.krungsricard.com/th/promotion/krungsri-pay-save · https://www.firstchoice.co.th/promotion/krungsri-paysave · **V**
- **Points at fuel**: Krungsri VISA / JCB / Lady / NOW and First Choice earn 1 pt/฿25 at Shell, PTT, Caltex and PT (fuel ≤ ฿50,000 a month per primary account); **only Bangchak / BSRC earns nothing** on Krungsri Platinum cards. Confirmed by Baiboon's Krungsri JCB ฿1,600 at Shell = 64 points (§0). **V/R**
- **First Choice NW4** (1 Oct – **31 Dec 2026**, `firstchoice-cashback`): fuel counts toward the pooled ladder up to **฿30,000 a month** per primary account; ฿50 at ฿5,000–9,999, then **2% per whole ฿10,000**, ≤ ฿2,000 a month, ≤ ฿6,000 a campaign. Fuel's value is "2% at the margin" for a household that already passes the steps. **No January successor is posted** (First Choice tiles: nothing starting 1 Jan). **V**
- First Choice also transfers 1,000 points → 500 Green Miles (`bangchak-transfer`, to 31 Dec 2026). Its `HRSF` (1.8% on loan-line spend at car services, ≥ ฿10,000 a slip, 14 Nov – 31 Dec) doesn't name fuel. **V**
- **The household**: Krungsri VISA, JCB (Takumi; Baiboon supplements) and Lady (Takumi) are registered for BXP round 1 and PaySave II (Krungsri cards); whether anyone registered **First Choice for `SAVE`** isn't recorded — Nuta's PTT fills are ฿500 anyway, under the ฿1,000 floor.

### 2.3 Lotus's (Lotus's Beyond / Platinum Rewards, Mastercard)

**Bangchak 3% ended 30 Nov 2026** ("ขอแจ้งสิ้นสุดสิทธิประโยชน์ปัจจุบัน 'รับเครดิตเงินคืนสูงสุด 3%* เมื่อเติมน้ำมันที่ปั๊มบางจาก' … ในวันที่ 30 พฤศจิกายน 2569", image notice). https://www.lotussmoney.com/announcement-corporate/corevalue-bangchak-2026 · **V**

**New: fuel "Tap & Go" 3%, 1 Dec 2026 – 31 Dec 2027** · https://www.lotussmoney.com/announcement-corporate/corevalue-gasoline-3percent (text + image `Soft-Opening-Tap-Go-Gasoline-25Nov26-3Percent-LMP-Details.webp`) · **V**

| | |
|---|---|
| Brands | **Bangchak, PT and PTT Station**, participating stations nationwide (not Shell, not Caltex) |
| Rate | **Lotus's Platinum Beyond 3%**, Platinum Rewards 2% |
| Payment | **contactless tap only ("แตะเพื่อจ่าย (Tap & Go)")**; inserting the chip, swiping, UCHOOSE scan-to-pay, abroad, and every app / e-wallet (xplORe, Max Me / Max Me Wallet, LINE Pay, TrueMoney, ShopeePay, GB Prime Pay) and top-ups of PT Max cards / Max Enterprise Connect don't count |
| Per slip | counted on **≤ ฿700 a slip** |
| Caps | **≤ 4 slips per primary-account cycle** (by posting date), the three brands together → **≤ ฿84 a cycle** (Beyond), ≤ ฿56 (Rewards) |
| Excluded | LPG, NGV, EV charging; non-oil tenants (Inthanin, FIT Auto, Autobacs, Jiffy, Max Mart, Punthai, Coffee World, Subway) |
| Matching | "ยอดใช้จ่ายแบบแตะเพื่อจ่าย ที่สถานีบริการน้ำมัน (MCC 5541 5542) ที่ปรากฏบนเซลล์สลิปและระบบของบริษัทฯ ว่าเป็นรายการใช้จ่ายและร้านค้าที่ร่วมรายการ" — the station must be recognised from the slip; dealer-named slips (`PT.(82K)…`) are a risk |
| Registration · crediting | none stated (card benefit) · crediting timing not printed (**not found**) |
| Coins | none at fuel from 1 Dec (below) |

So a ฿300 / ฿500 / ฿700 / ฿1,000 tap earns **฿9 / ฿15 / ฿21 / ฿21**. The fill size that wastes nothing is ฿700. At the pump the attendant runs the card: ask them to tap, not insert. **R**

**ดีต่อใจ "เติมดีต่อใจ" — fuel `CGS12`, 1–31 Dec 2026, invited cardholders only** · https://www.lotussmoney.com/promotion-segment/credit-card/deetorjai-joy-dec26 · **V** (page text + poster; the code `CGS12` is on the banner `…dec26-detailpro-4.webp`)
- **20% on one slip ≥ ฿500 at MCC 5541 ("อาทิ BANGCHAK, SHELL, PTT"), at most ฿100 per slip per primary account per month per category** → any fill from ฿500 earns ฿100, once. A ฿300 fill earns nothing. Caltex and PT stations post as 5541 too, so they should count (**R**).
- Register **before** the fill, **from 10:00 on 1 Dec**, **first 2,000 per category per month**, UCHOOSE or SMS **`CGS12`** (the SMS-number banner `…sms-(7).webp` returns an HTML page, not an image; Lotus's line for SMS registrations is **081-250-7777** per its PaySave page, **R**). Spend counts from the registration day; full-amount slips only; supplements pool to the primary.
- Credit within 30 days after 31 Dec. Other categories: department stores and restaurants (codes on banners 2–3). Stacking with the Tap & Go 3% isn't addressed. **U**

**Krungsri PaySave II, Lotus's copy** (1 Nov 2026 – 28 Feb 2027): PTT 5% on ≥ ฿1,000, ฿50 a slip a day, ฿100 a month; **Lotus's Mastercard cards only**; UCHOOSE `SAVE` or SMS **`SAVE <16 digits>` → 081-250-7777**; not combinable. https://www.lotussmoney.com/promotion/credit-card/dining/paysave · **V**

**Coins at fuel end 1 Dec 2026**: MCC 5541/5542 transactions recorded from 1 Dec earn no Lotus's Money coins (notice of 25 Oct). https://www.lotussmoney.com/announcement-corporate/lotus-money-coin-fuel-station-exclusion · **V** (Nov)

**The household**: the Lotus's Beyond is Takumi's; Baiboon books her Lotus's slips as `[บัตรหลัก]` rows. Invitation to ดีต่อใจ is per cardholder; whether Takumi was invited for December isn't recorded.

### 2.4 UOB

`data-promotion.json` (714 items, saved by the bank researcher at 00:06 today): two live fuel items, both unchanged. **V**

**SPW109 "ยิ่งเติม ยิ่งคุ้ม" — Shell and Caltex**, 1 Feb 2026 – **31 Jan 2027** (ref 26UA294) · terms JSON `/assets/web-resources/personal/credit-cards/promotions/v1/shell-caltex-cash-back-spw109-0326.json` · **V** (re-read today)

| UOB card | ต่อ 1 cashback per **whole ฿800** a slip |
|---|---|
| Reserve, Infinite, PRVI Miles (with ≥ ฿50,000 other spend that month; else 3%) | 10% (฿80) |
| Zenith, **Premier**, KrisFlyer World Elite | **3% (฿24)** |
| Lady Solitaire, KrisFlyer World, **World** | **2% (฿16)** |
| other UOB cards (incl. **UOB One, UOB Makro** for ต่อ 1 — the exclusion list sits in ต่อ 2's box) | 1% (฿8) |

- Spend counted ≤ **฿3,200 per cardholder per month**, ≤ **฿1,600 per slip** (principal + supplements pooled); remainders under ฿800 don't count; by transaction date. Credit within 60 days after the month, to the principal.
- Register once before fuelling: SMS **`USC <12 digits>` → 4545111** or Rewards+ (Reserve/Infinite automatic). The code is only on the poster (`…-d.webp`, read in November).
- **ต่อ 2 points burn**: 800 points per whole ฿800 → ฿64 (8%), ฿120 (15%) on Reserve/Infinite/PRVI Miles; ≤ 3,200 points a month; SMS **`SCP <12 digits> <amount>` → 4545111 every time, the same day**; not UOB One, Simple, ROP, Grab, Lazada, Mercedes, UOB Makro, KrisFlyer, TMRW.
- UOB cards earn **no points or cashback at fuel** otherwise (UOB One, World, Premier, Makro card pages).
- Household: UOB World (Takumi, Baiboon), Premier (Takumi), One (Nuta, Baiboon), Makro (Takumi). Under ฿800 nothing; ฿800–1,599 one step; ฿1,600 two steps.

**CPW747 Caltex Friday Surprise 50%**, last Friday of the month, **round 3 = Fri 25 Dec 2026**, 09:00–19:00, at **4 Bangkok/Nonthaburi Caltex stations**: ศรีบุญทอง (Kanchanaphisek, Bang Khae), เพชรพระเทพ (Taling Chan), บรมราชชนนี ขาเข้า (ดาวอุไร 1), ราชพฤกษ์ (Pak Kret). Fill **≥ ฿1,000** and redeem **1,000 points** on the bank's EDC at the station → **฿500 Star CASH card**; one per cardholder per day, **250 customers per station**; Thai-issued UOB **principal** cards incl. **World and Premier** — excluded: all supplements, business cards, KrisFlyer World Elite / World, ROP Preferred / ROP, YOLO Platinum, **UOB One**, Simple, Grab, Lazada, **UOB Makro**, TMRW. Ref 26UC78. https://www.uob.co.th/personal/credit-cards/promotions/shopping-lifestyle/caltex-friday-surprise-cpw747-1226.page · **V**

### 2.5 ttb

The `auto` category (14 tiles, two pages, read headless today) holds three fuel pages. **V**

| Campaign · brand | Pays | Caps | Registration | Period |
|---|---|---|---|---|
| **`BCG` Bangchak** · D | **3% of a slip ≥ ฿600, ≤ ฿18 a slip**; 5% (≤ ฿30) for a primary with a ttb DRIVE car loan or ttb home loan in good standing | **4 slips (฿72) per person a month** (5%: ฿120) | once: ttb touch or SMS **`BCG <last 12 digits>` → 4899777**; Reserve Infinite automatic | 1 Jul – **31 Dec 2026** · within 60 days after the month (`CB BANGCHAK <MON><YY>`) |
| **`CTG` Caltex** · X | the same 3% / 5% on ≥ ฿600 at "สถานีบริการน้ำมันคาลเท็กซ์ทั่วประเทศ" | the same | once: SMS **`CTG <last 12 digits>` → 4899777** | 1 Jul – **31 Dec 2026** |
| **Shell GO+ new members ฿50** (new) · F | ฿50 e-coupon for **Shell V-Power ≥ ฿1,200** a slip (after other discounts), paid by ttb card | **2 per Shell GO+ member** (฿100), **5,000 rights in total**; 1 per slip; not with other coupons | claim in **ttb touch** (สถานะ → แลกรางวัล → ยานยนต์และน้ำมัน; code valid 60 days) → enter in the Shell GO+ app ("ใช้รหัสคูปองพิเศษ", voucher valid 60 days) | **1 Dec 2026 – 31 Jan 2027** |

- BCG/CTG: every ttb card (TMB, Thanachart, Global House, Disney), primary and supplement; only registered cards' spend pools into the primary; e-wallet payments excluded (`ttb_campaigns.py`). The boilerplate "ยอดใช้จ่ายสูงสุดต่อเซลล์สลิปในแต่ละรอบรายการ" is read per slip (Baiboon's ฿54 = 3 × ฿18 in Aug). **V/R**
- ttb so smart's own 1% excludes every petrol station. **V** (Nov)
- **No January successor for BCG or CTG** is listed (no `…-jan27` tile today). **V**
- https://www.ttbbank.com/th/promotion/credit-card/auto/bangchak-jul26 · …/caltex-jul26 · …/shell-dec26

### 2.6 KBank

KBank's campaign list (242 items, bank researcher's dump at 00:07 today) has three fuel campaigns; the rest of its "fuel-automotive" category is car service, tyres and EV. **V**

- **BLUE Credit Card (PTT co-brand) cashback ladder** (new, `ACCS261168`), **1 Dec 2026 – 28 Feb 2027**, **BLUE card only** · https://www.kasikornbank.com/th/promotion/creditcard/pages/blue-cashback.aspx · **V** (headless, after a warm-up page)
  - PTT Station slips **≥ ฿1,000**, counted per month: slips 1–3 → 1% (≤ ฿10), slip 4 → 2% (≤ ฿20), slip 5 → 3% (≤ ฿30). With **≥ ฿4,000 of other spend** in the same month (not PTT fuel; not funds, utilities 4814/4816/4899 …, crypto, FX), each of those slips earns the same again: 2% / 2% / 2% / 4% / 6%. Running total ฿20 / 40 / 60 / 100 / 160. **≤ ฿160 a person a month**, five slips counted. (The page's meta description still says "สูงสุด 150 บาท/เดือน"; the T&C says 160.)
  - Register once in **K PLUS** by the day of the first payment; credit within 30 days after the month.
- **BLUE `BCC` K Point → 20%** at PTT Station, Café Amazon, FIT Auto, found & found, Jiffy (EDC) and EV Station PluZ, no minimum, SMS **`BCC <last 12> <amount>` → 4545888** each time, the same day; 16 Apr – **31 Dec 2026**; credit within 60 days. **V**
- **Points at Bangchak** (all KBank cards except Titanium and LINE Points): 1,000 K Point = ฿100, or 10% off for points equal to the spend; 1 Jan – **31 Dec 2026** (listing; the page body didn't render today). **V** (listing) · https://www.kasikornbank.com/th/promotion/creditcard/pages/bangchak.aspx
- K Point at fuel: 1 pt/฿25 on PLUSTINUM / JCB / Shopee, **≤ 800 points a cycle** at fuel and supermarkets together; the LINE Points card earns no normal points at fuel. **V** (Nov)
- The household holds no BLUE card.

### 2.7 CardX (SCB)

**Correction to November**: the fuel category isn't empty. Its tab is now **"รถยนต์/สถานีน้ำมัน"**, and it holds a year-long points burn that November's click missed. **V** (headless today)

- **`GAS` "เติมคุ้มทั่วไทย ตลอดทั้งปี"** (`gas-bp-jan26-usc04`), **1 Jan – 31 Dec 2026**: at **every fuel station** (MCC 5541/5542, Visa / Mastercard / JCB, full payment), redeem **POINTX points equal to the slip → 10% credit**; no cap per person; points must still sit on the card (not moved to the POINTX app). All CardX cards except CardX/SCB FAMILY PLUS. **Register every time, on the day**: CardX App / web form, or SMS **`GAS <last 12 digits> <amount>` → 4545777**. Credited within 60 days after each quarter (Q4 = Oct–Dec). Not combinable. https://www.cardx.co.th/th-TH/credit-card/promotion/gas-bp-jan26-usc04 · **V**
  - At ฿0.10 a point this is a cash-out route, not a bonus. Nuta's CardX JCB (her `PT.(82K)` fill in Nov 2025 earned 30 points on ฿750) could use it at any brand.
- No CardX cash campaign at any of the five brands. **V**

### 2.8 Bangkok Bank

- **Gas Cash Rebate (Bangchak and Caltex) ended 30 Nov 2026** (2 / 3 / 10% per whole ฿800, ≤ 6 rights a cycle; UnionPay cards excluded; an M Visa twin `gas-cash-rebate-mvisa-251201-261130` ended the same day). Its page is still listed; **no successor** among the feed's 261 items, and nothing new in the `gas` category. The only 2027 item already published is a Starbucks programme. **V** (`promotions.allpromo.th.json`, in-page fetch today)
- **BBL UnionPay 2%** (Takumi, with Baiboon's supplement since Nov): 2% of the month's spend once it reaches ฿2,000, ≤ ฿1,000 a month, 1 Jul 2026 – 30 Jun 2027; **fuel isn't excluded** (only Alipay / WeChat Pay and the usual cash/fees/funds). So a fill adds 2% at the margin (฿6 / 10 / 14 / 20 at ฿300 / 500 / 700 / 1,000). Whether a pump's EDC takes a **UnionPay card** (not QR) is station-level: KTC's PTT 3% names KTC UNIONPAY, so PTT terminals should (**R**); Shell, Bangchak, Caltex, PT: **U**. `docs/promotions/bbl-unionpay.md` · **V/R**

### 2.9 AEON, GSB, KKP, others

| Issuer | Checked | Result |
|---|---|---|
| **AEON** | promotion index, 203 tiles (headless today) | **no fuel tile**; AEON's all-spend campaigns exclude fuel. AEON World earns 1 pt/฿30 at fuel. **V** |
| **GSB** | promotions sitemaps (KTC/AEON researcher's dump today) | only `gsb-green-energy-ev-station` (EV); no petrol. **V** |
| **KKP** | `kkpfg.com/th/personal/promotion` | 403 to curl; **not read**. |
| **CIMB, ICBC, LH Bank, TISCO, Amex** | not re-checked this month; nothing at these brands in November | **U** |

### 2.10 Networks

- **UnionPay QR "Get 6% off" — December offer `260723112622`** (KTC Mobile, ICBC, BOC TH apps): 6% off, **≤ ฿60 a slip, 1 discounted slip a card a day, ≤ ฿300 a card a month**; merchant-presented (`02`) or consumer-presented (`07`) QR; **register each card for December** on https://marketing.unionpayintl.com/offer-promote/?language=en&insCode=299990156#/offer?offerNo=260723112622 (`enrollType` 1). Pool **12,000 a month** per the terms (the API's `totalCount` says 10,000); **99.95% left at ≈ 00:20 on 1 Dec**; 1–31 Dec. January is `260723112623` (listed, not yet shown). **V** (API `getCoupon` / `flushProcess`)
  - Pool history: gone **12 Sep, 10 Oct, 9 Nov** — fill early in the month.
  - **Acceptance**: proven at Bangchak, BSRC and Shell (CO and DO) stations in Chiang Mai, Lamphun and Nong Khai (§0). **PTT, Caltex (GENSTATION) and PT: no household evidence** — try once. **R/U**
  - Registration is per card and per month. In November Takumi's …1346 was registered; Baiboon's …2310 probably only from about 6 Nov (user, 7 Nov); Nuta's KTC UnionPay supplement isn't registered (`docs/promotions/unionpay-qr.md`).
- UnionPay's other new Thai offer, **10% via UnionPay QR or WeChat Pay QR (`261120113179`, 1 Dec 2026 – 28 Feb 2027)**, is for **merchants in mainland China** only (BBL Mobile Banking, K PLUS, BOC, ICBC, Krungthai NEXT, KTC Mobile). Not fuel. **V**
- **Visa**: perks API (69 offers, in-page POST today) — **no fuel station offer**. **V**
- **Mastercard Priceless**: "undergoing site maintenance" again (KTC/AEON researcher's capture today). **Not readable.**
- **JCB** `specialoffers.jcb` ajax.json: no connection from this machine today (curl `000`). **Not read**; November's 55 campaigns had no fuel offer.

### 2.11 Wallets

- **TrueMoney**: promotion list (r.jina.ai today) — **no Shell, PTT, Caltex, PT or Bangchak deal**. **V**
- **Lotus's, Krungsri Bangchak and ttb** all exclude e-wallet payments, and Lotus's Tap & Go names **xplORe** (OR's app wallet), **Max Me / Max Me Wallet** (PT's), LINE Pay, TrueMoney, ShopeePay and GB Prime Pay — so those wallets are taken at some pumps, but paying through them forfeits the card campaigns. **V** (exclusion lists)
- **blueplus+ wallet** (OR, PTT stations; list read through r.jina.ai today, **V** titles only): **฿100 back on the first wallet payment ≥ ฿300 at an OR shop, 15 Oct – 15 Dec 2026**; Café Amazon ≥ ฿100 by wallet on **15 Dec → ฿40 back**; new blueplus+ members **฿20 off a ≥ ฿500 fill** (1 Nov – 31 Dec). A wallet payment loses every card campaign above (PaySave, KTC, Lotus's all exclude e-wallets); topping the wallet up by card is a separate question for the `fuel-stations` report, which also covers Max Me, Bangchak and Shell app payments.
- ShopeePay / LINE Pay fuel promotions: **not found** (no page).

## 3. Per-brand tables (for ranking)

Money back per slip at a **฿300 / ฿500 / ฿700 / ฿1,000** fill. 🏠 = a household card. "pts" = a points burn (worth ฿0.10 a point elsewhere), shown separately because it spends points rather than earning money. Caps are per card or primary account as stated.

### Shell (F)

| Campaign | Card · 🏠 | Min slip | ฿300 | ฿500 | ฿700 | ฿1,000 | Cap | Period |
|---|---|---|---|---|---|---|---|---|
| Central The 1 `SE12` (the1 report) | REDZ 🏠 Takumi, Baiboon | ฿100 | 100 | 100 | 100 | 100 | once a month per primary account; first 1,500 | Dec |
| Lotus's ดีต่อใจ `CGS12` (invited) | Lotus's 🏠 Takumi | ฿500 | 0 | 100 | 100 | 100 | 1 slip a month; first 2,000 registrants | 1–31 Dec |
| UnionPay QR 6% | KTC UnionPay 🏠 Takumi, Baiboon | — | 18 | 30 | 42 | 60 | ฿60 a slip, 1 a day, ฿300 a card a month; pool | 1–31 Dec |
| UOB SPW109 ต่อ 1 | UOB Premier 🏠 / World 🏠 / One, Makro 🏠 | whole ฿800 | 0 | 0 | 0 | 24 / 16 / 8 | ฿3,200 spend a cardholder a month | to 31 Jan |
| UOB SPW109 ต่อ 2 | UOB World, Premier 🏠 | whole ฿800 | — | — | — | 800 pts → ฿64 | 3,200 pts a month | to 31 Jan |
| First Choice NW4 (at the margin) | First Choice 🏠 all | pooled | ≈6 | ≈10 | ≈14 | ≈20 | fuel ≤ ฿30,000 a month | to 31 Dec |
| BBL UnionPay 2% | BBL UnionPay 🏠 Takumi, Baiboon | month ≥ ฿2,000 | 6 | 10 | 14 | 20 | ฿1,000 a month | to Jun 2027 (card acceptance U) |
| KTC `SH` points 15% · V-Power ฿45 coupon | KTC 🏠 | ฿1,200 | 0 | 0 | 0 | 0 | 5,000 coupons a month | 1 Dec – 31 May |
| ttb Shell GO+ ฿50 (new members, V-Power) | ttb 🏠 | ฿1,200 V-Power | 0 | 0 | 0 | 0 | 2 per member, 5,000 total | 1 Dec – 31 Jan |
| CardX `GAS` | CardX 🏠 Nuta | — | pts 10% | pts | pts | pts | none | to 31 Dec |
| Base points | Krungsri, First Choice, KTC, KBank (≤ 800/cycle), AEON World | — | ≈1.2 | ≈2 | ≈2.8 | ≈4 | | |

Nothing pays at Shell on UOB below ฿800, on ttb so smart, Lotus's Tap & Go or Krungsri's Bangchak campaigns.

### PTT (P)

| Campaign | Card · 🏠 | Min slip | ฿300 | ฿500 | ฿700 | ฿1,000 | Cap | Period |
|---|---|---|---|---|---|---|---|---|
| Lotus's ดีต่อใจ `CGS12` (invited) | Lotus's 🏠 | ฿500 | 0 | 100 | 100 | 100 | once a month | 1–31 Dec |
| **Lotus's Tap & Go 3%** (tap only) | Lotus's Beyond 🏠 Takumi | — | 9 | 15 | 21 | 21 | ≤ ฿700 a slip, 4 slips a cycle (with Bangchak, PT), ฿84 | 1 Dec 2026 – 31 Dec 2027 |
| UnionPay QR 6% (acceptance U) | KTC UnionPay 🏠 | — | 18? | 30? | 42? | 60? | as Shell | 1–31 Dec |
| Krungsri PaySave II 5% | Krungsri VISA/JCB/Lady/NOW 🏠; First Choice/XU 🏠; Lotus's MC 🏠 (separate copies) | ฿1,000 | 0 | 0 | 0 | 50 | ฿50 a slip-day, ฿100 a month per primary account | to 28 Feb |
| KTC JCB ฿45 e-coupon | KTC JCB 🏠 Takumi | ฿900 | 0 | 0 | 0 | 45 | 10,000 a month | to 28 Feb |
| KTC `PTT` 3% | KTC VISA/MC/UnionPay 🏠 | ฿1,000 | 0 | 0 | 0 | 30 (no pts) | 2 a card a month, ฿240 a card; 35,000 cards | to 28 Feb |
| KTC `PTP` points 15% | KTC 🏠 | ฿100 | pts | pts | pts | pts | none | to 28 Feb |
| KBank BLUE ladder | BLUE (not held) | ฿1,000 | 0 | 0 | 0 | 10–60 (slip 1–5, ×2 with ฿4,000 other spend) | ฿160 a month | 1 Dec – 28 Feb |
| KBank BLUE `BCC` | BLUE (not held) | — | pts 20% | pts | pts | pts | — | to 31 Dec |
| First Choice NW4 · BBL UnionPay 2% | 🏠 | — | ≈6 | ≈10 | ≈14 | ≈20 | as Shell | |
| CardX `GAS` · base points | 🏠 | — | pts / ≈0.4% | | | | | |

UOB, ttb and Krungsri's Bangchak campaigns pay nothing at PTT.

### Bangchak / BSRC (D)

| Campaign | Card · 🏠 | Min slip | ฿300 | ฿500 | ฿700 | ฿1,000 | Cap | Period |
|---|---|---|---|---|---|---|---|---|
| Lotus's ดีต่อใจ `CGS12` (invited) | Lotus's 🏠 | ฿500 | 0 | 100 | 100 | 100 | once a month | 1–31 Dec |
| UnionPay QR 6% | KTC UnionPay 🏠 | — | 18 | 30 | 42 | 60 | ฿60 a slip, 1 a day, ฿300 a month | 1–31 Dec |
| Krungsri Bangchak700 + BXP | Krungsri VISA/JCB/Lady 🏠 | whole ฿700 | 0 | 0 | 24.50 | 24.50 | ฿21 a cycle + ฿52.50 a month, **per account (VISA, JCB, Lady each)** | to 31 May 2027 (BXP round 2 from 1 Feb) |
| ↳ Signature group (3% + BXS 2%) | not held | whole ฿700 | 0 | 0 | 35 | 35 | ฿105 a cycle + ฿42 a month | |
| Lotus's Tap & Go 3% (tap only) | Lotus's Beyond 🏠 | — | 9 | 15 | 21 | 21 | 4 slips a cycle, ฿84 | to 31 Dec 2027 |
| ttb `BCG` 3% | ttb so smart 🏠 Takumi, Baiboon | ฿600 | 0 | 0 | 18 | 18 | 4 slips (฿72) a month per person | to 31 Dec |
| KTC JCB ฿45 e-coupon | KTC JCB 🏠 | ฿900 | 0 | 0 | 0 | 45 | 8,000 a month | to 31 Dec |
| KTC `BC` points 15% | KTC 🏠 | ฿900 | 0 | 0 | 0 | pts | — | to 31 Dec |
| KTC Hi Premium coupon (spend) | KTC 🏠 | ฿1,200 | 0 | 0 | 0 | 0 | 40,000 a month | to 31 Dec |
| KBank points 10% | KBank 🏠 (not LINE Points, Titanium) | — | pts | pts | pts | pts | — | to 31 Dec |
| First Choice NW4 · BBL UnionPay 2% | 🏠 | — | ≈6 | ≈10 | ≈14 | ≈20 | | |
| ~~BBL Gas Cash Rebate~~ | — | — | — | — | — | — | **ended 30 Nov** | |

Krungsri Platinum cards earn no points at Bangchak; UOB earns nothing.

### Caltex (X)

| Campaign | Card · 🏠 | Min slip | ฿300 | ฿500 | ฿700 | ฿1,000 | Cap | Period |
|---|---|---|---|---|---|---|---|---|
| Lotus's ดีต่อใจ `CGS12` (MCC 5541; Caltex not named, **R**) | Lotus's 🏠 | ฿500 | 0 | 100 | 100 | 100 | once a month | 1–31 Dec |
| ttb `CTG` 3% | ttb so smart 🏠 | ฿600 | 0 | 0 | 18 | 18 | 4 slips (฿72) a month | to 31 Dec |
| UnionPay QR 6% (acceptance U) | KTC UnionPay 🏠 | — | 18? | 30? | 42? | 60? | | 1–31 Dec |
| UOB SPW109 ต่อ 1 / ต่อ 2 | UOB Premier / World / One, Makro 🏠 | whole ฿800 | 0 | 0 | 0 | 24 / 16 / 8 (+800 pts → ฿64) | as Shell | to 31 Jan |
| UOB CPW747 Friday Surprise (25 Dec, 4 Bangkok stations) | UOB World / Premier principals 🏠 | ฿1,000 + 1,000 pts | 0 | 0 | 0 | ฿500 Star CASH for 1,000 pts | 1 a day; 250 a station | 25 Dec |
| KTC `CT` points 15% | KTC 🏠 | ฿900 | 0 | 0 | 0 | pts | — | to 31 Dec |
| KTC ฿30 e-coupon (earn ≥ ฿900, use ≥ ฿1,300) | KTC 🏠 | ฿900 / ฿1,300 | 0 | 0 | 0 | coupon | 50,000 total | to 31 Dec |
| Krungsri Kebdao ฿30 coupon | Krungsri primaries 🏠 | ฿1,300 | 0 | 0 | 0 | 0 | 6 a person; 10,000 total | to 31 Dec |
| First Choice NW4 · BBL UnionPay 2% | 🏠 | — | ≈6 | ≈10 | ≈14 | ≈20 | | |
| ~~BBL Gas Cash Rebate~~ | — | | | | | | **ended 30 Nov** | |

Caltex isn't in Lotus's Tap & Go. Baiboon's Caltex (`GENSTATION CO.,LTD`) fill of ฿1,400.10 on 28 Nov should earn CTG's ฿18 if ttb recognises the station.

### PT (Q)

| Campaign | Card · 🏠 | Min slip | ฿300 | ฿500 | ฿700 | ฿1,000 | Cap | Period |
|---|---|---|---|---|---|---|---|---|
| Lotus's ดีต่อใจ `CGS12` (MCC 5541, **R**) | Lotus's 🏠 | ฿500 | 0 | 100 | 100 | 100 | once a month | 1–31 Dec |
| **Lotus's Tap & Go 3%** | Lotus's Beyond 🏠 | — | 9 | 15 | 21 | 21 | 4 slips a cycle, ฿84 | to 31 Dec 2027 |
| UnionPay QR 6% (acceptance U) | KTC UnionPay 🏠 | — | 18? | 30? | 42? | 60? | | 1–31 Dec |
| KTC `PTG` points 15% | KTC 🏠 | ฿800 | 0 | 0 | 0 | pts | — | to 28 Feb |
| KTC ฿49 Max Card Plus e-coupon | KTC 🏠 | ฿800 | 0 | 0 | 0 | ฿49 off a ฿599 card | 10,000 a month | to 28 Feb |
| Krungsri `gas-lover` (points → ฿100 voucher), `pt-max-point`, `max-card-plus` · KTC Max Card Plus for points | Krungsri / KTC 🏠 | — | pts | | | | | to 31 Dec |
| First Choice NW4 · BBL UnionPay 2% · CardX `GAS` | 🏠 | — | ≈6 | ≈10 | ≈14 | ≈20 | | |

No bank runs a cash campaign at PT beyond Lotus's.

## 4. Reading for the plan (household)

- **Shell, PTT, Caltex, PT and Bangchak at ฿500**: the big one-offs are **Central The 1 `SE12`** (Shell only, ฿100) and **Lotus's `CGS12`** (any brand, ฿100, invited). After those: **UnionPay QR 6%** where the pump takes it (Shell, Bangchak proven), early in the month; **Lotus's Tap & Go 3%** at Bangchak / PT / PTT (≤ 4 slips a cycle); then NW4 / BBL UnionPay 2%.
- **At ฿700**: Krungsri Bangchak700 + BXP (฿24.50 on each of VISA, JCB, Lady — nine slips a month across the three accounts) beats ttb BCG (฿18) and Lotus's (฿21) at Bangchak; at Caltex, ttb CTG (฿18) is the only cash offer under ฿800.
- **At ฿1,000** at PTT: Krungsri / First Choice / Lotus's PaySave II ฿50 (two a month per account) and KTC JCB ฿45 lead; KTC UnionPay 3% (฿30) or 6% QR (฿60, if accepted).
- **Nuta** (PTT, Bang Saen, ฿500 on First Choice): her First Choice earns only NW4 at ฿500. One ฿1,000 fill instead of two ฿500s would earn PaySave's ฿50 — but on First Choice "not combinable" probably takes that slip out of NW4. **R**
- **The fill sizes that waste nothing**: Krungsri exactly ฿700 (or ฿1,400); ttb ฿600; Lotus's Tap & Go ≤ ฿700; UnionPay QR up to ฿1,000; UOB ฿800 or ฿1,600; KTC / Krungsri / First Choice PTT offers ฿900–1,000.

## 5. What ends in December · announced for January

| Date | What |
|---|---|
| **1 Dec** | Lotus's coins stop at fuel; Lotus's Tap & Go 3% starts; KTC Shell starts; ttb Shell GO+ ฿50 starts; KBank BLUE ladder starts; UnionPay QR December offer opens (register each card); Lotus's `CGS12` registration 10:00 |
| **4 Dec** | Krungsri Bangchak700 cycle 5 Nov – 4 Dec closes (฿21 left on each of JCB, Lady, VISA); next cycle 5 Dec – 4 Jan |
| **25 Dec** | UOB Caltex Friday Surprise, last round (CPW747 ends) |
| **31 Dec** | ttb `BCG` and `CTG`; KTC Bangchak `BC`, JCB ฿45, Hi Premium spend coupon; KTC Caltex `CT` and its ฿30 coupon; KTC Max Card Plus for points and 0% × 3; KBank Bangchak points; KBank BLUE `BCC` 20%; Krungsri Caltex Kebdao coupon, `gas-lover`, `bangchak-points`, `pt-max-point`, `max-card-plus`, PT26; First Choice NW4 and `bangchak-transfer`; CardX `GAS` (Q4 credited within 60 days); Lotus's `CGS12`; UnionPay QR December offer |
| **31 Jan 2027** | UOB SPW109; Krungsri BXP / BXS round 1 (**register again for round 2, 1 Feb – 31 May**); ttb Shell GO+ ฿50; KTC `JLD` |
| **28 Feb 2027** | KTC PTT trio, KTC PT `PTG` + ฿49 coupon, KTC 9-point Hi Premium coupon; PaySave II (all copies); KBank BLUE ladder |
| **Later** | KTC Shell (31 May 2027), Krungsri Bangchak700 (31 May 2027), Lotus's Tap & Go (31 Dec 2027), BBL UnionPay 2% (30 Jun 2027) |

**Announced for January**: only the UnionPay QR January offer `260723112623` (listed, `show` 0) and the campaigns above that run through January. **No 2027 successor is published yet** for ttb BCG / CTG, KTC Bangchak / Caltex, KBank Bangchak, NW4, Krungsri's 2026 points programmes or BBL's fuel rebate. Re-check in late December.

## 6. Not found / couldn't read

- **Mastercard Priceless** (maintenance), **JCB specialoffers** (no connection), **KKP** (403): not read.
- **Lotus's `CGS12` SMS number**: the SMS banner URL returns HTML; 081-250-7777 is Lotus's number on its PaySave page (**R**). Lotus's **Tap & Go crediting timing** isn't printed; nor whether dealer-named slips (`PT.(82K)…`, `GENSTATION CO.,LTD`) are recognised; nor whether `CGS12` and Tap & Go stack.
- **UnionPay QR acceptance at PTT, Caltex and PT**, and **UnionPay card (BBL UnionPay) acceptance** at Shell, Bangchak, Caltex and PT terminals: no evidence.
- **KTC**: whether `PTT` 3% and `PTP` can both apply to one slip.
- **KBank Bangchak page body** (listing only, today); the BLUE ladder's "150 vs 160" (T&C 160 used).
- **Caltex's own bank-promotion list** on caltex.com still shows last year's "Year End Mega Sale" (Oct 2025 – Jan 2026), which named UOB, SCB, KTC, ttb and The 1 cashback; no December 2026 SCB/CardX Caltex cashback page exists on cardx.co.th.

## Lineage for campaigns.md

| Campaign | Issuer | Pays | Dec 2026 | Pages | Chain |
|---|---|---|---|---|---|
| Lotus's Bangchak 3% | Lotus's | 3% ≤ ฿700 a slip, 3 a cycle (฿63) | **ended 30 Nov** | D | → Tap & Go 3% |
| **Lotus's fuel Tap & Go 3%** | Lotus's | 3% (Rewards 2%) on contactless taps ≤ ฿700 a slip, 4 a cycle (฿84), Bangchak + PT + PTT | **new, 1 Dec 2026 – 31 Dec 2027** | D Q P | Bangchak 3% → this |
| Lotus's ดีต่อใจ fuel | Lotus's (invited) | ฿100 on one ≥ ฿500 slip, MCC 5541 | `CGS11` → **`CGS12`**, 1–31 Dec | F P D X Q | monthly |
| Lotus's coins at fuel | Lotus's | — | **none from 1 Dec** | F P D X Q | — |
| KTC × Shell `SH` + V-Power ฿45 e-coupon | KTC | points 15% / ฿45 coupon, both ≥ ฿1,200 | **new, 1 Dec – 31 May 2027** | F | 2025 `SHP`/`SHC` (Jul–Aug 2025) → none in 2026 → this |
| KTC × Caltex `CT` + ฿30 e-coupon | KTC | points 15% ≥ ฿900; ฿30 coupon (use ≥ ฿1,300) | `CT` to 31 Dec; coupon new 15 Nov – 31 Dec | X | — |
| KTC × PT `PTG` + ฿49 Max Card Plus coupon | KTC | points 15% ≥ ฿800 | continues to 28 Feb 2027 | Q | PT × JCB 3% e-coupon (Mar–Jun 2026) → this |
| KTC × PTT `PTT` 3% · JCB ฿45 · `PTP` 15% | KTC | ≥ ฿1,000 / ≥ ฿900 / ≥ ฿100 | continues to 28 Feb 2027 | P | — |
| KTC × Bangchak `BC` · JCB ฿45 · Hi Premium coupons | KTC | ≥ ฿900 / ≥ ฿900 / ≥ ฿1,200 | continue to 31 Dec (Nov JCB coupons ran out); 9-pt coupon to 28 Feb | D | — |
| Krungsri Bangchak700 + `BXP` / `BXS` | Krungsri Card | ฿7 + ฿17.50 per whole ฿700 | continues (round 1 to 31 Jan) | D | — |
| PaySave II (`SAVE`) | Krungsri Card · First Choice (→ 081-256-3333, missed in Nov) · Lotus's · Central The 1 | PTT 5% ≥ ฿1,000, ≤ ฿100 a month | continues to 28 Feb | P | PTT2 → PaySave II |
| Krungsri Caltex Kebdao ฿30 coupon | Krungsri Card | ฿30 on ≥ ฿1,300, 6 a person | to 31 Dec | X | — |
| Krungsri `gas-lover` · `pt-max-point` · `max-card-plus` · `bangchak-points` · PT26 | Krungsri Card | points burns / transfers | to 31 Dec | D Q P F X | 2026 programmes |
| UOB SPW109 `USC` / `SCP` | UOB | 1 / 2 / 3% per whole ฿800; 800 pts → ฿64 | continues to 31 Jan 2027 | F X | SPW371 → SPW109 |
| UOB CPW747 Caltex Friday Surprise | UOB | ≥ ฿1,000 + 1,000 pts → ฿500 Star CASH | round 3 on 25 Dec (4 Bangkok stations), ends | X | — |
| ttb `BCG` · `CTG` | ttb | 3% of ≥ ฿600, ≤ ฿18, 4 a month | **last month (31 Dec)**, no successor yet | D X | — |
| ttb Shell GO+ new member ฿50 | ttb | ฿50 on V-Power ≥ ฿1,200, ×2 | **new, 1 Dec – 31 Jan** | F | — |
| KBank BLUE PTT cashback ladder (`ACCS261168`) | KBank (BLUE only) | 1/1/1/2/3% (×2 with ฿4,000 other spend), ≤ ฿160 a month | **new, 1 Dec – 28 Feb** | P | — |
| KBank BLUE `BCC` 20% · KBank Bangchak points | KBank | K Point burns | to 31 Dec | P D | — |
| CardX `GAS` points 10% | CardX | POINTX = slip → 10%, every brand | to 31 Dec (missed in Nov: category renamed "รถยนต์/สถานีน้ำมัน") | F P D X Q | — |
| BBL Gas Cash Rebate (+ M Visa twin) | Bangkok Bank | 2 / 3 / 10% per whole ฿800, Bangchak + Caltex | **ended 30 Nov, no successor** | D X | — |
| BBL UnionPay 2% | Bangkok Bank | 2% of the month ≥ ฿2,000, fuel counts | continues to 30 Jun 2027 | F P D X Q | — |
| First Choice NW4 | First Choice | fuel ≤ ฿30,000 a month in the 2% ladder | last month (31 Dec), no NW5 yet | F P D X Q | NW3 → NW4 → ? |
| UnionPay QR 6% | UnionPay (KTC UnionPay) | ≤ ฿60 a slip, ฿300 a month | `…621` (gone 9 Nov) → **`…622`** (99.95% left 1 Dec) → `…623` Jan | F D (P X Q ?) | monthly |

## New site tricks for research-methods.md

- **KTC drops sub-pages into hubs**: the Bangchak and PTT single-offer URLs (`bangchak-cashback`, `ptt-cashback`, `ptt-point-cashback` …) now return the ≈103 KB "not found" page, while the hubs (`bangchak-x-jcb`, `ptt-station-cashback`) carry every offer's T&C. Start from the category page's slug list and treat a ≈103 KB response as gone. The hub's offer box carries "(สิทธิ์เดือน<month> เต็มจำนวนแล้ว)" when a monthly coupon quota ran out.
- **CardX's fuel category was renamed "รถยนต์/สถานีน้ำมัน"**. In headless Chrome, wait ≈ 6 s after load, then click the element whose text contains `สถานีน้ำมัน`; November's "empty category" reading was a missed click, not an empty list. Detail pages render after ≈ 18 s.
- **Lotus's corporate notices announce endings and successors** (`/announcement-corporate/corevalue-…`), images only; the sitemap lists them before any promotion page links to them. Grep the sitemap for `corevalue`, `deetorjai-joy-<mon><yy>`.
- **Lotus's ดีต่อใจ monthly code** (`CGS12`) is only on the category banner `…detailpro-4.webp`; the SMS banner URL with `(7)` in its name returns HTML (encoded or not).
- **KBank pages can render with an empty body** on the first navigation (only the meta description shows). Load the promotion index first in the same Chrome session, then the page with ≈ 30 s wait; the T&C come out of the saved `outerHTML`.
- **ttb's `auto` category** (`/th/promotion/credit-card/auto?page=N`, `__NEXT_DATA__` → `pageProps.contents.contents[]` with `slug`, `start_date`, `end_date`) lists every fuel page; page text is in `pageProps.content` `th` strings.
- **UnionPay `getCoupon` returns the offer's fields at the top level** (no `data` wrapper); `flushProcess` returns them under `data`. The merchant list now also carries a China-only 10% QR offer (`261120113179`): check `offerContent` before assuming an offer is Thai.
- **Bangkok Bank's allpromo JSON is `{"cards": [...]}`** (261 items today); search `id`/`detailDescription` for Thai brand names, and list items with `promotionStartDate` after today to see what's announced.
- **The fuel-stations researcher's Caltex dumps** (`caltex.com/th/motorists/rewards-and-offers/promotions/<slug>.html`) carry the banks' Caltex terms (KTC, ttb, UOB, BBL) — a quick cross-check, though some pages there are a year old.
