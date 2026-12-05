---
tags: [database, nuta, cards]
owner: nuta
role: cards
---

# Nuta — Cards (`สรุปบัตรและสินเชื่อที่นุตาถือ`)

The catalogue of supplement cards held by [[../people/nuta|Nuta]] on [[../people/takumi|Takumi]]'s accounts.

- **Notion URL**: https://www.notion.so/dward2nd/2a1cb755f0f18112a5a8d1c482c68f67
- **Collection ID**: `2a1cb755-f0f1-8188-9b00-000b5fa448b8`
- **Parent page**: `💳 รายการใช้จ่ายผ่านบัตรของนุตา` → `Personal Monetary Policy`
- **Last schema-verified**: 2026-05-19

## Properties

Schema is identical to [[baiboon-cards]] (modulo the relation target pointing at [[nuta-transactions]] instead).

| Name (Notion)             | Type     | Notes |
|---------------------------|----------|-------|
| `Name`                    | title    |  |
| `Card Network`            | select   | `JCB` / `Mastercard` / `VISA` / `UnionPay` / `Unspecified` |
| `ความพรีเมียม`              | select   | `สูง (Signature)` / `ธรรมดา (Platinum)` / `ไม่มี` |
| `ธนาคาร/บริษัท`             | select   | `UOB` / `Shopee` / `บัตรกรุงศรี` / `KTC` |
| `Date`                    | date     |  |
| `Note`                    | text     |  |
| `บาทต่อ 1 คะแนน`            | number (baht) |  |
| `คะแนนต่อ 1 หน่วย`          | number | Points per `บาทต่อ 1 คะแนน` block at ×1; empty = 1 (added 2026-10-05; unused on Nuta's cards) |
| `ให้คะแนนตามรอบบิล`         | checkbox |  |
| `วงเงินที่ได้`               | number (baht) |  |
| `รายการใช้จ่ายผ่านบัตรของใบบุญ` *(internal label, points at Nuta's transactions)* | relation → [[nuta-transactions]] | Note the property label still says "ใบบุญ" — likely a copy-paste artefact in Notion. |

### Rollups

Same shape as Baiboon's: `คะแนนสะสม` (sum of `คะแนนที่ได้จริง`), `ยอดค้างชำระ rollup` (sum of `ยอดชำระ`), `วันครบกำหนดชำระ` (latest `Due Date`), `วันตัดรอบบิล` (latest `Bill Cycle Date`).

### Formulas

- `ยอดค้างชำระ` — [[../formulas/outstanding-balance]]

## Card products observed (vs Baiboon)

Nuta-only: `AEON UnionPay`, `CardX JCB`. Baiboon-only: `Krungsri NOW`, `Lotus's Beyond`, `ttb so smart`. See [[../cards/_stubs]] for the full union.

`Central The 1` (named `Central The 1 Redz` until 2026-12-05) was added on 2026-11-29 (user-approved), when her `[บัตรหลัก] WWW.THAITICKETMAJOR.CO BANGKOK TH` ฿6,519 (26 Nov) moved over from Takumi's ledger. She holds no supplement on it: the row sits on Takumi's primary card …2611, like her AEON UnionPay rows. The page copies Baiboon's (Mastercard, `ธรรมดา (Platinum)`, `บาทต่อ 1 คะแนน` 25) and has no icon until the user sets the logo.

## Views

Same four as Baiboon: `ตาราง`, `บอร์ด` (by `ธนาคาร/บริษัท`), `การ์ต` (gallery), `ไทม์ไลน์วันตัดรอบบิลและวันครบกำหนดชำระ`.
