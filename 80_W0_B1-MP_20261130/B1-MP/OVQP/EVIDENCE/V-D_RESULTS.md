# V-D_RESULTS｜文件核證、受影修補與交付結果

> 版本：`2026-11-30_r2_CODEX_FINAL`；角色：本輪 V-D1–5 的實際方法、Expected／Observed、修補與結果。  
> 不是產品驗收、不是產品 A5 語義、不是產品 A6、不是 R16。  
> 最終文件狀態：`DOCUMENT_CANDIDATE_FROZEN`；`PRODUCT_ACTUAL=NOT_EXECUTED`；`FIN_ORDER=DENY`。

## 0｜核證範圍與方法

| 項 | 實際 |
|---|---|
| 範圍 | 本包六份核心 MD＋證據附件＋A6 receipt＋manifest／ZIP 讀回 |
| 來源 | K／H0／W72／W73 唯讀原件；GPT WORK r1 真成品；指定 Repo 去敏投影 |
| 方法 | UTF-8 解析、whole raw SHA-256、Unit JSON／Case 表雙向集合、逐 Unit 欄位比對、Markdown 相對連結解析、secret-like pattern 掃描、self-hash 檢查、ZIP 清單／內容比對 |
| 獨立性 | 核驗器不讀本包自述；直接從 S1–S8 原檔重導 Unit／key／case_ids／clause_sha／payload_sha／行定位，再與本包索引比對 |
| 限制 | 不做逐案 human semantic A5；不執行產品；不重跑 B0；不復工 B3；不改產品 active |
| 機器可讀結果 | 同目錄 `VERIFY_RESULTS.json`（`verify_b1mp.py` 輸出；manifest 另列） |

## 1｜V-D1 原件與完整性

**結果：PASS（文件／集合 scope）。**

| 檢查 | 實際觀測 | 判定 |
|---|---|---|
| S1–S3 exact-set | 1,860 Unit／3,742 Case；Unit ID／key／CaseID 唯一；`case_ids` ↔ §06 表雙向差 0／0 | PASS |
| S4–S8 exact-set | 305 Unit／705 Case；同上 | PASS |
| 合計 | 2,165 Unit／4,447 Case；duplicate 0；orphan 0 | PASS |
| 逐 Unit 欄位 | 2,165 列的 `full_key／op_id／kind／case_ids／direct_clause_sha／payload_sha` 與原 JSON 全等；`unit_json_lines` 對 `UNIT_BEGIN`／`UNIT_END`；`case_table_lines` 對 CaseID 行 | PASS |
| B1 EDGE/SEC | 9 具名臂，無 CaseID；不混入 60 | PASS |
| B6 183＋126 | 120 其他＋63 `PORT_FIELD` POS＋126 NEG＝309；183＋126＝309 | PASS |
| B2 Q | Q1 440／Q2 513／Q3 378／Q4 54＝1,385；80 non-Q | PASS |
| B3 kinds | 11／92／81／90／73／11／2／5＝365 | PASS |
| B4 kinds | 8 kind：9／18／5／7／6／2／5／7＝59 | PASS（W4「9 kind」文字差額已記） |
| B5 kinds | 5 kind：3／18／8／54／2＝85 | PASS（W4「6 kind」文字差額已記） |
| 來源 raw | G4／A4／W4／M0／BP／GC／S1–S8 重算一致 | PASS |
| M0 組件 | 5/5 組件存在且 hash 相符；不以合併 hash 冒組件 | PASS |
| Reader／Owner 導航 | 每 Unit 可由 map 回原 JSON／Case 表；Owner／Reader 在原欄位 | PASS |

**具名缺件：** 無「本輪無法回開」的原 Unit／Case；真產品權利／Reader 缺件見 §3、§7，不阻文件集合核證。

## 2｜V-D2 語義與主權

**結果：PASS（文件 scope）。**

| 檢查 | 實際觀測 | 判定 |
|---|---|---|
| 32 Op | 8 BID×4 Op 全在 ORSP §3；每 Op 11 欄合同 | PASS |
| 15 requires＋2 observes | ORSP §4 共 17 列；requires 15、observes 2 | PASS |
| 5 獨立 COMMIT | B3–B7 各一檔；檔名與原合同一致 | PASS |
| 原 Effect／Writer／Undo | ORSP §6 逐 BID；B1／B2／B8 `[]`；B3–B7 準備 `[]`、COMMIT 一檔 | PASS |
| B6 保護集合 | 20 Edge／8 Port／63 欄／6 COMPAT／2 Slot 全在 ORSP §8.4 | PASS |
| B1 EDGE/SEC 9 | ORSP §8.3 逐臂 | PASS |
| 原 enum | B4 `KEEP/ADAPT/DEFER/HOLD`；不注入 G4 REPLACE | PASS |
| 無第二 PD／Oracle | 文件只索引原 S1–S8；未重寫 payload／Oracle | PASS |
| 無硬門 | 未新增 B1→B2／B1→B3；B3 只 B0／B2 requires；B6 只 B4／B5 requires | PASS |
| 雙去耦合 | 32/32 Op 可在只讀 ORSP 下解析；0 個「必須先有 HERMES／Goal／queue／registry／Kanban」；0 個新增控制層 | PASS（文件／隔離） |

## 3｜V-D3 歷史與真權位

**結果：PASS（分帳）。**

| 檢查 | 實際觀測 | 判定 |
|---|---|---|
| B0 r34 | `B0_COMPLETE` 原 scope；Round10 ACCEPT；13 receiver／170 evidence／25 producer；137／100；6／6 | PASS（只承接） |
| B0 權利 | `WIN-056f06fe7b02` CLOSED；receipt 不重放；source_manifest UNVERIFIED | PASS（不冒 current） |
| R73 B1 | `B1_NOT_ACCEPTED_PARTIAL`；29/60 可取用、31 open；ReadyExecute NOT_READY | PASS（29 非 PASS） |
| R71 B2 | 2,766 PASS／164 HOLD／0 FAIL 歷史；非獨立接受 | PASS（不混當期） |
| R71 B3 | 688 SOURCE_BOUND／42 PASS／22 HOLD；44 NEG 42／2 | PASS（不代 752） |
| R71 B4 | 6 ACCEPT／29 REFUSE＝35 入站列 | PASS（不代 136） |
| R71 rev12 | 73 members 未獨立接受 | PASS（不轉 verdict） |
| A5 | B1–B3 機械 PASS／語義 NOT_RUN；B4–B8 round6 ACCEPT | PASS（分帳） |
| A6 | B1–B3／B4–B8 `ACTIVE_BOUNDED_SPEC`；產品 NOT_EXECUTED | PASS（不冒產品） |
| 公開 vs local | 不以 GitHub public projection 冒 local raw；不以檔案 hash 冒 candidate | PASS |
| 單一 OWNER | 未新增第二人類／Approval Board；R09／R13／R16／Reader 分離 | PASS（`GOVERNANCE_REVIEW.md`） |

## 4｜V-D4 可施工／可停止

**結果：PASS（文件演練；未呼叫產品）。**

| BID | 首個合法 slice | 真 mandatory／Writer／Reader | Stop／Resume |
|---|---|---|---|
| B1 | 一具身份 tracked BASE→B4 最小接收 | RepoReadSet 四欄；B1 Writer；B4 Reader | F01–F05 具名；缺權只停受影 |
| B2 | 一 Q＋一 HARD→B3／B5 各自 receiver | ToolReadSet 三欄／metadata；B2 Writer | 80 non-Q／20 ROUTE／40 限定詞具名 |
| B3 | 一原 key in-memory JOIN→CHILD→ROUTE | SourceChildLedger；B3 Writer | R-12 三前置；未成立只 DEV |
| B4 | 一 tracked BASE＋Child＋authority seam | BrownfieldFitGap；B4 Writer | U02／U03 具名 |
| B5 | 一 Need／ToolKey／Slot | WheelDecision；B5 Writer | U02／U04；selected≠installed |
| B6 | 一 Edge＋一 Port schema | FHSConsumerExitEdge；B6 Writer | U02／U03／U04；ABI_UNBOUND |
| B7 | 一同 tuple handoff readback | W0Handoff-TT；B7 Writer | U02／U03；後波另核 |
| B8 | 先 Expected 後 Read＋一 mutation | FindingSet 暫態；B8 Writer | U01／U02／U03；R16 未綁 |

**W0 七件：** 原 B0–B8 接受、四 Outcome、獨立 Wheel、B7、B8、原 Reader／R16、同候選 raw／合法交付／W1 readback；缺一 `W0_PARTIAL/HOLD`。  
**START_PROMPT：** 薄引用 README／ORSP／RECP／OVQP；不預填 W／credentials；B0 不重做；B3 依原復工；`FIN_ORDER=DENY`；UNKNOWN reconcile；2 次修補；必要才 DMP。

## 5｜V-D5 實際交付與安全

**結果：PASS（交付 scope）。**

| 檢查 | 實際觀測 | 判定 |
|---|---|---|
| 六份核心 MD | 全部存在、UTF-8 可讀 | PASS |
| 證據附件 | 5 份＋逐 Unit map；B6 126 另表 | PASS |
| 相對連結 | 全部解析至實際檔；無失效 | PASS |
| 正文／證據分離 | README／ORSP／RECP／OVQP／START 與 EVIDENCE 分開 | PASS |
| 無秘密／LOCAL_ONLY 原值 | secret-like pattern 掃描 0 命中 | PASS |
| 無 self-hash | 每檔不含自身 hash | PASS |
| 輸出根隔離 | 只用 W 與 workspace outputs；K 唯讀 | PASS |
| 候選 claim | `DOCUMENT_CANDIDATE_FROZEN`；產品 NOT_EXECUTED | PASS |
| ZIP | 保相對目錄；manifest 與檔案內容一致 | PASS |

## 6｜受影修補紀錄

| Finding | 根因 | 修補 | 重驗 |
|---|---|---|---|
| F-01 ORSP 32 Op 只有一行 | r1 以薄索引為目標 | r2 改為 32 個逐 Op 合同塊（11 欄） | 32/32 塊、11/11 欄通過 |
| F-02 RECP 無逐 Op 卡 | 同上 | r2 增逐 Op 施工卡 | 32/32 卡通過 |
| F-03 OVQP 無逐 BID 矩陣 | 只有原則 | r2 增 8 BID 矩陣 | 8/8 列通過 |
| F-04 治理散落 | 未做治理掃描 | r2 增 `GOVERNANCE_REVIEW.md` | 單一 OWNER／角色分離／過重掃描通過 |
| F-05 雙去耦合只有宣稱 | 未做隔離演練 | r2 做 D1–D5 | 32/32、0 hard coupling、0 新控制層 |
| F-06 Repo 未 fetch | r1 本機 clone 權限拒絕 | r2 指定認證通道 clone／push／readback | 見 `REPO_READBACK.md` |
| F-07 無 A5／A6 | r1 E3 邊界 | r2 文件 A5／A6 | 見 `A5_VERDICT.md`、`../ADOPTION/A6_RECEIPT.md` |
| F-08 B4 9 vs 8 kind | 文字與 JSON 差額 | 保留 JSON 8；明記 | 不阻文件 |
| F-09 B5 6 vs 5 kind | 同上 | 保留 JSON 5；明記 | 不阻文件 |
| F-10 B2 ROUTE drift | 原 vs observed 衝突 | 交 R17；不自行裁決 | HOLD |
| F-11 B3 R-12 | 產品停工 | 只 DEV／receiver | HOLD |
| F-12 B1 F03 常數案 | 需真 code／receipt | 交 FDA-XQ-R13 | HOLD |
| F-13 B0 source_manifest | 真相依未證 | 只阻真相依 | HOLD |
| F-14 產品 A5 semantic | 無分離 Checker | 明列 NOT_EXECUTED | HOLD |

## 7｜最終判定

| 項 | 值 |
|---|---|
| V-D1 | PASS（文件／集合） |
| V-D2 | PASS（文件 scope） |
| V-D3 | PASS（分帳） |
| V-D4 | PASS（文件演練） |
| V-D5 | PASS（交付／安全） |
| 文件狀態 | `DOCUMENT_CANDIDATE_FROZEN` |
| 文件 A5 | 見 `A5_VERDICT.md` |
| 文件 A6 | 見 `../ADOPTION/A6_RECEIPT.md` |
| 產品狀態 | `PRODUCT_ACTUAL=NOT_EXECUTED` |
| 產品 A5 | `NOT_EXECUTED` |
| 產品 A6 | `NOT_EXECUTED` |
| R16 | 未綁 |
| W0 | `W0_PARTIAL/HOLD`（未完成） |

**不是 PASS 的項目：** B1_ACCEPTED、B2_ACCEPTED、B3_ACCEPTED、B4–B8 產品接受、W0_COMPLETE、PH01 MVP、產品 A5、產品 A6、R16、世界效果。以上均未成立。

## 8｜真未決與下一手

具名未決見 [`../EVIDENCE_INDEX.md`](../EVIDENCE_INDEX.md) §7。下一手只由 [`../../START_PROMPT.md`](../../START_PROMPT.md) 啟動 E4；本輪不執行。

**停止點：** 文件交付與受界採納完成即停。不啟動 E4、不重跑 B0、不復工 B3、不改產品 active。
