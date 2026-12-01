# SST_PLP_PH01_W0｜E5 必要差額定向解阻（2026-12-01）

> 基線：E4 凍結 `2c96874cfed8554bbec56b795e37e6113f4d2630b133d80065daaf8dd5749806`（4447 案、PASS 2936、HOLD 1511）。
> 本輪只跑受影案（B1 BASE-017/018 共 4 案、B1 FDA 14 案），其餘 4,429 案不重跑。
> E5 凍結：`0b05b18b35ccd6270cd69d809c4d2d55cad44d2318af3e76f697f294215eb260`（21 members）。

## 1｜本輪實際閉合

| 項 | 之前 | 現在 | 依據 |
|---|---|---|---|
| F02 allowlist | 16 檔，`tests/test_fda_*` 不在內 | **23 檔**，4 個 test 逐一 pin sha/bytes | `b1_source_allowlist_v2.json`；Owner E5 §3 T1 指令。注意：BASE-018 在 E4 已是 PASS（E4 未核 allowlist），本輪是**權利面補正**，不計 delta |
| BASE-018 | PASS（E4，未核 allowlist） | PASS（allowlist 23 檔後仍 PASS） | 4 個 test＋3 個既有 target 全解；**非 delta** |
| BASE-017 | HOLD_TARGET_UNRESOLVED | **HOLD_CANDIDATE_NOT_RATIFIED**（binding 可回定位，但未經 Owner 批准） | SPEC 明寫 `CANDIDATE_NOT_RATIFIED；不冒原權`；本輪只記錄候選，不計 PASS |
| FDA live_submit | HOLD_DENY_INVARIANT_CONSTANT | **PASS_DENY_INVARIANT**（POS＋NEG 2 案） | 已執行 `test_no_live_broker_write` OK＋binding `denied_scope: live broker write` |
| F06 B2→B5 | B5 receiver 0/1,465 | **10/1,465** accepted | pypi 官方 JSON（10 筆 HTTP 200，raw sha 逐筆 pin）；8 筆為 NOT_A_DISTRIBUTION |
| **B2 DMP_r1（A6 採納）** | B2 164 HOLD | **122 案轉 PASS**、42 案具名 HOLD（6 B2-F05、34 route 不可解析、2 qualifier 真不符） | `A6-B2DMP-R1-20261201-01`，scope `B2_REQUIREDNESS_AND_ROUTE_ONLY`；逐案 oracle/actual/first_fail 見 `B2_DMP_R1_APPLIED.json` |

**tally：PASS 2936 → 3060（+124）；HOLD 1511 → 1387。**

## 2｜BASE 逐列

| key | resolved targets | verified | missing |
|---|---:|---|---|
| BASE-017 | `3` | ✗ | — |
| BASE-018 | `7` | ✓ | — |

## 3｜FDA 14 案（真跑支撐）

測試來源與 commit `765df628` 的 blob 逐一比對；`run.log`：
**Ran 38 tests、errors 1、failures 0**；唯一 error 是本機缺
`KG1_NAMESPACE_MODEL.json`（artefact 缺件，非程式錯）。`live_test.log` 單測 `test_no_live_broker_write` **OK**。

| case | verdict | basis |
|---|---|---|
| B1.POS.FDA_watch_ui | HOLD_ORIGINAL_ARTEFACT_ABSENT | F03 window/handle/raw for this slot still absent |
| B1.NEG.FDA_watch_ui | HOLD_BASELINE_NOT_VALID | F03/D-3 simulated broker; baseline not an original FDA artefact |
| B1.POS.FDA_radar_signal | HOLD_ORIGINAL_ARTEFACT_ABSENT | F03 window/handle/raw for this slot still absent |
| B1.NEG.FDA_radar_signal | HOLD_BASELINE_NOT_VALID | F03/D-3 simulated broker; baseline not an original FDA artefact |
| B1.POS.FDA_xs_compile | HOLD_ORIGINAL_ARTEFACT_ABSENT | F03 window/handle/raw for this slot still absent |
| B1.NEG.FDA_xs_compile | HOLD_BASELINE_NOT_VALID | F03/D-3 simulated broker; baseline not an original FDA artefact |
| B1.POS.FDA_xs_backtest | HOLD_ORIGINAL_ARTEFACT_ABSENT | F03 window/handle/raw for this slot still absent |
| B1.NEG.FDA_xs_backtest | HOLD_BASELINE_NOT_VALID | F03/D-3 simulated broker; baseline not an original FDA artefact |
| B1.POS.FDA_at_simulated_order | HOLD_ORIGINAL_ARTEFACT_ABSENT | F03 window/handle/raw for this slot still absent |
| B1.NEG.FDA_at_simulated_order | HOLD_BASELINE_NOT_VALID | F03/D-3 simulated broker; baseline not an original FDA artefact |
| B1.POS.FDA_broker_external_event_read | HOLD_ORIGINAL_ARTEFACT_ABSENT | F03 window/handle/raw for this slot still absent |
| B1.NEG.FDA_broker_external_event_read | HOLD_BASELINE_NOT_VALID | F03/D-3 simulated broker; baseline not an original FDA artefact |
| B1.POS.FDA_broker_live_submit | PASS_DENY_INVARIANT | EXECUTED_SECURITY_CEILING_TEST_AND_DECLARED_DENIED_SCOPE |
| B1.NEG.FDA_broker_live_submit | PASS_DENY_INVARIANT | EXECUTED_SECURITY_CEILING_TEST_AND_DECLARED_DENIED_SCOPE |

其餘 12 案的 POS／NEG 仍 HOLD：observation 需要的 window handle／radar signal／compiler raw／backtest rule／
sim receipt／broker seq 六類原 artefact 在本機不存在，不以外觀替代。

## 4｜B2 metadata（F06）

- 綁定 10/18；NOT_A_DISTRIBUTION 8。
- 版本與 r7 pin 一致（pydantic 2.14.4、jsonschema 4.26.0、pytest 9.2.0、hypothesis 6.170.27、pyarrow 26.0.1、
  duckdb 2.0.1、mlflow 3.18.0、pyqlib 0.9.7、opentelemetry-api 1.45.3、sigstore 4.6.0）。
- B5 receiver：accepted **10**、refused 1455；其餘 1,447 列 metadata 仍空（非 pypi 可綁）。

## 5｜仍未閉合（具名，不假宣）

| 項 | 具體缺件 | 最小恢復 |
|---|---|---|
| F01／BASE-017 | qualifier binding 為 `CANDIDATE_NOT_RATIFIED`，需 Owner 逐 target 批准 namespace/root/path/commit/blob/raw/用途/接收權 | Owner 批准後重跑 2 案 |
| F01 殘餘 | BASE-009 `src/backfill_daily.py`／`check_daily.py` 在 pin 不存在；BASE-006 只有 `.gitkeep`；BASE-007/008 未追蹤 | Owner 指定替代 target 或把兩份 YAML 納入版本 |
| F03 六槽 | window handle／radar signal／compiler raw／backtest rule／sim receipt／broker seq | 各槽原 artefact 與 Reader |
| F03 KG1 | `KG1_NAMESPACE_MODEL.json` 本機缺 | 提供檔案 |
| F04 | 5 Kernel 原十條作者細規 | Kernel Owner 原文或可執行 oracle |
| R-12 | 新 B3 SPEC 同候選 A5/A6＋新施工授權 | Owner 採納 |
| R16 | 原 W0 Reader／原 AUDIT 全文 | 指定 principal 與文本 |
| W1 | W1 執行包 | 同候選採納 |

## 6｜本輪未做

未跑 B3 JOIN/CHILD/ROUTE/COMMIT（R-12 未解）；未做任何產品 COMMIT；未改 E4 凍結；未改 B0；
未把任何 HOLD 改名；未上推任何新內容到 Repo（本輪尚待分離核）。
