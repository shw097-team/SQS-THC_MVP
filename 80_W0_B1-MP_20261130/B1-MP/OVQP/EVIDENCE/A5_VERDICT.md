# A5_VERDICT｜同候選文件核證判定

> 判定 ID：`A5-B1MP-R2-20261130-01`  
> 候選：`SST_PLP_PH01_W0_B1-MP`／`2026-11-30_r2_CODEX_FINAL`  
> 核心候選 digest：`d1a7c2d43e36e65bcb77b803a7c25536d4bd28f8457365355774c2d837fe948a`  
> 判定時間：`2026-11-30T21:31:15+08:00`  
> 判定者：獨立 deterministic oracle（`verify_b1mp.py`），不是作者自讀、不是產品 Checker、不是 R16。

## 1｜判定

| 項 | 值 |
|---|---|
| Verdict | `PASS` |
| Scope | `EXACT_SET_FIELD_LINKAGE_DELIVERY_CONTRACT`（文件 scope） |
| Checks | 81 |
| Failed | 0 |
| Blocking | 0 |
| Candidate core digest | `d1a7c2d43e36e65bcb77b803a7c25536d4bd28f8457365355774c2d837fe948a` |
| Evidence | `VERIFY_RESULTS.json`；`V-D_RESULTS.md`；`SOURCE_DICTIONARY.md`；`UNIT_CASE_MAP_*` |

**判定語句：** 在 `EXACT_SET_FIELD_LINKAGE_DELIVERY_CONTRACT` scope 內，本候選的 2,165 Unit／4,447 Case、B6 183＋126、B1 EDGE/SEC 9、32 Op 合同、15＋2、5 COMMIT、逐 Unit 欄位鏈、相對連結、交付完整性與治理／雙去耦合文件檢查均通過；未發現 blocking。

## 2｜獨立性

### 2.1 為什麼不是作者自讀

核驗器不讀本包的「PASS」自述，也不以本包 hash 作期望。它直接：

1. 從 S1–S8 原檔以 regex 抽 `<!-- UNIT_BEGIN Bx.Uxxxx -->` 與 JSON，重建 Unit 集合。
2. 從原 §06 表以 `<a id="case-...">` 抽 CaseID，重建 Case 集合。
3. 以原 Unit JSON 的 `key／op_id／kind／case_ids／direct_clause_sha／payload_sha` 作 Expected。
4. 以原檔行號核 `UNIT_BEGIN`／`UNIT_END` 與 Case 表列位置。
5. 再讀本包 `UNIT_CASE_MAP_*`，逐 Unit 比對；不由本包 map 反推原檔。
6. 以原 W4 §05.3 與 S1–S8 §04.OPS 核 32 Op／15＋2／5 COMMIT／B6 保護集合。
7. 以檔案系統核連結、secret-like pattern、self-hash。

### 2.2 不是什麼

| 不是 | 原因 |
|---|---|
| 產品 A5 | 沒有執行任何產品 callable／Case／Consumer |
| Human semantic A5 | 沒有逐案人類語義判斷；只做 deterministic 結構與欄位核證 |
| R16 | 沒有原 Reader 簽收 |
| A6 | A6 是外部採納收據，見 `../ADOPTION/A6_RECEIPT.md` |
| 世界效果 | `WORLD_EFFECT=NOT_EXECUTED` |

## 3｜檢查明細

### 3.1 Exact-set（節錄）

| 檢查 | Expected | Observed | 判定 |
|---|---:|---:|---|
| B1 Unit／Case | 30／60 | 30／60 | PASS |
| B2 Unit／Case | 1,465／2,930 | 1,465／2,930 | PASS |
| B3 Unit／Case | 365／752 | 365／752 | PASS |
| B4 Unit／Case | 59／136 | 59／136 | PASS |
| B5 Unit／Case | 85／176 | 85／176 | PASS |
| B6 Unit／Case | 119／309 | 119／309 | PASS |
| B7 Unit／Case | 21／42 | 21／42 | PASS |
| B8 Unit／Case | 21／42 | 21／42 | PASS |
| 合計 | 2,165／4,447 | 2,165／4,447 | PASS |

### 3.2 欄位鏈

| 檢查 | Observed | 判定 |
|---|---|---|
| Unit ID 唯一 | 2,165/2,165 | PASS |
| full key 唯一 | 2,165/2,165 | PASS |
| CaseID 唯一 | 4,447/4,447 | PASS |
| `case_ids` ↔ §06 表 | 0 symmetric diff | PASS |
| map 覆蓋全部 Unit | 2,165/2,165 | PASS |
| map 逐 Unit 欄位 | key／op／kind／case_ids／clause_sha／payload_sha 全等 | PASS |
| map 行定位 | `UNIT_BEGIN`／`UNIT_END`／Case 表行全中 | PASS |
| B6 PORT_FIELD | 63 Unit／189 Case／63 POS／126 NEG | PASS |
| B1 EDGE/SEC | 9 具名臂 | PASS |

### 3.3 合同與交付

| 檢查 | Observed | 判定 |
|---|---|---|
| 32 Op | 32/32 | PASS |
| 15 requires＋2 observes | 15＋2 | PASS |
| 5 COMMIT | 5/5 | PASS |
| B6 20 Edge | 20/20 | PASS |
| B6 8 Port／63 欄／6 COMPAT | 8／63／6 | PASS |
| 六核心 MD | 6/6 | PASS |
| 相對連結 | 0 broken | PASS |
| secret-like | 0 | PASS |
| self-hash | 0 | PASS |

## 4｜Open items（不阻文件 A5）

| 項 | 為何不阻文件 A5 | Owner |
|---|---|---|
| 產品 A5 semantic | 不在本 scope；產品需原分離 Checker | 原 A5 Owner |
| 產品 A6／R16 | 不在本 scope；需原具權 issuer／Reader | 原 issuer／R16 |
| B3 R-12 | 產品停工；文件合同完整 | 原 B3 Owner |
| B2 20 ROUTE | 產品語義衝突；文件已具名 | 原 Writer／R17 |
| B1 F01–F05 | 產品權利／Reader 缺；文件已具名 | 原 Source／FDA／Kernel |
| B0 source_manifest UNVERIFIED | 真相依未證；文件不冒 verified | 原 Source |
| B4／B5 kind 文字差額 | 文件已按原 JSON 修正；不改產品 | 原 B4／B5 Writer |

## 5｜判定邊界

1. 本判定只對 `d1a7c2d43e36e65bcb77b803a7c25536d4bd28f8457365355774c2d837fe948a` 這個核心候選有效。
2. 任何核心檔案變更（README／ORSP／RECP／OVQP／EVIDENCE_INDEX／START_PROMPT／maps／B6 NEG／SOURCE_DICTIONARY／GOVERNANCE_REVIEW／V-D_RESULTS／VERIFY_RESULTS）即需重新核證；A5／A6／REPO／MANIFEST 本身不在核心 digest 內。
3. 本判定不轉移任何產品 verdict、歷史 receipt、Reader 或 R16。
4. 本判定不證明產品可執行、產品已接受、W0 完成或世界效果。

## 6｜簽署

| 角色 | 記錄 |
|---|---|
| 判定工具 | `verify_b1mp.py`（獨立 deterministic oracle） |
| 工具輸出 | `VERIFY_RESULTS.json`（81 checks，0 failed） |
| 判定者簽章 | 無人類簽章；本檔是工具判定記錄，不是原 A5 human Checker 簽收 |
| 時間 | `2026-11-30T21:31:15+08:00` |

**結論：** 文件 A5 scope 內 `PASS`；產品 A5 仍 `NOT_EXECUTED`。兩者不得混用。
