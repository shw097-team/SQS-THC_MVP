# 工程衛生稽核 R12（2026-12-03）

> 範圍：本 SESSION 產生的全部檔案（W）。判準：每個 artefact 只能有一個活動世代；活動層不得放已被取代或僅為位元重複的收據；淘汰品不得刪除，只能移入 `90_SUPERSEDED`；真垃圾（`__pycache__`、位元重複檔）刪除並留紀錄。

## 1｜稽核發現與處置

| 類別 | 數量 | 處置 |
|---|---:|---|
| 已被取代但仍留在活動層的收據 | 19 | 移入 `30_VERIFY/90_SUPERSEDED/`（原名保留） |
| 位元完全相同的重複收據 | 2 | 刪除（`POST_PUBLISH_R8`＝`POST_V6`、`SELFTEST…POST_PUBLISH_R8`＝`SELFTEST…POST_V6`），留存者已移入舊層 |
| 真垃圾 | 1 | `10_CODE/__pycache__` 刪除；無 `.engineering.new` 殘留 |

**活動層現存收據（單一世代）**

- `A5_STRUCT_B6_V3.rev2.json`
- `A5_STRUCT_B7_V7.json`
- `B4_BASE_LOCATOR_V5.json`
- `B4_FUNC_PROBE.json`
- `B7_EXACT_SET_V3.POST_V7.json`
- `B7_V7_BUILD.json`
- `B8_AUDIT_MATRIX.json`
- `B8_CONTROL_CHECK.json`
- `HYGIENE_PASS_R12.json`
- `NATIVE_SIGN_SELFTEST.json`
- `PUBLISH_RECEIPT_r8.json`
- `SELFTEST_B7_V3.POST_V7.json`

舊層現存 19 件（含 R6 各輪、B4 locator v1–v4、v5/v6 世代收據、無 pin 的自測）。

## 2｜升格檢查（候選 → 主用）

| 項 | 是否已升格為主用 | 落點 |
|---|---|---|
| `SourceChildLedger.draft.v2.md` | 是 | `products/` ＋ `PRODUCTS.json` current ＋ REPO |
| `BrownfieldFitGap.draft.v4.md` | 是 | `products/` ＋ `PRODUCTS.json` current ＋ REPO |
| `WheelAdmissionPlan.draft.v6.md` | 是 | `products/` ＋ `PRODUCTS.json` current ＋ REPO |
| `FHSConsumerExitEdge.draft.v3.md` | 是 | `products/` ＋ `PRODUCTS.json` current ＋ REPO |
| `W0Handoff-TT.draft.v7.md` | 是 | `products/` ＋ `PRODUCTS.json` current ＋ REPO |
| B7 v7 候選 | 是（已 COMMIT 為 current） | `60_CLOSEOUT/candidates/W0Handoff-TT.draft.v7.md` 保留為 A6 preimage |
| B4 探針／B8 控制／B8 審計矩陣／A5_STRUCT_B7_V7／exact-set POST_V7／自測 POST_V7 | 是（工程證據，非產品） | `30_VERIFY/` 活動層 ＋ REPO |
| `PD_PATCH_F03_PROPOSAL.md` | **否，且不應升格**（規格層提案） | `60_CLOSEOUT/proposals/`，標 `PROPOSAL_NOT_ADOPTED` |
| B7 v6 及其收據 | 否（已被 v7 取代） | `90_SUPERSEDED/products/`、`90_SUPERSEDED/30_VERIFY/` |

**錯誤放置的檢查結果**：未發現「已過審但仍在候選層」的項目；亦未發現「候選被誤升為主用」——唯一升格的是 B7 v7，且其 preimage 與 A6 收據齊備。

## 3｜本輪額外更正（衛生發現，非整潔問題）

| 項 | 問題 | 更正 |
|---|---|---|
| B7 `hold_reason_rule.measured` | v6 沿用 382，實際重算 331（差額 51＝B6 記錄數，原比較早於 B6 進入比較集） | v7 改記 331 並寫明比較規則；`superseded_figure` 保留說明 |
| 自測收據 | 不含產物 pin，三份不同世代的收據位元相同（世代盲） | 自測結果加入 `fixture_pins`，並重跑 |
| 索引 a6 欄 | B3/B4 的 current 條目沒有 `a6` | 依既有簽章收據回填（id 原文保留，含其 `20260812` 日期缺陷，不代改） |

## 4｜一致性檢查（可重跑）

| 檢查 | 結果 |
|---|---|
| A6 收據 → 候選 preimage 存在且 sha 相符 | 5/5（B5 V6、B6 V3、B7 V4/V5/V6/V7） |
| `products/` 檔數 vs `current` vs 遠端 | 5／5／5，sha 逐一相符 |
| B7 exact-set（v7） | `EXACT 437/453`、`hard_findings 0` |
| B7 自測（v7） | 13/13 |
| B7 結構（v7） | 15/15 |
| 本地 `MANIFEST.sha256` | 已產生，可與遠端 `PUBLISH_MANIFEST.json` 對照 |

## 5｜claim ceiling

本稽核只證明「檔案層級」的世代與落點正確；不證明任何產品 Case 被執行或接受、不證明 R16、不證明 W0 任一件成立。
