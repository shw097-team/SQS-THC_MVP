# EVIDENCE_INDEX｜SST_PLP_PH01_W0_B1-MP 獨立證據型附錄入口

> 版本：`2026-11-30_r2_CODEX_FINAL`；角色：本包所有證據、來源、核證、採納、發布與未決的單一入口。  
> 原則：正文與證據分離；證據只記可回開的最小集合；不抄 LOCAL_ONLY 原值、不記秘密。  
> 狀態：文件 A5 見 `EVIDENCE/A5_VERDICT.md`；文件 A6 見 `../ADOPTION/A6_RECEIPT.md`；產品全部 `NOT_EXECUTED`。

## 1｜證據地圖

| 附件 | 內容 | 主要讀者 |
|---|---|---|
| [`SOURCE_DICTIONARY.md`](EVIDENCE/SOURCE_DICTIONARY.md) | G4／A4／W4／M0／BP／GC／S1–S8 的實際 bytes／行／SHA；GPT WORK r1 12 檔 hash | 所有人 |
| [`UNIT_CASE_MAP_B1-B3.md`](EVIDENCE/UNIT_CASE_MAP_B1-B3.md) | S1–S3 1,860 Unit／3,742 Case 逐 Unit 可逆定位 | 施工者、Checker |
| [`UNIT_CASE_MAP_B4-B8.md`](EVIDENCE/UNIT_CASE_MAP_B4-B8.md) | S4–S8 305 Unit／705 Case 逐 Unit 可逆定位 | 施工者、Checker |
| [`B6_PORT_FIELD_NEG.md`](EVIDENCE/B6_PORT_FIELD_NEG.md) | B6 63 欄×delete／wrong_type＝126 欄級 NEG | B6 施工者、Checker |
| [`GOVERNANCE_REVIEW.md`](EVIDENCE/GOVERNANCE_REVIEW.md) | 單一 human OWNER & issuer、角色分離、過重治理、雙去耦合實測、finding | Owner、Checker |
| [`V-D_RESULTS.md`](EVIDENCE/V-D_RESULTS.md) | V-D1–5 實際方法、Expected／Observed、修補、HOLD | 驗收者 |
| [`VERIFY_RESULTS.json`](EVIDENCE/VERIFY_RESULTS.json) | 獨立 deterministic oracle 的機器可讀結果 | 驗收者、自動化 |
| [`A5_VERDICT.md`](EVIDENCE/A5_VERDICT.md) | 同候選文件 A5 判定、scope、限制 | 驗收者、A6 記錄者 |
| [`REPO_READBACK.md`](EVIDENCE/REPO_READBACK.md) | 指定 Repo clone／commit／push／readback | 交接者 |
| [`../ADOPTION/A6_RECEIPT.md`](../ADOPTION/A6_RECEIPT.md) | 受界文件採納、主用、可施工宣達 | 所有人 |
| [`../MANIFEST.sha256`](../MANIFEST.sha256) | 本包全部交付檔 hash | 交接者 |

## 2｜來源與版本配對

| 代號 | 版本 | raw SHA-256 | 法位 |
|---|---|---|---|
| G4 | `SST_GEN4_重構方案_r3.md` | `660bce4e18a29f82f3b640121b4c97e9ee85b7863899afad149b01c98bf8c4cf` | 上位工程方案；不代 active SPEC |
| A4 | `SST_PLP_PH01_GEN4重構_ADR.md` | `bd680ae2c5b002537a2ad50e3e1439ad3424e02a0830488f96fd31ff36344d0b` | PH01 ADR 候選；未採納不切 active |
| W4 | `SST_PLP_PH01_W0M_實質正文_GEN4.md` | `7e132ec8d29d4f89c3e15dce05b32a95b9a5f0adc60f3f8a2030ec0f81f5e8ca` | W0M 母約候選 |
| M0 | `SST_PLP_PH01_W0_B0-MP_單一MD_2026-11-30_r1.md` | `91119ce12f3805392410903f903093ab13d6042da7c9ed06ae4c0532a98a8316` | B0-MP 歷史交接 |
| BP | `SST_PLP_PH01_W0_B1-MP_藍圖.md` | `d5bf64e7e7939ed22b2d27ac3a0da4523abb974e81b55452e50d576c3cc4e7e6` | 本輪詳規 |
| GC | `SST_PLP_PH01_W0_B1-MP_GPT_WORK_最小執行控制包.md` | `310fb8589869d1aa8228ffa49f70ac7823d4747a12623c3f36feb3d2dfbf359e` | GPT WORK E3 控制 |
| S1 | B1 r7 | `28437e1b249291f9a89c54c35c23fa11f515d1803c770d4a65e6b28f394f63f7` | 原 active bounded SPEC |
| S2 | B2 r7 | `acd3282319116142cf55b1bd7d109d1cf08a62907cd05dee8e65eef49554c340` | 原 active bounded SPEC |
| S3 | B3 r7 | `c1c9c5326a36c1e0e0b00dc1231b39b4f7c21e10a4f9320f2a4dbaabe6125ec5` | 原 active bounded SPEC；B3 HOLD |
| S4 | B4 r4 | `15a74095f1f0855c9d3efeb0efb7897564fa175d43e3b70e454358f7981bc5ae` | 原 active bounded SPEC |
| S5 | B5 r4 | `4c8af9a9fc1c8941d97bf6f3273ba51b4e331446f25788b762ebf33972dea29e` | 原 active bounded SPEC |
| S6 | B6 r4 | `bab32ae40e0caca101f1fe87c28b5aaf77ce3249dbaecc927cf05f68b59c2f00` | 原 active bounded SPEC |
| S7 | B7 r4 | `a78f3dc38f410bd9e72b247cc8de0853820b4d397ae4401ee51bd3c3ef2d0a55` | 原 active bounded SPEC |
| S8 | B8 r4 | `fdd364a767dcfad1f12d56884c779a9b9a592e4b667cadc54ac7ec30fbb3efe8` | 原 active bounded SPEC |

**版本配對：** B1–B3 r7 與 B4–B8 r4 各自 active；B0 r34 只承接原 scope；GPT WORK r1 是本包基線，其 12/12 manifest 已核。M0 五組件另核 5/5，不以合併 MD hash 冒組件。

## 3｜Exact-set 與可逆映射

| 檢查 | 期望 | 實際 | 判定 |
|---|---:|---:|---|
| S1–S3 Unit | 1,860 | 1,860 | PASS |
| S1–S3 Case | 3,742 | 3,742 | PASS |
| S4–S8 Unit | 305 | 305 | PASS |
| S4–S8 Case | 705 | 705 | PASS |
| 合計 Unit | 2,165 | 2,165 | PASS |
| 合計 Case | 4,447 | 4,447 | PASS |
| Unit ID 唯一 | 2,165 | 2,165 | PASS |
| full key 唯一 | 2,165 | 2,165 | PASS |
| CaseID 唯一 | 4,447 | 4,447 | PASS |
| Unit `case_ids` ↔ §06 表雙向差集 | 0／0 | 0／0 | PASS |
| duplicate | 0 | 0 | PASS |
| orphan | 0 | 0 | PASS |
| B6 PORT_FIELD Unit | 63 | 63 | PASS |
| B6 PORT_FIELD Case | 189（63 POS＋126 NEG） | 189／63／126 | PASS |
| B6 309 | 183 表列＋126 欄級 NEG | 309 | PASS |
| B1 EDGE/SEC | 9 | 9（無 CaseID） | PASS |

**逐 Unit 可逆：** `UNIT_CASE_MAP_*` 的每列含 `unit_id／full_key／op_id／kind／unit_json_lines／case_table_lines／case_ids／original_source_ref／direct_clause_sha／payload_sha／oracle_ref`。本輪獨立 parser 對每一 Unit 重新核對 key／op／kind／case_ids／direct_clause_sha／payload_sha，並核 `UNIT_BEGIN` 行與 Case 表行；0 mismatch。

## 4｜B6 309 的構成

| 類 | 數 | 說明 |
|---|---:|---|
| 其他 Case | 120 | 非 PORT_FIELD |
| PORT_FIELD POS | 63 | 63 欄各一 POS |
| PORT_FIELD NEG | 126 | 63 欄×delete／wrong_type |
| **合計** | **309** | 183 表列（含 63 POS）＋126 欄級 NEG |

**126 不是額外表列：** 它們是 `AUTHOR-W0-R2::SW-xx-<field>-delete_field` 與 `-wrong_type` 兩個 CaseID，逐欄在原 §06 表列；`B6_PORT_FIELD_NEG.md` 另表列出，避免被 183 吞併。

## 5｜本輪 finding 與處分

| ID | finding | 根因 | 處分 | 受影 | 狀態 |
|---|---|---|---|---|---|
| F-01 | GPT WORK r1 ORSP §3 32 Op 只有一行摘要 | 文件工程以「薄索引」為目標，未逐 Op 展開 | r2 改為 32 個逐 Op 合同塊（11 欄） | 全 32 Op | CLOSED（文件） |
| F-02 | r1 RECP 只有逐 BID 卡，無逐 Op 首切片／擴展 | 同上 | r2 增逐 Op 施工卡 | 全 32 Op | CLOSED（文件） |
| F-03 | r1 無逐 BID 驗收矩陣 | OVQP 只有原則 | r2 增 8 BID Expected／Observed／FirstFail／Reader／Consumer／status | 全 8 BID | CLOSED（文件） |
| F-04 | r1 治理散落，無單一 OWNER 映射 | 未做治理掃描 | r2 增 `GOVERNANCE_REVIEW.md` | 全包 | CLOSED（文件） |
| F-05 | r1 雙去耦合只有宣稱 | 未做隔離演練 | r2 做 D1–D5 演練：32/32、0 hard coupling、0 新控制層 | 全包 | CLOSED（文件） |
| F-06 | r1 Repo 未 fetch | 本機 clone 權限拒絕 | r2 以指定認證通道 clone／commit／push／readback | Repo | 見 `REPO_READBACK.md` |
| F-07 | r1 無 A5／A6 | E3 邊界 | r2 做文件 A5（獨立 oracle）＋A6（受界文件採納） | 文件 | CLOSED（文件） |
| F-08 | B4 W4 文字 9 kind vs S4 JSON 8 kind | 文字與 JSON 差額 | 保留 JSON 8；明記差額；不改產品 | B4 | OPEN（原權位；不阻文件） |
| F-09 | B5 W4 文字 6 kind vs S5 JSON 5 kind | 同上 | 保留 JSON 5；明記差額 | B5 | OPEN（原權位；不阻文件） |
| F-10 | B2 20 ROUTE drift | 原 vs observed 語義衝突 | 交原 Writer／R17；不自行裁決 | B2 | HOLD（Owner R17） |
| F-11 | B3 R-12 | 產品停工 | 只 DEV／receiver；不真 JOIN／COMMIT | B3 | HOLD（Owner B3） |
| F-12 | B1 F03 常數案 vs r7 guard | 需真 code／receipt | 交 FDA-XQ-R13／r7 guard | B1 FDA | HOLD（Owner FDA） |
| F-13 | B0 source_manifest UNVERIFIED | 真相依未證 | 只阻真相依；不冒 verified | B0 | HOLD（Owner Source） |
| F-14 | 產品 A5 semantic 未執行 | 無合法分離 Checker | 明列 `A5_PRODUCT=NOT_EXECUTED`；不冒產品 A6 | 全包 | HOLD（Owner A5） |

## 6｜V-D1–5 摘要

| ID | 範圍 | 判定 | 證據 |
|---|---|---|---|
| V-D1 原件與完整性 | 2,165／4,447；B6 183＋126；B1 9；逐 Unit 欄位 | PASS（文件） | `V-D_RESULTS.md` §1；`VERIFY_RESULTS.json` |
| V-D2 語義與主權 | 32 Op；15＋2；5 COMMIT；20 Edge／8 Port／63 欄／6 COMPAT；無第二 PD／新硬門 | PASS（文件） | `V-D_RESULTS.md` §2；`GOVERNANCE_REVIEW.md` |
| V-D3 歷史與真權位 | B0／R73／R71／B3／B4 歷史分帳；A5／A6 分帳；public vs local | PASS（分帳） | `V-D_RESULTS.md` §3；`GOVERNANCE_REVIEW.md` |
| V-D4 可施工／可停止 | 8 BID 首切片→完整擴展→權缺→Resume；W0 七件；START_PROMPT | PASS（文件演練） | `V-D_RESULTS.md` §4；`RECP/README.md` |
| V-D5 交付與安全 | 六核心 MD；連結；hash；ZIP；無秘密／LOCAL_ONLY；無 self-hash | PASS（交付） | `V-D_RESULTS.md` §5；`MANIFEST.sha256` |

## 7｜未決、Owner、Resume

| 項 | 只停什麼 | Owner | 最小 Resume |
|---|---|---|---|
| `A5_PRODUCT` | 產品逐案語義 A5 | 原 A5 Owner／分離 Checker | 同候選只讀；獨立 Expected；逐原 Case |
| `A6_PRODUCT` | 產品採納 | 原具權 issuer | 產品 A5 合格＋原 scope |
| `R16` | 產品接受 | 原 Reader／R16 | 真 Consumer／原 receipt |
| `B3 R-12` | B3 產品 JOIN／CHILD／ROUTE／COMMIT | 原 B3 Owner／Writer | 新 B3 SPEC A5／A6＋新授權＋reconcile |
| `B2 20 ROUTE` | 受影 ROUTE requiredness | 原 Writer／R17 | 逐 key 單變異 |
| `B1 F01／F02／F03／F04／F05` | 受影 B1 POS／FDA／Kernel／receiver | Repo／FDA／Kernel Owner | 逐 target 具身份重讀 |
| `B4／B5 kind 文字` | 文件導航 | 原 B4／B5 Writer | 原 JSON 為準；不改產品 |
| `B0 source_manifest` | 真相依 | 原 Source Owner | 真 manifest bytes |
| `fabricated_commit` | 原 2 次修補已耗 | Owner | 具名新 delta＋明確復工 |
| `CR_OPEN-001` | 原 CR | 原 CR Owner | 原 A5／A6／CR |

## 8｜採納與發布分帳

| 項 | 本輪 | 讀回 |
|---|---|---|
| 文件 A5 | 獨立 deterministic oracle 81 項；scope `EXACT_SET_FIELD_LINKAGE_DELIVERY` | `A5_VERDICT.md` |
| 文件 A6 | 受界文件採納；scope 見 `../ADOPTION/A6_RECEIPT.md` | A6 receipt |
| 文件主用 | README 唯一入口；A6 scope 內 | README + A6 |
| Repo 發布 | 合法去敏投影；必要增量 | `REPO_READBACK.md` |
| 產品 A5／A6 | `NOT_EXECUTED` | 不冒 |
| 世界效果 | `NOT_EXECUTED` | 不冒 |

## 9｜Claim ceiling

本索引能證明：原 2,165／4,447、B6 183＋126、B1 9、32 Op、15＋2、5 COMMIT 均可精確回開；文件 A5 已完成；文件 A6 受界；Repo 讀回可查。  
本索引不能證明：任何產品 Case PASS、任何 B 接受、W0 COMPLETE、PH01 MVP、產品 A5／A6／R16、世界效果。
