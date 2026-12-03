# SESSION HANDOVER｜SST PH01 W0 B1-MP（2026-12-03 收束）

> 這是**新 session 的第一份要讀的檔**。讀完本檔即可接手；細節再回 `HANDOFF.md`（正式移交）與 `HANDOFF_DMP_r6.md`（明細）。
> `W0_PARTIAL`｜`W1_NOT_ADMITTED`｜`FIN_ORDER=DENY`｜產品接受 0 件｜W0 七件 **0/7**

## 1｜這一個 session 到底做了什麼

| 輪 | 內容 | 結果 |
|---|---|---|
| R6/R7 | 修 `dmp_commit.py` 三缺陷（scope substring／短寫／readback 先切 index）；B7 檢查器改由 `PRODUCTS.json` 解析檔名並帶 pin；重生成被錯綁的 exact-set 收據 | 交易合約可執行，舊綠證實為上一代 |
| R7 | B4 四證據：11 個資產探針（7 個 `FUNC_POS_NEG_EXECUTED`、3 資料載體、1 import-only），零副作用含正控＋元控制 | `B4_FUNC_PROBE.json` |
| R7 | B8 五控制：F01 24/24、F02 63/63（活動規格已閉）、F03 OPEN、A01–A16 原文依 sha 綁定 | `B8_CONTROL_CHECK.json`、`B8_AUDIT_MATRIX.json` |
| R8 | B7 v6（`hold_reason_rule`，A6-B7COMMIT-V6）＋發布 | 已 COMMIT、已推 |
| R9 | T1 世代落差歸零：10_CODE 25/25 遠端 byte-equal、CLOSEOUT/HANDOFF 重寫 | 已推（b5b8db8e、d0edb82） |
| R12 | 衛生：19 件舊收據移舊層、2 件位元重複刪除、`__pycache__` 清除、索引 a6 回填；並發現 v6 的 382 不重現 → **B7 v7 改記 331**（A6-B7COMMIT-V7） | 已 COMMIT、已推 `001db6f1` |

## 2｜現行活動層（只認這一份）

**產品（`…E5_MIN_CLOSEOUT_20261202/products/`，恰五檔）**

| BID | 檔案 | sha256 前 10 | A6 |
|---|---|---|---|
| B3 | `SourceChildLedger.draft.v2.md` | `b9400813df` | `A6-B3COMMIT-V2-20260812-01` |
| B4 | `BrownfieldFitGap.draft.v4.md` | `914d29415e` | `A6-B4COMMIT-V4-20260812-01` |
| B5 | `WheelAdmissionPlan.draft.v6.md` | `f52c7f9f4d` | `A6-B5COMMIT-V6-20261203-01` |
| B6 | `FHSConsumerExitEdge.draft.v3.md` | `c936e936a0` | `A6-B6COMMIT-V3-20261203-01` |
| B7 | `W0Handoff-TT.draft.v7.md` | `03b530f442` | `A6-B7COMMIT-V7-20261203-01` |

**證據（`…DMP_r6/30_VERIFY/`，11 件，單一世代）**：`B7_EXACT_SET_V3.POST_V7`、`SELFTEST_B7_V3.POST_V7`（含 `fixture_pins`）、`A5_STRUCT_B7_V7`、`B7_V7_BUILD`、`B4_FUNC_PROBE`、`B8_CONTROL_CHECK`、`B8_AUDIT_MATRIX`、`B4_BASE_LOCATOR_V5`、`A5_STRUCT_B6_V3.rev2`、`NATIVE_SIGN_SELFTEST`、`PUBLISH_RECEIPT_r8`。

**文件**：`60_CLOSEOUT/CLOSEOUT.md`（正式結案）、`HANDOFF.md`（正式移交）、`HYGIENE_AUDIT_R12.md`、`STATUS_R7_FUNC_B8_CONTROLS.md`、`proposals/PD_PATCH_F03_PROPOSAL.md`。

## 3｜新 session 開工步驟（照做即可）

1. `skill_view('sst-w0-batch-execution')`；另讀 `references/hold-set-join.md`、`references/controls-and-drift.md`。
2. 讀本檔 → `HANDOFF.md` → 需要細節再 `HANDOFF_DMP_r6.md`。
3. 核現地（三條指令即可）：
   - `python 10_CODE/b7_exact_set_v3.py --out <新名>` → 應 `EXACT 437/453`
   - `python 10_CODE/selftest_b7_v3.py --out <新名>` → 13/13
   - `python 10_CODE/a5_struct_b7_v7.py --out <新名>` → 15/15（331 會重現）
4. `python <owner_envelope>/owner_window.py status`；`usable=false` 才請 OWNER 開窗，且**一次把整輪需要簽的效果放進同一窗**（重開會重寫 rights receipt，使已簽版本的 pin 失效）。
5. 只動 §4 的 PARK 項；其餘合法 READ／DEV 可並行。

## 4｜PARK（都需要人，不是程式）

| ID | 缺什麼 | 誰給 |
|---|---|---|
| `H-R16` | 非同一 Maker 權限的 Checker＋四負控 | 原 Source／Reader／Policy |
| `H-DOC14` | DOC14 原件或 Port 雙端等價 ABI | 原 Port 雙端 |
| `H-AUDIT16` | 原文已綁 16/16，缺 Reader 逐 A 判 | 原 AUDIT Reader |
| `H-ORACLE` | B3 11 Child 原值／B2 80 non-Q 父源 raw／F04 十細規 | 原 Domain Owner |
| `H-R12` | 新 S3 同候選 A5/A6＋新 scope＋舊 draft reconcile | 原 B3 Owner |
| `F03` | 採納 `proposals/PD_PATCH_F03_PROPOSAL.md` | 原 B5 作者 |
| `H-W1` | W1 入口包＋四 Ready＋原 Reader 讀回 | 原 W1 Writer／Reader |

## 5｜不要重做（已耗成本且已閉合）

- B0 137／100、B7 exact-set 的 437/453 對帳、F01／F02 的規格判定、B4 locator 18/18、10_CODE 世代同步。
- 不要為「更新日期」重簽、不要重跑未受影產品、不要把 `90_SUPERSEDED` 的東西搬回活動層。

## 5.1｜發布錨

| 輪 | commit |
|---|---|
| R9 世代同步 | `b5b8db8e` → `d0edb82` |
| R12 衛生＋B7 v7 | `001db6f1` |
| 收據 | `30_VERIFY/PUBLISH_RECEIPT_r8.json`（R9）、`_r9.json`（R12） |

## 6｜claim ceiling

可主張：五產品 current 且遠端可讀回；B7 v7 exact-set 437/453、自測 13/13、結構 15/15；B4 七資產 func/phys 實跑；F01/F02 規格閉合含 126 具名 Case；A01–A16 原文綁定 16/16。
不主張：任何產品 Case 執行或接受、任一 A-ID 審結、R16、W0 任一件成立、W1 准入、DOC14／Oracle 已具。
