# A5_VERDICT｜SST_PLP_PH01_W0_B1-MP r4 文件核證

> 判定 ID：`A5-B1MP-R4-20261203-01`  
> 候選：`SST_PLP_PH01_W0_B1-MP`／`2026-12-03_r4_CODEX_FINAL`  
> 候選 SHA-256：`d888691a391685289a773c9dee817e09ee65a131f7655ab4c977c975cc5ce7cc`  
> 判定時間：`2026-12-03T11:08:32+08:00`  
> 判定者：獨立 deterministic file oracle（`a5_file_oracle.py`），非作者自讀、非產品 Checker、非 R16。

## 1｜判定

| 項 | 值 |
|---|---|
| Verdict | `PASS` |
| Scope | `EXACT_SET_FIELD_LINKAGE_A5A6_DELIVERY`（文件 scope） |
| Checks | 100 |
| Failed | 0 |
| Blocking | 0 |
| Negative controls | 8／8 被拒（見 `A5_NEGATIVE_CONTROLS.json`） |
| Evidence | `A5_RESULTS.json`、`A5_NEGATIVE_CONTROLS.json`、`a5_file_oracle.py`、`a5_negative_controls.py` |

**判定語句：** 在文件 scope 內，r4 的 2,165 Unit／4,447 Case、B6 183＋126、B1 EDGE/SEC 9、32 Op 合同、17 邊（15 requires＋2 observes）、5 個單檔 COMMIT、12 責任域、4 Ready、18 類 1,388 HOLD、來源 pins、產品 pins、A5／A6 身份、交付與狀態限制均通過；未發現 blocking。

## 2｜獨立性

1. Oracle 不讀候選的「PASS」自述作 Expected；Expected 由原 S1–S8、r2、W0M 與原固定 pins 導出。
2. 以原檔 `<!-- UNIT_BEGIN -->` 重建 2,165 Unit；以 `case_ids` 重建 B1–B5/B7/B8 的 Case，B6 以 183 表列＋126 欄級 NEG 重建 309。
3. 對 32 卡逐卡檢查 11 欄與受影合同；對 17 邊逐列檢查 producer／consumer／type／InputRef／mandatory。
4. 對 B3 保護計數、B7 FUO exact key、`W0_PARTIAL`／`W0_COMPLETE`、`FIN_ORDER`、2,165／4,447、8 產品 pins 做反證。
5. 8 個變異副本全部被拒；原候選 100/100。

## 3｜不是什麼

| 不是 | 原因 |
|---|---|
| 產品 A5 | 未執行任何產品 callable／Case／Consumer |
| Human semantic A5 | 只做 deterministic 結構與欄位核證；未逐案人類語義判斷 |
| R16 | 未取得原 Reader 簽收 |
| A6 | A6 是外部文件採納收據，見 `A6_RECEIPT.md` |
| 世界效果 | `WORLD_EFFECT=NOT_EXECUTED`；`FIN_ORDER=DENY` |

## 4｜邊界

本判定只對 `d888691a391685289a773c9dee817e09ee65a131f7655ab4c977c975cc5ce7cc` 有效。任何正文語義改動須重跑 oracle 及更新 A5／A6；附件 A／B 變動不改變正文 candidate hash，但須更新交付指紋。

**結論：** 文件 A5 scope 內 `PASS`；產品 A5 仍 `NOT_EXECUTED`。
