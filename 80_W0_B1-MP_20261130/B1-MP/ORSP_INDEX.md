# ORSP_INDEX｜SST_PLP_PH01_W0_B1-MP 全量可施工合同索引

> 版本：`2026-11-30_r2_CODEX_FINAL`；角色：W0M／原 S1–S8 的薄精確索引與 32 Op 可施工合同。  
> 法位：以原 S1–S8、W4 §05–07、A4、原採納為最高精確來源；本索引固定合同、欄位、效果、Writer／Reader／Oracle／FirstFail 與原位，不重抄 12.55 MB payload。  
> 覆蓋：32 Op、2,165 Unit／4,447 Case、15 requires＋2 observes、5 個獨立 COMMIT、B1 EDGE/SEC 9、B6 183＋126。  
> 狀態：`DOCUMENT_ADOPTED_BOUNDED`（文件 scope）；`PRODUCT_ACTUAL=NOT_EXECUTED`；`FIN_ORDER=DENY`；B3 產品效果 `R-12 HOLD`。

## 0｜使用規則

1. 由 §3 選定原 BID／Op，讀該 Op 的 InputRef、mandatory、前置、算法、輸出、Effect／Writer、Consumer、Oracle、首切片、完整擴展、權缺。
2. 由 [`OVQP/EVIDENCE/UNIT_CASE_MAP_B1-B3.md`](OVQP/EVIDENCE/UNIT_CASE_MAP_B1-B3.md) 或 [`OVQP/EVIDENCE/UNIT_CASE_MAP_B4-B8.md`](OVQP/EVIDENCE/UNIT_CASE_MAP_B4-B8.md) 取得 `unit_id／full key／UNIT_BEGIN span／CaseID／case table line`。
3. 以該定位回原 S1–S8 的 §04.OPS、§05 Unit JSON、§06 Case 表，讀原 `original_source_ref／direct_parent_ref／direct_clause_sha／payload_sha／case_ids／oracle_ref／source_payload／resolved_source_ref`；B3 另讀 `procedure`。
4. `Owner／Reader／requiredness／polarity／scope／effect／Oracle／FirstFail` 不從本索引推導；它們在原 Unit JSON 與原 Case 表第 3–8 欄原位。
5. 原 full key 不截斷、不用尾碼 join；原 CaseID 不重編；原 FirstFail 不改名。
6. 本索引的 32 Op 合同是「可施工導航＋原欄位合同」，不是第二 PD、第二 Oracle、第二 Writer 或新 wire；任何與原 S1–S8 衝突，以原條文與原採納為準，並依 §10 走原 A5／A6／CR。

## 1｜12 個 ORSP 責任域（不是 12 道門）

| 責任域 | 本包落地 | 精確主權／入口 |
|---|---|---|
| Mission Intent | PH01 唯一 MVP、原六維、單一外部 Goal、B1–8 內部責任 | W4 §01.1–01.2；A4 NF01；G4 §07.1 |
| Outcome | 四 Outcome＋獨立 Wheel＋B7/B8；真 W1 readback；不預填完成 | W4 §01.3／§08.2；G4 §11.4 |
| Scope／Exclusions | 原 effect／Writer／不提前金融／後 PH；B3 HOLD；B0 只承接 | W4 §01.6–8／§05–06；A4 原十二紅線 |
| Deliverable | 逐原 32 Op／單一原出站；typed IO／ref／digest／hold_set；原 Consumer | §3；S1–S8 §04 |
| Functional／Behavioral | 每 full key、source_row、span、payload、三軸、Requiredness／Polarity、Case／NEG／exception | S1–S8 §05–06；`UNIT_CASE_MAP_*` |
| Quality Attributes | 原安全、parity、必要時間／預算／Stop／Resume；不另造全波 performance gate | W4 §02.3–02.4／§03–04；各 S §08 |
| Safety／Security | 原十二紅線、真 rights、same handle、one writer、UNKNOWN、`FIN_ORDER=DENY` | A4；W4 §03.8／§06.11–12 |
| Environment／ABI | 7 HardRoot／20 Edge／8 Port／63 欄／2 Slot／6 COMPAT；原 schema `$id`／Reader | W4 §03.5–6／§04.1–5；S6 |
| Operational Outcome | document ready ≠ effect ready ≠ accepted；E4 真 callable／Consumer | W4 §05.4；各 S §08；R72／R73 |
| Acceptance Criteria | 同唯一 AcceptanceBasis、原 2,165／4,447＋附加安全；不重寫 Oracle | W4 §07；S1–S8 §06；`OVQP/README.md` |
| Testability | 原合法 baseline、原 mutation、exact FirstFail／arms／Reader、雙來源 V&V、原 TQAEP／evidence | W4 §07；各 S §06；B8 合同 |
| Source／Change | 附錄 A–C／原入口／採納／LastGood、原權位、原 DMP／CR、真 Change Cone | `README.md` §4；`OVQP/EVIDENCE_INDEX.md` |

## 2｜身份、法位與不可縮減分母

| 項 | 值 |
|---|---|
| 外部 label | `SST-PLP-PH01-W0-B1-MP`（描述性） |
| PH／OriginalWave | PH01；`P1-W00M` |
| 原產品 Subject | 依各 Op；B0 wire `SST/SQS-THC/PH01/E00`；WaveMasterHandoff `SST/PH01/E00` |
| 原 BID | B1–B8；32 Op；2,165 Unit；4,447 Case |
| 額外安全 | B1 EDGE/SEC 9；B6 126 欄級 NEG；B2 40 作者限定詞；B3 44 具名 NEG；B8 C01／F01／F02／F03／C02／A01–16 |
| 交易 | 5 個獨立 COMMIT：B3、B4、B5、B6、B7 各一檔 |
| 原 DAG | 15 requires＋2 observes |
| 原 Writer | 各 BID 唯一 Writer；B1／B2／B8 `WriteSet=[]`；B3–B7 準備 `[]`，COMMIT 才一檔 |
| 原 Reader／Oracle | 各原 S §06／§08；本包不重寫 |
| 產品狀態 | `NOT_EXECUTED`；B3 `R-12 HOLD`；B1 live submit `DENY` |

**原共規與保護集合（原位引用，不重寫）：** 17 Protected；28 共規；24 主寫 Child＝B0 1＋B3 11＋B4 9＋B5 3；6 read-through（W8M REQ10）；五 Kernel；五金融窄腰；68 嵌套 PH01 Child；12 WorkSurface；16F／18REQ／18CAP／21Skill。以上以 W4 §01–03 原表為準；本包只固定責任與導航，不改原義、不新增第六 Kernel 或第二 Writer。

**原 canonical／ABI／真相依（原位引用）：** 原 PLP-09 canonical Writer／Reader／Compiler、DOC14 `$id`／Reader、真 P0／`source_manifest`、W8M REQ10 read-through、原 canonical PI／PD／ECP／TQAEP 均依 W4 原位引用；本包不重造、不替代、不以候選改原義。`source_manifest` `2012a28f630f4e28d60309de0bb5734ce138b18c677445a475c670f1d9f4245e` 仍 `UNVERIFIED`，只阻真相依 scope，不冒 verified。

**不可縮減：** 不以 29/60 冒 B1 接受；不以 2,766/164 冒 B2 當期接受；不以 688/42/22 冒 B3 752；不以 6/29（35 入站列）冒 B4 136；不以 selected 冒 B5 installed／verified；不以 W0 計畫冒 B6 切換；不以交接文字冒 B7 接收；不以作者自驗冒 B8 R16。

## 3｜32 Op 全量可施工合同

> 每個 Op 是「原合同的可施工展開」，不是新規格。`Effect／WriteSet` 以原 BID 為單位；B3–B7 的準備階段一律 `[]`，只有各自 COMMIT 才一檔。所有 `preimage` 除 COMMIT 外為 `N/A`。原欄位名、CaseID、FirstFail 以 S1–S8 原位為準；本節列出的欄位是必要導航，不是替代原 payload。

### 3.1｜B1：固定 Repo、BASE、FDA、ROOTS
**原分母：** 30 Unit／60 Case；EDGE/SEC 9 另計。  
**原檔：** S1 r7（`28437e1b…`）；§04.OPS L344–544；§05 L545–2197；§06 L2198–2781；§08 L2823–2877。

#### `B1.REPO`
| 合同欄 | 實質內容 |
|---|---|
| InputRef／mandatory | B0→B1 `SourceReadSet/2`；授權 RepoRoot；固定 commit／tree／blob／path。mandatory：`source_ref, sha, authority, acl_epoch, rights_epoch`（epoch 欄必存在，可依原政策 null）。 |
| 前置 | 原 B1 活動 SPEC；真 RepoRoot／remote／local HEAD 分欄；當期讀權；不 checkout／fetch／import 未知碼。 |
| 算法 | (1) 綁定授權 RepoRoot，核 owner/name、remote HEAD、branch protection、local HEAD/dirty/NON_GIT。 (2) 只執行 `rev-parse`／`ls-tree`／`cat-file` 類唯讀探查；不以工作樹狀態冒充固定 commit。 (3) 逐 target 固定 commit／tree／blob／path；remote-observed 與 local-unknown 分欄；缺身份即 typed missing。 (4) 輸出四 mandatory；任何 remote≠local 或 dirty 只隔離受影 target，不擴張成整批 HOLD。 |
| 輸出 | `RepoReadSet.commit`／`path`／`blob`／`missing`；remote 與 local 分欄。 |
| Effect／WriteSet／Writer | `SOURCE_READ`；`WriteSet=[]`；`preimage=N/A`。 B1 原 Writer（唯讀）。 |
| Consumer／readback | B4 原 Reader（四 mandatory）；B6 只經 B4 observes。 |
| Oracle／Case family | S1 §06 REPO／BASE 家族；F01 三 declared locator、F02 allow-list 四測試讀權；原 18 BASE NEG 不代所有 arm。 |
| 首切片 | 一條具身份 tracked BASE（優先 BASE-001；實際以當期合法原件為準）→ B4 獨立 Expected／readback。 |
| 完整擴展 | 18 BASE＋5 Kernel＋7 FDA＋7 HardRoot／20 Edge；逐原 key／Case／FirstFail。 |
| 權缺／Stop／Resume | F01 BASE-009/017 三 locator；11 個無身份 BASE POS；F02 BASE-018 allow-list 外與 FDA 四測試讀權。缺權只停受影 POS。 |
| 原位 | `S1 r7` §04.OPS L344–544；§05 L545–2197；§06 L2198–2781；§08 L2823–2877；逐 Unit／Case 由 `UNIT_CASE_MAP_*` 回開。 |

#### `B1.BASE`
| 合同欄 | 實質內容 |
|---|---|
| InputRef／mandatory | 18 BASE＋5 Kernel 原 declared path；固定 blob；原 AST symbol／span。mandatory 同 B1→B4 四欄。 |
| 前置 | 原 B1 SPEC；真 RepoRoot；AST parser 不 import；當期讀權。 |
| 算法 | (1) 按每原路徑取固定 blob，AST parse、不 import、不執行。 (2) 列 declared／remote／local／symbol／span／來源原 NEG；remote 存在不代表 local 可用。 (3) 5 Kernel 原符號與 10 作者細規分帳；作者細規未 ratified 只列候選。 (4) 輸出 `CommitPathSpan`；缺 path／blob／symbol 逐項 typed missing。 |
| 輸出 | `CommitPathSpan`：path／blob／symbol／span／declared／remote／local／missing。 |
| Effect／WriteSet／Writer | `SOURCE_READ`；`WriteSet=[]`；`preimage=N/A`。 B1 原 Writer（唯讀）。 |
| Consumer／readback | B4 `RepoReadSet` 四 mandatory；B6 observes。 |
| Oracle／Case family | S1 §06 BASE 18＋KERNEL 5；F04 五 Kernel／十作者細規／五 NEG；`KERNEL_FINANCE_ABI_DRIFT` 等原 FirstFail。 |
| 首切片 | BASE-001 單一 tracked path＋原 POS／NEG。 |
| 完整擴展 | 18 BASE＋5 Kernel；逐 BASE／KERNEL Unit 與 Case。 |
| 權缺／Stop／Resume | F04 五 Kernel 原 Oracle／十作者細規／SECOND_WRITER；未 ratified 只 SOURCE_BOUND。 |
| 原位 | `S1 r7` §04.OPS L344–544；§05 L545–2197；§06 L2198–2781；§08 L2823–2877；逐 Unit／Case 由 `UNIT_CASE_MAP_*` 回開。 |

#### `B1.FDA`
| 合同欄 | 實質內容 |
|---|---|
| InputRef／mandatory | FDA guide 原碼列；7 槽×5 action classes；`GUI ACK≠SimFill≠BrokerFact`。 |
| 前置 | FDA-XQ-R13 真 typed artifact／slot-action M:N；FDA 四測試讀權；live submit 永 DENY。 |
| 算法 | (1) 從原 guide 取 7 槽與 5 action classes，建立 M:N 映射，不強制一對一。 (2) `watch_ui／radar_signal／xs_compile／xs_backtest／at_simulated_order／broker_external_event_read／broker_live_submit` 分型。 (3) GUI ACK、SimFill、BrokerFact 三分，不以一者代另二者。 (4) `broker_live_submit` 只保留 DENY_INVARIANT，不產生 allowed-effect POS。 |
| 輸出 | 7 Slot／action-class 來源與 lease／raw 缺件；FDA typed M:N。 |
| Effect／WriteSet／Writer | `SOURCE_READ`；`WriteSet=[]`。 B1 原 Writer（唯讀）。 |
| Consumer／readback | B4 原 Reader；B6 FDA 槽。 |
| Oracle／Case family | S1 §06 FDA 7 槽；F03 7×5 M:N／12 模擬／2 常數案；live submit 永 DENY。 |
| 首切片 | `watch_ui` 唯讀槽＋原 action class。 |
| 完整擴展 | 7 槽×5 action；逐 Case；live submit 只 DENY。 |
| 權缺／Stop／Resume | F03 原 artefact／typed schema／policy／reader；12 模擬＋2 常數案。 |
| 原位 | `S1 r7` §04.OPS L344–544；§05 L545–2197；§06 L2198–2781；§08 L2823–2877；逐 Unit／Case 由 `UNIT_CASE_MAP_*` 回開。 |

#### `B1.ROOTS`
| 合同欄 | 實質內容 |
|---|---|
| InputRef／mandatory | 7 HardRoot／20 Edge；逐 config／import／AST／alias／env／exec／runtime 同 HEAD。 |
| 前置 | 原 B1 SPEC；真 RepoRoot；不運行未知碼。 |
| 算法 | (1) 對 7 HardRoot 逐 consumer chain 找 config／import／AST／alias／env／exec／runtime。 (2) 靜態未見只記 UNKNOWN，不以 grep 空證 OFF。 (3) 20 Edge 逐 ID 保原 scope／Owner／Consumer；缺 physical chain 即 UNKNOWN。 (4) 輸出 `UnknownPhysicalEdgeSet.scope/head/evidence/missing`。 |
| 輸出 | `UnknownPhysicalEdgeSet`：scope／head／evidence／missing。 |
| Effect／WriteSet／Writer | `SOURCE_READ`；`WriteSet=[]`。 B1 原 Writer（唯讀）。 |
| Consumer／readback | B4；B6 經 B4 observes。 |
| Oracle／Case family | S1 §06 ROOTS；F05 B4 最小真 receiver；7 根／20 Edge。 |
| 首切片 | 一條 HardRoot 的 config→import→runtime 靜態鏈。 |
| 完整擴展 | 7 根／20 Edge 全量；逐 Edge 證據。 |
| 權缺／Stop／Resume | F05 真 B4 receiver；缺合法 tracked BASE＋目標 NEG 只停受影。 |
| 原位 | `S1 r7` §04.OPS L344–544；§05 L545–2197；§06 L2198–2781；§08 L2823–2877；逐 Unit／Case 由 `UNIT_CASE_MAP_*` 回開。 |

### 3.2｜B2：四 Q、HARD、metadata、真接收
**原分母：** 1465 Unit／2930 Case；80 non-Q／40 限定詞／20 ROUTE。  
**原檔：** S2 r7（`acd32823…`）；§04.OPS L315–467；§05 L468–105019；§06 L105020–131457；§08 L131492–131546。

#### `B2.QROWS`
| 合同欄 | 實質內容 |
|---|---|
| InputRef／mandatory | 四 Q 全列；namespace＋carrier_SHA＋原 full key＋source_row；原欄序。mandatory：`tool_key, source_row, requiredness`。 |
| 前置 | B2 r7 parser／metadata／tqaep；原 Q1–Q4；原 B0→B2 入站。 |
| 算法 | (1) 以 namespace＋carrier_SHA＋full key＋source_row 識別，不截斷、不用尾碼 join。 (2) 按原欄序保存 JSON payload；獨立重算 Q1=440／Q2=513／Q3=378／Q4=54。 (3) 1,385 是四表列數，不是唯一工具數；Q4 不覆 Q1 HARD。 (4) 輸出 `ToolReadSet`；缺 source_row 保 typed missing，不補 0。 |
| 輸出 | `ToolReadSet.tool_key`／`source_row`／`requiredness`／`payload`。 |
| Effect／WriteSet／Writer | `SOURCE_READ`；`WriteSet=[]`。 B2 原 Writer（唯讀）。 |
| Consumer／readback | B3 三 mandatory；B5 含 metadata／missing。 |
| Oracle／Case family | S2 §06 Q1–Q4；80 non-Q；40 限定詞；原 2,930 Case。 |
| 首切片 | 一列具權 Q＋一 HARD 原 POS／NEG → B3 三欄 receiver。 |
| 完整擴展 | 1,465／2,930；Q 1,385＋80 non-Q。 |
| 權缺／Stop／Resume | 80 non-Q source_row；40 作者限定詞 `AUTHOR_QUALIFIER_UNRATIFIED`；6 E00 Oracle。 |
| 原位 | `S2 r7` §04.OPS L315–467；§05 L468–105019；§06 L105020–131457；§08 L131492–131546；逐 Unit／Case 由 `UNIT_CASE_MAP_*` 回開。 |

#### `B2.HARD`
| 合同欄 | 實質內容 |
|---|---|
| InputRef／mandatory | 18 HARD／9 PH01／8 E00 TECH／54 TECH route；原適用 PH/W/B。 |
| 前置 | B2 r7；原 HARD 表；不因未安裝降級。 |
| 算法 | (1) 分 18 原 HARD、9 PH01、8 E00、54 ROUTE；原適用性不降級。 (2) 差異送 B5，不自行准入；Q4 不覆蓋 Q1 HARD。 (3) 20 ROUTE observed `ROUTE_REQUIREDNESS_DRIFT_DENY` 與原 `TOOL_REQUIREDNESS_HOLD` 分帳，交原 Writer／R17。 (4) 輸出 `RequirednessDelta`。 |
| 輸出 | `RequirednessDelta.original`／`observed`／`missing`／`affected_scope`。 |
| Effect／WriteSet／Writer | `SOURCE_READ`；`WriteSet=[]`。 B2 原 Writer（唯讀）。 |
| Consumer／readback | B3／B5 各原 mandatory。 |
| Oracle／Case family | S2 §06 HARD 18／E00 8／ROUTE 54；9 HARD inner/outer；20 ROUTE FirstFail。 |
| 首切片 | 一 HARD 原合法 POS／NEG。 |
| 完整擴展 | 80 non-Q；18＋9＋8＋54。 |
| 權缺／Stop／Resume | 20 ROUTE drift 具名裁決；18 HARD 原 Oracle。 |
| 原位 | `S2 r7` §04.OPS L315–467；§05 L468–105019；§06 L105020–131457；§08 L131492–131546；逐 Unit／Case 由 `UNIT_CASE_MAP_*` 回開。 |

#### `B2.META`
| 合同欄 | 實質內容 |
|---|---|
| InputRef／mandatory | 逐 ToolKey 的 version／tag／commit／License／相容性／lock／功能原文；raw hash 與日期分欄。mandatory：`tool_key, source_row, metadata, missing`。 |
| 前置 | B2 r7 metadata；官方 artifact／License；pin mismatch 不採用。 |
| 算法 | (1) 依工具名固定 version／tag／commit；取官方 artifact／License／相容性／lock／功能原文。 (2) 原始 HTTP raw hash 與發布／擷取日期分欄。 (3) 遺失或 pin mismatch 不採用；方法／SKILL／RoleID 不假裝 binary。 (4) 輸出 `WheelMetadataRef`。 |
| 輸出 | `WheelMetadataRef.version`／`license`／`abi`／`lock`／`first_probe`／`TT`。 |
| Effect／WriteSet／Writer | `SOURCE_READ`；`WriteSet=[]`。 B2 原 Writer（唯讀）。 |
| Consumer／readback | B5 選型；B3 不消費 metadata。 |
| Oracle／Case family | S2 §06 META；原 License／lock／pin。 |
| 首切片 | 一 ToolKey 的官方 metadata。 |
| 完整擴展 | 全 ToolKey；逐 metadata。 |
| 權缺／Stop／Resume | License／ABI 未綁即 typed missing；不以名稱補。 |
| 原位 | `S2 r7` §04.OPS L315–467；§05 L468–105019；§06 L105020–131457；§08 L131492–131546；逐 Unit／Case 由 `UNIT_CASE_MAP_*` 回開。 |

#### `B2.RETURN`
| 合同欄 | 實質內容 |
|---|---|
| InputRef／mandatory | 同 session 或原合法通道；大型 Q 原列只存配對附錄一份。 |
| 前置 | B2 r7；原合法通道；producer filter≠ACK。 |
| 算法 | (1) 回 `ToolReadSet` → B3／B5；正文逐 key 保 op／Case。 (2) 大型 Q 原列本次只在配對附錄存一份，不重複散布。 (3) 接收者只取自身 mandatory；不以過濾摘要代 ACK。 (4) 輸出不可變 ToolReadSet refs。 |
| 輸出 | 不可變 `ToolReadSet` refs；B3／B5 各自 receiver。 |
| Effect／WriteSet／Writer | `SOURCE_READ`；`WriteSet=[]`。 B2 原 Writer（唯讀）。 |
| Consumer／readback | B3／B5 真 receiver。 |
| Oracle／Case family | S2 §06 RETURN；原 13 欄接收。 |
| 首切片 | 一 Q 的 B3 receiver＋一 HARD 的 B5 receiver。 |
| 完整擴展 | 全 ToolReadSet；逐 receiver。 |
| 權缺／Stop／Resume | producer filter 不是 ACK；缺真 receiver 只停受影。 |
| 原位 | `S2 r7` §04.OPS L315–467；§05 L468–105019；§06 L105020–131457；§08 L131492–131546；逐 Unit／Case 由 `UNIT_CASE_MAP_*` 回開。 |

### 3.3｜B3：JOIN／CHILD／ROUTE／COMMIT
**原分母：** 365 Unit／752 Case；44 NEG；R-12 停工。  
**原檔：** S3 r7（`c1c9c532…`）；§04.OPS L267–408；§05 L409–11145；§06 L11146–11921；§08 L11940–11983。

#### `B3.JOIN`
| 合同欄 | 實質內容 |
|---|---|
| InputRef／mandatory | B0→B3 `SourceReadSet/2`（`source_ref, sha, authority, missing`＋R/P/M）；B2→B3 `ToolReadSet`（`tool_key, source_row, requiredness`）。 |
| 前置 | R-12 未解前只合法 DEV／fixture／receiver；新 B3 SPEC A5／A6＋新授權＋reconcile 才真 in-memory。 |
| 算法 | (1) 同 tuple 合流；逐 mandatory 驗 source_manifest／scope／epoch／Reader。 (2) typed missing 可作合法 Draft，不當 ReadyAtom。 (3) Q4 不覆 Q1；B2 producer filter 不是 ACK。 (4) 輸出同 pin `SourceReadSet`／`ToolReadSet`。 |
| 輸出 | 同 pin `SourceReadSet`／`ToolReadSet` refs。 |
| Effect／WriteSet／Writer | `READ/IN_MEMORY_TRANSFORM`；`WriteSet=[]`。 B3 唯一 Writer（準備階段唯讀）。 |
| Consumer／readback | B4／B5／B7。 |
| Oracle／Case family | S3 §06 JOIN；44 NEG；R-12。 |
| 首切片 | 一原 key 的 B0／B2 合流（不持久化）。 |
| 完整擴展 | 365 keys；逐 mandatory。 |
| 權缺／Stop／Resume | R-12 三前置；缺新授權只做 DEV。 |
| 原位 | `S3 r7` §04.OPS L267–408；§05 L409–11145；§06 L11146–11921；§08 L11940–11983；逐 Unit／Case 由 `UNIT_CASE_MAP_*` 回開。 |

#### `B3.CHILD`
| 合同欄 | 實質內容 |
|---|---|
| InputRef／mandatory | 11 主寫；REQ01 十欄與 REQ12-02 分開；92 DOC→81 H1→90 Child；17 Protected。 |
| 前置 | B3 JOIN 成立；原 Source／PH00 Reader；Owner／requiredness／polarity 原值。 |
| 算法 | (1) REQ01 十欄與 REQ12-02 分別處理，不合併。 (2) 92 DOC→81 H1→90 Child 每 ID 帶原欄／NEG／Owner／Consumer。 (3) 17 Protected 不漏；各有／分別／對應拆開，不以父 PASS 遮子項。 (4) 輸出 `SourceChildLedger` child／source／expected-set／route／disposition。 |
| 輸出 | `SourceChildLedger`：child／source／expected-set／route／disposition。 |
| Effect／WriteSet／Writer | `READ/IN_MEMORY_TRANSFORM`；`[]`。 B3 唯一 Writer。 |
| Consumer／readback | B4／B5／B7。 |
| Oracle／Case family | S3 §06 CHILD／PROTECTED；11 CHILD／92 DOC／81 H1／90 CHILD_ROUTE／17 Protected。 |
| 首切片 | 一 Child 的完整欄＋原 NEG。 |
| 完整擴展 | 11／92／81／90／17。 |
| 權缺／Stop／Resume | 62 DOC／10 heading；22/92 child；183/273 owner；`AUTHOR:TRACE_ORPHAN`／`NEG_MISSING`／`CHILD_RULE_HOLD`。 |
| 原位 | `S3 r7` §04.OPS L267–408；§05 L409–11145；§06 L11146–11921；§08 L11940–11983；逐 Unit／Case 由 `UNIT_CASE_MAP_*` 回開。 |

#### `B3.ROUTE`
| 合同欄 | 實質內容 |
|---|---|
| InputRef／mandatory | 16F／18REQ／18CAP／21Skill；按 PH/W/B；非本 B 主寫只 `ROUTE_OUT`。 |
| 前置 | B3 JOIN；原 Source；缺 donor 保 HOLD。 |
| 算法 | (1) 16F／18REQ／18CAP／21Skill 各原義按 PH/W/B 路由。 (2) 非本 B 主寫只 `ROUTE_OUT`；缺 donor 原義保 HOLD。 (3) S1–S5／F14.MIN_STOP 與 FULL_DURABLE 分開。 (4) 輸出唯一來源／ExpectedSet snapshot 與受影 TT。 |
| 輸出 | 唯一來源／`ExpectedSet` snapshot；受影 TT。 |
| Effect／WriteSet／Writer | `READ/IN_MEMORY_TRANSFORM`；`[]`。 B3 唯一 Writer。 |
| Consumer／readback | B4／B5／B7。 |
| Oracle／Case family | S3 §06 ROUTE；44 NEG（33 結構／11 內容）；F14.MIN_STOP≠FULL_DURABLE。 |
| 首切片 | 一 route 的 disposition＋原 NEG。 |
| 完整擴展 | 16F／18REQ／18CAP／21Skill。 |
| 權缺／Stop／Resume | 缺 donor 保 HOLD；不改 `DIRECT_CLAUSE_SHA_MISMATCH`。 |
| 原位 | `S3 r7` §04.OPS L267–408；§05 L409–11145；§06 L11146–11921；§08 L11940–11983；逐 Unit／Case 由 `UNIT_CASE_MAP_*` 回開。 |

#### `B3.COMMIT`
| 合同欄 | 實質內容 |
|---|---|
| InputRef／mandatory | 完整候選先於記憶體驗 key／payload／逆 trace；原 Writer 受界提交一次。 |
| 前置 | B3 六條件：原有效 SPEC；真 Writer；當次 `LOCAL_DRAFT_WRITE`；具權 OutputRoot／containment／ACL／獨占建立；同候選 input digest；`preimage=ABSENT`。 |
| 算法 | (1) 在記憶體完成 key／payload／逆 trace 自檢。 (2) 原 Writer 綁定後，只在具權 OutputRoot 寫 `SourceChildLedger.draft.md` 一次。 (3) postimage／raw hash／readback／真 Consumer 同 tuple。 (4) 不得寫 `.tmp`／lock／sidecar 或第二產品檔；既有同名檔不 overwrite／delete。 |
| 輸出 | `SourceChildLedger.draft.md`＋`DraftRef`／readback。 |
| Effect／WriteSet／Writer | `LOCAL_DRAFT_WRITE`；`[SourceChildLedger.draft.md]`；`preimage=ABSENT`。 B3 唯一 Writer。 |
| Consumer／readback | B4／B5／B7 原 mandatory。 |
| Oracle／Case family | S3 §06 COMMIT；原 44 NEG；R-12 三前置。 |
| 首切片 | 首切片不佔正式檔位；R-12 未解不 COMMIT。 |
| 完整擴展 | R-12 解除後一次完整原允許集合。 |
| 權缺／Stop／Resume | R-12；兩份 29,624B 歷史 draft／舊 JSON／process／handle／pre／post／rights reconcile。 |
| 原位 | `S3 r7` §04.OPS L267–408；§05 L409–11145；§06 L11146–11921；§08 L11940–11983；逐 Unit／Case 由 `UNIT_CASE_MAP_*` 回開。 |

### 3.4｜B4：BrownfieldFitGap
**原分母：** 59 Unit／136 Case；8 kind 實測；W4 文字稱 9。  
**原檔：** S4 r4（`15a74095…`）；§04.OPS L162–270；§05 L346–2206；§06 L2207–2366；§08 L2385–2431。

#### `B4.JOIN`
| 合同欄 | 實質內容 |
|---|---|
| InputRef／mandatory | B1 `RepoReadSet`＋B3 `SourceChildLedger` 同 tuple。mandatory：`commit, path, blob, missing`；`atom, owner, scope, source_sha`。 |
| 前置 | B1／B3 同候選；Repo 未綁只記 affected unknown。 |
| 算法 | (1) 只消費同 tuple B1 RepoReadSet 與 B3 Ledger。 (2) Repo 未綁只記 affected unknown；固定遠端 bytes 不冒 local HEAD。 (3) 輸出原 Repo／Ledger refs／hold_set。 (4) 不以名稱或 KEEP 代真 parity。 |
| 輸出 | 原 Repo／Ledger refs／`hold_set`。 |
| Effect／WriteSet／Writer | `READ/IN_MEMORY_TRANSFORM`；`[]`。 B4 唯一 Writer（準備階段）。 |
| Consumer／readback | B6／B7／E04／E05。 |
| Oracle／Case family | S4 §06 JOIN；59/136。 |
| 首切片 | 一 tracked BASE＋一 Child＋authority seam。 |
| 完整擴展 | 59 Unit／136 Case。 |
| 權缺／Stop／Resume | U02.READER／REPO／HOST／RIGHTS／CHANNEL；U03.DONOR／KERNEL／PHYSICAL。 |
| 原位 | `S4 r4` §04.OPS L162–270；§05 L346–2206；§06 L2207–2366；§08 L2385–2431；逐 Unit／Case 由 `UNIT_CASE_MAP_*` 回開。 |

#### `B4.FIT`
| 合同欄 | 實質內容 |
|---|---|
| InputRef／mandatory | 9 主寫＋18 BASE；REQ06 六＋REQ18 三；5 Kernel。 |
| 前置 | B4 JOIN；原 enum `KEEP/ADAPT/DEFER/HOLD`；18 BASE 原 path／測試／Consumer。 |
| 算法 | (1) REQ06 六＋REQ18 三逐欄判 `KEEP/ADAPT/DEFER/HOLD`。 (2) 18 BASE 保原 path／測試／Consumer；5 Kernel 原符號與 10 作者規則分帳。 (3) 不以畫圖／方法替原 HARD；不以 AST PASS 充原義批准。 (4) 輸出 `BrownfieldFitGap` 逐項功能／delta／POS／NEG。 |
| 輸出 | `BrownfieldFitGap`：逐項原功能、delta、POS／NEG。 |
| Effect／WriteSet／Writer | `READ/IN_MEMORY_TRANSFORM`；`[]`。 B4 唯一 Writer。 |
| Consumer／readback | B6／B7。 |
| Oracle／Case family | S4 §06 FIT；9 CHILD／18 BASE／5 KERNEL／7 FDA／6 PROTECTED／2 RECOVERY／5 SEAM／7 AUTHORITY。 |
| 首切片 | 一 Child 的 FIT POS＋原 NEG。 |
| 完整擴展 | 9／18／5／7／6／2／5／7。 |
| 權缺／Stop／Resume | W4 文字稱 9 kind、實測 8 kind；以原 JSON 為準，不新增種別。 |
| 原位 | `S4 r4` §04.OPS L162–270；§05 L346–2206；§06 L2207–2366；§08 L2385–2431；逐 Unit／Case 由 `UNIT_CASE_MAP_*` 回開。 |

#### `B4.AUTH`
| 合同欄 | 實質內容 |
|---|---|
| InputRef／mandatory | 5 Kernel 與 5 金融窄腰；R00／R09／Policy／Issuer；7 FDA／CH59。 |
| 前置 | B4 JOIN；原 authority seam；Human OWNER 唯一、技術 principal 分離。 |
| 算法 | (1) 區分五 Kernel 和五金融窄腰，不互代。 (2) 保原 R00／R09／Policy／Issuer；原政策要兩人則 HOLD，不捏第二人。 (3) 七 FDA 槽／CH59 逐條；不搶 B6 Exit Writer。 (4) 輸出 `AuthorityMap`／scope／rights／NEG／B6 edge_ref。 |
| 輸出 | `AuthorityMap`／scope／rights／NEG／B6 `edge_ref`。 |
| Effect／WriteSet／Writer | `READ/IN_MEMORY_TRANSFORM`；`[]`。 B4 唯一 Writer。 |
| Consumer／readback | B6／B7。 |
| Oracle／Case family | S4 §06 AUTH；R00／R09／Policy／Issuer；7 FDA；CH59。 |
| 首切片 | 一 authority seam 的原 POS／NEG。 |
| 完整擴展 | 5 Kernel／5 窄腰／7 FDA／CH59。 |
| 權缺／Stop／Resume | 原 Reader 未綁只停受影；不代簽、不造 Grant。 |
| 原位 | `S4 r4` §04.OPS L162–270；§05 L346–2206；§06 L2207–2366；§08 L2385–2431；逐 Unit／Case 由 `UNIT_CASE_MAP_*` 回開。 |

#### `B4.COMMIT`
| 合同欄 | 實質內容 |
|---|---|
| InputRef／mandatory | 原 Writer 綁定；Consumer 以精確 SHA 讀回；5 Kernel 需原 Owner 逐作者細規核可。 |
| 前置 | B4 六條件；`preimage=ABSENT`；原 enum。 |
| 算法 | (1) 原 Writer 綁定後只寫 `BrownfieldFitGap.draft.md` 一檔。 (2) Consumer 用精確 SHA 讀回；5 Kernel 需原 Owner 逐作者細規核可。 (3) 不以 AST PASS 充原義批准；不搶 B6 Writer。 (4) postimage／raw hash／readback 同 tuple。 |
| 輸出 | `BrownfieldFitGap.draft.md`＋`DraftRef`／readback。 |
| Effect／WriteSet／Writer | `LOCAL_DRAFT_WRITE`；`[BrownfieldFitGap.draft.md]`；`preimage=ABSENT`。 B4 唯一 Writer。 |
| Consumer／readback | B6／B7／E04／E05。 |
| Oracle／Case family | S4 §06 COMMIT；原 59／136。 |
| 首切片 | FIT／AUTH 首切片後不佔正式檔位。 |
| 完整擴展 | 完整 59／136；5 Kernel 核可後。 |
| 權缺／Stop／Resume | U02／U03；5 Kernel 原 Owner 核可。 |
| 原位 | `S4 r4` §04.OPS L162–270；§05 L346–2206；§06 L2207–2366；§08 L2385–2431；逐 Unit／Case 由 `UNIT_CASE_MAP_*` 回開。 |

### 3.5｜B5：WheelAdmissionPlan
**原分母：** 85 Unit／176 Case；5 kind 實測；W4 文字稱 6。  
**原檔：** S5 r4（`4c8af9a9…`）；§04.OPS L162–302；§05 L303–2862；§06 L2863–3064；§07.1 L3079–3127；§08 L3128–3173。

#### `B5.JOIN`
| 合同欄 | 實質內容 |
|---|---|
| InputRef／mandatory | B2 `ToolReadSet`＋B3 `SourceChildLedger`；REQ15 三 Child；Q1 440／Q2 513／Q3 378；Q4 54。mandatory：`tool_key, source_row, metadata, missing`；`atom, requiredness, owner`。 |
| 前置 | B2／B3 同 scope／pin；Q4 不覆 HARD。 |
| 算法 | (1) 依 B2 ToolReadSet＋B3 Ledger 驗同 scope／pin。 (2) REQ15 三 Child 分別核 Q1=440／Q2=513／Q3=378，不互補分母。 (3) Q4 54 不是 HARD 覆蓋權。 (4) 輸出三 Child／Requiredness／來源鍵。 |
| 輸出 | 三 Child／Requiredness／來源鍵。 |
| Effect／WriteSet／Writer | `READ/IN_MEMORY_TRANSFORM`；`[]`。 B5 唯一 Writer（準備）。 |
| Consumer／readback | B6／B7／E02／E03／E05。 |
| Oracle／Case family | S5 §06 JOIN；85／176；3 CHILD／18 HARD／8 E00／54 ROUTE／2 SLOT。 |
| 首切片 | 一 Need／ToolKey／Slot。 |
| 完整擴展 | 85 Unit／176 Case。 |
| 權缺／Stop／Resume | Q2 managed compatibility owner／decision／deadline／undo。 |
| 原位 | `S5 r4` §04.OPS L162–302；§05 L303–2862；§06 L2863–3064；§07.1 L3079–3127；§08 L3128–3173；逐 Unit／Case 由 `UNIT_CASE_MAP_*` 回開。 |

#### `B5.SELECT`
| 合同欄 | 實質內容 |
|---|---|
| InputRef／mandatory | 每 ToolKey／Need／Slot；Requiredness／PH/W/B／版／License／lock／ABI／Native fit／替代理由／POS-NEG-EDGE-SEC／Consumer／undo。 |
| 前置 | B5 JOIN；2 Slot `CONTRACT-ABI`／`FHS-EXIT`。 |
| 算法 | (1) 逐 ToolKey／Need／Slot 寫 selected_design／Requiredness／PH/W/B。 (2) 核具名版／License／lock／ABI／Native fit／替代理由。 (3) 列功能 POS／NEG／EDGE／SEC、Consumer 與 undo；未知欄明示 TT，不變 optional。 (4) 輸出 `WheelDecision`；selected≠installed。 |
| 輸出 | `WheelDecision`；`CONTRACT-ABI`／`FHS-EXIT` 兩槽。 |
| Effect／WriteSet／Writer | `READ/IN_MEMORY_TRANSFORM`；`[]`。 B5 唯一 Writer。 |
| Consumer／readback | B6／B7。 |
| Oracle／Case family | S5 §06 SELECT；原 R17；2 WHEEL_SLOT。 |
| 首切片 | 一 Slot 的 decision。 |
| 完整擴展 | 全 ToolKey／Need／Slot。 |
| 權缺／Stop／Resume | U04.LICENSE／ABI／CAPTURE；selected≠installed。 |
| 原位 | `S5 r4` §04.OPS L162–302；§05 L303–2862；§06 L2863–3064；§07.1 L3079–3127；§08 L3128–3173；逐 Unit／Case 由 `UNIT_CASE_MAP_*` 回開。 |

#### `B5.RECIPE`
| 合同欄 | 實質內容 |
|---|---|
| InputRef／mandatory | Hermes native Profiles／Kanban／Delegation／Swarm；AGENTS／SKILL／RoleCapsule；OpenSpec／SpecKit／Superpowers；gstack；Matt；B6 §04.EX 20 Edge。 |
| 前置 | B5 JOIN；B6 §04.EX 單一 20 Edge SSOT 釘 filename／SHA。 |
| 算法 | (1) Hermes native Profiles／Kanban／Delegation／Swarm 優先。 (2) AGENTS／SKILL／RoleCapsule 只文件 adapter；OpenSpec／SpecKit／Superpowers optional-disabled；gstack NOFIT；Matt reference-only。 (3) B6 §04.EX 20 Edge 單一 SSOT 釘 filename／SHA 引用，B5 不重造。 (4) 輸出 Wheel recipe／enable predicate／ProviderOFF／HotSwap／LastGood。 |
| 輸出 | Wheel recipe／enable predicate／ProviderOFF／HotSwap／LastGood。 |
| Effect／WriteSet／Writer | `READ/IN_MEMORY_TRANSFORM`；`[]`。 B5 唯一 Writer。 |
| Consumer／readback | B6／B7。 |
| Oracle／Case family | S5 §06 RECIPE；原 R17；Native-first。 |
| 首切片 | 一 recipe 的 enable predicate。 |
| 完整擴展 | 全 recipe；逐 slot。 |
| 權缺／Stop／Resume | ABI／lock 未綁；不提前安裝。 |
| 原位 | `S5 r4` §04.OPS L162–302；§05 L303–2862；§06 L2863–3064；§07.1 L3079–3127；§08 L3128–3173；逐 Unit／Case 由 `UNIT_CASE_MAP_*` 回開。 |

#### `B5.COMMIT`
| 合同欄 | 實質內容 |
|---|---|
| InputRef／mandatory | 原 Writer 綁定；只寫 `WheelAdmissionPlan.draft.md`；本輪不安裝、不啟 runtime。 |
| 前置 | B5 六條件；`preimage=ABSENT`；後波 probe→shadow→parity→Reader→Owner scope enable。 |
| 算法 | (1) 原 Writer 綁定後只寫 `WheelAdmissionPlan.draft.md`。 (2) 本輪不安裝、不啟 runtime。 (3) 後波同原權限與 artifact lock 先 probe→shadow→function parity→原 Reader→Owner scope enable。 (4) 任何 unknown 停受影功能；postimage／readback 同 tuple。 |
| 輸出 | `WheelAdmissionPlan.draft.md`＋`DraftRef`／readback。 |
| Effect／WriteSet／Writer | `LOCAL_DRAFT_WRITE`；`[WheelAdmissionPlan.draft.md]`；`preimage=ABSENT`。 B5 唯一 Writer。 |
| Consumer／readback | B6／B7／E02／E03／E05。 |
| Oracle／Case family | S5 §06 COMMIT；85／176。 |
| 首切片 | 設計候選；不安裝。 |
| 完整擴展 | B2／B3 具備後完整 85／176。 |
| 權缺／Stop／Resume | U02.READER／HOST／RIGHTS／CHANNEL；U04.LICENSE／ABI／CAPTURE。 |
| 原位 | `S5 r4` §04.OPS L162–302；§05 L303–2862；§06 L2863–3064；§07.1 L3079–3127；§08 L3128–3173；逐 Unit／Case 由 `UNIT_CASE_MAP_*` 回開。 |

### 3.6｜B6：七根 20 Exit、8 Port／63 欄、6 COMPAT
**原分母：** 119 Unit／309 Case；183 表列＋126 欄級 NEG。  
**原檔：** S6 r4（`bab32ae4…`）；§04.OPS L161–269；§04.S L270–786；§05 L787–4379；§06 L4380–4712；§08 L4731–4777。

#### `B6.JOIN`
| 合同欄 | 實質內容 |
|---|---|
| InputRef／mandatory | B4／B5 requires；B1／B3 經 B4／B5 locator observes。mandatory：`edge_ref, authority_seam, physical_status`；`slot, pin, abi, parity_expectation`。 |
| 前置 | B4／B5 同 tuple；observes 不升 hard。 |
| 算法 | (1) 只把 B4／B5 作 requires；B1／B3 經 B4／B5 locator observes。 (2) 驗 edge_ref／authority_seam／physical_status／slot／pin／abi／parity_expectation。 (3) 缺 observes 不阻 requires 已具的操作。 (4) 輸出同 tuple refs。 |
| 輸出 | 同 tuple `BrownfieldFitGap`／`WheelAdmissionPlan` refs。 |
| Effect／WriteSet／Writer | `READ/IN_MEMORY_TRANSFORM`；`[]`。 B6 唯一 Writer（準備）。 |
| Consumer／readback | B7／E04／E05／E08。 |
| Oracle／Case family | S6 §06 JOIN；119／309。 |
| 首切片 | 一 Edge＋一 Port schema。 |
| 完整擴展 | 20 Edge／8 Port／63 欄／6 COMPAT。 |
| 權缺／Stop／Resume | U02.READER／REPO／HOST／RIGHTS／CHANNEL；U03.PHYSICAL；U04.ABI。 |
| 原位 | `S6 r4` §04.OPS L161–269；§04.S L270–786；§05 L787–4379；§06 L4380–4712；§08 L4731–4777；逐 Unit／Case 由 `UNIT_CASE_MAP_*` 回開。 |

#### `B6.EXIT`
| 合同欄 | 實質內容 |
|---|---|
| InputRef／mandatory | 7 根 20 Consumer Exit；逐 EdgeID Old/NewSymbol／scope／Active×Hard×Applicable／Owner/Consumer／Q02 decision/deadline/undo。 |
| 前置 | B6 JOIN；原 20 Edge SSOT；不把 grep 空當 OFF。 |
| 算法 | (1) 逐 EdgeID 寫 Old/NewSymbol、scope、Active×Hard×Applicable。 (2) 寫原 Owner／Consumer、Q02 decision／deadline／undo。 (3) unknown 原鏈保 unknown；不移 Policy／Issuer。 (4) 輸出 `FHSConsumerExitEdge` 20 列；W0 不切換。 |
| 輸出 | `FHSConsumerExitEdge` 20 列。 |
| Effect／WriteSet／Writer | `READ/IN_MEMORY_TRANSFORM`；`[]`。 B6 唯一 Writer。 |
| Consumer／readback | B7。 |
| Oracle／Case family | S6 §06 EXIT；20 Edge；`EXIT.GENIE.SW-01`…`SW-08` 逐 ID。 |
| 首切片 | 一條有真物理鏈的 Edge。 |
| 完整擴展 | 20 Edge；逐 ID。 |
| 權缺／Stop／Resume | U03.PHYSICAL；未知保 UNKNOWN。 |
| 原位 | `S6 r4` §04.OPS L161–269；§04.S L270–786；§05 L787–4379；§06 L4380–4712；§08 L4731–4777；逐 Unit／Case 由 `UNIT_CASE_MAP_*` 回開。 |

#### `B6.PORT`
| 合同欄 | 實質內容 |
|---|---|
| InputRef／mandatory | 8 Port 63 欄六組；原 DOC14 八契約 required／type／方向／extension。 |
| 前置 | B6 JOIN；DOC14 schema／`$id`／Reader 未知即 `ABI_UNBOUND`。 |
| 算法 | (1) 以原 DOC14 八契約抽 required／type／方向／合法 extension。 (2) 63 欄逐一設 delete／wrong_type 126 原 Case；schema 未知先 ABI_UNBOUND。 (3) 六 SQS×GENIE 組逐對驗 ProviderOFF／parity；七 FDA 槽分型。 (4) 輸出 8 Ports／63 fields／126 NEG refs／6 compatibility。 |
| 輸出 | 8 Ports／63 fields／126 NEG refs／6 compatibility。 |
| Effect／WriteSet／Writer | `READ/IN_MEMORY_TRANSFORM`；`[]`。 B6 唯一 Writer。 |
| Consumer／readback | B7。 |
| Oracle／Case family | S6 §06 PORT／PORT_FIELD；63×delete／wrong_type＝126；6 COMPAT。 |
| 首切片 | SW-01 一個 Port schema。 |
| 完整擴展 | 8 Port／63 欄／126 NEG／6 COMPAT。 |
| 權缺／Stop／Resume | U04.ABI；DOC14 `$id`／schema／Reader 缺即 ABI_UNBOUND。 |
| 原位 | `S6 r4` §04.OPS L161–269；§04.S L270–786；§05 L787–4379；§06 L4380–4712；§08 L4731–4777；逐 Unit／Case 由 `UNIT_CASE_MAP_*` 回開。 |

#### `B6.COMMIT`
| 合同欄 | 實質內容 |
|---|---|
| InputRef／mandatory | 只規劃 inventory→shadow→parity→原 ACK→受界 cutover→grace→OFF/rollback。 |
| 前置 | B6 六條件；同 HEAD／Policy／Rights／Consumer 才後波切換。 |
| 算法 | (1) 只規劃 inventory→shadow→parity→原 ACK→受界 cutover→grace→OFF/rollback。 (2) 同 HEAD／Policy／Rights／Consumer 均核實才後波切換。 (3) 本輪只由原 Writer 綁後寫 `FHSConsumerExitEdge.draft.md`。 (4) W0 只出計畫，不切換、不宣 parity。 |
| 輸出 | `FHSConsumerExitEdge.draft.md`；B7／E04／E05／E08 refs。 |
| Effect／WriteSet／Writer | `LOCAL_DRAFT_WRITE`；`[FHSConsumerExitEdge.draft.md]`；`preimage=ABSENT`。 B6 唯一 Writer。 |
| Consumer／readback | B7／E04／E05／E08。 |
| Oracle／Case family | S6 §06 COMMIT；119／309。 |
| 首切片 | 一 Edge＋一 Port 的計畫。 |
| 完整擴展 | 20 Edge／8 Port／63 欄／6 COMPAT。 |
| 權缺／Stop／Resume | cutover 需真權；W0 不提前切換。 |
| 原位 | `S6 r4` §04.OPS L161–269；§04.S L270–786；§05 L787–4379；§06 L4380–4712；§08 L4731–4777；逐 Unit／Case 由 `UNIT_CASE_MAP_*` 回開。 |

### 3.7｜B7：W0Handoff-TT、跨波與四 FUO
**原分母：** 21 Unit／42 Case；四 Outcome＋獨立 Wheel。  
**原檔：** S7 r4（`a78f3dc3…`）；§04.OPS L162–281；§05 L282–984；§06 L985–1050；§08 L1069–1110。

#### `B7.JOIN`
| 合同欄 | 實質內容 |
|---|---|
| InputRef／mandatory | 四 Outcome＝SourceChildLedger／BrownfieldFitGap／FHSConsumerExitEdge／受影 TT；Wheel 獨立；mandatory：`ref, digest, hold_set`。 |
| 前置 | B3–B6 真 ref／digest／hold_set；同候選與 scope／epoch。 |
| 算法 | (1) 四 Outcome 合流；Wheel 獨立引用，不吞入或漏引。 (2) 逐 ref／digest／hold_set，同候選與 scope／epoch。 (3) 輸出 `W0Handoff-TT.input_refs`／`expected_set`。 (4) 不以交接文字／聊天 ACK 代接收。 |
| 輸出 | `W0Handoff-TT.input_refs`／`expected_set`。 |
| Effect／WriteSet／Writer | `READ/IN_MEMORY_TRANSFORM`；`[]`。 B7 唯一 Writer（準備）。 |
| Consumer／readback | B8／E01／E04／E08.PLAN。 |
| Oracle／Case family | S7 §06 JOIN；21／42；四 Outcome＋獨立 Wheel。 |
| 首切片 | 一同 tuple handoff 讀回。 |
| 完整擴展 | 四 Outcome＋Wheel＋6 REQ10＋Q01–03＋四 FUO。 |
| 權缺／Stop／Resume | U02.READER／CHANNEL；U03.DONOR。 |
| 原位 | `S7 r4` §04.OPS L162–281；§05 L282–984；§06 L985–1050；§08 L1069–1110；逐 Unit／Case 由 `UNIT_CASE_MAP_*` 回開。 |

#### `B7.WAVE`
| 合同欄 | 實質內容 |
|---|---|
| InputRef／mandatory | 只讀 W8M r2 六 REQ10；WaveSliceMap；Q01／Q02／Q03。 |
| 前置 | B7 JOIN；W8M r2 設計 pin；不等 W8 實跑。 |
| 算法 | (1) 只讀 W8M r2 六 REQ10；WaveSliceMap 與 handoff-only。 (2) Q01 提案／Q02 OWNER_PENDING scoped deadline 與 undo／Q03 三條件未批。 (3) Q03 缺 lease／rights 只 `LIVE_READ_HOLD`，不阻 Replay／E08.PLAN。 (4) 輸出六 REQ10 refs／WaveSliceMap／Q01–03 TT。 |
| 輸出 | 六 REQ10 refs／WaveSliceMap／Q01–03 TT。 |
| Effect／WriteSet／Writer | `READ/IN_MEMORY_TRANSFORM`；`[]`。 B7 唯一 Writer。 |
| Consumer／readback | B8／E01／E04／E08.PLAN。 |
| Oracle／Case family | S7 §06 WAVE；6 REQ10；Q01–03。 |
| 首切片 | 一 REQ10 read-through。 |
| 完整擴展 | 六 REQ10；Q01–03。 |
| 權缺／Stop／Resume | W8 實跑未執行；W1 自身 Ready 另核。 |
| 原位 | `S7 r4` §04.OPS L162–281；§05 L282–984；§06 L985–1050；§08 L1069–1110；逐 Unit／Case 由 `UNIT_CASE_MAP_*` 回開。 |

#### `B7.FUO`
| 合同欄 | 實質內容 |
|---|---|
| InputRef／mandatory | 四 FUO `PH01_CORE_USABLE`／`LIVE_READ_QUALIFIED`／`ENGINEERING_QUALIFIED`／`UX_QUALIFIED` 各原 RequiredSet／Raw；Overall 另算。 |
| 前置 | B7 JOIN；Q03 缺 lease／rights 只 LIVE_READ_HOLD。 |
| 算法 | (1) 四 FUO 各原 RequiredSet／Raw，Overall 另算。 (2) Q03 缺 lease／rights 只 `LIVE_READ_HOLD`，不阻 Replay／E08.PLAN。 (3) `F14.MIN_STOP` 不等 `FULL_DURABLE`。 (4) 輸出四 FUO＋Overall `EXPECTED_NOT_OBSERVED`，不自簽。 |
| 輸出 | 四 FUO＋Overall `EXPECTED_NOT_OBSERVED`。 |
| Effect／WriteSet／Writer | `READ/IN_MEMORY_TRANSFORM`；`[]`。 B7 唯一 Writer。 |
| Consumer／readback | B8／E01／E04／E08.PLAN。 |
| Oracle／Case family | S7 §06 FUO；四 FUO／Overall。 |
| 首切片 | 一 FUO 的 Expected。 |
| 完整擴展 | 四 FUO＋Overall。 |
| 權缺／Stop／Resume | lease／rights；不宣 PH01 FUO qualified。 |
| 原位 | `S7 r4` §04.OPS L162–281；§05 L282–984；§06 L985–1050；§08 L1069–1110；逐 Unit／Case 由 `UNIT_CASE_MAP_*` 回開。 |

#### `B7.COMMIT`
| 合同欄 | 實質內容 |
|---|---|
| InputRef／mandatory | 只寫 `W0Handoff-TT.draft.md`；B8 findings 回原 Writer 新 transaction。 |
| 前置 | B7 六條件；`preimage=ABSENT`；跨 session 同 pin、拒 stale。 |
| 算法 | (1) 原 Writer 綁定後只寫 `W0Handoff-TT.draft.md`。 (2) B8 findings 回唯一原 Writer 新 transaction，B7 再讀新 input digest 出新版。 (3) 不原地改上游；跨 session 無通道重開同 pin，拒 stale。 (4) postimage／readback／Consumer 同 tuple。 |
| 輸出 | `W0Handoff-TT.draft.md`＋具名 Consumer 回讀通道。 |
| Effect／WriteSet／Writer | `LOCAL_DRAFT_WRITE`；`[W0Handoff-TT.draft.md]`；`preimage=ABSENT`。 B7 唯一 Writer。 |
| Consumer／readback | B8／E01／E04／E08.PLAN。 |
| Oracle／Case family | S7 §06 COMMIT；21／42。 |
| 首切片 | 一同 tuple handoff。 |
| 完整擴展 | 四 Outcome＋Wheel＋B8 回饋。 |
| 權缺／Stop／Resume | B8／R16；跨 session 通道。 |
| 原位 | `S7 r4` §04.OPS L162–281；§05 L282–984；§06 L985–1050；§08 L1069–1110；逐 Unit／Case 由 `UNIT_CASE_MAP_*` 回開。 |

### 3.8｜B8：獨立 Expected 與暫態 Finding
**原分母：** 21 Unit／42 Case；C01／F01／F02／F03／C02／A01–16。  
**原檔：** S8 r4（`fdd364a7…`）；§04.OPS L162–279；§05 L280–933；§06 L934–999；§08 L1018–1054。

#### `B8.EXPECTED`
| 合同欄 | 實質內容 |
|---|---|
| InputRef／mandatory | 父源原條文／原列；exact keys／payload／Case／edges／HARD／requiredness。 |
| 前置 | 讀候選前；10 Kernel 原義與全 donor 語義仍 HOLD；author projection 只比對。 |
| 算法 | (1) 在讀候選前，由父源獨立導出 exact keys／payload／Case／edges／HARD／requiredness。 (2) 10 Kernel 原義與全 donor 語義仍 HOLD。 (3) author projection 只作比對，不當 Expected。 (4) 輸出暫態 ExpectedSet＋來源／算法 digest。 |
| 輸出 | 暫態 `ExpectedSet`＋來源／算法 digest。 |
| Effect／WriteSet／Writer | `SOURCE_READ`；`[]`。 B8 原 Writer（暫態）。 |
| Consumer／readback | 原 W0 Reader；R16 未綁。 |
| Oracle／Case family | S8 §06 EXPECTED；21／42；C01／F01／F02／F03／C02／A01–16。 |
| 首切片 | 一父源的 Expected。 |
| 完整擴展 | 全 21／42。 |
| 權缺／Stop／Resume | 10 Kernel 原義；全 donor 語義；R16。 |
| 原位 | `S8 r4` §04.OPS L162–279；§05 L280–933；§06 L934–999；§08 L1018–1054；逐 Unit／Case 由 `UNIT_CASE_MAP_*` 回開。 |

#### `B8.READ`
| 合同欄 | 實質內容 |
|---|---|
| InputRef／mandatory | B7 exact version／digest／input_refs 及五件引用。 |
| 前置 | 拒 stale／同名異 namespace／source／pin／subject／scope／effect／claim 變異。 |
| 算法 | (1) 只讀 B7 exact version／digest／input_refs 及所引用五件原候選。 (2) 拒 stale／同名異 namespace／source／pin／subject／scope／effect／claim 變異。 (3) 記候選 bytes hash／暫態差額；不自己寫 Ledger／Finding 檔。 (4) 不以 observed 反推 Expected。 |
| 輸出 | 候選 bytes hash／暫態差額。 |
| Effect／WriteSet／Writer | `SOURCE_READ`；`[]`。 B8 原 Writer（暫態）。 |
| Consumer／readback | 原 W0 Reader；受影 Writer。 |
| Oracle／Case family | S8 §06 READ；21／42。 |
| 首切片 | 一候選 readback。 |
| 完整擴展 | 全 21／42。 |
| 權缺／Stop／Resume | B7 真交接；R16。 |
| 原位 | `S8 r4` §04.OPS L162–279；§05 L280–933；§06 L934–999；§08 L1018–1054；逐 Unit／Case 由 `UNIT_CASE_MAP_*` 回開。 |

#### `B8.CHECK`
| 合同欄 | 實質內容 |
|---|---|
| InputRef／mandatory | 固定 pin→subject/scope→claim→effect→sets/Case；C01 四變異；F01 三案；F02 126 dispatch；F03 單 SSOT；C02 R/P/M。 |
| 前置 | Expected 先於 observed；baseline 先成立；NEG 不證 POS。 |
| 算法 | (1) 固定 pin→subject/scope→claim→effect→sets/Case 順序。 (2) C01 四變異各用同有效 baseline；F01 三案／F02 126 dispatch／F03 單 SSOT／C02 R/P/M。 (3) baseline 先成立；NEG 不證 POS；作者測試不是 R16。 (4) 輸出暫態 `AuthorReadback`／`FindingSet`（Expected／Observed 分欄）。 |
| 輸出 | 暫態 `AuthorReadback`／`FindingSet`。 |
| Effect／WriteSet／Writer | `SOURCE_READ`；`[]`。 B8 原 Writer（暫態）。 |
| Consumer／readback | 原 W0 Reader；R16。 |
| Oracle／Case family | S8 §06 CHECK；C01／F01／F02／F03／C02／A01–16。 |
| 首切片 | 一合法 baseline＋一 mutation。 |
| 完整擴展 | 全 21／42。 |
| 權缺／Stop／Resume | R16 未綁；10 Kernel 原義。 |
| 原位 | `S8 r4` §04.OPS L162–279；§05 L280–933；§06 L934–999；§08 L1018–1054；逐 Unit／Case 由 `UNIT_CASE_MAP_*` 回開。 |

#### `B8.RETURN`
| 合同欄 | 實質內容 |
|---|---|
| InputRef／mandatory | 具名 finding／FirstFail／候選 digest／最小 change cone。 |
| 前置 | 不改 B7；同 scope／hash／FirstFail 無 delta 即 PARK。 |
| 算法 | (1) 具名 finding／FirstFail／候選 digest／最小 change cone 回原 Writer。 (2) 不改 B7；下一候選新 digest 再核。 (3) 同 scope／hash／FirstFail 無 delta 即 PARK。 (4) 只暫態回送；產品 `WriteSet=[]`。 |
| 輸出 | 只暫態回送；不改 B7。 |
| Effect／WriteSet／Writer | `SOURCE_READ`；`[]`。 B8 原 Writer（暫態）。 |
| Consumer／readback | 原 W0／Closeout Reader、受影唯一 Writer。 |
| Oracle／Case family | S8 §06 RETURN；21／42。 |
| 首切片 | 一 finding 回送。 |
| 完整擴展 | 全 finding；下一交易。 |
| 權缺／Stop／Resume | R16 未簽；不代 A5。 |
| 原位 | `S8 r4` §04.OPS L162–279；§05 L280–933；§06 L934–999；§08 L1018–1054；逐 Unit／Case 由 `UNIT_CASE_MAP_*` 回開。 |

## 4｜原 15 requires＋2 observes（精確保留）

| # | Producer → Consumer | Type | InputRef | 原 mandatory fields | 失敗模式 |
|---:|---|---|---|---|---|
| 1 | B0 → B1 | requires | `SourceReadSet/2` | complete v2 envelope；`source_ref, sha, authority, acl_epoch, rights_epoch`；epoch 可 null 而欄必存在 | 缺 envelope／authority／epoch 欄；caller 自授權 |
| 2 | B0 → B2 | requires | `SourceReadSet/2` | complete v2；`source_ref, sha, authority, acl_epoch, rights_epoch`；B2 Q Requiredness 自己獨立 | 以 B2 Q 反推 B0 R；以 filter 代 ACK |
| 3 | B0 → B3 | requires | `SourceReadSet/2` | complete v2；`source_ref, sha, authority, missing`；原 R/P/M 與每源 metadata | 缺 R/P/M；以 missing 當完整 |
| 4 | B1 → B4 | requires | `RepoReadSet` | `commit, path, blob, missing` | remote 冒 local；缺 blob |
| 5 | B1 → B6 | observes | `B4.RepoReadSetRef` | `locator` | 升 hard；缺 observes 阻 requires |
| 6 | B2 → B3 | requires | `ToolReadSet` | `tool_key, source_row, requiredness` | 以 metadata 代 requiredness；補 0 |
| 7 | B2 → B5 | requires | `ToolReadSet` | `tool_key, source_row, metadata, missing` | 以 Q 列數代工具數 |
| 8 | B3 → B4 | requires | `SourceChildLedger` | `atom, owner, scope, source_sha` | owner role token 當 actual owner |
| 9 | B3 → B5 | requires | `SourceChildLedger` | `atom, requiredness, owner` | Q4 覆 Q1；互補分母 |
| 10 | B3 → B6 | observes | `B4/B5.SourceChildLedgerRef` | `locator` | 升 hard；以 B3 直接 require B6 |
| 11 | B3 → B7 | requires | `SourceChildLedger` | `ref, digest, hold_set` | 以首切片代 365；缺 hold_set |
| 12 | B4 → B6 | requires | `BrownfieldFitGap` | `edge_ref, authority_seam, physical_status` | KEEP 名稱代 parity；缺 physical |
| 13 | B4 → B7 | requires | `BrownfieldFitGap` | `ref, digest, hold_set` | 空 diff 代完整 |
| 14 | B5 → B6 | requires | `WheelAdmissionPlan` | `slot, pin, abi, parity_expectation` | selected 冒 installed |
| 15 | B5 → B7 | requires | `WheelAdmissionPlan` | `ref, digest, hold_set` | 吞 Wheel 入四 Outcome |
| 16 | B6 → B7 | requires | `FHSConsumerExitEdge` | `edge_ref, digest, hold_set` | grep 空冒 OFF；B0 OFF 替 20 邊 |
| 17 | B7 → B8 | requires | `W0Handoff-TT` | `input_refs, expected_set, version, digest` | 交接文字／聊天 ACK 代接收 |

**DAG 裁適：** B1／B2 可並行；不新增 B1→B2、B1→B3；B3 只 B0／B2 requires 且 R-12 恢復；B4／B5 各真 requires 具備即可各自推進；B5 對 B6 §04.EX 是設計引用，非反向 gate；B8 回 Writer 是下一 transaction。合法兄弟及下游 receiver DEV 可獨立進展；首切片不代完整適用集合。

## 5｜四 Ready 與狀態分離

| 狀態 | 原必要事實 | 不可推出 |
|---|---|---|
| ReadyDraft | 具權設計 scope、原 pin 或合法 typed missing、無 integrity 錯 | 不授 COMMIT／世界效果 |
| ReadyAtom | 當前 exact key、mandatory、requiredness／polarity、Owner／Oracle／原源齊 | SOURCE_BOUND≠Atom；父 PASS 不遮子 |
| ReadyExecute | 自身活動 SPEC＋真 requires＋原 callable＋當期 rights／Host／Repo／preimage／effect 授權 | B0_COMPLETE、B1-MP 文件 done 皆不推出 |
| ReadyAccept | 同 subject／scope／Host／candidate／input／output／rights、原 POS／NEG／Reader／raw | 只可送接受，非已 Accepted |

原 SPEC／active、DEV candidate、OPS actual、TQAEP、獨立 acceptance、Consumer、distribution／readback、Wave accepted／ready 分帳；不新增狀態服務。

## 6｜5 個獨立 COMMIT、原 Writer、WriteSet 與 Undo

| BID | Effect | 產品 WriteSet／preimage | 唯一輸出 | 原 Writer | 主要 Consumer | Undo |
|---|---|---|---|---|---|---|
| B1 | `SOURCE_READ` | `[]`／N/A | RepoReadSet／CommitPathSpan／FDA／UnknownPhysicalEdgeSet | B1 原 Writer | B4；B6 observes | 無來源 undo |
| B2 | `SOURCE_READ` | `[]`／N/A | ToolReadSet／RequirednessDelta／WheelMetadataRef | B2 原 Writer | B3／B5 | 無來源 undo |
| B3 | 準備 `[]`；COMMIT `LOCAL_DRAFT_WRITE` | `[SourceChildLedger.draft.md]`／ABSENT | `SourceChildLedger.draft.md` | B3 唯一 Writer | B4／B5／B7 | 同 root／path／sha＋撤回權 |
| B4 | 準備 `[]`；COMMIT `LOCAL_DRAFT_WRITE` | `[BrownfieldFitGap.draft.md]`／ABSENT | `BrownfieldFitGap.draft.md` | B4 唯一 Writer | B6／B7／E04／E05 | 同上 |
| B5 | 準備 `[]`；COMMIT `LOCAL_DRAFT_WRITE` | `[WheelAdmissionPlan.draft.md]`／ABSENT | `WheelAdmissionPlan.draft.md` | B5 唯一 Writer | B6／B7／E02／E03／E05 | 同上 |
| B6 | 準備 `[]`；COMMIT `LOCAL_DRAFT_WRITE` | `[FHSConsumerExitEdge.draft.md]`／ABSENT | `FHSConsumerExitEdge.draft.md` | B6 唯一 Writer | B7／E04／E05／E08 | 同上 |
| B7 | 準備 `[]`；COMMIT `LOCAL_DRAFT_WRITE` | `[W0Handoff-TT.draft.md]`／ABSENT | `W0Handoff-TT.draft.md` | B7 唯一 Writer | B8／E01／E04／E08.PLAN | 同上 |
| B8 | `SOURCE_READ` | `[]`／N/A | 暫態 AuthorReadback／FindingSet | B8 原 Writer（暫態） | 原 W0／Closeout Reader、受影 Writer | 無產品檔 |

**COMMIT 六條件：** 原有效 SPEC；真 Writer；當次具權 `LOCAL_DRAFT_WRITE`；具權 OutputRoot／containment／ACL／真獨占建立；同候選 input digest；`preimage=ABSENT`；postimage／sha／readback／真 Consumer 同 tuple。不得寫 `.tmp`／lock／sidecar 或第二產品檔；既有同名檔不得 overwrite／delete；UNKNOWN 先 reconcile；Undo 只撤本候選同 root／path／sha 且另具撤回權。

## 7｜逐 BID 原分母、kind 與額外義務

| BID | Unit／Case | 原 kind（實測 Unit 數） | 額外義務／不可漏 |
|---|---:|---|---|
| B1 | 30／60 | BASE 18、KERNEL 5、FDA 7 | EDGE/SEC 9 另計；18 BASE NEG；5 Kernel 10 作者細規；7 FDA×5 action；F01–F06 |
| B2 | 1,465／2,930 | HARD 18、E00_TECH 8、TECH_ROUTE 54、Q_SOURCE_ROW 1,385 | Q1 440／Q2 513／Q3 378／Q4 54；80 non-Q；40 作者限定詞；20 ROUTE；6 E00 Oracle；9 HARD inner/outer |
| B3 | 365／752 | CHILD 11、DOC_BRIDGE 92、H1_ROUTE 81、CHILD_ROUTE 90、BEHAVIOR_ROUTE 73、PROTECTED 11、RECOVERY 2、AUTHORITY_SEAM 5 | 44 NEG（33 結構／11 內容）；62 DOC／10 heading；22/92 child；183/273 owner；`AUTHOR:TRACE_ORPHAN`／`NEG_MISSING`／`CHILD_RULE_HOLD` |
| B4 | 59／136 | CHILD 9、BASE 18、KERNEL 5、FDA 7、PROTECTED 6、RECOVERY 2、AUTHORITY_SEAM 5、AUTHORITY 7 | 原 enum `KEEP/ADAPT/DEFER/HOLD`；R00／R09／Policy／Issuer；9 主寫（REQ06 六＋REQ18 三）；W4 文字稱 9 kind、實測 8，按原 JSON |
| B5 | 85／176 | CHILD 3、HARD 18、E00_TECH 8、TECH_ROUTE 54、WHEEL_SLOT 2 | REQ15 三 Child；Q2 managed compatibility owner／decision／deadline／undo；selected≠installed；W4 文字稱 6 kind、實測 5，按原 JSON |
| B6 | 119／309 | FDA 7、RECOVERY 2、AUTHORITY_SEAM 5、ORIGINAL_PORT_CLAUSE 8、EXIT 20、PORT 8、PORT_FIELD 63、COMPAT 6 | 183 表列（含 63 `PORT_FIELD` POS）＋126 欄級 NEG；63 欄×delete／wrong_type；7 HardRoot／20 Edge／8 Port／6 COMPAT／2 Slot |
| B7 | 21／42 | RECOVERY 2、AUTHORITY_SEAM 5、READONLY_CHILD 6、FUO_STATE 5、HANDOFF 3 | 四 Outcome＋獨立 Wheel；6 REQ10 read-through；Q01–03；四 FUO／Overall |
| B8 | 21／42 | CONTROL 5、AUDIT_REGRESSION 16 | C01 四變異；F01 三案；F02 126 單欄 dispatch；F03 單 SSOT；C02 R/P/M；A01–16 |
| **合計** | **2,165／4,447** | 43 kind 列 | B1 EDGE/SEC 9 另計；B6 126 已含在 309 |

**B6 309 的算術：** 120 其他 Case＋63 `PORT_FIELD` POS＋126 `PORT_FIELD` NEG＝309；等價於 183 表列（含 63 POS）＋126 欄級 NEG。`63×delete／wrong_type＝126` 不可被 183 吞併。

## 8｜逐 Unit／Case 可逆定位

### 8.1 S1–S3（1,860／3,742）

| 原檔 | §04 OPS | §05 Unit（含原補編） | §06 Case（含原補編） | 本包索引 |
|---|---:|---:|---:|---|
| S1 | 344–544 | 545–2197；`05.R5_PARAMETERS` 1476–2197 | 2198–2781；`06.R5_PARAMETERS` 2293–2781 | `UNIT_CASE_MAP_B1-B3.md` §B1 |
| S2 | 315–467 | 468–105019；`05.R5_PARAMETERS` 44415–105019 | 105020–131457；`06.R5.HARD` 107984、Case parameters 108009 起 | 同上 §B2 |
| S3 | 267–408 | 409–11145 | 11146–11921 | 同上 §B3 |

| BID | Unit 行 | Case 行 | 首 Unit | 末 Unit |
|---|---:|---:|---|---|
| B1 | 599–1472 | 2217–2276 | `B1.U0001 BASE-001` | `B1.U0030 FDA:broker_live_submit` |
| B2 | 534–44411 | 105039–107968 | `B2.U0001 R3-REGISTRY-Q1::ECP_TECH43::TECH-01` | `B2.U1465 R3-REGISTRY-Q4::GOLD-D17-TECH-054::ROW=1638` |
| B3 | 521–11142 | 11165–11916 | `B3.U0001 REQ-01::AUTHOR-SPLIT-01` | `B3.U0365 SEAM:S5 Raw/Oracle／Checker/Publisher` |

### 8.2 S4–S8（305／705）

| 原檔 | §04 OPS | §05 Unit | §06 Case | 本包索引 |
|---|---:|---:|---:|---|
| S4 | 162–270 | 346–2206 | 2207–2366 | `UNIT_CASE_MAP_B4-B8.md` §B4 |
| S5 | 162–302 | 303–2862 | 2863–3064 | 同上 §B5 |
| S6 | 161–269；§04.S 270–786 | 787–4379 | 4380–4712 | 同上 §B6 |
| S7 | 162–281 | 282–984 | 985–1050 | 同上 §B7 |
| S8 | 162–279 | 280–933 | 934–999 | 同上 §B8 |

| BID | Unit 行 | Case 行 | 首 Unit | 末 Unit |
|---|---:|---:|---|---|
| B4 | 458–2203 | 2226–2361 | `B4.U0001 REQ-06::AUTHOR-SPLIT-01` | `B4.U0059 AUTHORITY:R18` |
| B5 | 380–2859 | 2882–3057 | `B5.U0001 REQ-15::AUTHOR-SPLIT-01` | `B5.U0085 SLOT:FHS-EXIT` |
| B6 | 900–4376 | 4399–4707 | `B6.U0001 FDA:watch_ui` | `B6.U0119 COMPAT:SQS_Full:GENIE_Full` |
| B7 | 359–981 | 1004–1045 | `B7.U0001 F14.MIN_STOP` | `B7.U0021 WAVE_SLICE_MAP` |
| B8 | 322–930 | 953–994 | `B8.U0001 AUTHOR:SOURCE_AUTHORITY` | `B8.U0021 A16` |

### 8.3 B1 EDGE/SEC 9（不混入 60 Case）

原 S1 §06.0 第 6 條明列 9 個另驗臂，無獨立 CaseID，不得造 ID：

1. pin／epoch stale；
2. root 逃逸／reparse／ADS；
3. caller 自授權；
4. 假 ACK；
5. 跨 subject；
6. 權利 race；
7. READ 寫；
8. COMMIT 越界；
9. UNKNOWN 重入。

每臂需適用 Native OFF 正常 baseline、同候選隔離對照、observer 自測，及必要 process／path／argv／import／config／env／network／write 觀測；觀測不足 `NOT_VERIFIED`，grep 空或取樣零不證 OFF。

### 8.4 B6 20 Edge／8 Port／63 欄／6 COMPAT／2 Slot

**20 Edge：**

| 家族 | Edge ID | 數量 |
|---|---|---:|
| 啟動／建置 | `EXIT.startup.CORE`、`EXIT.startup.POLICY`、`EXIT.build.REPO`、`EXIT.CI.TEST` | 4 |
| 三 Profile／Runtime | `EXIT.profile.sqs-orchestrator`、`EXIT.profile.sqs-data-analysis`、`EXIT.profile.sqs-risk`、`EXIT.runtime.DISPATCH`、`EXIT.runtime.STOP` | 5 |
| Shared Ports | `EXIT.GENIE.SW-01`、`EXIT.GENIE.SW-02`、`EXIT.GENIE.SW-03`、`EXIT.GENIE.SW-04`、`EXIT.GENIE.SW-05`、`EXIT.GENIE.SW-06`、`EXIT.GENIE.SW-07`、`EXIT.GENIE.SW-08` | 8 |
| DEV admission | `EXIT.DEV-admission.POLICY`、`EXIT.DEV-admission.REPO`、`EXIT.DEV-admission.PIPD` | 3 |
| **合計** | — | **20** |

每 Edge 必須有 OldCall／NewSymbol、scope、`Active×Hard×Applicable`、原 Owner／Consumer、decision／deadline／undo、physical chain（config／import／alias／exec／runtime）。未觀測不等 absent；grep 空不等 OFF。

**8 Port／63 欄：**

| Port | 名稱 | 欄數 | 原 payload 原序 |
|---|---|---:|---|
| SW-01 | FinancialDecisionProjection | 7 | `decision_id, finance_subject, as_of, opinion_ref, permitted_evidence_refs, no_trade, financial_decision_status` |
| SW-02 | CapabilityResultEnvelope | 8 | `capability_id, status, result_type, artifact_refs, citations, validation_scope, model_and_validation_refs, known_at` |
| SW-03 | BoundedTaskExchange | 9 | `task_id, origin, destination, message_kind, action, deadline, budget, reply_ref, workorder_ref` |
| SW-04 | RiskSummaryProjection | 5 | `risk_ref, veto_state, observed_at, valid_until, source_receipt_ref` |
| SW-05 | ScreenObservationEnvelope | 10 | `screen_id, capture_hash, observed_at, lease_ref, window_id, ui_fingerprint, route_ref, build_ref, action_class, confidence` |
| SW-06 | DomainOracleProjection | 8 | `oracle_id, source_clause_id, fixture_id, expected_predicate, dataset_hash, expected_result, case_time, maker_id` |
| SW-07 | ContractHandoffEnvelope | 9 | `contract_id, pi_ref, pi_hash, pd_ref, repo_head, admission_ref, admission_state, effect_prohibited, profile_ref` |
| SW-08 | ExternalFactProjection | 7 | `fact_ref, broker_receipt_ref, reconciliation_state, provenance_sha, as_of, ledger_version, broker_origin` |
| **合計** | — | **63** | — |

**6 COMPAT：** `SQS_MVP×GENIE_OFF`、`SQS_MVP×MVP`、`SQS_MVP×Full`、`SQS_Full×GENIE_OFF`、`SQS_Full×MVP`、`SQS_Full×Full`。每組各自 POS／NEG，不得以一組通過補其他組；ProviderOFF→`SQS_ONLY`。

**2 Slot：** `CONTRACT-ABI`（Pydantic 2.14.4／Draft2020-12／jsonschema 4.26.0 設計 pin）與 `FHS-EXIT`（Hermes v0.23.3＋Git＋原 Policy／Issuer 設計 pin）。兩者只是設計 pin，不是 installed／bound／verified；需具權採用及真 Host。

## 9｜Source／Reader／Owner／Acceptance 路由

| BID | 原 Owner／Reader | 主要 Consumer | 原 Acceptance 入口 |
|---|---|---|---|
| B1 | Repo Owner／Repo Reader／FDA-XQ-R13 Reader；Kernel Owner | B4；B6 observes | S1 §06；B1 60＋EDGE/SEC 9；R73 狀態 |
| B2 | 原 Tool／R17 Reader；E00 Owner | B3／B5 | S2 §06；1,465／2,930；R71 rev6 歷史分帳 |
| B3 | Original Source／PH00 Reader；B3 唯一 Writer | B4／B5／B7 | S3 §06；365／752；R-12 |
| B4 | 原 Kernel／R00／R09／Policy／Issuer Reader | B6／B7／E04／E05 | S4 §06；59／136 |
| B5 | R17／原 PIPD Reader／Repo Reader | B6／B7／E02／E03／E05 | S5 §06；85／176 |
| B6 | 各原 Consumer／Repo／Host／Policy Owner | B7／E04／E05／E08 | S6 §06；119／309；20 Edge／8 Port／63 欄 |
| B7 | Original Source／PH00 Reader | B8／E01／E04／E08.PLAN | S7 §06；21／42 |
| B8 | 原 W0 Reader；R16 未綁 | 原 W0／Closeout Reader、受影 Writer | S8 §06；21／42 |

**原 Reader 不是本包作者：** 本包只固定 Reader 位置與必要輸出；不代簽、不造 receipt、不把作者自驗當 R16。

## 10｜Change／CR／DMP 與不可變項

- `CR_OPEN-001` 仍 OPEN；D01–06 只 B0 與三端入站；M01–09／V01–05 不擴原權位。
- 真規格變更走原 A5／A6／CR；未採納不得切 active。
- 普通 bug 由 E4 原生 loop 修；同 finding 累計最多 2 次實質不同修補；無新 delta 即 `PARK_UNTIL_DELTA`。
- DMP 只在當期必要、原額度內不能收斂／真原義欠定／真外部權位或原 Reader 缺／閉環必要阻斷時觸發；名稱 `SST_PLP_PH01_W0_B1-DMP_r{k}`，不是第四包。
- 不可變：原 BID／Op／Unit／Case／full key／CaseID／FirstFail／Oracle／Writer／Reader／effect／WriteSet／preimage／Undo／原分母。

## 11｜Claim ceiling

本索引能證明：原 32 Op、2,165／4,447、15＋2、5 COMMIT、B1 EDGE/SEC 9、B6 183＋126 均可精確回開，且每個 Op 的 InputRef／mandatory／Effect／Writer／Consumer／Oracle／首切片／完整擴展／權缺已實質展開。  
本索引不能證明：原產品已實作、已實跑、已接受、已 W0 完成、已可發布。  
`DOCUMENT_ADOPTED_BOUNDED` ≠ A5 產品語義 ≠ A6 產品採納 ≠ R16 ≠ ACCEPTED。
