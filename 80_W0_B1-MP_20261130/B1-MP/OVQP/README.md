# OVQP｜SST_PLP_PH01_W0_B1-MP 唯一驗證與鑑定合同

> 版本：`2026-11-30_r2_CODEX_FINAL`；角色：原 AcceptanceBasis 的可施工驗收合同；不是結果報告、不是 A5 產品語義、不是 A6 產品採納、不是 R16。  
> 狀態：`PRODUCT_ACTUAL=NOT_EXECUTED`；所有新 Actual 欄為 `NOT_EXECUTED`；歷史值另標原 scope／candidate／time。  
> 入口：先讀 [`../README.md`](../README.md) 與 [`../ORSP_INDEX.md`](../ORSP_INDEX.md)。

## 0｜本檔的效力

本檔只固定「如何驗、用什麼 Expected、何時可送接受、何時必須 HOLD」。它不預填任何產品 PASS，也不把文件核證升為產品接受。

| 分帳 | 本檔可做 | 本檔不可做 |
|---|---|---|
| 文件 A5 | 同候選獨立 deterministic 核證（見 `EVIDENCE/A5_VERDICT.md`） | 產品逐案 human semantic A5 |
| 文件 A6 | 受界文件採納（見 `../ADOPTION/A6_RECEIPT.md`） | 產品 A6、Grant、世界效果 |
| 產品驗收 | 固定原 Case／Oracle／FirstFail／Reader／Consumer | 代替原 Reader／R16 簽收 |
| 歷史證據 | 引用原 scope／candidate／time 與上限 | 把歷史 PASS 當當期 Actual |

## 1｜唯一 AcceptanceBasis

唯一主權＝W4 §07＋原各 S1–S8 §06。任何本包文字、索引、摘要、hash、ZIP、公開投影，均不能替代原條文與原 Case。

| 原 Batch | Unit／Case | 額外分母 | 原 Acceptance 入口 |
|---|---:|---|---|
| B0 | 6／14＋8 補充／N01–09 | 13 receiver／170 evidence／25 producer；137／100；三端 6/6 | M0／R72 Round10；原 scope 只承接 |
| B1 | 30／60 | EDGE/SEC 9；F01–F06 | S1 §06；R73 狀態 |
| B2 | 1,465／2,930 | 80 non-Q；40 限定詞；20 ROUTE；6 E00 Oracle | S2 §06；R71 rev6 歷史 |
| B3 | 365／752 | 44 NEG（33 結構／11 內容）；R-12 | S3 §06；R71 rev6 歷史 |
| B4 | 59／136 | 9 CHILD／18 BASE／5 KERNEL／7 FDA／6 PROTECTED／2 RECOVERY／5 SEAM／7 AUTHORITY | S4 §06 |
| B5 | 85／176 | 3 CHILD／18 HARD／8 E00／54 ROUTE／2 SLOT | S5 §06 |
| B6 | 119／309 | 183 表列＋126 欄級 NEG；20 Edge／8 Port／63 欄／6 COMPAT／2 Slot | S6 §06 |
| B7 | 21／42 | 四 Outcome＋獨立 Wheel；6 REQ10；Q01–03；四 FUO／Overall | S7 §06 |
| B8 | 21／42 | C01／F01／F02／F03／C02／A01–16 | S8 §06 |
| **合計** | **2,165／4,447** | B1 EDGE/SEC 9 另計；B6 126 已含 309 | — |

**不可縮減：** 不以 29/60 冒 B1；不以 2,766/164 冒 B2 當期；不以 688/42/22 冒 B3 752；不以 6/29（35 入站列）冒 B4 136；不以 selected 冒 B5 installed；不以 W0 計畫冒 B6 切換；不以交接文字冒 B7 接收；不以作者自驗冒 B8 R16。

## 2｜雙來源 V&V

| 來源 | 導出方式 | 必要產物 | 不得替代 |
|---|---|---|---|
| 規格導出 | 從原 S1–S8 §05 Unit JSON、§06 Case 表、原 RequiredSetSpec／Oracle／FirstFail 獨立導出 exact keys、payload、Case、edges、HARD、requiredness | ExpectedSet＋來源 raw／span／digest；逐 Case Expected | 作者 projection、observed、歷史 PASS |
| 實作導出 | 從真 callable／CLI／ABI／真 Host 導出 robustness／safety／architecture 反例；必要 mutation 證明不是常數拒絕或早期共同拒絕 | 反例集＋FirstFail＋change cone | fixture 綠、coverage、exit 0、grep 空 |

**順序：** 先由規格導出 Expected，再讀候選／observed；不得從 observed 反推 Expected。兩來源各自成立；一方缺件只停受影，不用另一方補。

**獨立 Expected 的要求：**

1. 由父源原文／原列導出，不由 B1-MP 文件自比。
2. 固定 pin、subject、scope、claim、effect、sets／Case。
3. 10 Kernel 原義與全 donor 語義未綁時，Expected 只到可證層級，其餘 `HOLD`。
4. 同一 baseline 上的單一 mutation；NEG 不證 POS。
5. Checker 只讀同候選，不改 bytes；候選任何成員改變即新同候選判定。

## 3｜五維不互補

| 維度 | 必要檢測 | 可證 | 不可補 |
|---|---|---|---|
| Outcome & Value | 四 Outcome＋獨立 Wheel＋B7／B8、真受影 Consumer、原使命 | 產品對原 JTBD 的可觀測成果 | 文件數、exit 0、靜態分數 |
| Requirements Conformance | exact sets／三軸／原 mandatory／Reader／IO／Case／FirstFail／arms、合法 applicability | 原合同符合 | 未具權 N/A、少案、摘要 |
| Implementation & Architecture | 真 callable／Native-first／原安全 primitive／Writer／effect／undo／必要 parity 與受影 OFF | 實作與架構符合 | fixture、grep、CI 綠 |
| Governance & Authorization | 原 scope／role／Host／Repo／rights／epoch／R09／R13／R16／R18／SoD、真 enforcement | 權位與隔離成立 | 越權成功、文件宣稱 |
| Evidence Integrity／Freshness／Sufficiency | 同 candidate／subject／scope／Expected／Actual／Raw／時效／Consumer／原分離判定、freeze／LastGood | 證據可回開且新鮮 | 外部／stale／foreign／摘要／self-test |

**判定規則：** 任一 applicable mandatory 未證、拒絕、未知、STALE／FOREIGN、未執行 → 原適用 `HOLD`／`PARTIAL`／`FAIL`，不能平均分。N/A 必有原適用性與具權裁決且可逆。`SOURCE_BOUND`、`FIXTURE_ONLY`、`PASS_EVIDENCE`、`CONTRACT_COMPATIBLE`、原正確拒絕各有 ceiling，不升全部產品 PASS。

## 4｜逐 BID 驗收矩陣

> 下表是本輪文件層的「驗收合同」；`Observed` 全部 `NOT_EXECUTED`，不是產品結果。歷史值只作背景，不作當期 Actual。

| BID | Expected（原合同） | Observed（本輪） | FirstFail（原） | 原 Reader／Consumer | 文件層判定 | 產品層 |
|---|---|---|---|---|---|---|
| B1 | 30／60＋EDGE/SEC 9；18 BASE／5 Kernel／7 FDA／7 Root；F01–F05 | `NOT_EXECUTED`；R73 29/60 可取用、31 open | 原 S1 §06 逐 Case；`BASE_ROW_MISSING`、`KERNEL_FINANCE_ABI_DRIFT`、`PIT_LOOKAHEAD` 等 | Repo／FDA-XQ-R13／Kernel Reader → B4 | 合同可回開；`B1_NOT_ACCEPTED_PARTIAL` | 未接受；live submit DENY |
| B2 | 1,465／2,930；Q 1,385；80 non-Q；20 ROUTE；40 限定詞 | `NOT_EXECUTED`；R71 rev6 2,766／164 歷史 | 原 S2 §06；`TOOL_REQUIREDNESS_HOLD`／`ROUTE_REQUIREDNESS_DRIFT_DENY` | 原 Tool／R17 → B3／B5 | 合同可回開；歷史不升接受 | 未接受 |
| B3 | 365／752；44 NEG；11 Child／92 DOC／81 H1／90 Child | `NOT_EXECUTED`；R71 rev6 688／42／22 歷史；R-12 HOLD | 原 S3 §06；`TRACE_ORPHAN`／`NEG_MISSING`／`CHILD_RULE_HOLD` | Original Source／PH00 → B4／B5／B7 | 合同可回開；R-12 未解 | 未復工；不 COMMIT |
| B4 | 59／136；8 kind 實測；KEEP/ADAPT/DEFER/HOLD | `NOT_EXECUTED`；6 ACCEPT／29 REFUSE＝35 入站列 | 原 S4 §06；U02／U03 具名 | Kernel／R00／R09／Policy／Issuer → B6／B7 | 合同可回開；kind 文字差額已記 | 未接受 |
| B5 | 85／176；5 kind 實測；2 Slot | `NOT_EXECUTED`；selected≠installed | 原 S5 §06；U02／U04 | R17／PIPD／Repo → B6／B7 | 合同可回開；不安裝 | 未接受 |
| B6 | 119／309；183＋126；20 Edge／8 Port／63 欄／6 COMPAT | `NOT_EXECUTED`；W0 只計畫 | 原 S6 §06；`ABI_UNBOUND`、`SW_FIELD_ORPHAN`、`SWOF_ABI_HOLD` | 各 Consumer／Repo／Host／Policy → B7 | 合同可回開；不切換 | 未接受 |
| B7 | 21／42；四 Outcome＋Wheel；6 REQ10；四 FUO | `NOT_EXECUTED`；交接文字不算 | 原 S7 §06；Q01–03、F14.MIN_STOP≠FULL_DURABLE | Original Source／PH00 → B8／E01／E04／E08.PLAN | 合同可回開；不提前後波 | 未接受 |
| B8 | 21／42；C01／F01／F02／F03／C02／A01–16 | `NOT_EXECUTED`；作者自驗不算 | 原 S8 §06；Expected／Observed 分欄 | 原 W0 Reader／R16 → 受影 Writer | 合同可回開；R16 未綁 | 未接受 |

**文件層判定 ≠ 產品層。** 文件層可回開、合同完整、缺件具名；產品層仍全部 `NOT_EXECUTED`，不得寫 `PASS`／`ACCEPTED`。

## 5｜每案最小證據

每個原 Case 在 E4 真執行時，至少留：

| 欄 | 內容 | 不得替代 |
|---|---|---|
| 身份 | subject／PH／original_wave／EWI／BID／op／CaseID／full key | 檔名、摘要、總數 |
| 來源 | source／ref／raw SHA／span／source_row／Expected | 作者 projection |
| 候選 | candidate／version／digest／Host／rights／epoch／scope | 公開投影、舊 receipt |
| 執行 | command／argv／cwd／input pin／exit／raw stdout／stderr | exit 0、coverage |
| 觀測 | observed／FirstFail／arms／postimage／readback | fixture 綠、grep 空 |
| Reader | 原 Reader／Consumer／獨立 acceptance ref | 作者自驗、A5 文件 verdict |
| 時間 | checked_at（RFC3339 含 offset） | 舊收據時間 |

原 schema 欄名為準；本表不是新 wire。未知留 typed missing，不填 0／PASS。

## 6｜原 Consumer 與出站驗收

| Producer | 真完成的直接接收 | 不可替代 |
|---|---|---|
| B1 | B4 `RepoReadSet` 四 mandatory（原全適用集合＋獨立 Expected）；B6 only observes | 歷史 6/29、producer summary、B0 receipt |
| B2 | B3 `ToolReadSet` 三 mandatory、B5 `ToolReadSet` metadata／missing 各原集合 | B3／B5 過濾計數互代、自報 ACK |
| B3 | B4／B5／B7 各原 mandatory、完整 ledger ref／digest | in-memory 首切片、舊 draft、SOURCE_BOUND |
| B4 | B6 edge_ref／authority_seam／physical_status；B7 ref／digest／hold_set | KEEP 名稱、空 diff |
| B5 | B6 slot／pin／abi／parity_expectation；B7 ref／digest／hold_set | selected≠installed／verified |
| B6 | B7 edge_ref／digest／hold_set | B0 OFF、grep 空 |
| B7 | B8 input_refs／expected_set／version／digest；E01／E04／E08.PLAN 原 Reader | 交接文字、聊天 ACK |
| B8 | 原 W0／Closeout Reader、原 R16（獨立）、受影唯一 Writer 下一交易 | 作者自驗、A5 替代、同候選回圈 |

**分離 Checker：** 同候選只讀、獨立 Expected、不改候選；候選任何成員改變要新同候選判定（原未受影可重用 evidence）。接受與證據 freeze、發布 projection、文檔 SHA 分開。真 Reader 未綁不得簽原 acceptance；A5 文件核證非 R16，A6 文件採納非產品實跑。

## 7｜W0 真完成七件

1. B0～B8 所有當期必要原義務接受（B0 歷史 scope 可承接）。
2. 四 Outcome：`SourceChildLedger`／`BrownfieldFitGap`／`FHSConsumerExitEdge`／受影 TT。
3. 獨立 `WheelAdmissionPlan`。
4. B7 `W0Handoff-TT`。
5. B8 `AuthorReadback`／`FindingSet`。
6. 適用原 Reader／R16。
7. 同候選原 raw、合法交付、W1 真讀回。

缺一即 `W0_PARTIAL/HOLD`，不以已設計後波、Goal done 或 4,447 數量替代。W0 真完成才在同一 W0-MP 成熟原 W0M ORSP／RECP／OVQP、原 B0／B1 CLOSEOUT／HANDOFF、LastGood、真未決；不再造另一份 W0M PD。

## 8｜A5／A6／R16 分帳

| 項 | 本輪 | 可推出 | 不可推出 |
|---|---|---|---|
| 文件 A5 | 獨立 deterministic oracle 81 項；scope `EXACT_SET_FIELD_LINKAGE_DELIVERY` | 文件 exact-set、欄位鏈、交付完整 | 產品逐案 semantic A5 |
| 文件 A6 | 受界文件採納；scope 見 `../ADOPTION/A6_RECEIPT.md` | 文件主用、E4 導航、可施工宣達 | 產品 A6、Grant、世界效果 |
| 產品 A5 | `NOT_EXECUTED` | 需原分離 Checker 同候選 | 作者自評、第二次自讀 |
| 產品 A6 | `NOT_EXECUTED` | 需原 A5 合格＋原具權 issuer | 文件採納、聊天同意 |
| R16 | 未綁 | 需原 Reader／獨立 Checker 真簽 | 文件 hash、A5 文件 verdict |

**誠實邊界：** 本輪沒有合法的產品分離 Checker，因此不宣產品 A5／A6／R16。文件 A5 是 deterministic 獨立核證，不是 human semantic A5；文件 A6 只在文件 scope 生效。

## 9｜Claim ceiling

本檔能證明：原 AcceptanceBasis、雙來源、五維、逐 BID Expected／FirstFail／Reader／Consumer、每案證據欄、W0 七件均已固定且可回開。  
本檔不能證明：任何產品 Case PASS、任何 B 接受、W0 COMPLETE、PH01 MVP、產品 A5／A6／R16。
