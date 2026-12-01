# SST_PLP_PH01_W0｜CLOSEOUT（B1-MP E4，2026-12-01）

> 本件由 `30_VERIFY/*_receipt.json` 生成，數字全部引用收據，不手打。
> 狀態：**W0_PARTIAL**（B1/B2/B3/B8 具名 HOLD；B4–B7 產品已跑但無 COMMIT、無原 Reader／R16）。
> `FIN_ORDER=DENY`；B3 `R-12 HOLD`；W1 **未准入**。

## 0｜撤回表（rev1 分離核 REJECT → 本 rev2 的處置）

`30_VERIFY/verdict_r1_round1.json`（同候選、read-only、非膨脹核）對 rev1 判 **REJECT**，7 blocking。
rev1 凍結未被覆寫，另存為歷史；本 rev2 逐項處置如下，**不以改名過關**：

| # | rev1 被指 | 本 rev2 處置 | 量測變化 |
|---|---|---|---|
| C1 | 凍結在核證途中被整包重寫（23→22 members、RUN_SUMMARY 成員不符） | 凍結改為 `_rev2`，`supersedes` 明列 rev1 digest；本輪改動後才重凍結，且凍結後不再改成員 | rev1 保留為歷史；rev2 由磁碟重新計算 |
| C2 | B2 1,385 NEG 的 expected/observed 相反（`expected=NAMESPACE_JOIN_DENY`、`observed=NONE`、`first_fail_matches=null`） | 修 `run_b2()`：改讀 r7 `actual.observed`（原碼把拒絕碼放這裡），並記 `first_fail_matches` | B2 NEG 1,385 列 observed 改為 `NAMESPACE_JOIN_DENY`；不再是「無比較 PASS」 |
| C3 | B8 五筆 control 值硬編碼、SPEC 0 次出現 | 刪 `control_table` 自造值；CONTROL 10 案一律 `HOLD_ORACLE_UNBOUND` | B8 PASS 10 → 0 |
| C4 | B8 五筆 PASS_SOURCE_BOUND 同列 `source_bound=false` | 同上，不再有 CONTROL PASS | — |
| C5 | 6 筆 `PASS_DENY_INVARIANT` 為固定字面 | 改記 `HOLD_DENY_INVARIANT_CONSTANT`（宣告常量、無判別輸入） | 6 PASS → HOLD |
| C6 | B5 3 筆 CHILD NEG 把 expected 當 product code | 改記 HOLD（B3 ledger 缺＋無原欄值） | 3 PASS → HOLD |
| C7 | B4 18 筆以 `SOURCE_BOUND::*` 作假值，違 SPEC 明文 | CHILD POS/FIELD NEG 一律 `HOLD_ORACLE_UNBOUND`；delete 兩臂保留（不依賴該常量） | 18 PASS → HOLD |
| C1(r2) | B4 AUTHORITY 14 案（7 POS＋7 NEG）用自造 4 角色表，未讀 `AUTHORITY:<role>` 的 pinned payload | AUTHORITY 14 案一律 `HOLD_ORACLE_UNBOUND`；不再自造 principal 表 | 14 PASS → HOLD |
| C2(r2) | B5 CHILD 3 案只驗身份即 `PASS_SOURCE_BOUND`（REQ-15 欄值需 B3 ledger） | CHILD 3 案改 `HOLD_BASELINE_NOT_VALID` | 3 PASS → HOLD |
| C1(r3) | B6 63 筆欄級 delete 用自造 fixture，observed 恆為 `SW_FIELD_ORPHAN` | 63 案改 `HOLD_FIXTURE_CONSTRUCTED`；不再記 PASS | 63 PASS → HOLD |
| C2(r3) | B4 CHILD 18 筆 delete 臂「先剔除再回查」，且 ledger 是 B4 自己的 59 unit 而非 B3 | 18 案改 HOLD（構造性 NEG＋B3 ledger 缺） | 18 PASS → HOLD |
| C3(r3) | B4 KERNEL 5 筆 writer 名冊程式自造 | 5 案改 HOLD（無 pinned 規則） | 5 PASS → HOLD |
| N7 | `supersedes` 亂碼、B2 carrier 路徑亂碼且無 bytes；rev1 freeze 檔未保留 | `external_inputs` 改用 `L.KBASE` 執行時組路徑並補 bytes；rev1 bytes 未保留一事在 §7 如實列出 | — |
| N2/N3/N5 | delete 臂與 fixture 臂屬建構保證；STALE 用自造 digest | delete 臂保留但標 `basis`；STALE 改用另一真實候選 digest（B6 plan）；fixture 臂維持 `FIXTURE_BASIS` 且不計入 source-bound | 文件已標 |
| N4 | B6 TSV 未在凍結內 | 凍結新增 `external_inputs`（TSV、B2 carrier、8 SPEC） | 來源已 pin |
| N6 | B2 receipt `units=0` | `run_b2()` 加 1,465 unit 的 verify 表 | units=1,465；`source_bound_units` 仍只 26（B2 的驗證層是 carrier row，不是 source span；不再謊報 1,465） |
| N7 | 宣告排除 .json 實際排除 .log | 宣告改為 `.log` transcript + `.json` verdict slot，實作同一 `startswith("verdict")` | 一致 |

**rev1 REJECT 原文保留在 `30_VERIFY/verdict_r1_round1.log`（transcript）與 `.json`（verdict slot），不重寫。**

## 1｜身份與本輪法位

| 項 | 值 |
|---|---|
| 規格 | B1–B3 r7（`28437e1b…`／`acd32823…`／`c1c9c532…`）；B4–B8 r4（`15a74095…`／`4c8af9a9…`／`bab32ae4…`／`a78f3dc3…`／`fdd364a7…`） |
| 文件候選 | `SST_PLP_PH01_W0_B1-MP` r2 CODEX FINAL，`core_digest 36bded0c…`（13 檔逐檔 sha 相符；該 digest 的重算規則未文件化，本輪以逐檔核代替） |
| 產品法位 | 本輪為 **E4 真施工**：B4–B8 首次有產品 callable 與逐案實際結果；B1 重新解析 Repo 身份；B2 重跑 2,930 案 |
| 效果 | `SOURCE_READ`／`READ_IN_MEMORY_TRANSFORM`；產品 WriteSet 全 `[]`；**0 個 COMMIT** |
| 權利 | Owner 簽署視窗 `<OWNER_WINDOW_ID>`（READ_ONLY_PROBE、`usable=True`、到期 `<EPOCH>`）；口令未經代理 |
| 分母 | 2,165 Unit／4,447 Case（census 逐批相符；B6＝183 表列＋126 欄級 NEG） |

## 2｜本輪實際產品改動（不是報表）

| # | callable（before → after） | 量測 |
|---|---|---|
| 1 | `B4.run()` **不存在 → 實作**：8 kind、FIT/AUTH 逐 unit 決策、`trace_orphan`／`neg_missing`／`field_rule`／`single_writer_registry`／`sod` 五個產品側守衛 | 136 案：PASS_SOURCE_BOUND 25、PASS_REFUSAL 12、HOLD 99 |
| 2 | `B5.run()` **不存在 → 實作**：B2 ToolReadSet 精確 join、HARD requiredness、8 個 typed selection 的狀態互斥守衛 | 176 案：PASS 52、HOLD 124；**selected≠installed** |
| 3 | `B6.run()` **不存在 → 實作**：20 Edge 計畫、8 Port／63 欄宣告清單、126 欄級 delete／wrong_type 守衛、8 個 schema-required 案 | 309 案：PASS_REFUSAL 0、PASS_REFUSAL_FIXTURE_BASIS 0、HOLD 268；parity 未宣 |
| 4 | `B7.run()` **不存在 → 實作**：四 Outcome＋獨立 Wheel 合流、handoff digest 突變即 `STALE_CANDIDATE`、FUO 狀態由證據導出 | 42 案：PASS 11、HOLD 31 |
| 5 | `B8.run()` **不存在 → 實作**：先由父源導出 ExpectedSet（每批 unit/case set digest），再讀本輪候選做 AuthorReadback／FindingSet | 42 案：PASS 0、HOLD 42；R16 未綁 |
| 6 | `B1.repo_readset()` **6/18 → 12/18 identity_verified**：把 Fabric 授權根依 `00_PREFLIGHT/b1_source_allowlist.json` 的 16 檔逐一以 commit/blob/raw sha 解析 | BASE POS 6→12；B1 可用案 29→29/60 |
| 7 | `B3.run()` DEV-only：365 unit identity ＋ 兩份 29,624B 歷史 draft reconcile | 752 案全 `HOLD_R12`；draft 兩份皆在、未覆寫 |

**未改**：B0 137／100 未重跑；`FIN_ORDER=DENY` 未動；B3 未 JOIN／CHILD／ROUTE／COMMIT。

## 3｜逐批結果（收據原文）

| BID | 名稱 | Case | 判定分布 | claim ceiling |
|---|---|---:|---|---|
| B1 | REPO/BASE/KERNEL/FDA/ROOTS | 60 | HOLD_BASELINE_NOT_VALID 12／HOLD_DENY_INVARIANT_CONSTANT 2／HOLD_ORACLE_UNBOUND 5／HOLD_ORIGINAL_ARTEFACT_ABSENT 6／HOLD_TARGET_UNRESOLVED 6／PASS_REFUSAL 12／PASS_SOURCE_BOUND 17 | SOURCE_BOUND_REPO_IDENTITY_AND_DECLARED_REFUSALS; no Reader/R16 acceptance |
| B2 | 四Q/HARD/META/RETURN | 2930 | HOLD 164／PASS 2766 | CARRIER_ROW_PAYLOAD_PIN_AND_DECLARED_REFUSALS; 164 HOLD unchanged |
| B3 | JOIN/CHILD/ROUTE/COMMIT (R-12 HOLD) | 752 | HOLD_R12_NO_NEW_AUTHORISATION 752 | DEV_SOURCE_BOUND_ONLY_R12_HOLD; no JOIN/CHILD/ROUTE/COMMIT |
| B4 | BrownfieldFitGap | 136 | HOLD_BASELINE_NOT_VALID 48／HOLD_DENY_INVARIANT_CONSTANT 2／HOLD_ORACLE_UNBOUND 37／HOLD_ORIGINAL_ARTEFACT_ABSENT 6／HOLD_SOURCE_UNBOUND 6／PASS_REFUSAL 12／PASS_SOURCE_BOUND 25 | SOURCE_BOUND_FIT_AND_DECLARED_REFUSALS; B3 JOIN absent; no semantic acceptance |
| B5 | WheelAdmissionPlan | 176 | HOLD_ABI_UNBOUND 2／HOLD_BASELINE_NOT_VALID 122／PASS_REFUSAL 26／PASS_SOURCE_BOUND 26 | SOURCE_BOUND_SELECTION_AND_HARD_REQUIREDNESS; not installed |
| B6 | FHSConsumerExitEdge | 309 | HOLD_ABI_UNBOUND 71／HOLD_BASELINE_NOT_VALID 63／HOLD_DENY_INVARIANT_CONSTANT 2／HOLD_FIXTURE_CONSTRUCTED 63／HOLD_PARITY_NOT_CLAIMED 6／HOLD_SOURCE_UNBOUND 63／PASS_SOURCE_BOUND 41 | PLAN_ONLY_EDGES_AND_DECLARED_FIELD_NEG; ABI unbound, no parity/cutover |
| B7 | W0Handoff-TT | 42 | HOLD_BASELINE_NOT_VALID 18／HOLD_FUO_NOT_QUALIFIED 5／HOLD_ORACLE_UNBOUND 5／HOLD_REQUIRES_INCOMPLETE 3／PASS_REFUSAL 3／PASS_SOURCE_BOUND 8 | PLAN_ONLY_HANDOFF; B3 missing; no cross-session acceptance |
| B8 | Expected/AuthorReadback/FindingSet | 42 | HOLD_BASELINE_NOT_VALID 16／HOLD_ORACLE_UNBOUND 10／HOLD_ORIGINAL_AUDIT_ABSENT 16 | AUTHOR_READBACK_ONLY; original AUDIT absent, R16 unbound |

合計 **4,447 案**；PASS 家族 2936、HOLD 1511。PASS 家族僅含
`PASS_SOURCE_BOUND`（locator／payload／clause 身份）、`PASS_REFUSAL`（同一產品守衛對基線放行、
對單一突變回傳 SPEC 宣告碼）、`PASS_REFUSAL_FIXTURE_BASIS`（B6 欄級 NEG，基線為 DOCUMENT_FIXTURE）、
`PASS_DENY_INVARIANT`（FIN_ORDER 恆 DENY）。**不含語義接受**。

### 3.1｜B2 164 HOLD 的再分解（由 TQAEP 逐案重算）

| 維度 | 值 |
|---|---|
| 案別 | POS 110／NEG 54 |
| requiredness | `UNKNOWN`（作者限定詞，`AUTHOR_QUALIFIER_UNRATIFIED`）68；其餘 96 為無 Requiredness 欄的列（Q3／Q4 的 `NOT_APPLICABLE` 維度或 TECH_ROUTE 陳述） |
| 是否被稀釋 | 否；`verdict` 仍為 `HOLD`，未改名 |

## 4｜殘餘五向分解

1. **可自取但本輪未取**：B1 `BASE-009` 的 `src/backfill_daily.py`／`check_daily.py`、`BASE-006` 三個 profile 目錄（樹內僅 `.gitkeep`）、`BASE-007/008` 兩份 YAML（工作樹在、未追蹤）、`BASE-017` 的 `FDA_INTEROP_DISPOSITION.yaml`（實體在 `governance/`，宣告少一層 qualifier）。→ 需 Owner 一次 locator binding 或補追蹤。
2. **語義已定、需工程**：B4 9 CHILD 的 `AUTHOR:CHILD_RULE_HOLD` 目前只比對 SOURCE_BOUND 常量；要升級為原原子 Oracle 需作者細規（見 4）。
3. **SPEC 欠定、需我補編**：B2 `80 non-Q` 的 source_row／Oracle 語義、`40 作者限定詞`（`AUTHOR_QUALIFIER_UNRATIFIED`）——需 `DMP_r1` 受影 delta，非本輪可自決。
4. **需原 Owner／第三方**：`F01`（3 個 declared locator）、`F02`（B1 四測試讀權，已由 allowlist 覆蓋 12–17，僅 `tests/test_fda_*` 未列）、`F03`（FDA 7 槽原 artefact）、`F04`（5 Kernel 原十條作者細規）、B3 `R-12` 三前置（新 SPEC A5／A6＋新施工授權＋兩份 draft reconcile 已備）。
5. **後波（B8／W1 使用時回填）**：B7 FUO 四門需原 Reader 的 qualification actual；B8 A01–16 需原 AUDIT 全文。

## 5｜具名 HOLD／Resume

| 項 | 停什麼 | Owner | 最小 Resume |
|---|---|---|---|
| `F01` | BASE-009/017、006 三 profile、007/008 | Repo/Source Owner | 逐 target 核 namespace/root/path/commit/blob/raw/用途/接收權；重跑受影 POS |
| `F02` | BASE-018 `tests/test_fda_*` 4 檔 | Owner | 在既有 16 檔 allowlist 追加這 4 檔 sha；重跑 BASE-018 |
| `F03` | FDA 7 槽（B1 14 案、B6 7 案） | FDA Owner／FDA-XQ-R13 Reader | 原 artefact＋typed schema＋reader；重導 M:N；live submit 永 DENY |
| `F04` | 5 Kernel NEG、10 作者細規 | Kernel Owner | 原十條細規與 Oracle；逐案重判 |
| `R-12` | B3 全部產品效果 | 原 B3 Owner／Writer | 新 B3 SPEC 同候選 A5／A6＋明確新施工授權；draft reconcile 已備（見 B3 receipt） |
| `F06`（本輪新發現） | B5 輪選：B2 metadata 全面 `FORMAT_UNSUPPORTED`，B5 receiver 0/1465 接受 | B2／R17 Owner | 綁官方 metadata（version/license/ABI/lock）並 pin HTTP raw；否則 wheel 選型維持 HOLD |
| `R16` | B8 獨立接受 | 原 W0 Reader／R16 | 分離 Checker 於同候選出 verdict；本輪 verdict 只作非膨脹核 |

## 6｜證據、凍結與非膨脹核

| 項 | 值 |
|---|---|
| 凍結 | `30_VERIFY/EVIDENCE_FREEZE.json`／`.tsv`；22 members；`evidence_digest` `2c96874cfed8554bbec56b795e37e6113f4d2630b133d80065daaf8dd5749806` |
| 重算規則 | sha256 over `path\tsha256\n`，UTF-8 byte order，無尾換行（檔內已宣告） |
| 自我核 | manifest 與磁碟逐 member 重算：**0 不符** |
| 偵測器自測 | 7/7（刪 unit、翻 payload_sha、截 span、改 FirstFail、守衛判別、孤兒、假 digest） |
| 真 Consumer | `40_OPS/receivers.json`：B4←B1 14 收／4 拒；B3←B2 1385 收／80 拒；B5←B2 0 收／1465 拒；B6←B4 0 收／25 拒；B7←B6 20 收／0 拒；B8←B7 4 收／1 拒；自測 B4_from_B1_selftest 3/3、B5_from_B2_selftest 3/3、B6_from_B4_selftest 3/3、B8_from_B7_selftest 3/3 臂 |
| 分離 Checker | 見 `30_VERIFY/verdict_r1_round1.*`（同候選、read-only、非膨脹核） |

## 7｜本輪明確未做

- 未重跑 B0 137／100、未重跑三端 6/6；未動 B0 FREEZE_r34。
- 未執行任何產品 COMMIT（B3–B7 draft 一檔都未寫）；既有檔未覆寫／刪除。
- 未申請或宣稱 W1 ReadyExecute；未安裝任何 wheel、未啟 runtime。
- 未把任何 HOLD 改名為 PASS；B2 164 HOLD、B3 752 HOLD、B8 16 筆 AUDIT HOLD 原樣保留。
- **衛生缺口（如實列出）**：rev1 凍結（23 members、digest `1a4ba924…`）的 bytes 在本輪被 rev2 覆寫前未另存，只剩文字 digest 可引；rev2／rev3 已另存 `EVIDENCE_FREEZE_rev(2, 3).json`。下一輪起凍結一律先寫 `_revN` 再切指標。

## 8｜W0 七件判斷

| 必要項 | 狀態 |
|---|---|
| B0–B8 全部當期必要原義務真接受 | ✗（B1/B2/B3/B8 具名 HOLD；B4–B7 無原 Reader 接受） |
| 四 Outcome（Ledger/FitGap/ExitEdge/受影 TT） | △（FitGap/ExitEdge/TT 有 plan-only 產物；Ledger R-12 HOLD） |
| 獨立 Wheel | △（B5 選型 rows 在；metadata 全缺，未安裝） |
| B7 Handoff-TT | △（plan-only，B3 缺） |
| B8 AuthorReadback／FindingSet | ✓（作者回讀；R16 未綁） |
| 原 Reader／R16 | ✗ |
| 同候選 raw／合法交付／W1 真讀回 | △（本輪 raw 與凍結成立；W1 未准入） |

**結論：`W0_PARTIAL`。** 不以本案換 `W0_COMPLETE`。

## 9｜W1 准入核（只核，不施工）

| 項 | 值 | 依據 |
|---|---|---|
| W0 → W1 前置 | ✗ 未成立 | 七件中 3 項 ✗、4 項 △；`W0_COMPLETE` 不成立 |
| W1 活動 SPEC | `W1M` 設計母約在（`SST_PLP_PH01_WM/SST_PLP_PH01_ALL_WNM_2026-11-24_r2/SST_PLP_PH01_W1M_實質正文.md`）；W1 執行包不在本候選 | 依 §1 唯一入口 |
| HardPred／TT／EWI | 未核 | 無 W1 執行包可對 |
| Host／rights／ABI／Reader | ABI `UNBOUND`；原 Reader 未綁 | B6 63 欄、B8 R16 |
| 四 Ready | `ReadyDraft` only | 本輪收據 |

**W1 判定：`W1_ADMISSION_NOT_ASSESSABLE`**；不在本輪宣 `ReadyExecute`，也不啟動 W1 產品施工。
Resume predicate：W0 七件成立（至少 B1/B2/B3 接受、B8 R16 綁定）＋W1 活動 SPEC 同候選採納。

## 10｜分離核結果與已知非阻斷缺陷

`30_VERIFY/verdict_r5_round1.json`：**`ACCEPT_NON_INFLATION`**，blocking 0、inflated 0；
量測：freeze 0 不符、payload 2,165/2,165、clause 2,165/2,165、window `<OWNER_WINDOW_ID>` 一致。
r1–r3 的 REJECT 原文保留，r4 未判即中止（只有半截 log）。

非阻斷缺陷（核證明列，未修，下一輪處理）：

| # | 內容 | 影響 |
|---|---|---|
| N1 | `preflight.json` 被排除在 members 外但未宣告 | 來源可讀、非成員 |
| N2 | `external_inputs` 的 B2 carrier 路徑多一段 `SST_PLP_PH01_W0_B0-B8`；sha/bytes 正確、真檔在 `PHASE 01-04\藍圖\實質正文\` | 路徑需修，sha 可回定位 |
| N3 | B2 case rows 的 `source_bound` 由 verdict 反推（循環欄） | B2 另有 26/1,465 的 span 級 source-bound 計數 |
| N4 | B1/B4 BASE NEG 為建構性 NEG（先剔除再回查） | 作用在真 readset、以 git blob sha 為 gate |
| N5 | B5 8 筆 E00 的突變目標為固定字面，`legal_pairs=set()` | 守衛本身可判別 |
| N6 | B7 3 筆 STALE 所在 unit 的 POS 是 HOLD | 謂詞為兩個真 digest 比較 |
| N7 | B2 76 個 unit 一面 POS HOLD、一面 NEG PASS | 兩謂詞不相涉 |
| N8 | CLOSEOUT 曾把 B6←B4 收據數字手打錯 | **已修**：改由 `receivers.json` 生成（現為 0 收／25 拒） |
| N9 | `10_CODE` 不在凍結內、mtime 等於 run 起始 | 以 SELFTEST 7/7＋讀碼補 |
| N10 | 發布腳本以 regex 從本機憑證檔取 PAT | 未執行前無外洩；檔案掃描無命中 |
| N11 | B4 receipt 仍帶自造 principal 表 | 14 筆 AUTHORITY 已全 HOLD |
| N12 | `SOURCE_BOUND::*` 死碼殘留 | 0 個 case 路徑呼叫 |
| N13 | `window.json` 對 checker 不可讀 | 8 份收據彼此一致 |

