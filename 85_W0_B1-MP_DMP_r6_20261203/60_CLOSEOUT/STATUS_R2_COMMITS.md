# STATUS_R2 — B5 v6 / B7 v4 兩筆真產品 COMMIT 與 B7 exact HoldSet 閉環

> 2026-12-03（Asia/Taipei）｜`LOCAL_ONLY / ENGINEERING_EVIDENCE / W0_PARTIAL / W1_NOT_ADMITTED / FIN_ORDER=DENY`
> 本檔承接 `STATUS_T1_DMP_r6.md`。T1 當時記錄的是「無活動權位」狀態；本檔記錄 OWNER 開窗後的實際結果。
> 仍非 A5（分離）、非 A6 接受、非 R16、非 W0 完成。

## 1｜權位

| 項 | 值 |
|---|---|
| window_id | `WIN-098188a241a2` |
| task | `SST_PLP_PH01_W0_B1-MP_DMP_r6_20261203` |
| scope | `b7_commit, b5_commit, b3_commit, b4_commit, b6_commit, index_update, publish` |
| effect ceiling | `HOST_OPERATIONS` |
| TTL / ops | 2.0 h；`max_ops=8`，本輪用 **2** |
| 口令 | 由 OWNER 於可信本機介面自行輸入；本代理未接觸、未記錄、未傳輸 |

## 2｜兩筆 COMMIT（真簽、真寫、真讀回）

| BID | A6 | candidate sha256 | bytes | ops | readback |
|---|---|---|---:|---:|---|
| B5 | `A6-B5COMMIT-V6-20261203-01` | `f52c7f9f4db162ca712f9f267cb47e0ad3a8be08fbabb46c197af72c4e19e857` | 89,009 | 1 | equal |
| B7 | `A6-B7COMMIT-V4-20261203-01` | `b4ea746980415da089a62edaa63d3789884b1a4eb042c475315d99d8b86ee27a` | 136,703 | 2 | equal |

收據落在 `40_OPS/*.signed.json`，欄位沿用 `SST.PH01.W0.A6/1`：`body.payload_sha256`、`signature_hex`、`window_id`、`ops_used`、`signed_at`。候選路徑 `60_CLOSEOUT/candidates/`，`preimage=ABSENT`，`write_set` 各一檔，`output_root` 為原 products 根。

**未做**：未改已簽歷史 payload、未重簽未受影版本、未把簽章當產品接受。

## 3｜B5 v6 的實質變更（生產者側）

只改兩筆 WHEEL_SLOT hold 記錄的 `key`，使其等於該 Unit 自身 key：

| Unit | 舊 | 新 |
|---|---|---|
| `B5.U0084` | `CONTRACT-ABI` | `SLOT:CONTRACT-ABI` |
| `B5.U0085` | `FHS-EXIT` | `SLOT:FHS-EXIT` |

依 DMP §10「Slot identity 只依原 key `SLOT:CONTRACT-ABI`/`SLOT:FHS-EXIT`；原裸名須原 identity 映射…不能通用去前綴」，缺陷在生產者掉前綴，故修生產者，不在消費者剝前綴。

`A5_STRUCT_CANDIDATES.json` 的 `a5_b5` 以逐欄比對證明：units 85、unit_id/key/kind 與順序全等、disposition 全等、`detail` 全等、payload `version` 未動，**唯一差異就是上表兩筆**。

## 4｜B7 v4 的實質變更（消費者側）

| 項 | v3 | v4 |
|---|---:|---:|
| `hold_set` 記錄 | 387 | **453** |
| distinct `(source, full_key)` | 387 | **437** |
| `input_refs` | b3, b5, b6 | b3, b4(**新**), b5(改釘 v6), b6 |
| 缺件 | 50 B4 + 缺 b4 ref | 0 |

補入的是 B4 自身 payload 的**全部 66 筆 reason 記錄**（50 個 distinct unit，其中 16 個 unit 各有 2 個原因），逐欄 verbatim 抄錄 `full_key / reason / owner / resume_input`，`unit_id` 由所屬 Unit 綁定。依 r4 §07.4 step 3「保同 key 所有原原因／Owner／Resume／source／unit_id，不因多原因抹除」，故**未去重**。

`a5_b7` 證明：21 個 unit 全等、`tt_id/version/effect/fin_order/expected_set/fuo_claim/w0_complete` 全等、v3 的 387 筆全數保留、新增恰為 B4 且逐筆 verbatim、b3/b6 ref 未動、b4 為 B4 raw sha、b5 改釘 v6 raw sha、distinct 437、records 453。

## 5｜核證結果

| 檔 | 內容 | 結論 |
|---|---|---|
| `B7_EXACT_SET.rev2.json` | 修補前基線（v3 vs 四上游） | `missing 50`（全 B4）、`extra 0`、`input_refs` 缺 b4 |
| `SELFTEST_B7.rev3.json` | v1 consumer 9 臂 | **9/9 PASS**（含 producer sha drift、slot 前綴剝除、input-ref 單獨缺失） |
| `A5_STRUCT_CANDIDATES.json` | 兩候選逐欄結構核 | **23/23 STRUCT_OK** |
| `B7_EXACT_SET_V2_POST.json` | **已 COMMIT 的 live current** | **EXACT：437 keys / 453 records 兩側相等**，missing 0／extra 0／count_loss 0／empty_reason 0／dups 0／refs 正確 |

`reason_divergence = 382` 為**資訊性**：B7 對已 join 的 B3/B5/B6 自行改寫 reason 文句（例如生產者 `NOT_READY:EXACT_NOT_READY` → B7 `EXACT_NOT_READY::PRESERVE_ROUTE`）。核證規則因此定為「記錄數不得減少、reason 不得為空」，而非字串全等；新 join 的 B4 66 筆為 verbatim，不產生 divergence。此一區分寫在收據的 `reason_divergence_note`。

## 6｜與 DMP／SΔ 診斷數字的差異（須更正）

| 來源 | missing | extra | 機制 |
|---|---:|---:|---|
| DMP §0.3、SΔ 附錄 D | 52 | 2 | 以 hold 記錄自身字串 join |
| 本輪（所屬 Unit 自身 key 為權威） | **50** | **0** | 兩 Slot 本已在 B7 正確；缺口即 B4 50 unit 與 `input_refs.b4` |

本次另在 `slot_map` 保留顯式映射（`CONTRACT-ABI → SLOT:CONTRACT-ABI` 等），不靠通用去前綴；B5 v6 修好後，該映射已非必要但仍留作審計與舊版相容。

## 7｜仍未成立（與 STATUS_T1 §5 相同，一項已可結）

| ID | 狀態 | 說明 |
|---|---|---|
| `H-GRANT` | **本輪已解**（`WIN-098188a241a2` 涵蓋 b5/b7 commit、index、publish） | 到期或新受影 effect 需另開 |
| `H-B4-JOIN` | **本輪已解**（B7 v4 已讀 B4 66 筆、`input_refs.b4` 已釘） | 原 B4/B7 雙端 Reader 的**具權接受**仍未取得 |
| `H-B5-SLOT` | **本輪已解**（B5 v6 補回前綴） | 同上，仍需原 Reader 接受 |
| `H-R16` | 未解 | 仍只有程序分離 PASS（4 件，缺 B4，且只到 v3）；無不同真實 effect principal |
| `H-DOC14` / `H-AUDIT16` / `H-ORACLE` / `H-R12` / `H-W1` | 未解 | 見 STATUS_T1 §5，本輪未動 |

**W0 七件**：第 4 件（B7 Handoff-TT 完整 HoldSet）之**工程條件**已具（437/437），但第 4 件仍要求原 TT/Wheel/Outcome 真義與原 Consumer 接受，故**仍未成立**。其餘六件不變。`W0_PARTIAL`、`W1_NOT_ADMITTED` 維持。

## 8｜claim ceiling

可主張：B5 v6 與 B7 v4 是在 `WIN-098188a241a2` 下、對凍結候選簽章後單檔寫入並逐 byte 讀回的真產品版本；B7 的 HoldSet 相對四上游已 exact（437 keys / 453 records）。
不主張：兩版已獲原 Reader 接受、B4 的 50 個 hold 理應屬當期必要集合（N/D/U 裁決屬原 Owner）、B7 理由/Owner/Resume 語義正確、R16 成立、W0 完成。
