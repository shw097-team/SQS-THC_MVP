# STATUS_R7 — B4 func/phys 執行證據、B8 五控制回歸、檢查器釘圖修正

> 2026-12-03（Asia/Taipei）｜`LOCAL_ONLY / ENGINEERING_EVIDENCE / W0_PARTIAL / W1_NOT_ADMITTED / FIN_ORDER=DENY`
> 承接 `HANDOFF_DMP_r6.md` §5「可以不動 HOLD 就做的事」第 1、2 項，並修掉在動工前實際撞到的兩個自體缺陷。
> 本輪**未開口令視窗、未簽章、未改任何產品 bytes、未發布**；所有產物只落在 W 的 `10_CODE/`、`30_VERIFY/`、`90_SUPERSEDED/`。

## 0｜開工即撞到的兩件事（先修，否則後面全是假綠）

| # | 缺陷 | 實況 | 修法 |
|---|---|---|---|
| D1 | 活動檢查器釘在**已被取代**的產品檔名 | `b7_exact_set_v3.py` 的 `FILES` 寫死 `FHSConsumerExitEdge.draft.v2.md` / `W0Handoff-TT.draft.v4.md`；兩檔已移到 `90_SUPERSEDED/products/`，因此 **HANDOFF §6 第 4 步照打會 `FileNotFoundError`** | `FILES` 改由 `60_CLOSEOUT/PRODUCTS.json` 的 `current` 解析，並把 index 的 `sha256` 一併帶入；實測 `index_pin_drift` 為空才算通過 |
| D2 | `B7_EXACT_SET_V3_POST.json` 綁的是**上一代**產品 | 該收據 `producer_pins` = B6 `e58f8eec`(v2)／B7 `b4ea7469`(v4)，而 current 是 B6 `c936e936`(v3)／B7 `b2107413`(v5)。主包 §2.7 早已點名此事，但收據本身一直沒重生成 | 以真 current 重生成 `B7_EXACT_SET_V3.POST_CURRENT.json`；舊 POST 不刪、留歷史 |

**這正是 skill 寫的「乾淨、可信、錯的牆」**：舊收據讀起來是 `EXACT 437/453`，但它證的是舊世代。

### 重生成結果（真 current）

| 項 | 值 |
|---|---|
| verdict | `EXACT` |
| expected／declared | 437 keys／453 records（兩側相等） |
| hard_findings | 0 |
| input_refs_missing／wrong | `[]`／`[]` |
| producer_pins | B3 `b9400813`、B4 `914d2941`、B5 `f52c7f9f`、B6 `c936e936`、B7 `b2107413` |
| 收據 | `30_VERIFY/B7_EXACT_SET_V3.POST_CURRENT.json`（sha256 `b4df092d…`） |

`selftest_b7_v3.py` 同時加 `--out`，對 current 重跑 **13/13 PASS**（`SELFTEST_B7_V3.POST_CURRENT.json`），含 A12 規則總體性（382 筆文字差異全部由宣告式規則吸收、無一逃逸）。

## 1｜B4 四證據的 `func`／`phys`：7 個資產由 `NOT_PROBED` 轉為**實際執行**

`10_CODE/b4_func_probe.py` → `30_VERIFY/B4_FUNC_PROBE.json`（sha256 `db391a71…`）。

| 資產 | 類型 | 結果 |
|---|---|---|
| BASE-001 `fsdt` | 五 Kernel | `FUNC_POS_NEG_EXECUTED` 4/4：`validate_contract`→`CONTRACT_VALID`；`compute_value(10,3,×2)=60.0`；錯幣別→`CurrencyMismatchError`；偽 owner→`OwnerMismatchError` |
| BASE-002 `temporal` | 五 Kernel | 4/4：時鐘有序→`CLOCK_BOUND`；`validate_calendar`→`CALENDAR_VALID`；availability>decision→`LookaheadError`；`-draft` 版本→`StaleVersionError` |
| BASE-003 `knowledge` | 五 Kernel | 4/4：`DOC-04#CH10`→`CHUNKED`→`INDEXED`；寬鬆 anchor→`BroadLocatorError`；`untrusted_as_truth`→`ContextPoisoningError` |
| BASE-004 `harness` | 五 Kernel | 4/4：DAG→通過；ACK→通過；環→`CircularDependencyError`；缺 ACK→`AckMissingError` |
| BASE-005 `capability` | 五 Kernel | 4/4：合格 provider→`DESIGNATED`；有 manifest→`QUALIFIED`；未合格→`ProviderUnqualifiedError`；`DEFERRED`→`NativeControlUnsuppressedError` |
| BASE-014 `fda_router` | 七 FDA | 6/6，含**窮舉性質**：8 flag 組合 × 4 matrix × 4 action = 128 次呼叫，`financial_side_effect=True` **0 次**落到 `CUA/UFO2`（一律 `HITL`） |
| BASE-015 `fda_lease` | 七 FDA | 7/7：第二 writer→`LeaseDenied`；無 checkpoint 轉移→`ValueError`；已生效再重放→`False`；狀態未知→`UnknownState`；`idempotency_key` 決定性 |
| BASE-013／017／018 | 資料載體 | `NOT_A_CALLABLE`（yaml／md，無可執行對象） |
| BASE-016 `xq_native_adapter` | 七 FDA | `IMPORT_ONLY`：需活體桌面，**未執行**，不記 PASS |

**觀察器**：`sys.addaudithook` 全程監看——路徑寫入 0、網路事件 0、子程序 0，且**正控成立**（同一 hook 確實看到探針自己的暫存寫入），所以「零副作用」不是空集合的假綠。另有**元控制**：把 `route()` 換成會回 `CUA` 的洩漏版，性質檢查立刻抓到 16 筆外洩（`meta_controls.pass=true`）。

**claim ceiling（寫進收據，不可省略）**：Expected 來自各模組自己宣告的契約（docstring，另存 sha），**不是原 Domain Oracle**。因此 `authority_evidence` 仍 `NOT_BOUND`、`oracle_status` 仍 `ORACLE_UNBOUND`、`decision_unchanged` 仍 `HOLD`。**7 個資產不因本輪變 KEEP。**

## 2｜B8 五控制：對「活動規格」跑，不對產品跑

先釐清一個容易誤判的事實：**五份產品沒有任何 `case_ids`**（B3/B4/B5/B6/B7 五個 payload 的 unit 鍵集合裡都沒有）。產品是 unit 層 disposition ledger，Case 層在原 S1–S8 §06。所以 B8 的 C01/F01/F02/F03/C02 只能在**原規格**上跑。

`10_CODE/b8_control_check.py` → `30_VERIFY/B8_CONTROL_CHECK.json`（sha256 `2ba0e12a…`）。

| 控制 | 判準 | 結果 |
|---|---|---|
| `CTL-F01` | 24 個 author-split Child 必須拆成 `DELETE_CHILD` / `DELETE_NEG` / `FIELD_<x>` 三案，且**三個 FirstFail 互異**（單一 baseline） | **`CLOSED_IN_ACTIVE_SPEC` 24/24**（B0 1＋B3 11＋B4 9＋B5 3）；例：`TRACE_ORPHAN` / `NEG_MISSING` / `CHILD_RULE_HOLD` |
| `CTL-F02` | 63 個 `PORT_FIELD` 必須各有 POS＋`delete_field`＋`wrong_type` 三案，且規則同時具名 `SW_FIELD_ORPHAN`、`SWOF_ABI_HOLD`、`ABI_UNBOUND` 優先序 | **`CLOSED_IN_ACTIVE_SPEC` 63/63** |
| `CTL-F03` | B5 recipe 對 B6 §04.EX 必須給 `filename@sha`，不能只寫「設計 pin」 | **`OPEN`**：2 次引用、0 個具名 sha → 具名 Resume（B5 recipe 補 pin） |
| `CTL-A01A16` | A01–A16 控制原文必須可依 sha 綁定、16 列齊 | **`BOUND`**：控制包 `dfb004a2…` 在庫（`…\SST_PLP_PH01_W0_B0-B8_本地GPT_WORK_最小執行控制包_2026-11-24_r1.md`），§09 十六列完整 |
| `CTL-C01` | 歷史 4,461 案 replay | `DEFERRED`：無 replay corpus 可綁，缺件具名 |
| `CTL-C02` | B0 R/P/M | `DEFERRED`：需原 `RequiredSetSpec`＋B0 Original Reader，M0 只是歷史投影 |

### 這一節真正改寫了什麼

- **F01／F02 不是未解缺陷，是已在 r7／r4 活動規格修好、只是沒人回頭認證**。本輪把它變成可重跑的判定（含「三個碼互異」這個真正的 predicate，而不是「case id 有沒有出現」這個代理）。
- **A01–A16 的「原文缺件」判斷可以下修**：控制包依 `04a5d0b5`（AUDIT r1）與 `dfb004a2`（CONTROL）兩個 sha 都在庫且**逐 byte 相符**，A01–A16 逐條責任與原入口可回開。`H-AUDIT16` 從「原文缺件」收斂為「原文已綁、只缺原 Reader 判定」。
- **F03 是真的還開著**，而且只有 P3 等級：B5 對 B6 §04.EX 只寫「設計 pin」，沒有 pin 值。

## 3｜本輪**沒有**做的事（防冒）

- 未開 owner 口令視窗、未簽任何 A6、未 COMMIT、未改五份產品任何 byte、未動 `PRODUCTS.json` 的 current、未發布。
- 未宣任何 B4 資產 KEEP；未宣 B8 任一 Case PASS；未宣 A01–A16 已審結；未宣 `W0_COMPLETE`、`W1_ADMITTED`。
- 未碰 B3 停工（R-12 三前置仍缺）、未碰 R16（真 principal 仍未具）。

## 4｜下一步（依可動性排序）

| 序 | 工作 | 是否需要口令視窗 | 前置 |
|---:|---|---|---|
| 1 | `F03` 補釘：B5 recipe 引 B6 §04.EX 的 `filename@sha` | **需要**（產品 v7 變更 → COMMIT＋A6） | 視窗＋B5 作者 |
| 2 | 把 382 筆等價規則併入 B7 正文（純文字） | **需要**（B7 v6 → COMMIT＋A6；上游 body 一改，B7 refs 需同批重釘） | 視窗＋同批重跑 exact-set |
| 3 | B4 `BASE-013..018` 其餘 FDA 真呼叫（`fda_lease` 已做） | 否 | 原 FDA 合法只讀對照 |
| 4 | `CTL-C02` B0 R/P/M | 否（但需原件） | 原 `RequiredSetSpec`＋B0 Reader |
| 5 | `H-R16`／`H-DOC14`／`H-ORACLE`／`H-R12`／`H-W1` | 否 | 各原具權者具名 |

**視窗風險提示（本輪選擇不開的理由）**：`HANDOFF_DMP_r6` §4 已記載重開會重寫 rights receipt，使已簽版本的 `usage_evidence_sha`／`authorization_sha` 釘失效。若只是為了 F03／B7 文字而開，必須同一輪把 B5＋B6＋B7 的 refs 與 exact-set 一起重跑重簽，否則會把現在已成立的 5 個 current 版本弄成 `RIGHTS_UNVERIFIED`。這件事應由 OWNER 在場、一次成批做。

## 5｜產物與層級

| 檔 | 層 | 說明 |
|---|---|---|
| `10_CODE/b7_exact_set_v3.py` | 活動 | `FILES` 改由 index 解析、新增 `index_pin_drift` |
| `10_CODE/selftest_b7_v3.py` | 活動 | 加 `--out` |
| `10_CODE/b4_func_probe.py` | 活動（新） | 11 個資產的 func/phys 探針＋audit hook＋元控制 |
| `10_CODE/b8_control_check.py` | 活動（新） | B8 五控制回歸（F01/F02/F03/A01A16，C01/C02 具名延後） |
| `30_VERIFY/B7_EXACT_SET_V3.POST_CURRENT.json` | 活動 | 真 current 的 exact-set 收據 |
| `30_VERIFY/SELFTEST_B7_V3.POST_CURRENT.json` | 活動 | 13/13 |
| `30_VERIFY/B4_FUNC_PROBE.json` | 活動 | 7 資產執行證據 |
| `30_VERIFY/B8_CONTROL_CHECK.json` | 活動 | 五控制判定 |
| `90_SUPERSEDED/30_VERIFY/B4_FUNC_PROBE.rev1_*`、`.pre_fix_*`、`B8_CONTROL_CHECK.rev1..rev4_*`、`B7_EXACT_SET_V3.*`（舊） | 歷史 | 保留每次自我更正的痕跡，不刪 |

## 6｜claim ceiling

可主張：舊 exact-set 收據綁錯世代且檢查器釘到已刪檔名（已修並以真 current 重生成、13/13）；7 個 B4 資產的 `func`／`phys` 已實際執行且零副作用（有正控與元控制）；F01／F02 在活動規格已封閉且判定可重跑；A01–A16 原文已依 sha 綁定；F03 仍開且已具名 Resume。
不主張：任何產品 Case 執行或接受、任何 B4 資產 KEEP、B8 任一 A-ID 審結、R16、W0 任一件成立、W1 准入、DOC14／Oracle 已具。


## 7｜同一輪追加：B7 v6 已 COMMIT 並發布（視窗 WIN-6d66ad76e0db）

OWNER 於 13:2x 完成口令輸入，視窗 `WIN-6d66ad76e0db`（scope `b3..b7_commit,index_update,publish`／ceiling `HOST_OPERATIONS`／12 ops）。

| 步 | 實況 |
|---|---|
| 交易器修正 | `dmp_commit.py` 三處真缺陷先修：①scope 改**精確成員**匹配（`b7_commit` 不再靠 substring）；②寫入迴圈處理短寫並 `fsync`；③readback 不等即 `UNKNOWN_READBACK_MISMATCH` 且**不切 index**；index 另以 `.engineering.new` + `os.replace` 原子落盤 |
| 候選 | `build_b7_v6.py` → `candidates/W0Handoff-TT.draft.v6.md`（138,558 B，`da9d253f…`）；語義差恰為 `version`＋`hold_reason_rule`，`hold_set/units/expected_set/input_refs` 逐項不動；簽前在暫存集上跑 exact-set **EXACT 437/453** |
| COMMIT | `A6-B7COMMIT-V6-20261203-01` 簽章 PASS，`preimage=ABSENT`、`WriteSet=[products/W0Handoff-TT.draft.v6.md]`、完整寫入 138,558 B、readback 相等；收據 `40_OPS/A6-B7COMMIT-V6-20261203-01.signed.json` |
| 索引 | `current` 5/5；B7 → `W0Handoff-TT.draft.v6.md`／`da9d253f…`；v5 移入 `90_SUPERSEDED/products/` |
| 簽後重驗 | `B7_EXACT_SET_V3.POST_V6.json` = `EXACT 437/453`、`hard_findings 0`、`input_refs_wrong []`；`SELFTEST_B7_V3.POST_V6.json` = **13/13 PASS**（A12 規則總體性仍成立） |
| 發布 | `25fdec0f…` → `7ca5eb20…`（fast-forward、非強推、30 檔）；遠端以 contents API 逐檔 base64 解碼重算 **10/10 byte-equal、products 5/5**；收據 `30_VERIFY/PUBLISH_RECEIPT_r7.json` |

**`hold_reason_rule` 內容**：`identity=(source, enclosing unit_id)`（key 取所屬 unit，不取 hold 記錄自身字串）；五來源規則（B3 `EXACT_NOT_READY::`/`POINTER_HOLD::`、B4 逐字、B5 `<disposition>`、B6 `<physical_status>`、B7 `<unit disposition>` 且 `EXPECTED_NOT_OBSERVED` 必帶 hold）；總體性要求 `observed − rule_vocabulary == []`，並註明「 plausible-but-wrong（如 ledger key 上的 `DEFER_EWI`）必拒」。`measured` 記 453／437／382／0。**不內嵌任何收據 hash**，因收據釘的是當時 bytes，commit 後必然過期——規則本身每次重跑都重證。

**仍未做**：F03（B5 recipe 對 B6 §04.EX 的 `filename@sha`）屬**原 S5 規格**層，需原 B5 作者 PD_PATCH＋規格 A5/A6，不是產品 COMMIT 能解的，維持具名 HOLD。`H-R16`／`H-DOC14`／`H-ORACLE`／`H-R12`／`H-W1` 不變。W0 仍 `W0_PARTIAL`（七件 0/7 不因本輪改變）。
