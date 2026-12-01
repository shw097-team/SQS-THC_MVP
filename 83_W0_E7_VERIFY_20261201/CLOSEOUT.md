# SST_PLP_PH01_W0｜E7 獨立核驗 CLOSEOUT

live repo：`6c4edaa563d4a66075f5cbd6995300f0f947e789`（main，E5 已推）

## 1｜本輪核驗

1. **B2 DMP_r1＋A6**：A6 candidate sha 與 DMP_r1 相符；A5 `PASS_MECHANICAL`；scope `B2_REQUIREDNESS_AND_ROUTE_ONLY`，排除 B3／product A6／R16／F01 批准。
2. **B2 122 案**：122 PASS 全部在 E4 原為 HOLD；每列有 rule／oracle.carrier_line／actual／first_fail；另有 **40 HOLD＋2 FAIL_QLF**。
3. **真分類**：全域 **PASS 3060／HOLD 1385／FAIL_QLF 2**（合計 4447）。
   E5 `hold_after=1387` 是「非 PASS」數（1385 HOLD＋2 FAIL），不是全為 HOLD。
4. **DMP_r2**：365 units，8 kind 全覆蓋；A5 `PASS_MECHANICAL`；owner／requiredness 各缺 104 列；**無 A6** → B3 仍 `HOLD_R12`，不得 JOIN／CHILD／ROUTE／COMMIT。
5. **Freeze 漂移**：E5 freeze `d22271b…` 24 members，其中 `50_PUBLISH/PUBLISH_RECORD.json` 在 freeze 後被 publish 重寫（bytes／sha 不符）；其餘 23/24 相符。此為 mutable 操作記錄，應排除於 evidence freeze。
6. **A6 性質**：delegated receipt，無 window id／無人類簽章；依 B1-MP A6 先例，需能回溯 Owner 明示授權。本輪記為「scope-bounded delegated record」，不代簽。

## 2｜剩餘（1387 非 PASS）

| 原因 | 數量 |
|---|---:|
| SPEC_AND_AUTHORITY（R-12） | 752 |
| SPEC_BASELINE | 278 |
| ABI | 73 |
| SOURCE | 69 |
| REAL_FIXTURE | 63 |
| ORACLE | 57 |
| UNCLASSIFIED_B2 | 34 |
| R16_AUDIT | 16 |
| ORIGINAL_ARTEFACT | 12 |
| ORACLE_B2F05 | 6 |
| PARITY | 6 |
| LOCATOR | 5 |
| FUO | 5 |
| DISCRIMINATING_INPUT | 4 |
| DEPENDENCY | 3 |
| OWNER_RATIFICATION | 2 |
| QUALIFIER_MISMATCH_FAIL | 2（FAIL，非 HOLD） |

## 3｜W1

**NOT_ADMITTED**：repo 無 W1 執行包、無同候選 A5/A6；W0 七件未全成立。

## 4｜裁決

| 項 | 值 |
|---|---|
| W0 | `W0_PARTIAL` |
| B2 A6 | `ACCEPT_B2_DMP_APPLIED_SCOPE_BOUNDED`（conditional on delegated A6） |
| B3 DMP_r2 | `CANDIDATE_A5_PASS_A6_ABSENT` → HOLD |
| 產品 COMMIT | 0 |
| FIN_ORDER | DENY |

## 5｜下一步（Owner）

1. 對 DMP_r2 作 A6（B3 施工授權；需明列 `B3_CONSTRUCTION_AUTHORISED`）。
2. BASE-017 逐 target 批准；F01 殘餘指定替代 target。
3. F03 六槽＋KG1、F04 Kernel 原文、R16 AUDIT／Reader。
4. 修正 E5 freeze：將 `50_PUBLISH/PUBLISH_RECORD.json` 移出 freeze 或重凍結。
5. 提供 W1 執行包＋同候選 A5/A6。
