# A5_VERDICT｜SST_PLP_PH01_W0_B1-MP r5 文件核證

> 判定 ID：`A5-B1MP-R5-20261203-01`  
> 候選：`SST_PLP_PH01_W0_B1-MP`／`2026-12-03_r5_HERMES_FINAL`  
> 候選 SHA-256：`d95604c7ce07426cb14b95ed567b90574d7421011edabf8dcf62a117ef590bf3`／158,781 bytes  
> 前版：r4 `d888691a391685289a773c9dee817e09ee65a131f7655ab4c977c975cc5ce7cc`／156,991 bytes（已受界採納；r5 合同逐字相同，見 §3）  
> 判定時間：`2026-12-03T12:06:20+08:00`  
> 判定者：r4 遺留的 deterministic file oracle（判準未改）＋ HERMES 終審獨立檢查（`hermes_final_review.py`）；兩者皆非產品 Checker、非 R16。

## 1｜判定

| 項 | 值 |
|---|---|
| Verdict | `PASS` |
| Scope | `EXACT_SET_FIELD_LINKAGE_A5A6_DELIVERY`（文件 scope） |
| File oracle | 100／100，0 failed（`A5_RESULTS.json`） |
| HERMES 終審獨立檢查 | 63／63，0 failed（`HERMES_FINAL_REVIEW.json`） |
| Negative controls | 10／10 被拒（`A5_NEGATIVE_CONTROLS.json`） |
| Blocking | 0 |

**判定語句：** 在文件 scope 內，r5 的 2,165 Unit／4,447 Case、B6 183＋126、B1 EDGE/SEC 9、32 Op × 11 欄、17 邊（15 requires＋2 observes）、5 個單檔 COMMIT、12 責任域、4 Ready、18 類 1,388 HOLD、19 個來源 pin（以內容 hash 解析）、5 個產品 pin、A5／A6 身份與交付限制均通過；相對 r4 的修補為 15 個 hunk、27 行新增／24 行刪除，32 張 Op 卡與 §1.4／§2.9–2.12／§3.1／§3.7 逐字未動。

## 2｜兩個判定器的分工與限界（不誇大）

| 判定器 | 證什麼 | 不證什麼 |
|---|---|---|
| `a5_file_oracle.py`（r4 版，判準未改） | 由原 S1–S8 重算分母、32 Op 11 欄、17 邊、5 COMMIT、12 域、4 Ready、18 HOLD 合計、來源與產品 hash 出現 | 其 4 項「版本／收據常數」只做 presence 檢查（r5 內文仍需出現 r4 id 於前版語境），故不能單獨證 r5 身份 |
| `hermes_final_review.py`（r5 新增） | r5 身份（版本／A5／A6 id；r4 id 僅限歷史語境）、3 類修補確實落地、19 pin 以內容 hash 解析、Op 卡與關鍵章節逐字不變、hunk 上界 | 不是語義 A5：不逐案判讀 4,447 Case 的原義與 FirstFall |

**兩者的共同限界：** 皆為 deterministic 文件核證，不是 human semantic A5、不是產品 A5、不是 R16、不是 Grant、不是世界效果。

## 3｜最小修補證明（可機檢）

| 檢查 | 結果 |
|---|---|
| 32 張 Op 卡（含 `r3 受影合同` 欄）逐字比對 r4 | 32／32 byte-identical |
| §1.4／§2.9／§2.10／§2.11／§2.12／§3.1／§3.7 逐字比對 | 全部 identical |
| `unified diff` hunk 數 | 15（上界 15） |
| 新增／刪除行 | 27／24 |
| 變更性質 | 版本與收據 ID、前版鏈、C15 列、3 類導航修補、交付檔名／入口名 |

## 4｜獨立性與資料來源

1. Oracle 的 Expected 由原 S1–S8 與 r2／W0M／固定 REPO 導出，不讀候選自述；`EXPECT_*` 常數與原檔實算一致（r5 重跑時逐 bid 對原檔重算）。
2. r5 重跑時 K 的 `r2`／`D6`／`M0` 已被移入 `OLD/`，原 oracle 的固定路徑失效；本次以**只改 11 行來源路徑常數**的副本重跑（`a5_file_oracle_pathfix.py`，判準文字未改），並另以 `hermes_final_review.py` 用 **hash → 實物** 解析 19／19 命中，兩路互為交叉驗證。
3. 十個反證副本（刪 Op 卡、改 edge mandatory、復活 `REPO_HEAD` 假 HOLD、還原失效指針、`17 Protected`、`FIN_ORDER=ALLOW`、改 752、刪產品 hash、把 r4 收據當現行）**全部被拒**；其中 3 個只有 HERMES 終審抓到（oracle PASS），證明第二層不是裝飾。

## 5｜邊界

本判定只對 `d95604c7ce07426cb14b95ed567b90574d7421011edabf8dcf62a117ef590bf3` 有效。任何正文語義改動須重跑兩個判定器並更新 A5／A6；附件 A／B 或薄 PROMPT 變動不改正文 candidate hash，但須更新交付指紋與發布收據。

**結論：** 文件 A5 scope 內 `PASS`；產品 A5 仍 `NOT_EXECUTED`，R16 仍未綁。
