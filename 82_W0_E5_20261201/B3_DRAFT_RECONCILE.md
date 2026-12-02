# B3 歷史 draft reconcile（R-12 解除前置）

> 只核對帳，不產生產品效果。母體：《SST_PLP_PH01_W0_B1-MP》365 Unit／752 Case 不變。

## 1｜兩份歷史 draft

| 檔 | sha256 | bytes | 差異 |
|---|---|---:|---|
| `SourceChildLedger.draft.md` | `4732841099875e32032454582bce7811624e2cb8a04d4f1035c23073bebc1b87` | 29624 | 基準 |
| `SourceChildLedger.draft.v2.md` | `cc1cb866f9650a97b601d679a3a3ae35861a2f5038368cdd19d369aa2e54a084` | 29624 | **僅 `generated_at` 一行**（generated_at → generated_at） |

結論：兩份 draft 內容同一，**不是兩份獨立成果**；先前把它們當兩個來源是誤讀。

## 2｜結構對帳（draft ↔ DMP_r4 `b57002cb81217e11…`）

| 項目 | draft.v2 表頭 | draft 內文實算 | DMP_r4 | 是否一致 |
|---|---:|---:|---:|---|
| units | 365 | 365 routes | 365 | ✅ |
| atoms | — | 114＝CHILD 11＋DOC_BRIDGE 92＋PROTECTED 11 | 11／92／11 | ✅ |
| child_ready | 22 | CHILD 11＋PROTECTED 11＝22 | 11 CHILD＋11 PROTECTED | ✅（22＝兩類合計） |
| join_ready／held | 273／92 | routes 273＋holds 92 | HOLD／POINTER 220 | 定義不同，見 §3 |
| holds 類別 | — | `source_verified:UNVERIFIED` ×92 | `BY_ORIGINAL_CLAUSE` POINTER ×92（DOC_BRIDGE） | ✅ 同一批 |

## 3｜語義差額（draft → DMP_r4）

| 欄 | draft 的寫法 | DMP_r4 的寫法 | 差異性質 |
|---|---|---|---|
| Requiredness | 單一 `READY_ATOM`／`SOURCE_BOUND_VERIFIED` | `EXACT_TOKEN` 145／`POINTER` 220／`MISSING` 0 | draft 把「已綁來源」當成 requiredness；r4 只認來源明寫的 token |
| Owner | 無獨立欄 | 52 案缺 owner（原文即無） | draft 未區分 owner 與 reader |
| Route／Applicability／Admission | 混在同一 `routes` 行的 `PH01/E00/B5` 字串 | 三欄分開（`applicability`／`admission`／`route`） | draft 的 `PH01/E00/B5` 不是 admission |
| Predicate | 無 | 11 CHILD 各有 predicate（取自 W0M span） | draft 無可執行 predicate |

## 4｜R-12 解除的判定

| 條件 | 狀態 |
|---|---|
| 兩份 draft 逐欄 reconcile | ✅ 本件 §1–3 |
| 同候選新 SPEC | ✅ DMP_r4 `b57002cb81217e11…`（未採納） |
| 同候選 A5 | PASS_SEMANTIC（EXACT 145／Ready 90） |
| 明確新施工授權（A6＋R-12 release） | ❌ **未具**——需 Owner 簽章 |
| 真 in-memory JOIN／CHILD／ROUTE | 未執行（前置未齊） |

**結論：reconcile 完成；R-12 仍未解除，原因只剩「未簽的 A6」。**
