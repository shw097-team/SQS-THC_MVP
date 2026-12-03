# SST_PLP_PH01_W0｜B1-MP r5 正式結案 CLOSEOUT（2026-12-03）

> 唯一現行 CLOSEOUT（前波 E5 版保留於 `…E5_MIN_CLOSEOUT_20261202/60_CLOSEOUT/CLOSEOUT.md`，只作歷史）
> 狀態：**`W0_PARTIAL`**｜W1：`NOT_ADMITTED`｜`FIN_ORDER=DENY`（全程有效）
> 產品：五份 draft 皆 `CURRENT`、各有 A6 收據、遠端可讀回｜**產品接受 0 件**（`A5_PRODUCT`／`A6_PRODUCT`／`R16` 全未執行）
> 文件主用：`SST_PLP_PH01_W0_B1-MP` `2026-12-03_r5_HERMES_FINAL`（`d95604c7…`），A6 `A6-B1MP-R5-20261203-02`

## 1｜W0 七件（如實）

| # | 件 | 狀態 |
|---:|---|---|
| 1 | B0–B8 當期必要原義務全部接受 | **未成立** |
| 2 | 四 Outcome 真原義、原 Writer、Consumer | 僅 draft，未接受 |
| 3 | 獨立 `WheelAdmissionPlan` | 僅 v6 draft |
| 4 | B7 `W0Handoff-TT` | 僅 v7 draft（hold_set 437/453 已 exact；382→331 已更正） |
| 5 | B8 `AuthorReadback`／`FindingSet` | 控制已判、審計 0/16 未執行 |
| 6 | 適用原 Reader／R16 | **未綁**（`H-R16`） |
| 7 | 同候選 raw／合法交付／W1 真讀回 | 交付已推；W1 讀回未成立 |

**七件 0/7。** 不以產品存在、COMMIT、exact-set 綠或本文件交付沖銷。

## 2｜現行產品（`products/` 恰五檔，一 BID 一版）

| BID | 檔案 | raw sha256 | A6 | 狀態 |
|---|---|---|---|---|
| B3 | `SourceChildLedger.draft.v2.md` | `b9400813…8d348c1` | `A6-B3COMMIT-V2`（前波） | 365 Unit；R-12 停工 |
| B4 | `BrownfieldFitGap.draft.v4.md` | `914d2941…3facd80` | `A6-B4COMMIT-V4`（前波） | 59 Unit；9 ADAPT／50 HOLD |
| B5 | `WheelAdmissionPlan.draft.v6.md` | `f52c7f9f…4e19e857` | `A6-B5COMMIT-V6-20261203-01` | 85 Unit；56 hold |
| B6 | `FHSConsumerExitEdge.draft.v3.md` | `c936e936…149fa7a5` | `A6-B6COMMIT-V3-20261203-01` | 119 Unit；51 hold |
| B7 | `W0Handoff-TT.draft.v7.md` | `03b530f4…4b9267e` | `A6-B7COMMIT-V7-20261203-01` | 21 Unit；453 records／437 keys |

索引：`60_CLOSEOUT/PRODUCTS.json`（current 5、last_good 15，逐筆 path＋sha 相符）；被取代版本在 `90_SUPERSEDED/products/`，不刪。

## 3｜本波三輪實際產出

### 3.1 交易安全與世代校正

| 項 | 實況 |
|---|---|
| `dmp_commit.py` 三缺陷 | ①scope 改精確成員 ②短寫迴圈＋`fsync` ③readback 不等即停且**不切 index**；index 原子落盤 |
| B7 檢查器 | `FILES` 改由 `PRODUCTS.json` 解析並帶 index pin；`index_pin_drift` 成判定項（原寫死 v2/v4，照舊指令會 `FileNotFoundError`） |
| 舊收據 | `B7_EXACT_SET_V3_POST.json` 綁 B6v2/B7v4 已確認為**上一代綠**，移入 `30_VERIFY/90_SUPERSEDED/` 並改名標明 |

### 3.2 B4 四證據（`func`／`phys`）

`30_VERIFY/B4_FUNC_PROBE.json`：7 個資產 `FUNC_POS_NEG_EXECUTED`（五 Kernel 各 4/4、`fda_router` 6/6 含窮舉性質「金融副作用永不落 CUA/UFO2」、`fda_lease` 7/7）；3 個資料載體 `NOT_A_CALLABLE`、1 個 `IMPORT_ONLY`。
觀察器：路徑寫 0／網路 0／子程序 0，**正控成立**；元控制注入洩漏 `route()` 被抓 16 筆。
**Ceiling**：`authority=NOT_BOUND`、`oracle=ORACLE_UNBOUND`、`decision=HOLD`——7 個資產不因此變 KEEP。

### 3.3 B8 五控制與 A01–A16

| 控制 | 結果 |
|---|---|
| `CTL-F01` | `CLOSED_IN_ACTIVE_SPEC` 24/24（三案且**三個 FirstFail 互異**） |
| `CTL-F02` | `CLOSED_IN_ACTIVE_SPEC` 63/63；`CTL-F02-DISPATCH`＝**63 delete＋63 wrong_type＝126** 具名 Case |
| `CTL-F03` | **`OPEN`**：B5 對 B6 §04.EX 無 `filename@sha` → 已備 `PD_PATCH_F03_PROPOSAL.md`（未採納） |
| `CTL-A01A16` | **`BOUND` 16/16**：控制包 `dfb004a2…` §09 十六列，逐 A 與 B8 的 POS/NEG 對上；**審計 0/16 未執行** |
| `CTL-C01`／`C02` | `DEFERRED`（缺歷史 replay corpus／原 `RequiredSetSpec`＋B0 Reader） |

## 4｜B7 v6→v7（本波產品變更）

**v6**：新增 `hold_reason_rule`——把「453 筆 hold 中大量文字與上游散文不同卻仍正確」寫成宣告式規則（identity 取所屬 unit 的 key；B3 `EXACT_NOT_READY::`／`POINTER_HOLD::`、B4 逐字、B5 `<disposition>`、B6 `<physical_status>`、B7 `<unit disposition>`；總體性 `observed − rule_vocabulary == []`；`DEFER_EWI` 類 plausible-but-wrong 必拒）。`hold_set`／`units`／`expected_set`／`input_refs` 逐項不動。

**v7（衛生輪發現並更正）**：v6 沿用的「382 筆文字差異」是**上一代產物集**的數字——以現行五份產品重算為 **331**，差額 51 正是 B6 的 hold 記錄數（原比較早於 B6 進入比較集）。這與「收據釘在已取代版本」是同一類缺陷：**依當次載入了哪些 producer 而變動的指標不是量測**。v7 寫明比較規則並改記 331，同時保留 `superseded_figure` 說明 382 為何不再沿用。

簽後驗證（v7）：exact-set `EXACT 437/453`、`hard_findings 0`；自測 **13/13**（收據已加 `fixture_pins`，與產物世代綁定）；`A5_STRUCT_B7_V7` **15/15**，含 331 的重算。`hold_set`／`units`／`expected_set`／`input_refs` 於 v6→v7 逐項相同（程式斷言）。

## 5｜具名未決（PARK，均非本波可自解）

| ID | 阻擋 | Owner | 最小 Resume |
|---|---|---|---|
| `H-R16` | 第 6 件、正式接受 | 原 Source／Reader／Policy 具名採納**非同一 Maker 權限** Checker | 同候選獨立 Expected＋四負控（Maker 改 Expected／改 verdict／Checker 改候選／越界讀寫） |
| `H-DOC14` | B5 兩 Slot 真 ABI、B6 63 欄真 typed ABI | 原 DOC14／Port 雙端 | 原件或雙端具權最薄等價（每欄 type/requiredness/方向＋delete/wrong-type 反例） |
| `H-AUDIT16` | 已收斂為「原文已綁、Reader 未綁」 | 原 AUDIT Reader | 逐 A 回原條文取 Expected；現況 16/16 可回開、0/16 執行 |
| `H-ORACLE` | T2 全面施工 | 原 Domain Owner | B3 11 Child 原值／B2 80 non-Q 父源 raw／F04 十細規 |
| `H-R12` | B3 產品效果 | 原 B3 Owner | 新 S3 同候選 A5/A6＋新 scope／Host／OutputRoot＋兩份 29,624 B 舊 draft reconcile |
| `F03` | B5 recipe 定位 | 原 B5 作者（PD_PATCH） | 採納 `PD_PATCH_F03_PROPOSAL.md`；採納後 `CTL-F03` 應轉 CLOSED |
| `H-W1` | W1 准入 | 原 W1 Writer／Reader | W1 入口包＋四 Ready＋原 Reader 真讀回 |

## 6｜claim ceiling

可主張：五產品 current 且遠端可讀回；B7 exact-set 437/453 與 13 臂自測在真 current 上成立；B4 七資產 func/phys 已實際執行且有正控／元控制；F01/F02 於活動規格封閉（含 126 具名 Case）；A01–A16 原文已依 sha 綁定。
不主張：任何產品 Case 執行或接受、任何 B4 資產 KEEP、任一 A-ID 審結、R16、W0 任一件成立、W1 准入、DOC14／Oracle 已具、`W0_COMPLETE`。
