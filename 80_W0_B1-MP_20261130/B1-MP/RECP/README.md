# RECP｜SST_PLP_PH01_W0_B1-MP 活動施工控制

> 版本：`2026-11-30_r2_CODEX_FINAL`；角色：E4 真施工的最小活動控制；不是歷史 B0 T1–T4，不是新產品 SPEC，不是新 gate。  
> 入口：先讀 [`../README.md`](../README.md) 與 [`../ORSP_INDEX.md`](../ORSP_INDEX.md)。  
> 狀態：`PRODUCT_ACTUAL=NOT_EXECUTED`；`FIN_ORDER=DENY`；B3 產品效果 `R-12 HOLD`；本檔不執行任何產品 callable。

## 0｜施工身份與不可變項

| 項 | 值 |
|---|---|
| 外部 Goal | `SST-PLP-PH01-W0-B1-MP`（描述性 label） |
| PH／OriginalWave | PH01；`P1-W00M` |
| 原 BID | B1–B8；32 Op；2,165 Unit／4,447 Case；B1 EDGE/SEC 9 另計 |
| 原交易 | 5 個獨立 COMMIT：B3／B4／B5／B6／B7 各一檔 |
| 原 DAG | 15 requires＋2 observes |
| 原 Writer | 各 BID 唯一 Writer；B1／B2／B8 `WriteSet=[]`；B3–B7 準備 `[]`，COMMIT 才一檔 |
| 原 Reader | 各原 S §06／§08；不由 Maker 換角色代簽 |
| 產品效果 | `FIN_ORDER=DENY`；B1 live submit 永 DENY；B3 產品 JOIN／CHILD／ROUTE／COMMIT HOLD |
| 不可變 | BID／Op／Unit／Case／full key／CaseID／FirstFail／Oracle／Writer／Reader／effect／WriteSet／preimage／Undo／原分母 |

## 1｜原八責任（最薄活動內容）

| # | 責任 | 本包落地 |
|---:|---|---|
| 1 | Goal／基準 | 唯一 Goal；同 ORSP pin；scope／exclusion；E4 真成果，不由 TODO done 代接受 |
| 2 | 現況／重用 | R72／R73／R71／LastGood；現地新實際優先；保成功 code／test／receipt／原 finding；只做真差額 |
| 3 | 真權位／寫界 | 合法 W／K／H0／W72／W73／Host／Repo／Reader；原 permission／rights／epoch／OutputRoot；不接觸秘密 |
| 4 | 依賴／effect | 原 15＋2、四 Ready、32 Op、5 COMMIT；原 WorkOrder 准入、WriteSet／preimage／UndoRadius；不合交易 |
| 5 | 原生自治 | 既有 SST 成功資產→native language／OS／HERMES→成熟外部→薄 adapter→必要 domain 自研；工具／並行／排程自主 |
| 6 | 停／修補 | 原 first_fail／root cause／attempts；兩次實質修補；UNKNOWN reconcile；有限暫態重讀；PARK_UNTIL_DELTA；change cone |
| 7 | 替代／待升級／CR／DMP | 真必要阻斷才具名 DMP；原 Owner 裁決非必要進階；普通 bug 自治；原 5 種資產處分依原 enum |
| 8 | 交付／證據／發布 | 真實作、原 OPS／TQAEP／Raw／receipt／Consumer／R16、同候選 freeze／LastGood、原 CLOSEOUT／HANDOFF；發布另權 |

## 2｜Goal、Scope 與停止終點

**Goal：** 承接原 B0 r34 已接受 scope，完成原 B1～B8 當期所有剩餘必要產品成果、真實驗跑、必要差額閉合、原獨立接受、真 Consumer 與 W0 CLOSEOUT／HANDOFF。

**Scope：** 原 32 Op、2,165 Unit／4,447 Case、B1 EDGE/SEC 9、B6 126 欄級 NEG、原 15＋2、5 COMMIT、原 Writer／Reader／Oracle／FirstFail。

**終點：** 原所有當期適用必要義務真接受＋四 Outcome＋獨立 Wheel＋B7＋B8＋原 Reader／R16＋同候選 raw／合法交付／W1 真讀回。缺一即 `W0_PARTIAL/HOLD`。

**不是終點：** 文件完成、Goal done、TODO done、Kanban done、exit 0、fixture 綠、coverage 高、歷史 PASS、公開 projection、聊天 ACK。

## 3｜現況、可重用資產與真差額

| 資產 | 可用性 | 施工用法 |
|---|---|---|
| R72 B0 r34 | `B0_COMPLETE` 原 scope；13 receiver／170 evidence／25 producer；137/100；6/6 | 只承接；不重跑；新 delta 才回原受影 |
| R73 B1 | 五檔 `b1_spec／b1_engine／b1_cli／b1_tqaep／b1_edge_sec`；29/60 可取用；31 open | 合法新 W 部署；不重寫五檔；真 B1 CLI／engine 消費 R3；F01–05 具名 |
| R71 B2 | r7 parser／metadata／tqaep；2,766 PASS／164 HOLD 歷史 | 保 parser；不把歷史 PASS 當接受；80 non-Q／20 ROUTE／40 限定詞 |
| R71 B3 | 365／752 原規格；688 SOURCE_BOUND／42 PASS／22 HOLD；44 NEG 42/2 | R-12 未解前只做合法 DEV／fixture／receiver；不真產品 JOIN／COMMIT |
| B4 | r4 原 59／136；r7_b4_receiver 6 ACCEPT／29 REFUSE＝35 入站列 | 只作歷史輸入；不冒 136 Case 或真 Reader |
| B5 | r4 原 85／176；B2/B3 歷史輸入 | selected≠installed；不提前安裝 |
| B6 | r4 原 119／309；20 Edge／8 Port／63 欄／126 NEG／6 COMPAT | W0 只出計畫；不切換、不宣 parity |
| B7 | r4 原 21／42；四 Outcome＋Wheel＋6 REQ10＋四 FUO | 真 B3–6 輸入才 JOIN；不提前後波 |
| B8 | r4 原 21／42；C01／F01／F02／F03／C02／A01–16 | 先 Expected 後 Read；暫態 finding 回 Writer |

**真差額原則：** 新合法結果優先核受影 scope；不回退、不以公開投影冒 local raw、不以歷史 receipt 發新權、不以文件 hash 冒產品 candidate。

## 4｜真權位、寫界與 COMMIT

### 4.1 讀寫界

- B1／B2／B8：`SOURCE_READ`；產品 `WriteSet=[]`；`preimage=N/A`。
- B3–B7：準備 `[]`；只有各自原 COMMIT 具權 `LOCAL_DRAFT_WRITE`、獨立 Writer／OutputRoot／input digest／`preimage=ABSENT`／安全獨占建立，才寫一檔。
- 不得寫 `.tmp`／lock／sidecar／第二產品檔；既有同名檔先 reconcile，不 overwrite／delete。
- 工程 recorder 另帳，不混產品 WriteSet。

### 4.2 五個 COMMIT

| BID | 唯一檔 | 原 Writer | Consumer | Undo |
|---|---|---|---|---|
| B3 | `SourceChildLedger.draft.md` | B3 唯一 Writer | B4／B5／B7 | 同 root／path／sha＋撤回權 |
| B4 | `BrownfieldFitGap.draft.md` | B4 唯一 Writer | B6／B7／E04／E05 | 同上 |
| B5 | `WheelAdmissionPlan.draft.md` | B5 唯一 Writer | B6／B7／E02／E03／E05 | 同上 |
| B6 | `FHSConsumerExitEdge.draft.md` | B6 唯一 Writer | B7／E04／E05／E08 | 同上 |
| B7 | `W0Handoff-TT.draft.md` | B7 唯一 Writer | B8／E01／E04／E08.PLAN | 同上 |

### 4.3 權位矩陣

| 效果 | 必要權位 | 不得替代 | 缺權處分 |
|---|---|---|---|
| `SOURCE_READ` | 原 Source／Repo／Tool Owner 的當期使用權；OS 身分；ACL；資料用途；epoch／時效 | OS 可讀、路徑前綴、舊 receipt、公開投影 | 只停該源／該 target；合法兄弟續 |
| `READ/IN_MEMORY_TRANSFORM` | 同上＋原 SPEC／Reader；不持久寫 | 檔案可讀≠可推導；作者自證 | 只停受影 Op；不擴全批 |
| `LOCAL_DRAFT_WRITE` | 原唯一 Writer；具權 OutputRoot；containment／ACL；獨占建立；`preimage=ABSENT`；同候選 input digest | 一般檔案寫入權、既有檔覆寫、`.tmp` | 不 COMMIT；保留 in-memory 與 finding |
| 產品接受 | 原 Reader／R16／A5；同 subject／scope／Host／candidate／input／output／rights | 作者自驗、文件 A5、hash 一致 | `ReadyAccept` 只送審，不代簽 |
| 世界效果 | 原 WorkOrder admission／PEP／Policy／Issuer；`FIN_ORDER=DENY` | 文件採納、Goal done、聊天同意 | 不執行；記 HOLD／Owner／Resume |

### 4.4 權位規則

- 先核原有效 SPEC、當期 rights／epoch／Host／Repo／Reader／OutputRoot／preimage／在途／attempts；已具權不重請，未具只停受影。
- OS ACL、資料用途、散布、issuer、時效、撤回分別核；DACL 不是資料授權。
- 不把原控制包、本文件、歷史 Grant 或舊窗口當新 grant。
- 不代簽、不造 Grant、不捏第二人；原政策要多人則 HOLD。
- `FIN_ORDER=DENY` 全程；B1 live submit／replace／cancel 永 DENY；B6 `broker_live_submit` 永 DENY。

## 5｜依賴、四 Ready 與 Effect 隔離

### 5.1 原 15＋2

完整表見 [`../ORSP_INDEX.md`](../ORSP_INDEX.md) §4。施工時只取當前 Op 的 mandatory，不把 observes 升 hard，不新增 B1→B2／B1→B3，不把全批集體門。

### 5.2 四 Ready

| 狀態 | 施工前必核 | 不可推 |
|---|---|---|
| ReadyDraft | 活動 SPEC／原 pin／typed missing／integrity | 不授 COMMIT |
| ReadyAtom | exact key／mandatory／requiredness／polarity／Owner／Oracle／原源 | SOURCE_BOUND≠Atom |
| ReadyExecute | 自身 SPEC＋真 requires＋原 callable＋rights／Host／Repo／preimage／effect | B0_COMPLETE／文件 done 不推出 |
| ReadyAccept | 同 candidate／scope／Host／input／output／rights／POS／NEG／Reader／raw | 只可送接受 |

### 5.3 Effect 隔離

- READ 不能繼承 DEV／FIN；DEV 不能繼承產品 WriteSet。
- B3–B7 準備階段不持久寫；只有 COMMIT 條件全成立才寫。
- 已有同名檔或 UNKNOWN：先 WorldReader 核 worker／handle／pre／post／rights／sha／LastGood；未明不重入、不盲刪、不盲覆寫。
- 已生效只回讀；未執行才依法新交易。

## 6｜原生自治、工具選擇與雙去耦合

1. 先重用 SST 既有成功資產：R72 receiver／R3 安全 primitive、R73 五檔、R71 parser／engine／receipt。
2. 次選 native language／OS／HERMES 既有能力；再選成熟外部；必要時薄 adapter；最後才 domain 自研。
3. 不新增 registry／compiler／dispatcher／queue／board DB／權利服務／固定 agent／model／強制全流程框架。
4. Hermes `/goal`／`/todo_list` 先核 help／version；不存在時用既有等效機制，不猜命令、不安裝替代控制層。
5. 一唯一合併 Writer；獨立 Checker 同候選只讀；不同寫界隔離。
6. Kanban／Swarm／delegation 只在真耐久／真並行收益且可用時用；不把 4,447 案派成 4,447 Agent。
7. 外部 GPT 只在 HERMES 無法自主閉合的真差額；不把 §7 子節轉成八次外部 prompt。

**雙去耦合的施工含義：** 產品的 callable、typed IO、authority、Writer／Reader／Oracle 必須在沒有 Goal／模型／隊列／通用 compiler／控制平台時仍可被原合同定義與測試；施工的 Codex／HERMES／OS／Git／Python／真工具必須能在沒有產品 runtime 時自主執行。兩者只在薄 ORSP→RECP→OVQP 與唯一 AcceptanceBasis 交會。任何「必須先有 registry／queue／model／Kanban 才能跑產品」的設計，均為耦合缺陷，E4 應先移除或記 DMP。

## 7｜停止、修補、UNKNOWN 與 PARK

| 真狀態 | 最小處分 | Stop／Resume |
|---|---|---|
| 普通程式 bug／可自主修 | 原 finding／root cause、真重現、一個有界假設、最薄 diff、受影 case／consumer | 累計最多 2 次實質不同修補；不重置、不換 ID |
| 暫態 READ | 確認前次已終止且無副作用、同 pin／rights／receiver | 最多額外 1 次；權利／格式／完整性／語義拒不 retry |
| UNKNOWN／timeout／取消／ack lost | WorldReader reconcile worker／handle／pre／post／digest／rights／LastGood | 無確認不重入、不盲刪；已生效只回讀 |
| 原 SPEC 欠定／真合同衝突 | 原 SPEC Worker／Owner 定向補編；old／new／Oracle／Reader／NEG | 原 A5／A6／CR 採納後受影執行；其他合法兄弟續 |
| 外部真權利／Reader／ABI 缺 | 指定 Owner／Reader／來源／用途／時效／精確恢復 | 不 fake、不用 substitute；只停相依 |
| 同根因額度盡／無合法 delta | `PARK_UNTIL_DELTA`；保已做與必要未決 | 新可驗證差額＋原具權復工，非新 session |
| 非當期必要進階 | 原 Owner 具名裁決、原條款／非必要理由／實際替代／再研究條件 | 不拿必要成果延期換 COMPLETE |

**原帳繼承：** `C-R1-01`、`fabricated_commit` 已耗兩次；`STATE_CONFLICT` 歷史自報超額；`REV-W0M-01..04` UNKNOWN。不得用本輪文件修補改產品帳，不得造剩餘次數。

## 8｜DMP 觸發與合流

`SST_PLP_PH01_W0_B1-DMP_r{k}` 只是 Delta Multi-pack，不是第四包、不是每 bug 一包。

**觸發：** 當期必要、原額度內自主不能收斂／真原義欠定／真外部權位或原 Reader 缺／閉環必要阻斷。

**內容：** base MP／W0M／AcceptanceBasis／active pin／candidate／原 finding／attempts；具名定向方案；原 old→new／範圍／權責／驗證；`ORSP_DELTA`（真正規格變才有）；`RECP_DELTA`（受影執行／復工）；`OVQP_DELTA`（原受影 Case／反證／真證據）；最薄續工 prompt。

**合流：** 按原 A5／A6／CR 適用才採納；真重驗後合流唯一入口；原歷史 DMP 保留但不堆 prompt。無合法必要解如實 HOLD／PARK，不自動減分母。

## 9｜逐 Op 施工卡

> 每卡是施工順序與停止條件的壓縮版；完整合同在 [`../ORSP_INDEX.md`](../ORSP_INDEX.md) §3。`首切片` 不是完整義務，`完整擴展` 才是原分母。所有產品 Case 在 E4 未執行前均 `NOT_EXECUTED`。

### 9.1｜B1：固定 Repo、BASE、FDA、ROOTS（30／60；EDGE/SEC 9 另計）

#### `B1.REPO`
- **Input／mandatory：** B0→B1 `SourceReadSet/2`；授權 RepoRoot；固定 commit／tree／blob／path。mandatory：`source_ref, sha, authority, acl_epoch, rights_epoch`（epoch 欄必存在，可依原政策 null）。
- **前置：** 原 B1 活動 SPEC；真 RepoRoot／remote／local HEAD 分欄；當期讀權；不 checkout／fetch／import 未知碼。
- **首切片：** 一條具身份 tracked BASE（優先 BASE-001；實際以當期合法原件為準）→ B4 獨立 Expected／readback。
- **完整擴展：** 18 BASE＋5 Kernel＋7 FDA＋7 HardRoot／20 Edge；逐原 key／Case／FirstFail。
- **輸出：** `RepoReadSet.commit`／`path`／`blob`／`missing`；remote 與 local 分欄。
- **Effect／Writer：** `SOURCE_READ`；`WriteSet=[]`；`preimage=N/A`。 B1 原 Writer（唯讀）。
- **Consumer：** B4 原 Reader（四 mandatory）；B6 只經 B4 observes。
- **Oracle／FirstFail：** S1 §06 REPO／BASE 家族；F01 三 declared locator、F02 allow-list 四測試讀權；原 18 BASE NEG 不代所有 arm。
- **權缺／Stop／Resume：** F01 BASE-009/017 三 locator；11 個無身份 BASE POS；F02 BASE-018 allow-list 外與 FDA 四測試讀權。缺權只停受影 POS。

#### `B1.BASE`
- **Input／mandatory：** 18 BASE＋5 Kernel 原 declared path；固定 blob；原 AST symbol／span。mandatory 同 B1→B4 四欄。
- **前置：** 原 B1 SPEC；真 RepoRoot；AST parser 不 import；當期讀權。
- **首切片：** BASE-001 單一 tracked path＋原 POS／NEG。
- **完整擴展：** 18 BASE＋5 Kernel；逐 BASE／KERNEL Unit 與 Case。
- **輸出：** `CommitPathSpan`：path／blob／symbol／span／declared／remote／local／missing。
- **Effect／Writer：** `SOURCE_READ`；`WriteSet=[]`；`preimage=N/A`。 B1 原 Writer（唯讀）。
- **Consumer：** B4 `RepoReadSet` 四 mandatory；B6 observes。
- **Oracle／FirstFail：** S1 §06 BASE 18＋KERNEL 5；F04 五 Kernel／十作者細規／五 NEG；`KERNEL_FINANCE_ABI_DRIFT` 等原 FirstFail。
- **權缺／Stop／Resume：** F04 五 Kernel 原 Oracle／十作者細規／SECOND_WRITER；未 ratified 只 SOURCE_BOUND。

#### `B1.FDA`
- **Input／mandatory：** FDA guide 原碼列；7 槽×5 action classes；`GUI ACK≠SimFill≠BrokerFact`。
- **前置：** FDA-XQ-R13 真 typed artifact／slot-action M:N；FDA 四測試讀權；live submit 永 DENY。
- **首切片：** `watch_ui` 唯讀槽＋原 action class。
- **完整擴展：** 7 槽×5 action；逐 Case；live submit 只 DENY。
- **輸出：** 7 Slot／action-class 來源與 lease／raw 缺件；FDA typed M:N。
- **Effect／Writer：** `SOURCE_READ`；`WriteSet=[]`。 B1 原 Writer（唯讀）。
- **Consumer：** B4 原 Reader；B6 FDA 槽。
- **Oracle／FirstFail：** S1 §06 FDA 7 槽；F03 7×5 M:N／12 模擬／2 常數案；live submit 永 DENY。
- **權缺／Stop／Resume：** F03 原 artefact／typed schema／policy／reader；12 模擬＋2 常數案。

#### `B1.ROOTS`
- **Input／mandatory：** 7 HardRoot／20 Edge；逐 config／import／AST／alias／env／exec／runtime 同 HEAD。
- **前置：** 原 B1 SPEC；真 RepoRoot；不運行未知碼。
- **首切片：** 一條 HardRoot 的 config→import→runtime 靜態鏈。
- **完整擴展：** 7 根／20 Edge 全量；逐 Edge 證據。
- **輸出：** `UnknownPhysicalEdgeSet`：scope／head／evidence／missing。
- **Effect／Writer：** `SOURCE_READ`；`WriteSet=[]`。 B1 原 Writer（唯讀）。
- **Consumer：** B4；B6 經 B4 observes。
- **Oracle／FirstFail：** S1 §06 ROOTS；F05 B4 最小真 receiver；7 根／20 Edge。
- **權缺／Stop／Resume：** F05 真 B4 receiver；缺合法 tracked BASE＋目標 NEG 只停受影。

### 9.2｜B2：四 Q、HARD、metadata、真接收（1465／2930；80 non-Q／40 限定詞／20 ROUTE）

#### `B2.QROWS`
- **Input／mandatory：** 四 Q 全列；namespace＋carrier_SHA＋原 full key＋source_row；原欄序。mandatory：`tool_key, source_row, requiredness`。
- **前置：** B2 r7 parser／metadata／tqaep；原 Q1–Q4；原 B0→B2 入站。
- **首切片：** 一列具權 Q＋一 HARD 原 POS／NEG → B3 三欄 receiver。
- **完整擴展：** 1,465／2,930；Q 1,385＋80 non-Q。
- **輸出：** `ToolReadSet.tool_key`／`source_row`／`requiredness`／`payload`。
- **Effect／Writer：** `SOURCE_READ`；`WriteSet=[]`。 B2 原 Writer（唯讀）。
- **Consumer：** B3 三 mandatory；B5 含 metadata／missing。
- **Oracle／FirstFail：** S2 §06 Q1–Q4；80 non-Q；40 限定詞；原 2,930 Case。
- **權缺／Stop／Resume：** 80 non-Q source_row；40 作者限定詞 `AUTHOR_QUALIFIER_UNRATIFIED`；6 E00 Oracle。

#### `B2.HARD`
- **Input／mandatory：** 18 HARD／9 PH01／8 E00 TECH／54 TECH route；原適用 PH/W/B。
- **前置：** B2 r7；原 HARD 表；不因未安裝降級。
- **首切片：** 一 HARD 原合法 POS／NEG。
- **完整擴展：** 80 non-Q；18＋9＋8＋54。
- **輸出：** `RequirednessDelta.original`／`observed`／`missing`／`affected_scope`。
- **Effect／Writer：** `SOURCE_READ`；`WriteSet=[]`。 B2 原 Writer（唯讀）。
- **Consumer：** B3／B5 各原 mandatory。
- **Oracle／FirstFail：** S2 §06 HARD 18／E00 8／ROUTE 54；9 HARD inner/outer；20 ROUTE FirstFail。
- **權缺／Stop／Resume：** 20 ROUTE drift 具名裁決；18 HARD 原 Oracle。

#### `B2.META`
- **Input／mandatory：** 逐 ToolKey 的 version／tag／commit／License／相容性／lock／功能原文；raw hash 與日期分欄。mandatory：`tool_key, source_row, metadata, missing`。
- **前置：** B2 r7 metadata；官方 artifact／License；pin mismatch 不採用。
- **首切片：** 一 ToolKey 的官方 metadata。
- **完整擴展：** 全 ToolKey；逐 metadata。
- **輸出：** `WheelMetadataRef.version`／`license`／`abi`／`lock`／`first_probe`／`TT`。
- **Effect／Writer：** `SOURCE_READ`；`WriteSet=[]`。 B2 原 Writer（唯讀）。
- **Consumer：** B5 選型；B3 不消費 metadata。
- **Oracle／FirstFail：** S2 §06 META；原 License／lock／pin。
- **權缺／Stop／Resume：** License／ABI 未綁即 typed missing；不以名稱補。

#### `B2.RETURN`
- **Input／mandatory：** 同 session 或原合法通道；大型 Q 原列只存配對附錄一份。
- **前置：** B2 r7；原合法通道；producer filter≠ACK。
- **首切片：** 一 Q 的 B3 receiver＋一 HARD 的 B5 receiver。
- **完整擴展：** 全 ToolReadSet；逐 receiver。
- **輸出：** 不可變 `ToolReadSet` refs；B3／B5 各自 receiver。
- **Effect／Writer：** `SOURCE_READ`；`WriteSet=[]`。 B2 原 Writer（唯讀）。
- **Consumer：** B3／B5 真 receiver。
- **Oracle／FirstFail：** S2 §06 RETURN；原 13 欄接收。
- **權缺／Stop／Resume：** producer filter 不是 ACK；缺真 receiver 只停受影。

### 9.3｜B3：JOIN／CHILD／ROUTE／COMMIT（365／752；44 NEG；R-12 停工）

#### `B3.JOIN`
- **Input／mandatory：** B0→B3 `SourceReadSet/2`（`source_ref, sha, authority, missing`＋R/P/M）；B2→B3 `ToolReadSet`（`tool_key, source_row, requiredness`）。
- **前置：** R-12 未解前只合法 DEV／fixture／receiver；新 B3 SPEC A5／A6＋新授權＋reconcile 才真 in-memory。
- **首切片：** 一原 key 的 B0／B2 合流（不持久化）。
- **完整擴展：** 365 keys；逐 mandatory。
- **輸出：** 同 pin `SourceReadSet`／`ToolReadSet` refs。
- **Effect／Writer：** `READ/IN_MEMORY_TRANSFORM`；`WriteSet=[]`。 B3 唯一 Writer（準備階段唯讀）。
- **Consumer：** B4／B5／B7。
- **Oracle／FirstFail：** S3 §06 JOIN；44 NEG；R-12。
- **權缺／Stop／Resume：** R-12 三前置；缺新授權只做 DEV。

#### `B3.CHILD`
- **Input／mandatory：** 11 主寫；REQ01 十欄與 REQ12-02 分開；92 DOC→81 H1→90 Child；17 Protected。
- **前置：** B3 JOIN 成立；原 Source／PH00 Reader；Owner／requiredness／polarity 原值。
- **首切片：** 一 Child 的完整欄＋原 NEG。
- **完整擴展：** 11／92／81／90／17。
- **輸出：** `SourceChildLedger`：child／source／expected-set／route／disposition。
- **Effect／Writer：** `READ/IN_MEMORY_TRANSFORM`；`[]`。 B3 唯一 Writer。
- **Consumer：** B4／B5／B7。
- **Oracle／FirstFail：** S3 §06 CHILD／PROTECTED；11 CHILD／92 DOC／81 H1／90 CHILD_ROUTE／17 Protected。
- **權缺／Stop／Resume：** 62 DOC／10 heading；22/92 child；183/273 owner；`AUTHOR:TRACE_ORPHAN`／`NEG_MISSING`／`CHILD_RULE_HOLD`。

#### `B3.ROUTE`
- **Input／mandatory：** 16F／18REQ／18CAP／21Skill；按 PH/W/B；非本 B 主寫只 `ROUTE_OUT`。
- **前置：** B3 JOIN；原 Source；缺 donor 保 HOLD。
- **首切片：** 一 route 的 disposition＋原 NEG。
- **完整擴展：** 16F／18REQ／18CAP／21Skill。
- **輸出：** 唯一來源／`ExpectedSet` snapshot；受影 TT。
- **Effect／Writer：** `READ/IN_MEMORY_TRANSFORM`；`[]`。 B3 唯一 Writer。
- **Consumer：** B4／B5／B7。
- **Oracle／FirstFail：** S3 §06 ROUTE；44 NEG（33 結構／11 內容）；F14.MIN_STOP≠FULL_DURABLE。
- **權缺／Stop／Resume：** 缺 donor 保 HOLD；不改 `DIRECT_CLAUSE_SHA_MISMATCH`。

#### `B3.COMMIT`
- **Input／mandatory：** 完整候選先於記憶體驗 key／payload／逆 trace；原 Writer 受界提交一次。
- **前置：** B3 六條件：原有效 SPEC；真 Writer；當次 `LOCAL_DRAFT_WRITE`；具權 OutputRoot／containment／ACL／獨占建立；同候選 input digest；`preimage=ABSENT`。
- **首切片：** 首切片不佔正式檔位；R-12 未解不 COMMIT。
- **完整擴展：** R-12 解除後一次完整原允許集合。
- **輸出：** `SourceChildLedger.draft.md`＋`DraftRef`／readback。
- **Effect／Writer：** `LOCAL_DRAFT_WRITE`；`[SourceChildLedger.draft.md]`；`preimage=ABSENT`。 B3 唯一 Writer。
- **Consumer：** B4／B5／B7 原 mandatory。
- **Oracle／FirstFail：** S3 §06 COMMIT；原 44 NEG；R-12 三前置。
- **權缺／Stop／Resume：** R-12；兩份 29,624B 歷史 draft／舊 JSON／process／handle／pre／post／rights reconcile。

### 9.4｜B4：BrownfieldFitGap（59／136；8 kind 實測；W4 文字稱 9）

#### `B4.JOIN`
- **Input／mandatory：** B1 `RepoReadSet`＋B3 `SourceChildLedger` 同 tuple。mandatory：`commit, path, blob, missing`；`atom, owner, scope, source_sha`。
- **前置：** B1／B3 同候選；Repo 未綁只記 affected unknown。
- **首切片：** 一 tracked BASE＋一 Child＋authority seam。
- **完整擴展：** 59 Unit／136 Case。
- **輸出：** 原 Repo／Ledger refs／`hold_set`。
- **Effect／Writer：** `READ/IN_MEMORY_TRANSFORM`；`[]`。 B4 唯一 Writer（準備階段）。
- **Consumer：** B6／B7／E04／E05。
- **Oracle／FirstFail：** S4 §06 JOIN；59/136。
- **權缺／Stop／Resume：** U02.READER／REPO／HOST／RIGHTS／CHANNEL；U03.DONOR／KERNEL／PHYSICAL。

#### `B4.FIT`
- **Input／mandatory：** 9 主寫＋18 BASE；REQ06 六＋REQ18 三；5 Kernel。
- **前置：** B4 JOIN；原 enum `KEEP/ADAPT/DEFER/HOLD`；18 BASE 原 path／測試／Consumer。
- **首切片：** 一 Child 的 FIT POS＋原 NEG。
- **完整擴展：** 9／18／5／7／6／2／5／7。
- **輸出：** `BrownfieldFitGap`：逐項原功能、delta、POS／NEG。
- **Effect／Writer：** `READ/IN_MEMORY_TRANSFORM`；`[]`。 B4 唯一 Writer。
- **Consumer：** B6／B7。
- **Oracle／FirstFail：** S4 §06 FIT；9 CHILD／18 BASE／5 KERNEL／7 FDA／6 PROTECTED／2 RECOVERY／5 SEAM／7 AUTHORITY。
- **權缺／Stop／Resume：** W4 文字稱 9 kind、實測 8 kind；以原 JSON 為準，不新增種別。

#### `B4.AUTH`
- **Input／mandatory：** 5 Kernel 與 5 金融窄腰；R00／R09／Policy／Issuer；7 FDA／CH59。
- **前置：** B4 JOIN；原 authority seam；Human OWNER 唯一、技術 principal 分離。
- **首切片：** 一 authority seam 的原 POS／NEG。
- **完整擴展：** 5 Kernel／5 窄腰／7 FDA／CH59。
- **輸出：** `AuthorityMap`／scope／rights／NEG／B6 `edge_ref`。
- **Effect／Writer：** `READ/IN_MEMORY_TRANSFORM`；`[]`。 B4 唯一 Writer。
- **Consumer：** B6／B7。
- **Oracle／FirstFail：** S4 §06 AUTH；R00／R09／Policy／Issuer；7 FDA；CH59。
- **權缺／Stop／Resume：** 原 Reader 未綁只停受影；不代簽、不造 Grant。

#### `B4.COMMIT`
- **Input／mandatory：** 原 Writer 綁定；Consumer 以精確 SHA 讀回；5 Kernel 需原 Owner 逐作者細規核可。
- **前置：** B4 六條件；`preimage=ABSENT`；原 enum。
- **首切片：** FIT／AUTH 首切片後不佔正式檔位。
- **完整擴展：** 完整 59／136；5 Kernel 核可後。
- **輸出：** `BrownfieldFitGap.draft.md`＋`DraftRef`／readback。
- **Effect／Writer：** `LOCAL_DRAFT_WRITE`；`[BrownfieldFitGap.draft.md]`；`preimage=ABSENT`。 B4 唯一 Writer。
- **Consumer：** B6／B7／E04／E05。
- **Oracle／FirstFail：** S4 §06 COMMIT；原 59／136。
- **權缺／Stop／Resume：** U02／U03；5 Kernel 原 Owner 核可。

### 9.5｜B5：WheelAdmissionPlan（85／176；5 kind 實測；W4 文字稱 6）

#### `B5.JOIN`
- **Input／mandatory：** B2 `ToolReadSet`＋B3 `SourceChildLedger`；REQ15 三 Child；Q1 440／Q2 513／Q3 378；Q4 54。mandatory：`tool_key, source_row, metadata, missing`；`atom, requiredness, owner`。
- **前置：** B2／B3 同 scope／pin；Q4 不覆 HARD。
- **首切片：** 一 Need／ToolKey／Slot。
- **完整擴展：** 85 Unit／176 Case。
- **輸出：** 三 Child／Requiredness／來源鍵。
- **Effect／Writer：** `READ/IN_MEMORY_TRANSFORM`；`[]`。 B5 唯一 Writer（準備）。
- **Consumer：** B6／B7／E02／E03／E05。
- **Oracle／FirstFail：** S5 §06 JOIN；85／176；3 CHILD／18 HARD／8 E00／54 ROUTE／2 SLOT。
- **權缺／Stop／Resume：** Q2 managed compatibility owner／decision／deadline／undo。

#### `B5.SELECT`
- **Input／mandatory：** 每 ToolKey／Need／Slot；Requiredness／PH/W/B／版／License／lock／ABI／Native fit／替代理由／POS-NEG-EDGE-SEC／Consumer／undo。
- **前置：** B5 JOIN；2 Slot `CONTRACT-ABI`／`FHS-EXIT`。
- **首切片：** 一 Slot 的 decision。
- **完整擴展：** 全 ToolKey／Need／Slot。
- **輸出：** `WheelDecision`；`CONTRACT-ABI`／`FHS-EXIT` 兩槽。
- **Effect／Writer：** `READ/IN_MEMORY_TRANSFORM`；`[]`。 B5 唯一 Writer。
- **Consumer：** B6／B7。
- **Oracle／FirstFail：** S5 §06 SELECT；原 R17；2 WHEEL_SLOT。
- **權缺／Stop／Resume：** U04.LICENSE／ABI／CAPTURE；selected≠installed。

#### `B5.RECIPE`
- **Input／mandatory：** Hermes native Profiles／Kanban／Delegation／Swarm；AGENTS／SKILL／RoleCapsule；OpenSpec／SpecKit／Superpowers；gstack；Matt；B6 §04.EX 20 Edge。
- **前置：** B5 JOIN；B6 §04.EX 單一 20 Edge SSOT 釘 filename／SHA。
- **首切片：** 一 recipe 的 enable predicate。
- **完整擴展：** 全 recipe；逐 slot。
- **輸出：** Wheel recipe／enable predicate／ProviderOFF／HotSwap／LastGood。
- **Effect／Writer：** `READ/IN_MEMORY_TRANSFORM`；`[]`。 B5 唯一 Writer。
- **Consumer：** B6／B7。
- **Oracle／FirstFail：** S5 §06 RECIPE；原 R17；Native-first。
- **權缺／Stop／Resume：** ABI／lock 未綁；不提前安裝。

#### `B5.COMMIT`
- **Input／mandatory：** 原 Writer 綁定；只寫 `WheelAdmissionPlan.draft.md`；本輪不安裝、不啟 runtime。
- **前置：** B5 六條件；`preimage=ABSENT`；後波 probe→shadow→parity→Reader→Owner scope enable。
- **首切片：** 設計候選；不安裝。
- **完整擴展：** B2／B3 具備後完整 85／176。
- **輸出：** `WheelAdmissionPlan.draft.md`＋`DraftRef`／readback。
- **Effect／Writer：** `LOCAL_DRAFT_WRITE`；`[WheelAdmissionPlan.draft.md]`；`preimage=ABSENT`。 B5 唯一 Writer。
- **Consumer：** B6／B7／E02／E03／E05。
- **Oracle／FirstFail：** S5 §06 COMMIT；85／176。
- **權缺／Stop／Resume：** U02.READER／HOST／RIGHTS／CHANNEL；U04.LICENSE／ABI／CAPTURE。

### 9.6｜B6：七根 20 Exit、8 Port／63 欄、6 COMPAT（119／309；183 表列＋126 欄級 NEG）

#### `B6.JOIN`
- **Input／mandatory：** B4／B5 requires；B1／B3 經 B4／B5 locator observes。mandatory：`edge_ref, authority_seam, physical_status`；`slot, pin, abi, parity_expectation`。
- **前置：** B4／B5 同 tuple；observes 不升 hard。
- **首切片：** 一 Edge＋一 Port schema。
- **完整擴展：** 20 Edge／8 Port／63 欄／6 COMPAT。
- **輸出：** 同 tuple `BrownfieldFitGap`／`WheelAdmissionPlan` refs。
- **Effect／Writer：** `READ/IN_MEMORY_TRANSFORM`；`[]`。 B6 唯一 Writer（準備）。
- **Consumer：** B7／E04／E05／E08。
- **Oracle／FirstFail：** S6 §06 JOIN；119／309。
- **權缺／Stop／Resume：** U02.READER／REPO／HOST／RIGHTS／CHANNEL；U03.PHYSICAL；U04.ABI。

#### `B6.EXIT`
- **Input／mandatory：** 7 根 20 Consumer Exit；逐 EdgeID Old/NewSymbol／scope／Active×Hard×Applicable／Owner/Consumer／Q02 decision/deadline/undo。
- **前置：** B6 JOIN；原 20 Edge SSOT；不把 grep 空當 OFF。
- **首切片：** 一條有真物理鏈的 Edge。
- **完整擴展：** 20 Edge；逐 ID。
- **輸出：** `FHSConsumerExitEdge` 20 列。
- **Effect／Writer：** `READ/IN_MEMORY_TRANSFORM`；`[]`。 B6 唯一 Writer。
- **Consumer：** B7。
- **Oracle／FirstFail：** S6 §06 EXIT；20 Edge；`EXIT.GENIE.SW-01`…`SW-08` 逐 ID。
- **權缺／Stop／Resume：** U03.PHYSICAL；未知保 UNKNOWN。

#### `B6.PORT`
- **Input／mandatory：** 8 Port 63 欄六組；原 DOC14 八契約 required／type／方向／extension。
- **前置：** B6 JOIN；DOC14 schema／`$id`／Reader 未知即 `ABI_UNBOUND`。
- **首切片：** SW-01 一個 Port schema。
- **完整擴展：** 8 Port／63 欄／126 NEG／6 COMPAT。
- **輸出：** 8 Ports／63 fields／126 NEG refs／6 compatibility。
- **Effect／Writer：** `READ/IN_MEMORY_TRANSFORM`；`[]`。 B6 唯一 Writer。
- **Consumer：** B7。
- **Oracle／FirstFail：** S6 §06 PORT／PORT_FIELD；63×delete／wrong_type＝126；6 COMPAT。
- **權缺／Stop／Resume：** U04.ABI；DOC14 `$id`／schema／Reader 缺即 ABI_UNBOUND。

#### `B6.COMMIT`
- **Input／mandatory：** 只規劃 inventory→shadow→parity→原 ACK→受界 cutover→grace→OFF/rollback。
- **前置：** B6 六條件；同 HEAD／Policy／Rights／Consumer 才後波切換。
- **首切片：** 一 Edge＋一 Port 的計畫。
- **完整擴展：** 20 Edge／8 Port／63 欄／6 COMPAT。
- **輸出：** `FHSConsumerExitEdge.draft.md`；B7／E04／E05／E08 refs。
- **Effect／Writer：** `LOCAL_DRAFT_WRITE`；`[FHSConsumerExitEdge.draft.md]`；`preimage=ABSENT`。 B6 唯一 Writer。
- **Consumer：** B7／E04／E05／E08。
- **Oracle／FirstFail：** S6 §06 COMMIT；119／309。
- **權缺／Stop／Resume：** cutover 需真權；W0 不提前切換。

### 9.7｜B7：W0Handoff-TT、跨波與四 FUO（21／42；四 Outcome＋獨立 Wheel）

#### `B7.JOIN`
- **Input／mandatory：** 四 Outcome＝SourceChildLedger／BrownfieldFitGap／FHSConsumerExitEdge／受影 TT；Wheel 獨立；mandatory：`ref, digest, hold_set`。
- **前置：** B3–B6 真 ref／digest／hold_set；同候選與 scope／epoch。
- **首切片：** 一同 tuple handoff 讀回。
- **完整擴展：** 四 Outcome＋Wheel＋6 REQ10＋Q01–03＋四 FUO。
- **輸出：** `W0Handoff-TT.input_refs`／`expected_set`。
- **Effect／Writer：** `READ/IN_MEMORY_TRANSFORM`；`[]`。 B7 唯一 Writer（準備）。
- **Consumer：** B8／E01／E04／E08.PLAN。
- **Oracle／FirstFail：** S7 §06 JOIN；21／42；四 Outcome＋獨立 Wheel。
- **權缺／Stop／Resume：** U02.READER／CHANNEL；U03.DONOR。

#### `B7.WAVE`
- **Input／mandatory：** 只讀 W8M r2 六 REQ10；WaveSliceMap；Q01／Q02／Q03。
- **前置：** B7 JOIN；W8M r2 設計 pin；不等 W8 實跑。
- **首切片：** 一 REQ10 read-through。
- **完整擴展：** 六 REQ10；Q01–03。
- **輸出：** 六 REQ10 refs／WaveSliceMap／Q01–03 TT。
- **Effect／Writer：** `READ/IN_MEMORY_TRANSFORM`；`[]`。 B7 唯一 Writer。
- **Consumer：** B8／E01／E04／E08.PLAN。
- **Oracle／FirstFail：** S7 §06 WAVE；6 REQ10；Q01–03。
- **權缺／Stop／Resume：** W8 實跑未執行；W1 自身 Ready 另核。

#### `B7.FUO`
- **Input／mandatory：** 四 FUO `PH01_CORE_USABLE`／`LIVE_READ_QUALIFIED`／`ENGINEERING_QUALIFIED`／`UX_QUALIFIED` 各原 RequiredSet／Raw；Overall 另算。
- **前置：** B7 JOIN；Q03 缺 lease／rights 只 LIVE_READ_HOLD。
- **首切片：** 一 FUO 的 Expected。
- **完整擴展：** 四 FUO＋Overall。
- **輸出：** 四 FUO＋Overall `EXPECTED_NOT_OBSERVED`。
- **Effect／Writer：** `READ/IN_MEMORY_TRANSFORM`；`[]`。 B7 唯一 Writer。
- **Consumer：** B8／E01／E04／E08.PLAN。
- **Oracle／FirstFail：** S7 §06 FUO；四 FUO／Overall。
- **權缺／Stop／Resume：** lease／rights；不宣 PH01 FUO qualified。

#### `B7.COMMIT`
- **Input／mandatory：** 只寫 `W0Handoff-TT.draft.md`；B8 findings 回原 Writer 新 transaction。
- **前置：** B7 六條件；`preimage=ABSENT`；跨 session 同 pin、拒 stale。
- **首切片：** 一同 tuple handoff。
- **完整擴展：** 四 Outcome＋Wheel＋B8 回饋。
- **輸出：** `W0Handoff-TT.draft.md`＋具名 Consumer 回讀通道。
- **Effect／Writer：** `LOCAL_DRAFT_WRITE`；`[W0Handoff-TT.draft.md]`；`preimage=ABSENT`。 B7 唯一 Writer。
- **Consumer：** B8／E01／E04／E08.PLAN。
- **Oracle／FirstFail：** S7 §06 COMMIT；21／42。
- **權缺／Stop／Resume：** B8／R16；跨 session 通道。

### 9.8｜B8：獨立 Expected 與暫態 Finding（21／42；C01／F01／F02／F03／C02／A01–16）

#### `B8.EXPECTED`
- **Input／mandatory：** 父源原條文／原列；exact keys／payload／Case／edges／HARD／requiredness。
- **前置：** 讀候選前；10 Kernel 原義與全 donor 語義仍 HOLD；author projection 只比對。
- **首切片：** 一父源的 Expected。
- **完整擴展：** 全 21／42。
- **輸出：** 暫態 `ExpectedSet`＋來源／算法 digest。
- **Effect／Writer：** `SOURCE_READ`；`[]`。 B8 原 Writer（暫態）。
- **Consumer：** 原 W0 Reader；R16 未綁。
- **Oracle／FirstFail：** S8 §06 EXPECTED；21／42；C01／F01／F02／F03／C02／A01–16。
- **權缺／Stop／Resume：** 10 Kernel 原義；全 donor 語義；R16。

#### `B8.READ`
- **Input／mandatory：** B7 exact version／digest／input_refs 及五件引用。
- **前置：** 拒 stale／同名異 namespace／source／pin／subject／scope／effect／claim 變異。
- **首切片：** 一候選 readback。
- **完整擴展：** 全 21／42。
- **輸出：** 候選 bytes hash／暫態差額。
- **Effect／Writer：** `SOURCE_READ`；`[]`。 B8 原 Writer（暫態）。
- **Consumer：** 原 W0 Reader；受影 Writer。
- **Oracle／FirstFail：** S8 §06 READ；21／42。
- **權缺／Stop／Resume：** B7 真交接；R16。

#### `B8.CHECK`
- **Input／mandatory：** 固定 pin→subject/scope→claim→effect→sets/Case；C01 四變異；F01 三案；F02 126 dispatch；F03 單 SSOT；C02 R/P/M。
- **前置：** Expected 先於 observed；baseline 先成立；NEG 不證 POS。
- **首切片：** 一合法 baseline＋一 mutation。
- **完整擴展：** 全 21／42。
- **輸出：** 暫態 `AuthorReadback`／`FindingSet`。
- **Effect／Writer：** `SOURCE_READ`；`[]`。 B8 原 Writer（暫態）。
- **Consumer：** 原 W0 Reader；R16。
- **Oracle／FirstFail：** S8 §06 CHECK；C01／F01／F02／F03／C02／A01–16。
- **權缺／Stop／Resume：** R16 未綁；10 Kernel 原義。

#### `B8.RETURN`
- **Input／mandatory：** 具名 finding／FirstFail／候選 digest／最小 change cone。
- **前置：** 不改 B7；同 scope／hash／FirstFail 無 delta 即 PARK。
- **首切片：** 一 finding 回送。
- **完整擴展：** 全 finding；下一交易。
- **輸出：** 只暫態回送；不改 B7。
- **Effect／Writer：** `SOURCE_READ`；`[]`。 B8 原 Writer（暫態）。
- **Consumer：** 原 W0／Closeout Reader、受影唯一 Writer。
- **Oracle／FirstFail：** S8 §06 RETURN；21／42。
- **權缺／Stop／Resume：** R16 未簽；不代 A5。

## 10｜T1–T4 高層 TODO（可動態調整，不是四道門）

| TODO | 最小有效進展 | 停止／下一步 |
|---|---|---|
| T1 現地核收＋部署 | 一次核原入口／採納／原件／候選／真 W／rights／在途／attempts；合法重用與接線 | 不止於 STATUS；真合法部分立即動手；缺件只停受影 |
| T2 真讀取／語義／最小 receiver | 原 B1／B2 真四 Op；R3 真入站；B3 具權恢復才真 in-memory；B4／B5／B7 最小 receiver | 真 POS／NEG／Consumer；首切片後擴原必要集合；不等 B1 全接受才 B2 |
| T3 B4–8 必要成果 | 真 JOIN／FIT／AUTH／SELECT／RECIPE／EXIT／PORT／WAVE／FUO／EXPECTED／READ／CHECK／RETURN 與五 COMMIT | 原 inputs／rights／Writer 適用才執行；不提前後波效果 |
| T4 真驗證／結案交接 | 以 OVQP 原 Case／Oracle、真證據、Consumer、獨立接受、W0 七件、合法交付 | 真接受才 COMPLETE；缺則 PARTIAL／HOLD＋Resume |

## 11｜HARNESS LOOP

```text
核當期原證／真准入
  → 直接實作原 Op
  → 真合法 POS＋獨立 Expected／原特異 NEG
  → first_fail／root cause／受影 scope
  → 原額度內最小修補（最多 2 次實質不同）
  → 受影重驗
  → 真 Consumer／獨立核證
  → 接受退出或具名 HOLD／PARK
```

首次未執行的必要義務不能以 change cone 省略；已接受且同 scope 真未受影直接承接。普通編輯／工具選擇／重排不製造新 finding。原 TQAEP／原工單／attempts 足以記錄，不另建 ledger 系統。

## 12｜W0 真完成七件與結案

1. 原 B0～B8 所有當期必要義務接受（B0 歷史 scope 可承接）。
2. 四 Outcome：`SourceChildLedger`、`BrownfieldFitGap`、`FHSConsumerExitEdge`、受影 TT。
3. 獨立 `WheelAdmissionPlan`。
4. B7 `W0Handoff-TT`。
5. B8 `AuthorReadback`／`FindingSet`。
6. 適用原 Reader／R16。
7. 同候選原 raw、合法交付、W1 真讀回。

缺一即 `W0_PARTIAL/HOLD`，不以已設計後波、Goal done 或 4,447 數量替代。W0 真完成才在同一 W0-MP 成熟原 W0M ORSP／RECP／OVQP、原 B0／B1 CLOSEOUT／HANDOFF、LastGood、真未決；不再造另一份 W0M PD。

**CLOSEOUT／HANDOFF：** 只由 E4 真結果生成；本包不預造。必要欄：原 scope／active version／actual state／candidate／raw／receipt／未決 finding／attempts／Owner／Resume／每原 Reader／pre／post／Undo／LastGood／獨立判定／真 Consumer／W0 七件／合法交付與發布分帳。

## 13｜本輪停止點

本檔是 E4 施工控制，不是本輪 E3 執行命令。本輪不呼叫任何產品、不測試、不開窗、不復工 B3、不重跑 B0、不改產品 active。文件交付與受界採納完成即停。
