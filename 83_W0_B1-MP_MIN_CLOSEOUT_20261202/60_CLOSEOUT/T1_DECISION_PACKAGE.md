# SST_PLP_PH01_W0_B1-MP｜T1.2 集中決策包（Owner 待決）

> 2026-12-02｜本檔只列「已具權／待具權／不可由 Executor 解」三類，不代簽、不預鑄 Grant。
> 依據：`30_VERIFY/T1_LEDGER.json`、A6-B2DMP-R1-20261201-02、A6-B3DMP-R4-20261201-03、main `b4466c29`。

## 1｜已具權且已生效（不重請）

| 項 | 收據 | 範圍 | 限制 |
|---|---|---|---|
| B2 DMP_r1 | `A6-B2DMP-R1-…-02`（真視窗簽章） | `B2_REQUIREDNESS_AND_ROUTE_ONLY`，124 列 | 不含 B3、產品 A6、R16、F01/F03/F04 |
| B3 DMP_r4 | `A6-B3DMP-R4-…-03`（真視窗簽章） | `B3_IN_MEMORY_JOIN_CHILD_ROUTE`＋`B3_PRODUCT_CONSTRUCTION_READY_SUBSET`，90 ready／220 POINTER HOLD | 不含 COMMIT；COMMIT 需 §10 前五條件＋當次窗口 |
| main 記錄 | `b4466c29`（`82_W0_E5`） | 3061/1386、freeze `53be1324…` | `W0_PARTIAL`；E7 的 `HOLD_R12` 只在未併入的 `codex/w0-e7-verify` 分支 |

## 2｜待 Owner 決策（按解鎖順序）

### 2.1 五個產品 COMMIT 的 OutputRoot 與當次授權

五個唯一檔位（原 §10）目前**皆不存在**，且無 live 窗口。需要 Owner 指定：

| BID | 唯一檔 | Writer | 前置 |
|---|---|---|---|
| B3 | `SourceChildLedger.draft.md` | B3 Writer | 90 ready 真 JOIN/CHILD/ROUTE、220 POINTER 具名 HOLD |
| B4 | `BrownfieldFitGap.draft.md` | B4 Writer | B1 RepoReadSet＋B3 Ledger 真接收 |
| B5 | `WheelAdmissionPlan.draft.md` | B5 Writer | B2 ToolReadSet（D1 消費端）＋B3 |
| B6 | `FHSConsumerExitEdge.draft.md` | B6 Writer | B4/B5；當期 SQS_ONLY 窄驗證 |
| B7 | `W0Handoff-TT.draft.md` | B7 Writer | 四 Outcome＋獨立 Wheel |

待決：①五檔的 `OutputRoot`（精確絕對路徑、ACL、containment）；②是否逐檔 `LOCAL_DRAFT_WRITE`（`preimage=ABSENT`、exclusive create、寫後 readback／Consumer）；③`REPOSITORY_WRITE` 承載級別是否限制到單檔（原 §08.2 要求）。

> 現階段**不宜**開窗：候選檔尚未形成，盲簽 digest 違反「先真候選再具名授權」。候選一旦形成，集中在一次窗口簽發。

### 2.2 D1 的 B3/B5 消費端

- B3 端已在 A6-03 的 in-memory 範圍內。
- B5 端（`tool_key, source_row 或合法 source_locator, metadata, missing`）**無 A6**；需與 B3/B5 雙端同候選 A5/A6，或由 Owner 明示 B5 暫用原合同、非 Q 列留 HOLD。

### 2.3 D2／D3／D5 的實質採納（方案 P §06／§04–05／§07.5）

方案 P（`c190243d…`，253,578 B）提出三項「縮必要性」的實質變更；未經 A6 不生效：

| 差額 | 影響案數 | 需要 Owner 決定 |
|---|---:|---|
| D2 92 DOC 全卷遷移不作全域 HARD | 752（B3）＋220 POINTER | 是否採納「原身份全量 trace＋當期必要語義」取代全卷遷移 |
| D3 FDA 六槽後波效果、Profile、Kernel 最小替代 | 73 ABI＋57 ORACLE＋12 ORIGINAL_ARTEFACT | 是否以原生最薄能力替代，並把六槽實際效果交後波 |
| D5 16 AUDIT 歷史載體→成熟可反證驗收 | 16 R16_AUDIT＋16 BASELINE | 是否以真必要審計＋pytest/unittest 替代，未辨明者保 HOLD |

> 三者皆需同候選語義 A5（現有 `A5_SEMANTIC_r4` 只覆蓋 B3 DMP_r4），再由 Owner 簽 A6。Executor 不自評語義、不代簽。

### 2.4 R16 與 W1

- R16 需**真獨立具權 Reader**（非作者、非 A5、非 non-inflation）對同候選接受；目前未指定。
- W1：`NOT_ADMITTED`（repo 無 W1 執行包、無同候選 A5/A6、W0 七件未全成立）。

### 2.5 發布憑證

- 現地 Git **無 credential helper**（`git config --get credential.helper` 為空）。本輪**不推送**，不以 regex 讀 PAT 或自建 workaround。
- 需要 Owner 以既有安全機制接入（GCM／credential helper），或明示本輪維持 publish HOLD。

## 3｜不可由 Executor 解（真外部缺件）

| 缺件 | 影響 |
|---|---|
| F03 六槽原 artefact、`KG1_NAMESPACE_MODEL.json` | 12 案 ORIGINAL_ARTEFACT、FDA 正例 |
| F04 五 Kernel 十條作者細規可執行 Oracle | 57 案 ORACLE_UNBOUND |
| 220 B3 POINTER 的原值 | 不得以作者推測補 |
| B8 16 案 AUDIT 全文與 Reader principal | R16 無法成立 |
| BASE-017 逐 target 批准、F01 殘餘 target | 5 案 TARGET_UNRESOLVED＋2 案 CANDIDATE_NOT_RATIFIED |

## 4｜本次已完成的實質修補

| 修補 | 內容 | 證據 |
|---|---|---|
| B2 複合 qualifier 比較 | 68 列改為 full-composite；2 列（TECH-040 Q1、TECH-044 Q1）由同表 Q2 完整值還原，保留 `recovered_from`／prefix 檢查；E7 的 2 個假 `FAIL_QLF` 消解 | `T1_LEDGER.json` → `b2_recheck` |

> 未改 E5 凍結內任何檔（`b2_apply.py` 保持原樣）；修正版比較器在新波 `10_CODE/t1_reconcile.py`，供下一次 E5 revision 採納。
