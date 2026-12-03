# HANDOFF_DMP_r6 — W0 B1-MP 接續移交（給全新 SESSION）

> 2026-12-03（Asia/Taipei）｜`W0_PARTIAL / W1_NOT_ADMITTED / FIN_ORDER=DENY`
> 本檔是**唯一接續入口**。新 session 先讀本檔，再按 §6 的順序回開原件。不要從舊 prompt 重新推導。

## 1｜一句話現況

W0 已有一個「可比對、可重現、可判別」的下游閉環：B5 v6／B6 v3／B7 v5 三個產品版本已簽章 COMMIT、索引唯一 current、遠端已發布並讀回；**W0 七件仍一件未成立**，全部卡在四個外部缺件與 R16 真 principal。

## 2｜現行版本與釘值（全部已驗證）

| BID | current | raw sha256 | A6 | 已發布 |
|---|---|---|---|---|
| B3 | `SourceChildLedger.draft.v2.md` | `b9400813dfe8eae5ca9d6225c0f881bc78739211e08bb90e429a3bf0c8d348c1` | 舊（A6-B3COMMIT-V2） | 是 |
| B4 | `BrownfieldFitGap.draft.v4.md` | `914d29415e7dc4c81ac0fdf1d71dd00cd82a37cb27f55741623adf61b3facd80` | 舊（A6-B4COMMIT-V4） | 是 |
| B5 | `WheelAdmissionPlan.draft.v6.md` | `f52c7f9f4db162ca712f9f267cb47e0ad3a8be08fbabb46c197af72c4e19e857` | `A6-B5COMMIT-V6-20261203-01` | 是 |
| B6 | `FHSConsumerExitEdge.draft.v3.md` | `c936e936a0945ca83cf94d588361ad0cf9a5936737bc7f343db0f5ed149fa7a5` | `A6-B6COMMIT-V3-20261203-01` | 是 |
| B7 | `W0Handoff-TT.draft.v5.md` | `b21074131e0e8ef5f9ef5789d2bfbcb82c42d48c15b452a0313f2a032dc6410a` | `A6-B7COMMIT-V5-20261203-01` | 是 |

- 產品根：`W\SST_PLP_PH01_W0_B1-MP_E5_MIN_CLOSEOUT_20261202\products`（恰 5 檔，一 BID 一版）
- 索引：同根 `60_CLOSEOUT\PRODUCTS.json`（current 5、last_good 15，全部有 path 且 hash 相符）
- 被取代版本：`90_SUPERSEDED\products\`（v5/v3/v2/v4，不刪）
- A6 簽章收據：`W\SST_PLP_PH01_W0_B1-MP_DMP_r6\40_OPS\*.signed.json`（4 張，候選 preimage 全部存在且 sha 相符）

## 3｜本波已完成的三個實質修補

| 項 | 內容 | 反證 |
|---|---|---|
| B5 v6 | 兩筆 WHEEL_SLOT hold 的 `key` 補回 `SLOT:` 前綴（生產者側掉前綴，不是消費者該剝） | 結構核 6/6：唯一差異即該兩筆 |
| B6 v3 | `detail.payload` 由 Python literal 字串改為其所指的值（111 轉 JSON 陣列；8 個散文保持字串）。**未斷定欄型、未宣 ABI_BOUND** | 結構核 18/18；`value_identity_preserved` |
| B7 v5 | `input_refs.b6` 重釘至 B6 v3；`hold_set` 453 筆不動 | 結構核 12/12，diff 恰為 `{b6}` |

**B7 HoldSet 結論**：relative to 四上游 exact —— **437 distinct keys / 453 reason records**，`hard_findings 0`，refs 4/4 正確。檢查器 `b7_exact_set_v3.py` 六項硬化、13 臂反證全過。

**重要更正**：DMP §0.3／SΔ 附錄 D 的「missing 52／extra 2」是以 hold 記錄自身字串 join 的產物；以所屬 Unit 自身 key 為權威是 **missing 50／extra 0**，兩 Slot 本已正確。

## 4｜權位與簽署（OWNER 裁決已落地）

- 視窗 `WIN-098188a241a2`，task `SST_PLP_PH01_W0_B1-MP_DMP_r6_20261203`，scope 含 `b3/b4/b5/b6/b7_commit, index_update, publish`，ceiling `HOST_OPERATIONS`，ops **4/8**。
- **OWNER 裁決**：保留既有 owner key passphrase envelope 與口令視窗；不因源自 FHS／SBL／HGK 即視為殘留；OpenSSH 僅為可選替代，不列本波遷移。→ `native_sign.py` 為已自證的可選件（機制 6/6；真金鑰 `KEY_LOCKED`，因有口令）。
- **開新視窗前先跑 `python owner_window.py status`**：若 `usable=true` 且 scope 足夠，直接沿用——重開會重寫 rights receipt，使已簽版本的 rights 釘失效；且第二個視窗會被**靜默拒絕**（OWNER 看不到任何視窗）。

## 5｜具名 HOLD 與 Resume（新 session 照此判斷可否動工）

| ID | 阻擋 | Resume predicate |
|---|---|---|
| `H-R16` | W0 第 6 件、正式接受 | 由原 Source/Reader/Policy 具名採納一個**非同一 Maker 權限**的 Checker，並能過四負控（Maker 改 Expected／Maker 改 verdict／Checker 改 candidate／Checker 越界讀寫）。現有 `R16_codex_verdict.json` 只 4 件、缺 B4、只到 v3，且自陳僅程序分離 |
| `H-DOC14` | B5 兩 Slot 真 ABI、B6 8 Port／63 欄真 typed ABI | 原件，或 Port 雙端受界採納的等價合同（含每欄 type/requiredness/方向＋delete/wrong-type 反例） |
| `H-AUDIT16` | W0 第 5 件、B8 16 AUDIT | 逐 A-ID 給原 clause/purpose、CaseID、合法 baseline、Expected/FirstFail、Reader |
| `H-ORACLE` | T2 全面施工 | B3 11 Child 原值／Oracle、B2 80 non-Q 父源 raw、F04 十細規，逐 key 給原值或原具權替代 |
| `H-R12` | B3 產品效果 | 新 S3 同候選 A5/A6、新 scope/Host/OutputRoot 權、兩份 29,624 B 舊 draft reconcile |
| `H-W1` | W1 准入 | W1 入口包＋四 Ready＋原 Reader 真讀回 |

**可以不動這些 HOLD 就做的事**（新 session 優先）：B4 自身四證據（git/func/auth/phys）在現有 repo 的可判別部分；B8 五 Control 在現有原規格下的可實作部分；把 `reason_divergence` 的 382 筆等價規則併入 B7 文件正文（純文字）。

## 6｜新 session 開工順序

1. `skill_view('sst-w0-batch-execution')` 與其 `references/hold-set-join.md`（本波教訓已寫入）。
2. 讀本檔 §1–§5。
3. 核現地：`products/` 5 檔 hash、`PRODUCTS.json` current、`40_OPS` 4 張 A6 的候選 preimage。
4. 跑 `python 10_CODE/b7_exact_set_v3.py --out <新名>` → 應得 `EXACT 437/453`。若不得，先查 change cone，不要改檢查器。
5. 跑 `python 10_CODE/selftest_b7_v3.py`（需改名輸出）→ 應得 13/13。
6. `owner_window.py status`；足夠則沿用，不足則請 OWNER 開新窗。
7. 才開始 §5「可以不動 HOLD 就做的事」。

## 7｜檔案地圖

```
W\SST_PLP_PH01_W0_B1-MP_DMP_r6\
  10_CODE\        b7_exact_set_v3.py（活動檢查器）｜selftest_b7_v3.py｜build_b6_v3.py
                  build_b7_v5.py｜dmp_commit.py（簽章+單檔寫入+索引）｜native_sign.py（可選）
                  b7_exact_set.py / v2 / selftest_b7.py / build_candidates.py / a5_struct.py（v1 世代，歷史）
  30_VERIFY\      活動核證：B7_EXACT_SET_V3.rev2 / V3_POST｜SELFTEST_B7_V3.rev2
                  A5_STRUCT_B6_V3.rev2 / A5_STRUCT_B7_V5｜NATIVE_SIGN_SELFTEST
                  HYGIENE_AUDIT｜PUBLISH_RECEIPT_r6 / _r2
  90_SUPERSEDED\30_VERIFY\  9 件被取代或候選階段核證＋STATUS_SUPERSEDED.md
  40_OPS\         4 張 A6 signed receipt
  60_CLOSEOUT\    STATUS_T1_DMP_r6｜STATUS_R2_COMMITS｜STATUS_R3_HARDENING｜STATUS_R4_BATCH2｜HANDOFF_DMP_r6
  60_CLOSEOUT\candidates\  4 個 A6-pinned preimage（必須保留，A6 body 指向此路徑）
W\_e8_publish_wt\85_W0_B1-MP_DMP_r6_20261203\   發布副本，manifest 與 products 已 5/5 一致
```

## 8｜禁止事項（本波已驗證的教訓）

- 不要為了「更新日期」重開視窗、重簽未受影版本、重跑未受影產品。
- 不要以 hold 記錄自身的字串做 join（會得出 52/2 的假數字）；以所屬 Unit 自身 key 為權威。
- 不要只檢查 reason 非空；必須用宣告式規則（B3 前置詞、B5 disposition、B6 physical_status、B4/B7 逐字）。
- 不要讓 `input_refs` 的鍵大小寫導致比對永遠為空（本波已抓到一個結構性假綠）。
- 上游 body 一改，下游 `input_refs` 必失效；批次處理，不要每修一項就升版。
- 不要把候選或候選階段核證留在活動層；也不要把活動核證誤放 `90_SUPERSEDED`。
- 不得以結構 PASS、COMMIT、程序分離或局部切片冒充正式接受。

## 9｜claim ceiling

可主張：三個產品版本已簽章 COMMIT、索引與目錄一致、遠端已發布並逐成員讀回、B7 HoldSet 相對四上游 exact、B6 typed 化未宣 ABI。
不主張：任何原 Reader／R16 接受、W0 任一件成立、W1 准入、DOC14/A01–16/Oracle 已具。

## 10｜R7 續接（2026-12-03 晚）— 本檔 §6 第 4／5 步已被 R7 修正

`STATUS_R7_FUNC_B8_CONTROLS.md` 已把 §6 的第 4、5 步落地，並修掉兩個會讓它們變成假綠的缺陷：

1. `selftest_b7_v3.py` 現在吃 `--out`；`b7_exact_set_v3.py` 的 `FILES` 改由 `PRODUCTS.json` 的 `current` 解析（原本寫死 v2/v4，兩檔已被移入 `90_SUPERSEDED/`，照 §6 第 4 步打會 `FileNotFoundError`）。
2. 舊 `B7_EXACT_SET_V3_POST.json` 綁的是 B6 v2／B7 v4（上一代）；現行收據是 `B7_EXACT_SET_V3.POST_CURRENT.json`，`EXACT 437/453`、`hard_findings 0`、`index_pin_drift {}`。
3. §5「可以不動 HOLD 就做的事」第 1 項（B4 四證據）與第 2 項（B8 五控制）已產出：`B4_FUNC_PROBE.json`（7 資產 `FUNC_POS_NEG_EXECUTED`、零副作用含正控與元控制）、`B8_CONTROL_CHECK.json`（F01 24/24、F02 63/63 於活動規格已封閉；F03 仍開；A01–A16 原文已依 sha 綁定）。
4. 尚未做：§5 第 3 項（382 筆等價規則併入 B7 正文）。它與 F03 補釘都是**產品變更**，需 OWNER 在場開一次口令視窗，並同批重跑 B5／B6／B7 的 refs 與 exact-set 後重簽；不要單獨為文字開窗，否則現有 5 個 current 會變 `RIGHTS_UNVERIFIED`。
