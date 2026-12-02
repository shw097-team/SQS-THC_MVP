# E8 結案與移交（2026-12-02，供全新 session 接手）

## 0｜一句話狀態

`W0_PARTIAL`；五件產品已同候選 A6 落盤並成為**唯一 current**；R16 只到**程序層**（同模型）；B1 F01/F03 有實跑結論，F04/F05、B8、W0 七件、W1 未做。`FIN_ORDER=DENY`。

## 1｜路徑與身分

| 用途 | 路徑 |
|---|---|
| 唯讀知識根 K | `C:\Projects\Agent_Workspace\知識庫\SQS\【1】SST_PLP_PH01-04` |
| 唯一產出 W | `C:\Projects\Agent_Workspace\SQS-THC_MVP_Workspace` |
| 現行產品根 | `W\SST_PLP_PH01_W0_B1-MP_E5_MIN_CLOSEOUT_20261202\products\`（**只放 current，一 BID 一版**） |
| 歷史版本 | 同上 `90_SUPERSEDED\products\`（6 檔，已登錄 `PRODUCTS.json.last_good`） |
| 本波工程根 | `W\SST_PLP_PH01_W0_B1-MP_E8_20261202\`（10_CODE／30_VERIFY／40_OPS／50_VERIFIER／60_CLOSEOUT） |
| 發布遙測 | repo `shw097-team/SQS-THC_MVP`，波目錄 `84_W0_B1-MP_E8_20261202/` |
| 工作副本 | `W\_e8_publish_wt`（origin/main 的乾淨 clone，用於 tree/blob 讀取與發布） |

## 2｜現行產品（`PRODUCTS.json.current`，一 BID 一版）

| BID | 檔案 | raw SHA-256 | A6 |
|---|---|---|---|
| B3 | `SourceChildLedger.draft.v2.md` | `b9400813dfe8eae5ca9d6225c0f881bc78739211e08bb90e429a3bf0c8d348c1` | `A6-B3COMMIT-V2-20260812-01` |
| B4 | `BrownfieldFitGap.draft.v4.md` | `914d29415e7dc4c81ac0fdf1d71dd00cd82a37cb27f55741623adf61b3facd80` | `A6-B4COMMIT-V4-20260812-01` |
| B5 | `WheelAdmissionPlan.draft.v5.md` | `9dedb1e2377b5b2e973126c77f8936cbcf8f9294a261e2110608970f7c18215a` | `A6-B5COMMIT-V5-20260812-01` |
| B6 | `FHSConsumerExitEdge.draft.v2.md` | `e58f8eec10257a07b09ffaf4c8b109ab0d9b6f577e1e69698434cd8553abd4e6` | `A6-B6COMMIT-V2-20260812-01` |
| B7 | `W0Handoff-TT.draft.v3.md` | `2586c4420ccb97a9e688db5d568d7d66c353cc135912f08efa38b3cde8d8e223` | `A6-B7COMMIT-V3-20260812-01` |

另：`A6-B2DMP-R1-REPIN-20260812-01`（A6-02 的 detached row-digest 重釘，payload 未改）。

## 3｜簽章與核證（新機制）

- **Owner key**：`~/.ssh/sst_owner_ed25519`（口令保護，OWNER 自設；代理未接觸口令），指紋 `SHA256:VEY+UrDv2RJkTccBZXW4J6rxeLfznf8bkp+0tY2QJE8`。
- 簽章形：`ssh-keygen -Y sign -f ~/.ssh/sst_owner_ed25519 -n sst-a6 <payload>` → detached `.sig`；驗章只用 `.pub`。
- **舊 FHS envelope 已退役**（前幾輪收據仍以其窗口簽發，屬歷史）；排程器／專用帳號方案已被 OWNER 撤回，不得恢復。
- R16：`codex exec --skip-git-repo-check -s workspace-write --cd <50_VERIFIER> - < R16_BRIEF.md`，verdict 於 `50_VERIFIER\verdict\R16_codex_verdict.json`（PASS 4/4；**同模型，僅程序分離**）。

## 4｜本輪已完成的判定（勿重做）

| 項 | 結論 | 證據 |
|---|---|---|
| B1 F02 | 23/23 FABRIC 檔、commit `765df628`、blob＋raw SHA 全核，未受影不重跑 | `30_VERIFY/B1_REPO_READSET.json` |
| B1 F01 | BASE-017 `LOCATOR_EXACT`；BASE-006/007/008/009 `HOLD_TARGET_UNRESOLVED`（payload 無路徑或樹中確無） | `30_VERIFY/F01_LOCATOR_DECISION.json` |
| B1 F03 | guard `d_broker_live_submit` 對 5 類輸入恆回 `FIN_ORDER_DENY_ALWAYS`；socket spy 零連線；判為 `DENY_INVARIANT_CONSTANT`（政策成立、判別力不成立） | `30_VERIFY/F03_FDA_GUARD_RUN.json` |

## 5｜未完成與下一動作（按序）

1. **F04 五 Kernel 真 Oracle**：fsdt／temporal／knowledge／harness／capability，各建合法 POS ＋單變異 NEG；缺原 10 細規者標 `ORACLE_UNBOUND`，不得自造。
2. **F05 ROOTS 七根＋EDGE/SEC 九臂**：config/import/alias/exec/runtime/Host 逐根；九臂＝pin/epoch、逃逸/reparse/ADS、自授權、假 ACK、跨 subject、rights race、READ 寫、COMMIT 越界、UNKNOWN 重入。
3. **B8 五控制**：以 `verify_e8.mjs` 的 body-reader 形態改寫，Expected 由 S8 SPEC 導出；16 AUDIT 缺原文者 `HOLD_ORIGINAL_AUDIT_ABSENT`。
4. **W0 七件**（W0M §08.2 逐項取收據）→ **W1 四 Ready／OriginalWave/EWI/HardPred/Host/rights/ABI/Reader**。
5. 最後才動 `CURRENT`／`C-H`（只能由真 receipts 生成），並以 `publish_r5.sh` 形態增量上推＋遠端逐成員讀回。

## 6｜禁止事項（本波已定）

- 不得恢復 FHS／SBL／HGK runtime、排程器、專用帳號、提權前置；不得新增治理層或第二驗收平台。
- 不得以 Draft／COMMIT／結構自檢／GoalDone 代替接受；`FIN_ORDER=DENY` 全程有效。
- 不得把 superseded 版本放回 `products/`；不得改已簽 payload（採納事實只寫 detached receipt）。
- 不得重跑已接受未受影項、不得重置原 finding 額度（`fabricated_commit` 2 次、`STATE_CONFLICT` 5 次已用）。

## 7｜快速驗證指令

```
# 獨立 verifier（四產品＋九類變異）
"C:\Program Files\nodejs\node.exe" 50_VERIFIER\tools\verify_e8.mjs --candidate-dir 50_VERIFIER\candidate --pins 50_VERIFIER\expected\pins.json --specs 50_VERIFIER\expected\specs.json --out 50_VERIFIER\verdict\node_sanity.json
# 產品索引完整性
python -c "import json,hashlib,os;p=r'...\60_CLOSEOUT\PRODUCTS.json';d=json.load(open(p));print(all(hashlib.sha256(open(os.path.join(r'...\products',c['name']),'rb').read()).hexdigest()==c['sha256'] for c in d['current']))"
```
