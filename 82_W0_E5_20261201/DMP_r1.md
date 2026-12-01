# SST_PLP_PH01_W0_B1-DMP_r1｜必要差額定向解阻包

> 性質：**Delta Multi-pack（DMP）**，不是第四包、不是產品 A6、不是 R16。
> 本件只承載「原義可確定但現行 SPEC 未寫死」的差額；採納與否由 Owner A6 決定。
> 基線：E4 凍結 `2c96874c…`、E5 凍結 `6a7270f9…`；不改 B0／E4 已接受項。

## 0｜範圍

| 節 | 差額 | 是否需 Owner 裁決 |
|---|---|---|
| 1 | B2 作者限定詞（27 個 token）→ Requiredness | 是（語義映射） |
| 2 | B2 非 Q 合同（18 HARD／8 E00／54 TECH_ROUTE） | 是（合同） |
| 3 | B2 ROUTE FirstFail 代碼優先序 | 是（衝突解） |
| 4 | B3 kind→typed mapping 與 R-12 恢復合同 | 是（施工授權） |
| 5 | F01 locator 批准表 | 是（逐 target） |
| 6 | F03 FDA M:N（7 slots × actions × readers） | 是（Reader 指派） |
| 7 | F04 Kernel 十條 | 是（Kernel Owner 原文） |
| 8 | DOC14 ABI／AUDIT／R16 | 是（第三方） |

## 1｜B2 作者限定詞 → Requiredness（B2-QLF）

B2 有 164 案 HOLD，其中 68 案卡在 carrier 的「作者限定詞」。
本節把每個 token 映射到 PH01 可用的 Requiredness 類；映射只決定「這列在本波是不是 runtime 依賴」，
不改 carrier 原文、不改 B2 的 carrier pin。

| token | 案數 | 類 | PH01 Requiredness | 理由 |
|---|---:|---|---|---|
| `REUSE_INTERNAL_FIRST` | 6 | REUSE | HARD | reuse the internal implementation first |
| `EVAL_ONLY_COMPARATOR` | 6 | EVAL_ONLY | EVAL_ONLY | evaluation comparator; never installed |
| `BASE_REQUIRED_AS_ADAPTER` | 4 | BASE_REQUIRED | HARD | required, implemented as an adapter |
| `REUSE_NATIVE_FIRST` | 4 | REUSE | HARD | reuse the native implementation first |
| `EVAL_ONLY_RESEARCH` | 4 | EVAL_ONLY | EVAL_ONLY | research candidate |
| `REFERENCE_ONLY` | 2 | REFERENCE | NOT_ADMITTED | carrier says reference only; not a runtime dependency |
| `EVAL_ONLY_FOR_PROVIDER` | 2 | EVAL_ONLY | EVAL_ONLY | provider-specific evaluation |
| `BASE_REQUIRED` | 2 | BASE_REQUIRED | HARD | base capability required by PH01 |
| `EVAL_ONLY_AS_FORMAT` | 2 | EVAL_ONLY | EVAL_ONLY | format evaluation |
| `EVAL_ONLY_WHEN_NEED` | 2 | EVAL_ONLY | EVAL_ONLY | on-demand evaluation |
| `DEFER_UNTIL_GAP` | 2 | DEFER | DEFERRED | deferred until a named gap |
| `EVAL_ONLY_OPTIONAL` | 2 | EVAL_ONLY | OPTIONAL | optional evaluation |
| `BLOCKED_REPO` | 2 | BLOCKED | NOT_ADMITTED | blocked on a repo binding |
| `BASE_REQUIRED_LOGICAL` | 2 | BASE_REQUIRED | HARD | required as a logical base |
| `BASE_REQUIRED_AS_STUDY_SURFACE` | 2 | BASE_REQUIRED | HARD | required study surface |
| `EVAL_ONLY_WHEN_GAP` | 2 | EVAL_ONLY | EVAL_ONLY | gap-triggered evaluation |
| `EVAL_ONLY_ALTERNATIVE` | 2 | EVAL_ONLY | EVAL_ONLY | alternative under evaluation |
| `EVAL_ONLY_AFTER_BASELINE` | 2 | EVAL_ONLY | EVAL_ONLY | only after the baseline is accepted |
| `BASE_REQUIRED_AUTHORITY` | 2 | BASE_REQUIRED | HARD | required authority surface |
| `REUSE_EXISTING_PROVIDER_FIRST` | 2 | REUSE | HARD | existing provider first (paper-only qualifier kept in the cell) |
| `EVAL_ONLY_CONDITIONAL` | 2 | EVAL_ONLY | CONDITIONAL | conditional evaluation |
| `EVAL_ONLY_ADAPTER` | 2 | EVAL_ONLY | EVAL_ONLY | adapter evaluation |
| `EVAL_ONLY_UNTIL_REPO` | 2 | EVAL_ONLY | EVAL_ONLY | until the repo binding exists |
| `REFERENCE_STANDARD` | 2 | REFERENCE | NOT_ADMITTED | standard text, not a dependency |
| `REUSE_STD_TEST_FIRST` | 2 | REUSE | HARD | reuse the std test harness first |
| `DEFER_UNTIL_REPO` | 2 | DEFER | DEFERRED | deferred until the repo binding |
| `DEFER_BY_DEFAULT` | 2 | DEFER | DEFERRED | deferred by default |

**規則 Q1**：映射表未列的 token 一律維持 `UNKNOWN`／HOLD，不得就近歸類。
**規則 Q2**：`NOT_ADMITTED`／`DEFERRED`／`EVAL_ONLY` 皆不進 wheel 安裝集，只留在 ToolReadSet。
**規則 Q3**：映射只作用於 Requiredness；carrier 的 row、payload_sha、維度不變。

## 2｜B2 非 Q 合同（B2-NONQ）

| 類 | 案數 | Requiredness 來源 | POS 判準 | NEG 判準 |
|---|---:|---|---|---|
| HARD（18） | 18 | carrier Q1 index 2 | carrier row 的 requiredness 逐字等於 `HARD`，且 payload pin 成立 | 移除／無權啟用該 HARD → `TOOL_REQUIREDNESS_HOLD` |
| E00_TECH（8） | 8 | payload[2] 的 DesignSelection | selection 為 `*_DISABLED`／`NOT_SELECTED`／`DEFER_*`，且未啟用 | 翻轉為 SELECTED+ENABLED → `STATE_CONFLICT` |
| TECH_ROUTE（54） | 54 | 自身 route 陳述 vs carrier row | 兩者一致 → 無 FirstFail | 任一側被改 → `TOOL_REQUIREDNESS_HOLD`（reason=`ROUTE_REQUIREDNESS_DRIFT_DENY`） |

**規則 N1**：E00 的 selection 不是 requiredness；不得把 `SELECTED_OPTIONAL_DISABLED` 讀成 HARD。
**規則 N2**：HARD 的 18 列以 carrier 為唯一權威；pypi metadata 只補 version/license/requires_python。
**規則 N3**：metadata 只對 pypi 可分發者綁定；本輪 10/18 已綁，其餘 8 列為 NOT_A_DISTRIBUTION。
**規則 N4（B2-F05）**：E00／TECH_ROUTE 的 typed DesignSelection Oracle 由 pinned SPEC 宣告 `ORACLE_HOLD (B2-F05)`；
在 E05／PIPD 的 Oracle owner 綁定 selection 語義前，這些列維持 HOLD。本 DMP 不代寫該 Oracle。
**規則 N5（複合 cell）**：E00 的設計選擇 cell 若為 `A / B`，`A` 是 design selection、`B` 是 admission decision；
與 carrier 比對時只比 `A`；`B` 另存 detail，不當成不一致。
（投影：164 HOLD 中 122 案可依 §1–§3 閉合；其餘 42 案見 §2 規則 N4／N5 的細分。）

## 3｜B2 ROUTE FirstFail 優先序（B2-ROUTE）

現行 SPEC 的 case 期望是 `TOOL_REQUIREDNESS_HOLD`，r7 產品內部另用 `ROUTE_REQUIREDNESS_DRIFT_DENY`。
本節消歧：

**規則 R1**：對外 FirstFail 一律 `TOOL_REQUIREDNESS_HOLD`；`ROUTE_REQUIREDNESS_DRIFT_DENY` 只作 `detail.reason`。
**規則 R2**：baseline（route 陳述 == carrier requiredness）不得產生任何 FirstFail。
**規則 R3**：route 陳述缺漏或不可解析時，`detail.reason=ROUTE_STATEMENT_UNPARSED`，仍回 `TOOL_REQUIREDNESS_HOLD`。

## 4｜B3 typed mapping 與 R-12 恢復（B3-TYPED）

| kind | units | 欄數 | Owner 來源 | Consumer 來源 |
|---|---:|---:|---|---|
| CHILD | 11 | — | payload text | payload text |
| DOC_BRIDGE | 92 | 6 | `SWOF_SQS-THC_PIPD-LS-PKG_DOC-00(8).md`< | CH-00:E00 trace / later PH; OriginalRead |
| H1_ROUTE | 81 | 2 | ／ PLP-00 ／ 148 ／ 產品憲章、範圍與版本法位 ／ PH01_PRI | ／ PLP-00 ／ 148 ／ 產品憲章、範圍與版本法位 ／ PH01_PRI |
| CHILD_ROUTE | 90 | 2 | B3 主責 | B3 主責 |
| BEHAVIOR_ROUTE | 73 | 7 | 首次啟用之真 Version/Profile/SafeMode/Host | S6:L75 |
| PROTECTED | 11 | — | payload text | payload text |
| RECOVERY | 2 | — | payload text | payload text |
| AUTHORITY_SEAM | 5 | 4 | 原 FHS/SBL OriginalReader → SQS SourceCap | 只釘原 ABI，FHS Reader 不可用便本地 Draft |

**規則 B3-1（Owner）**：每 unit 的 Owner 取 payload 的 Owner 欄；缺者以 `original_source_ref` 所指原章為 Owner，
不得以本 DMP 自任 Owner。
**規則 B3-2（Requiredness）**：CHILD／CHILD_ROUTE 的 requiredness 取原章 `RequiredSet`；
DOC_BRIDGE 取文件憲章的 reader 契約；H1_ROUTE 取該列 `PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE` 的適用法位。
**規則 B3-3（Oracle）**：Oracle = unit 的 `resolved_source_ref`（W0M 原文 span）；Expected 由該 span 的
原文 token 導出，不由本 DMP 自寫值。
**規則 B3-4（Child/Route）**：CHILD 只接受 Exact OriginalID；ROUTE 只接受同 SourceSHA 的 ChildCheck；
不符 → `TRACE_ORPHAN`／`CHILD_RULE_HOLD`。
**R-12 恢復合同**（三前置）：
1. 新 B3 SPEC 同候選 A5／A6（本 DMP 第 4 節即為該 delta；A5 由 §9 機械核，A6 由 Owner）；
2. 明確新施工授權（Owner 在 A6 receipt 明列 `B3_CONSTRUCTION_AUTHORISED`）；
3. 兩份 29,624B 歷史 draft 的 reconcile（E4 `B3_receipt.reconcile` 已完成，sha 見該 receipt）。
三項齊備後，B3 才可 JOIN／CHILD／ROUTE／COMMIT；未齊備前只做 DEV。

## 5｜F01 locator 批准表

| key | declared | 候選 resolved | 狀態 | Owner 決定 |
|---|---|---|---|---|
| BASE-017 | `FDA_INTEROP_DISPOSITION.yaml` | `governance/FDA_INTEROP_DISPOSITION.yaml` | `CANDIDATE_NOT_RATIFIED` | 批准／否決 |
| BASE-009 | `src/backfill_daily.py`、`check_daily.py` | 無（pin 不存在） | ABSENT | 指定替代 target |
| BASE-006 | `agents/profiles/sqs-*` | 僅 `.gitkeep` | ABSENT | 指定實體或降級 |
| BASE-007/008 | 兩份 YAML | 工作樹有、未追蹤 | UNTRACKED | 納入版本或降級 |

**規則 F01-1**：binding 只在 A6 明列批准後才算 identity；批准前一律 `HOLD_CANDIDATE_NOT_RATIFIED`。

## 6｜F03 FDA M:N

7 個 slot 的 typed 合同（M:N）以 `FDA_DESKTOP_CAPABILITY_MATRIX.yaml` 的 action classes 為權威；
Reader 指派見 `40_OPS/fda_tests/FDA_EXECUTION_BINDING.json` 的 `delegation/lease`。
**規則 F03-1**：`broker_live_submit` 永久 DENY（`denied_scope: live broker write`＋已執行
`test_no_live_broker_write` OK）。
**規則 F03-2**：其餘 6 槽的 observation 需各自原 artefact；本機缺件者維持 HOLD，不以測試替代。

## 7｜F04 Kernel 十條

| kernel | 行數 | 對外函式（前 6） |
|---|---:|---|
| fsdt | 218 | _require_kernel_owner, _require_currency_match, _require_adjustment_consistent, _require_value_formula, _require_valid_clock, _clocks_equal |
| temporal | 163 | parse_iso, _is_frozen, bind_clocks, validate_calendar, quality_pass |
| knowledge | 194 | _resolve_source_anchor, _parse_freshness, _is_stale, _untrusted_as_truth, chunk, index_chunk |
| harness | 217 | validate_graph, dispatch, handoff, merge_review, _require_owner, _require_schema_version |
| capability | 138 | designate, qualify, finalize |

**規則 F04-1**：Kernel 的 Oracle 取原 kernel 原始碼的對外函式契約；`SECOND_WRITER` 只在原碼明示單一 writer
時可判，否則 HOLD。
**規則 F04-2**：本 DMP 不代 Kernel Owner 寫規則；未具原文者維持 F04 HOLD。

## 8｜DOC14 ABI／AUDIT／R16

- **DOC14 ABI**：8 Port／63 欄的 type 未在原 artefact 宣告；本 DMP 只固定「欄名集合＋required 語義」，
  type 由 SWOF owner 補。未補前 `SWOF_ABI_HOLD` 不變。
- **AUDIT**：A01–A16 需原 AUDIT 全文；未具前 `AUTHOR:AUDIT_REGRESSION_HOLD` 不變。
- **R16**：需原 W0 Reader 具名 principal；本 DMP 不指定、不代簽。

## 9｜A5 機械核（本 DMP 自身）

見 `A5_MECHANICAL.json`：檢查 8 節齊備、每個 token 有映射或明列 UNMAPPED、B3 每個 kind 有規則、
R-12 三前置逐項有落點。**這是機械核，不是語義接受。**

## 10｜採納與施工順序

1. Owner 對本 DMP 作 A6（文件 scope：`B1-DMP_r1`），並在其中明列是否 `B3_CONSTRUCTION_AUTHORISED`。
2. 採納後依 §1–§3 重跑 B2 的 164 HOLD（只受影案）。
3. 依 §4–§5 處理 B3 與 BASE-017；未列批准者不動。
4. §6–§8 未具者維持 HOLD，不假宣。
