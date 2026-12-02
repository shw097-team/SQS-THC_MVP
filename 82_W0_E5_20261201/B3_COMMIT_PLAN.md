# B3 產品 COMMIT 前置手冊（未執行）

> 授權：`A6-B3DMP-R4-20261201-03`（施工）；COMMIT 需另一次 `REPOSITORY_WRITE` op。
> 目標檔：`60_CLOSEOUT/SST_PLP_PH01_W0_B3_Ledger.md`（preimage 現況：ABSENT）

## 1｜五前置現況

| 前置 | 要求 | 現況 |
|---|---|---|
| 唯一 Writer | 本波 B3 只一個 writer | 本 session 單一 writer；子代理未寫 B3 |
| 當次具權 | 窗內 op、effect=REPOSITORY_WRITE | 前窗已關（ops 3/4）；需新窗 |
| OutputRoot／ACL 獨占建立 | 目標落 W 內、獨占 create | `60_CLOSEOUT/SST_PLP_PH01_W0_B3_Ledger.md` 目錄可寫，未建立 |
| 同 input digest | DMP_r4 `b57002cb81217e11…` | 切片 90 案皆綁此 digest |
| preimage=ABSENT | 不得覆寫既有檔 | ABSENT ✅ |

## 2｜寫入內容（只寫切片已證部分）

- 標頭：`claim_ceiling: IN_MEMORY_VERIFIED_ONLY`、`authorisation: A6-03`、`slice_digest`。
- 90 列：unit／kind／own_line／span sha／consumer／verdict，逐列附 slice 行的 sha。
- 未證項另節：220 POINTER（列 unit 與缺值）、12 E4 BASE NEG、F01/F03/F04/R16。
- 不寫任何「已接受」字樣；不接受、不 W1、不後波。

## 3｜寫後必做

1. `sha256` 目標檔、記 bytes。
2. 回讀：`head -1` 與最後一行、總行數。
3. 更新 `E5_DELTA.b3_commit = {path, sha256, bytes, writer, window, checked_at}`。
4. 重凍結，送分離核（只核 change cone：B3 一檔＋咦帳）。

## 4｜切片實數（本次）

| 類 | 案 | 判定 |
|---|---:|---|
| CHILD_ROUTE | 68 | PASS_IN_MEMORY_JOIN |
| CHILD | 11 | PASS_IN_MEMORY_JOIN |
| H1_ROUTE | 11 | PASS_IN_MEMORY_JOIN |
| 合計 | **90** | 全部 join 到原 span，無產品效果 |

POINTER 220、MISSING 0、join 對端 0/11（B2 無 id 級對應）。
