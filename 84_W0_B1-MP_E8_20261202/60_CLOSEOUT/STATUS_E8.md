# SST_PLP_PH01_W0_B1-MP｜E8 受影施工狀態與具名 HOLD

> 2026-12-02｜E8 波（承接 B0 r34／B1-MP r2／R83／P r3／DMP r5）｜施工者：本輪代理（Maker）
> 本檔只陳述本輪**實跑過的**結果與**未成立的**事項。無 A5 文件採納、無 R16 獨立接受、無 W0 COMPLETE。
> `FIN_ORDER=DENY`；產品 WriteSet 只含三件受影新版本（各有同候選 A6）；其餘仍為 R83 狀態。

## 0｜本輪結論一句話

R83 的四項具名缺陷已由**獨立重現**證實（非作者自驗），並以最小修補消除；B5／B6／B7 三件產品改以**完整機器載荷**重新 COMMIT（A6 已簽、離線驗章 PASS、讀回位元相同）；B8 讀回器改為**讀實際已持久化 body** 並以原 SPEC 單元產生 Expected，對受保護欄變異有判別力。B3 判準強化後，A6-B3 的 202 案由「202 PASS」誠實降為 **191 PASS／11 HOLD_ORACLE_UNBOUND／0 FAIL**。R16、W0 七件、W1 准入、B3 產品 v2 仍未成立，具名 HOLD。

## 1｜獨立重現（`30_VERIFY/REPRO_DEFECTS.json`）

方法：對**已出貨的 R83 程式與產物**實跑，不引用任何作者報告。

| 缺陷 | 實測 | 判讀 |
|---|---|---|
| B2 身份 | 1,465 筆 entry，僅 1,447 個相異 `tool_key`；18 組同名 | 以 `tool_key` 單鍵 join 會靜默丟 18 列 |
| B2 requiredness | 54 筆 `requiredness` 為空，`missing` 內保留 0 筆（`counts` 區塊卻宣稱 54） | 產物與自身計數互相矛盾＝缺因被剝除 |
| B2 metadata | 433 個 cell 長度恰為 120 | 靜態截斷（真值長度不會整齊落在上限） |
| B3 判準 | 6 個單變異（錯 SHA／`B3.FAKE` owner／`x` oracle／4 個無關 CaseID／任意 span／子字串命中）**全部未被攔下** | 判準非判別性 |
| B5 可消費 | 85 列 Detail，`json.loads` 成功 **0/85**；最長 140，5 列恰 140 | 機器載荷不可消費 |
| B8 判別力 | 把 B7 產品 7 列 disposition 改為 `HACKED_WRONG`／`DELETED`（digest 行不動），出貨 harness 仍回 `B8=PASS`、`B7_reads_B6=true`；同一份 Expected 的獨立 reader 判 7 處不符 | E2E 不讀 body，只自比重新生成的 rows |

## 2｜修補與實跑結果（`30_VERIFY/E8_PRODUCE.json`）

| 項 | 修正後實測 |
|---|---|
| B2 v2 | 1,465 筆、**1,465 個相異 entry_key**（複合鍵 `tool_key|kind|row/span|unit_id`）；54 筆 requiredness 以 typed missing 保留（reason 逐筆）；截斷 0；B3／B5 兩個真接收器各 **1,465/1,465 ACCEPT** |
| B3 判準 v2 | 判準改為：宣告來源的 **path＋SHA＋span 實核**（11 個 Child 的宣告路徑 `PHASE 00~04` 不存在，實檔在 `PHASE 01-04`，SHA 完全相同 → `PATH_REBOUND_BY_SHA`，非以格式正確的錯值放行）＋ exact owner/oracle/case set；重評 202 案＝**191 PASS／11 HOLD_ORACLE_UNBOUND／0 FAIL**；11 個 POS 的原 `original_oracle` 為 null，故只能 HOLD，不得冒 PASS |
| B5 v5 | 85 Unit；完整 JSON 載荷（`56` 筆逐 key hold）；disposition：26 JOIN_ACCEPTED／3 B3／8 E00／46 DEFER_EWI／2 WHEEL |
| B6 v2 | 119 Unit；完整載荷（不再 `[:160]`）；51 筆逐 key hold（63 個 PORT_FIELD 繼承母 Port 的 ABI hold，不重複計） |
| B7 v2 | 21 Unit；`hold_set` **385 筆逐 key**（B3 275／B5 54／B6 51／B7 5），取代 R83 的 5 行彙總字串 |
| B8 v2 | 讀已持久化 body；clean＝PASS（21/21 disposition 相符）、單欄變異＝FAIL；對**已 COMMIT 的 v2 檔**同樣：clean PASS、變異 FAIL（`B8_READBACK_COMMITTED.json`） |

## 3｜已 COMMIT 的三件產品（同候選 A6、離線驗章、讀回）

| BID | 產品 | bytes | raw SHA-256 | A6 | 驗章 |
|---|---|---:|---|---|---|
| B5 | `WheelAdmissionPlan.draft.v5.md` | 88,864 | `9dedb1e2377b5b2e973126c77f8936cbcf8f9294a261e2110608970f7c18215a` | `A6-B5COMMIT-V5-20260812-01` | Ed25519 PASS（以 live window 公鑰） |
| B6 | `FHSConsumerExitEdge.draft.v2.md` | 116,222 | `e58f8eec10257a07b09ffaf4c8b109ab0d9b6f577e1e69698434cd8553abd4e6` | `A6-B6COMMIT-V2-20260812-01` | PASS |
| B7 | `W0Handoff-TT.draft.v2.md` | 117,227 | `9da1450780443d35b095845a519fe22a17a3ddff637b436acf99ac6b70f6b008` | `A6-B7COMMIT-V2-20260812-01` | PASS |

條件均已具備並記錄：preimage ABSENT、`O_EXCL` 單次建立、postimage／raw SHA 讀回相同、`PRODUCTS.json.current` 指標另帳更新（工程索引效果，非產品 WriteSet）、前版 `v4`／`v1` 原位保留為 LastGood。
窗口 `WIN-9f602c891b23`（scope `b5/b6/b7_commit,publish`、ceiling `HOST_OPERATIONS`、ops 3/4）。**口令由 OWNER 於本機 tkinter 視窗自行輸入，代理未接觸任何秘密。**

## 4｜未成立（具名 HOLD 與最小 Resume）

| ID | 未成立 | 受影 | Owner／最小 Resume |
|---|---|---|---|
| E8-H1 | 文件 A5（P r3 與本波） | P r3 尚未成 active 導航 | 原獨立 Checker 對同候選出 verdict；本檔不作替代 |
| E8-H2 | 文件 A6（P r3） | 同上 | OWNER 於 A5 成立後同候選簽 |
| E8-H3 | R16 獨立接受 | 產品正式接受、W0 COMPLETE | 本機**存在** `B1-CHECKER`／`B1-MAKER` 兩個相異 principal，但以 verifier 身分執行需其憑證；代理不得持有或猜測。Resume＝OWNER 以 `B1-CHECKER` 執行 `verifier` 腳本（或授權排程），並先完成 §08.3 的四項負控 |
| E8-H4 | B3 產品 v2 | `missing` 欄仍只有 7 種泛用 token（非逐 key provenance） | 原 Source/PH00 Reader；依 P §06.4 `MISSING_REASON_GENERIC` 逐 key 重寫後新交易 |
| E8-H5 | B1／B4 本輪未動 | B1 F01–F05、B4 FIT 仍 R83 狀態 | 依 P §04／§07.1；F01 exact locator 需原 Repo/Source Owner 裁決 |
| E8-H6 | 全域帳未重算 | `CURRENT` 仍 3,059／1,388／0 | 只因本輪未對 4,447 案逐案重評；B3 202 案屬 slice（`counted_in_global=false`），其 11 案降 HOLD 不改變全域帳 |
| E8-H7 | W0 七件 | `NOT_ALL_MET` | 原七件逐項真收據；不得以本波 3 件 COMMIT 代替 |
| E8-H8 | W1 准入 | `NOT_ADMITTED` | 原 Program/PH 的 W1 OriginalWave/EWI/HardPred/Host/rights/ABI/Reader |

## 5｜Claim ceiling

本波可宣：四項缺陷已獨立重現並定向修補；B5 v5／B6 v2／B7 v2 為同候選 A6 之產品 COMMIT；B8 讀回器對受保護欄變異具判別力；B3 slice 誠實降級 11 案。
本波**不可**宣：A5／A6 文件採納、R16、產品整體接受、W0 COMPLETE、W1 ADMITTED、PH01 MVP、4,447 案已全量處分、B3 752 案已解 HOLD。
