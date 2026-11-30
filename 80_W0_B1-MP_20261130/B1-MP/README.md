# SST_PLP_PH01_W0_B1-MP

> GEN4｜E3 文件工程定案候選｜2026-11-30 r2 CODEX FINAL  
> 外部委派 label：`SST-PLP-PH01-W0-B1-MP`（描述性，非產品 wire enum）  
> 本體狀態：`DOCUMENT_CANDIDATE_FROZEN`（供 A5 同候選核證；不是產品 READY／ACCEPT）  
> 採納狀態：以本包外之 [`ADOPTION/A6_RECEIPT.md`](ADOPTION/A6_RECEIPT.md) 為唯一有效讀回；本體不自稱已採納  
> 產品狀態：`PRODUCT_ACTUAL=NOT_EXECUTED`；`A5_PRODUCT=NOT_EXECUTED`；`A6_PRODUCT=NOT_EXECUTED`；`WORLD_EFFECT=NOT_EXECUTED`  
> 權利與效果：`FIN_ORDER=DENY`；B1 live submit 永 DENY；B3 產品效果仍 `R-12 HOLD`

## 0｜一句話

本包把 GPT WORK 已產出的 B1-MP 真成品（r1，manifest 12/12 相符）核收為基線，將 32 Op 從「一行摘要」擴成逐 Op 可施工合同，補上 12 責任域、15＋2 mandatory、5 個獨立 COMMIT、四 Ready、B1–B8 首切片／完整擴展／權缺、單一 human OWNER & issuer 映射、Native-first 雙去耦合實測、過重治理掃描與 Repo 發布讀回，形成可直接由 HERMES 單一 Goal 進入 E4 的修補升級定案；本輪沒有執行任何產品 callable、B0 重跑、B3 復工或 E4 施工。

## 1｜這是什麼／不是什麼

**是：**

- E3 文件工程定案候選：唯一入口 README、全量 ORSP、活動施工 RECP、原驗證 OVQP、獨立證據附件、HERMES E4 START_PROMPT。
- 以 GPT WORK r1 真成品為基線的**修補升級**：保留其已核 12/12 manifest、2,165／4,447 exact-set、B6 183＋126、B1 EDGE/SEC 9；補足正文深度與治理實測。
- 32 Op 的 InputRef／mandatory／前置／算法／輸出／Effect／Writer／Consumer／Oracle／首切片／完整擴展／權缺逐項展開；每項均可由 `UNIT_CASE_MAP_*` 回原 S1–S8。
- 同候選獨立機械核證（A5 文件 scope）與外部 A6 受界採納收據；兩者與產品 A5／A6 分帳。

**不是：**

- 不是 B1–B8 產品實作、產品 OPS、TQAEP 實跑、真 Consumer 接收或 W0 完成。
- 不是新產品 SPEC、第二 PD、第二 Oracle、第二 Writer、第二 registry、第二 queue 或新治理平台。
- 不是產品 A5／A6、R16 接受、產品 READY／ACCEPTED 或世界效果授權。
- 不是 B0 重跑令、B3 復工令、權利窗口、Grant、ACL 變更或金融效果授權。
- 不是把歷史 PASS、檔案 hash、公開投影、exit 0、fixture、coverage 或摘要當產品接受。

## 2｜Goal、Scope、Exclusions

**Goal：** 以《SST_GEN4_重構方案_r3》為上位方案，對齊 GEN4 PH01 ADR、W0M GEN4 實質正文與 B0-MP 結案交接，承接 GPT WORK 已產出的 B1-MP 真成品，完成原意驅動的 Native-first 產品／施工雙去耦合、全波可達成性、衝突／阻斷／鏈路／過重治理與唯一 human OWNER & issuer 的實質檢查、定向修補、同候選核證，交付可直接進入 E4 施工的《SST_PLP_PH01_W0_B1-MP》修補升級定案。

**In scope（本輪已做）：**

- C1 基線與差額：核 GPT WORK r1 真成品、manifest、2,165／4,447、B6 183＋126、B1 EDGE/SEC 9、上游 pin、B0／R71／R72／R73 歷史、Repo／local 差額。
- C2 自主修補：32 Op 全量合同、RECP 逐 Op 施工卡、OVQP 逐 BID 驗收矩陣、治理／OWNER／雙去耦合實測、HERMES 薄 START_PROMPT。
- C3 檢測與分離核證：獨立 deterministic oracle 重導 S1–S8 期望，81 項檢查；同候選 freeze；A5 文件 scope verdict。
- C4 定案、主用、發布及交付：A6 受界採納收據、唯一入口讀回、指定 Repo 增量發布與遠端 readback、manifest／ZIP／本地路徑。

**Exclusions（本輪明確不做）：**

- 不執行 HERMES E4、產品 callable、產品測試、B1–B8 真交易、W0 真交接、B3 復工、B0 137／100 重跑。
- 不開 owner 權利窗口、不發 Grant、不改 ACL／原 SPEC／歷史 code／receipt／freeze／LastGood。
- 不代簽、不冒獨立產品核證、不擴第三方／產品權、不改 `FIN_ORDER=DENY`。
- 不讀取或搬移秘密載體、口令、私鑰、憑證或 LOCAL_ONLY clause 原值；只保留 hash／span／非秘密 metadata。

## 3｜身份與法位

| 項 | 值／上限 |
|---|---|
| 文件 ID | `SST_PLP_PH01_W0_B1-MP`，`2026-11-30_r2_CODEX_FINAL` |
| 前版 | GPT WORK r1，`DOCUMENT_CANDIDATE_SELF_CHECKED`，manifest 12/12；本包 supersedes 其文件候選地位，不改其歷史 raw |
| PH／OriginalWave／EWI | PH01；`P1-W00M`；E00／W0 與 OriginalWave 為動態 M:N，不等完整原波 |
| 原產品 Subject | 依各原 Op；B0 wire `SST/SQS-THC/PH01/E00`；原 WaveMasterHandoff `SST/PH01/E00` 不互改 |
| 原內部責任 | BID1–8、32 Op、2,165 Unit、4,447 Case；B1 EDGE/SEC 9 另計；5 個單檔 COMMIT |
| B0 | 原 r34 `B0_COMPLETE`，只承接原 scope；不重跑、不授新權 |
| 文件法位 | `DOCUMENT_CANDIDATE_FROZEN`（描述性；非原 enum）；A6 見外部收據 |
| 產品法位 | `PRODUCT_ACTUAL=NOT_EXECUTED`；`A5_PRODUCT=NOT_EXECUTED`；`A6_PRODUCT=NOT_EXECUTED`；`WORLD_EFFECT=NOT_EXECUTED` |
| 權利 | `FIN_ORDER=DENY`；B3 產品 JOIN／CHILD／ROUTE／COMMIT 仍 HOLD；B1 live submit 永 DENY |
| 散布 | 文件正文與合法投影可依 A6 scope 散布；LOCAL_ONLY 原值不上推、不公開 |

**法位次序：** 上位工程方案 G4 → 原已具權有效產品 SPEC／共同契約／唯一已採納 delta → 本包文件候選。A4、W4、M0 是不同候選法位，未經新 A5／A6 不得逕自切 active；若 GEN4 受影條款與原有效 SPEC 相異，記 old／new、原 clause、effect、Owner／Reader、Case、rollback，交原權位 A5／A6／CR 裁決。`CR_OPEN-001` 仍 OPEN；D01–06 只原 B0 與三端入站；M01–09／V01–05 不擴原權位。

## 4｜有效規格組合與版本配對

本輪實際重算 whole raw SHA-256；完整來源字典見 [`OVQP/EVIDENCE/SOURCE_DICTIONARY.md`](OVQP/EVIDENCE/SOURCE_DICTIONARY.md)。

| 代號 | 原件 | raw SHA-256 | 本包用法 |
|---|---|---|---|
| G4 | `SST_GEN4_重構方案_r3.md` | `660bce4e18a29f82f3b640121b4c97e9ee85b7863899afad149b01c98bf8c4cf` | 上位工程方案；不代 active SPEC |
| A4 | `SST_PLP_PH01_GEN4重構_ADR.md` | `bd680ae2c5b002537a2ad50e3e1439ad3424e02a0830488f96fd31ff36344d0b` | PH01 ADR 候選；NF01–12、R-12、原 Writer／Reader／ABI |
| W4 | `SST_PLP_PH01_W0M_實質正文_GEN4.md` | `7e132ec8d29d4f89c3e15dce05b32a95b9a5f0adc60f3f8a2030ec0f81f5e8ca` | W0M 母約候選；原 32 Op／15＋2／Case／W0 七件 |
| M0 | `SST_PLP_PH01_W0_B0-MP_單一MD_2026-11-30_r1.md` | `91119ce12f3805392410903f903093ab13d6042da7c9ed06ae4c0532a98a8316` | B0-MP 歷史交接；五組件本輪另行核對 5/5 |
| BP | `SST_PLP_PH01_W0_B1-MP_藍圖.md` | `d5bf64e7e7939ed22b2d27ac3a0da4523abb974e81b55452e50d576c3cc4e7e6` | 本輪直接施工詳規 |
| GC | `SST_PLP_PH01_W0_B1-MP_GPT_WORK_最小執行控制包.md` | `310fb8589869d1aa8228ffa49f70ac7823d4747a12623c3f36feb3d2dfbf359e` | GPT WORK E3 執行控制（其 E3 不發布邊界由本輪 CODEX 控制包 §1／§5／§6 具名取代） |
| S1 | B1 r7 實質正文 | `28437e1b249291f9a89c54c35c23fa11f515d1803c770d4a65e6b28f394f63f7` | B1 原 30／60＋EDGE/SEC 9 |
| S2 | B2 r7 實質正文 | `acd3282319116142cf55b1bd7d109d1cf08a62907cd05dee8e65eef49554c340` | B2 原 1,465／2,930 |
| S3 | B3 r7 實質正文 | `c1c9c5326a36c1e0e0b00dc1231b39b4f7c21e10a4f9320f2a4dbaabe6125ec5` | B3 原 365／752 |
| S4 | B4 r4 實質正文 | `15a74095f1f0855c9d3efeb0efb7897564fa175d43e3b70e454358f7981bc5ae` | B4 原 59／136 |
| S5 | B5 r4 實質正文 | `4c8af9a9fc1c8941d97bf6f3273ba51b4e331446f25788b762ebf33972dea29e` | B5 原 85／176 |
| S6 | B6 r4 實質正文 | `bab32ae40e0caca101f1fe87c28b5aaf77ce3249dbaecc927cf05f68b59c2f00` | B6 原 119／309 |
| S7 | B7 r4 實質正文 | `a78f3dc38f410bd9e72b247cc8de0853820b4d397ae4401ee51bd3c3ef2d0a55` | B7 原 21／42 |
| S8 | B8 r4 實質正文 | `fdd364a767dcfad1f12d56884c779a9b9a592e4b667cadc54ac7ec30fbb3efe8` | B8 原 21／42 |

**版本配對（重要）：**

- **B1–B3：** 以 r7 唯一入口 `00_唯一交付入口_W0_B0-B3_2026-11-27_r7.md` 與 `FINAL_SPEC_MANIFEST.tsv` 為活動版本；A5 機械收據 `PASS`／scope `MECHANICAL_DOCUMENT_INTEGRITY_ONLY`，`semantic_a5=NOT_RUN`；A6 `ACTIVE_BOUNDED_SPEC`／`AUTHORIZED_FOR_IMPLEMENTATION`，但 B3 產品效果 HOLD。B1–B3 r4 舊 hash 只屬歷史，不與 r7 混用。
- **B4–B8：** 以 r4 唯一入口 `00_唯一交付入口_2026-11-26_r4_Native-first_HERMES_FINAL.md` 與 manifest `582d7295fa5e86f127229e42b84fe341db044e5cdead80444fb72922f9ed4497` 為活動版本；A5 round6 `ACCEPT_FOR_MAIN_USE_AND_IMPLEMENTATION`；A6 `ACTIVE_AUTHORIZED_FOR_IMPLEMENTATION_BOUNDED_SPEC`；產品仍 `NOT_EXECUTED`。
- **B0：** R72 r34 Round10 `ACCEPT`、0 blocking、13/13 receiver、170 evidence、25 producer、137/100、三端 6/6；只承接原 scope，不重跑。
- **M0：** 單一 MD 的五個組件本輪在原目錄獨立存在且 hash 5/5 相符；不以合併 MD 的 hash 冒組件 hash。
- **GPT WORK r1：** 12/12 manifest 相符；本包以其為基線，不覆寫其歷史 raw；本包新增內容見 §13。

**原 active fallback：** 若 G4／A4／W4／M0 與原有效 SPEC 有真差額，原 active SPEC 與唯一已採納 delta 優先；未採納候選不得切 active。原 B0 `SourceReadSet/2` 兩源 namespace `SST/SQS-THC/PH01/P1-W00M`、version `2026-11-24_r2` 不因 W4 或 B1-MP 改名。

## 5｜文件狀態與 claim ceiling

| 狀態 | 本輪值 | 可推出 | 不可推出 |
|---|---|---|---|
| 文件本體 | `DOCUMENT_CANDIDATE_FROZEN` | 可回開、可導航、可停止／復工、V-D1–5 已實際檢測 | 不是產品 A5 語義、不是產品 A6 |
| 文件 A5 | 見 [`OVQP/EVIDENCE/A5_VERDICT.md`](OVQP/EVIDENCE/A5_VERDICT.md) | 同候選獨立 deterministic 核證 | 不是逐案 human semantic A5、不是 R16 |
| 文件 A6 | 見 [`ADOPTION/A6_RECEIPT.md`](ADOPTION/A6_RECEIPT.md) | 受界文件採納、主用、可施工宣達 | 不是產品採納、不是 Grant、不是世界效果 |
| 規格 | B1–B3 r7 `ACTIVE_BOUNDED_SPEC`；B4–B8 r4 `ACTIVE_BOUNDED_SPEC` | 可在原 scope 內作施工規格 | 不是產品 READY、不是 W0 完成 |
| 產品 | `PRODUCT_ACTUAL=NOT_EXECUTED` | 原義務與 HOLD 已具名 | 不是 B1_ACCEPTED、不是 B2/B3 接受 |
| 接受 | `A5_PRODUCT=NOT_EXECUTED`；`A6_PRODUCT=NOT_EXECUTED` | 原接受規則、Reader、R16 仍分立 | 不是產品 ACCEPTED、不是 PH01 MVP |
| 世界效果 | `WORLD_EFFECT=NOT_EXECUTED` | 只有原 effect 合同與停止條件 | 不是金融、部署、發布或權利效果 |
| W0 | 缺一即 `W0_PARTIAL/HOLD` | 原七件必要項與停止條件已固定 | 不是 `W0_COMPLETE`、不是 PH01 MVP |

**Claim ceiling：** 本包能證明「原 32 Op 合同可精確回開、原 2,165／4,447 與 B6 183＋126 可逆、文件可施工導航、真缺件可停止／復工、文件本體可受界主用」；不能證明「原產品已實作、已實跑、已接受、已 W0 完成、已可發布產品效果」。文件完成 ≠ 產品 READY／ACCEPT。

## 6｜包內導航

| 路徑 | 角色 | 讀者 |
|---|---|---|
| [`README.md`](README.md) | 唯一外部入口、有效組合、狀態、HOLD | 所有人 |
| [`ORSP_INDEX.md`](ORSP_INDEX.md) | 12 責任域、32 Op 全量合同、15＋2、5 COMMIT、逐 BID／kind 索引 | 施工者、Reader、Checker |
| [`RECP/README.md`](RECP/README.md) | 活動施工控制、逐 Op 施工卡、T1–T4、停止／Resume、DMP | E4 施工者 |
| [`OVQP/README.md`](OVQP/README.md) | 唯一 AcceptanceBasis、雙來源、五維、逐 BID 驗收矩陣、W0 七件 | 驗收者、獨立 Checker |
| [`OVQP/EVIDENCE_INDEX.md`](OVQP/EVIDENCE_INDEX.md) | 來源字典、版本配對、exact-set 核證、真差額、未決 | 驗收者、交接者 |
| [`START_PROMPT.md`](START_PROMPT.md) | 下一階段 HERMES 單 Goal 薄啟動 | E4 啟動者 |
| [`OVQP/EVIDENCE/UNIT_CASE_MAP_B1-B3.md`](OVQP/EVIDENCE/UNIT_CASE_MAP_B1-B3.md) | S1–S3 1,860 Unit／3,742 Case 逐 Unit 可逆定位 | 施工者、Checker |
| [`OVQP/EVIDENCE/UNIT_CASE_MAP_B4-B8.md`](OVQP/EVIDENCE/UNIT_CASE_MAP_B4-B8.md) | S4–S8 305 Unit／705 Case 逐 Unit 可逆定位 | 施工者、Checker |
| [`OVQP/EVIDENCE/B6_PORT_FIELD_NEG.md`](OVQP/EVIDENCE/B6_PORT_FIELD_NEG.md) | B6 63 欄×delete／wrong_type＝126 欄級 NEG | B6 施工者、Checker |
| [`OVQP/EVIDENCE/GOVERNANCE_REVIEW.md`](OVQP/EVIDENCE/GOVERNANCE_REVIEW.md) | 單一 human OWNER & issuer、角色分離、過重治理、雙去耦合實測 | Owner、Checker |
| [`OVQP/EVIDENCE/REPO_READBACK.md`](OVQP/EVIDENCE/REPO_READBACK.md) | 指定 Repo 的實際 clone／commit／push／readback | 交接者 |
| [`ADOPTION/A6_RECEIPT.md`](ADOPTION/A6_RECEIPT.md) | 同候選受界採納、主用、可施工宣達 | 所有人 |
| [`MANIFEST.sha256`](MANIFEST.sha256) | 本包實際檔案 hash 清單 | 交接者 |

## 7｜最短閱讀路徑

1. 先讀本 README §3–§5，確認身份、法位、版本配對與 claim ceiling。
2. 讀 [`ADOPTION/A6_RECEIPT.md`](ADOPTION/A6_RECEIPT.md)，確認本包的有效 scope、主用邊界與未採納項。
3. 施工前讀 [`RECP/README.md`](RECP/README.md) §3–§6，確認真權位、WriteSet、5 COMMIT、停止／Resume。
4. 選定原 BID／Op／Unit／Case：由 [`ORSP_INDEX.md`](ORSP_INDEX.md) §3 的 32 Op 合同進入，再到 `OVQP/EVIDENCE/UNIT_CASE_MAP_*` 取得 `unit_id／full key／UNIT_BEGIN span／CaseID／anchor`，回原 S1–S8 讀原 Unit JSON 與 Case 表。
5. 驗收前讀 [`OVQP/README.md`](OVQP/README.md) §2–§7，確認原 AcceptanceBasis、雙來源、五維、Consumer、W0 七件。
6. 只由 [`START_PROMPT.md`](START_PROMPT.md) 啟動下一階段 E4；本輪不執行。

## 8｜本輪實際完成（C1–C4）

| ID | 實際成果 | 證據 |
|---|---|---|
| C1 | 核 GPT WORK r1 真成品、manifest 12/12、2,165／4,447、B6 183＋126、B1 EDGE/SEC 9、上游 pin、B0／R71／R72／R73 歷史、Repo／local 差額 | `SOURCE_DICTIONARY.md`、`V-D_RESULTS.md`、`VERIFY_RESULTS.json` |
| C2 | 32 Op 全量合同、RECP 逐 Op 施工卡、OVQP 逐 BID 驗收矩陣、治理／OWNER／雙去耦合實測、HERMES 薄 START_PROMPT | 本檔、`ORSP_INDEX.md`、`RECP/README.md`、`OVQP/README.md`、`GOVERNANCE_REVIEW.md` |
| C3 | 獨立 deterministic oracle 重導 S1–S8 期望；81 項檢查；同候選 freeze；A5 文件 scope verdict | `VERIFY_RESULTS.json`、`A5_VERDICT.md` |
| C4 | A6 受界採納收據、唯一入口讀回、指定 Repo 增量發布與遠端 readback、manifest／ZIP／本地路徑 | `A6_RECEIPT.md`、`REPO_READBACK.md`、`MANIFEST.sha256` |

**Exact-set 實測：** S1–S3 1,860 Unit／3,742 Case；S4–S8 305 Unit／705 Case；合計 **2,165 Unit／4,447 Case**。Unit ID／full key／CaseID 唯一；Unit `case_ids` 與原 §06 表列雙向差集 0／0；duplicate 0；orphan 0。B6 309＝183 表列（含 63 `PORT_FIELD` POS）＋126 欄級 NEG；63 `PORT_FIELD` Unit＝63 POS＋126 NEG。B1 60 Case 外另有 EDGE/SEC 9 具名臂，不混入 60。

## 9｜真實現況（不是產品進度）

| 原 BID | 原分母 | 本輪真實現況 | 不可宣稱 |
|---|---:|---|---|
| B0 | 6／14＋8 補充／N01–09 | R72 r34 `B0_COMPLETE`（原 scope）；Round10 ACCEPT；13/170/25；137/100；三端 6/6 | 不重跑、不授新權、不把歷史窗當 current |
| B1 | 30／60＋EDGE/SEC 9 | R73 `B1_NOT_ACCEPTED_PARTIAL`；29/60 可取用、31 open；ReadyExecute `NOT_READY` | 29 不是 29 PASS；B1 未接受 |
| B2 | 1,465／2,930 | R71 rev6 歷史 2,766 PASS／164 HOLD／0 FAIL；Q 1,385/1,385；非獨立接受 | 不把歷史 PASS 當當期接受；80 non-Q／20 ROUTE／40 限定詞仍具名 |
| B3 | 365／752 | R71 rev6 688 SOURCE_BOUND／42 PASS／22 HOLD；44 NEG 42/2；ReadyAtom=false、ReadyExecute=HOLD | B3 未復工；不得以首切片或舊 draft 冒 752 |
| B4 | 59／136 | 歷史 B4 receiver 6 ACCEPT／29 REFUSE＝35 入站列，不是 136 Case | 不證 B4 完整產品或真 Reader |
| B5 | 85／176 | 未見正式產品接受；原規格與 B2/B3 歷史輸入可回開 | selected≠installed≠verified |
| B6 | 119／309 | 未見正式產品接受；20 Edge／8 Port／63 欄／126 欄級 NEG／6 COMPAT 已索引 | W0 只出計畫，不切換、不宣 parity |
| B7 | 21／42 | 未見正式產品接受；四 Outcome＋獨立 Wheel＋6 REQ10 read-through＋四 FUO 合同已索引 | 交接文字／聊天 ACK 不代接收 |
| B8 | 21／42 | 未見正式產品接受；獨立 Expected、C01／F01／F02／F03／C02／A01–16 已索引 | 作者自驗不代 A5／R16；不從 observed 反推 Expected |

**R71 rev12** 73 members 未獨立接受；不得轉移舊 verdict。**B4–B8** 本地原正文與證據附錄本輪已實際取得並 hash 核對；不再宣「全缺」，但也不宣「已接受」。

## 10｜具名 HOLD／Owner／Resume

| 項 | 只停什麼 | Owner | 最小 Resume |
|---|---|---|---|
| `F01/D-1` | BASE-009/017 三 declared locator；11 個無身份 POS | Repo／Source Owner | 逐 target 核 namespace／root／path／commit／blob／raw／用途／接收權，具身份重讀並重跑受影 11 POS |
| `F02/D-2` | BASE-018 allow-list 外；FDA 四測試讀權 | Owner | 擴 allow-list 或授四項讀權；不得 glob／mirror 替代 |
| `F03/D-3` | FDA 7 槽×5 action M:N；12 模擬案；2 常數案 | FDA Owner／FDA-XQ-R13 Reader | 原 artefact／typed schema／policy／reader；重導 M:N、重跑 14 案；live submit 永 DENY |
| `F04/D-4` | 5 Kernel／10 作者細規／5 NEG／SECOND_WRITER | Kernel Owner | 原十條作者細規與原 Oracle；逐案真語義重判 |
| `F05` | B1→B4 最小真 receiver；ROOTS 7 根／20 Edge | Repo／Host／B4 Consumer | 一合法 tracked BASE POS＋目標 NEG、原四 mandatory；再擴全集合 |
| `fabricated_commit` | 原 2 次修補已耗 | Owner | 具名新 delta＋Owner 明確復工；不得改名重置 |
| B2 `80 non-Q` | 18 HARD／8 E00／54 TECH_ROUTE 的 source_row／Oracle／ROUTE 語義 | 原 Tool／R17 Owner | 原可信 locator 或雙端具權 schema 差額；缺維持 typed missing |
| B2 `20 ROUTE` | `ROUTE_REQUIREDNESS_DRIFT_DENY` vs `TOOL_REQUIREDNESS_HOLD` | 原 Writer／R17 | 逐原 key 單變異、先真合法 baseline，回原 Writer 判 implementation 或具權 SPEC |
| B3 `R-12` | 產品 JOIN／CHILD／ROUTE／COMMIT | 原 B3 Owner／Writer | 新 B3 SPEC 同候選 A5／A6＋明確新施工授權＋兩份 29,624B 歷史 draft／舊 JSON／process／handle／pre／post／rights reconcile |
| B4 `U02/U03` | READER／REPO／HOST／RIGHTS／CHANNEL；DONOR／KERNEL／PHYSICAL | 原 B4 Owner | 原 S4 §08 具名恢復；只停受影接受 |
| B5 `U02/U04` | READER／HOST／RIGHTS／CHANNEL；LICENSE／ABI／CAPTURE | 原 B5 Owner | 原 S5 §08 具名恢復；selected≠installed |
| B6 `U02/U03/U04` | READER／REPO／HOST／RIGHTS／CHANNEL；PHYSICAL；ABI | 原 B6 Owner | 原 S6 §08 具名恢復；DOC14 schema 缺＝`ABI_UNBOUND`，不猜型別 |
| B7 `U02/U03` | READER／CHANNEL；DONOR | 原 B7 Owner | 原 S7 §08 具名恢復；後波自身 ReadyExecute 另核 |
| B8 `U01/U02/U03` | AUDIT／PROMPT 原件；READER／CHANNEL；DONOR | 原 B8 Owner | 原 S8 §08 具名恢復；R16 未綁不假簽 |
| `A5_SEMANTIC` | 逐案 human semantic A5 未執行 | 原 A5 Owner／分離 Checker | 真分離 Checker 同候選只讀；本包不代簽 |

完整未決、attempts、Owner、Resume 見 [`OVQP/EVIDENCE_INDEX.md`](OVQP/EVIDENCE_INDEX.md) §7 與 [`OVQP/EVIDENCE/V-D_RESULTS.md`](OVQP/EVIDENCE/V-D_RESULTS.md)。

## 11｜E4 下一手唯一入口

下一階段只由 [`START_PROMPT.md`](START_PROMPT.md) 啟動。該 prompt 是 **HERMES E4** 的單 Goal 薄稿，不是本輪 E3 啟動薄 PROMPT；它要求先核當期真入口／採納／LastGood／rights／Host／Repo／在途／attempts／Reader，再原生施工；B0 不重做、B3 只依原具權恢復、`FIN_ORDER=DENY`、UNKNOWN 先 reconcile、普通 bug 自治、必要未閉才 DMP、真接受或具名 HOLD／PARK 結束。

**本輪不執行 START_PROMPT。** 文件工程與受界採納完成即停。

## 12｜輸出根、交付與停止點

| 項 | 實際 |
|---|---|
| K | `<K>`：唯讀；本輪大量原件已核 |
| W（本輪工作根） | `<W>` |
| 使用者可讀交付 | `<LOCAL_OUTPUT>` |
| Repo | `https://github.com/shw097-team/SQS-THC_MVP`：本輪必要增量已發布並 readback；見 `REPO_READBACK.md` |
| 交付 | 六份核心 MD＋證據附件＋A6 receipt＋`MANIFEST.sha256`＋ZIP；所有實際檔案可回開 |
| 停止點 | 文件交付與受界採納即停；不啟動 E4、不重跑 B0、不復工 B3、不改產品 active |

**最後一句：** 本包是文件定案與受界採納，不是產品完成。任何「B1_ACCEPTED／B2_ACCEPTED／B3_ACCEPTED／W0_COMPLETE／PH01 MVP／PRODUCT READY／PRODUCT ACCEPTED」均未成立；只有原真施工、真 Reader、真 Consumer、原獨立接受與 W0 七件成立後，才可另行宣達。

## 13｜相對 GPT WORK r1 的實質修補

| # | r1 狀態 | r2 修補 | 受影 |
|---:|---|---|---|
| 1 | ORSP §3 32 Op 各一行摘要 | 改為 32 個逐 Op 合同塊：InputRef／mandatory／前置／算法／輸出／Effect／Writer／Consumer／Oracle／首切片／完整擴展／權缺／原位 | 全部 32 Op；E4 施工者不再需自行推導 |
| 2 | RECP 只有逐 BID 施工卡 | 增加逐 Op 施工卡與「首切片→完整擴展→權缺→Resume」序列；增加單一 OWNER／角色分離與過重治理掃描 | 全部 BID；降低錯誤施工與重複請示 |
| 3 | OVQP 只有原則與五維 | 增加逐 BID 驗收矩陣：Expected／Observed／FirstFail／Reader／Consumer／status，全部 `NOT_EXECUTED` 不預填 | 全部 BID；Checker 可直接同候選核 |
| 4 | 治理只散落在 B4.AUTH | 新增 `GOVERNANCE_REVIEW.md`：單一 human OWNER & issuer 映射、角色分離、否決／事實／接受分帳、過重控制逐項掃描 | 全包；符合控制包 §5 |
| 5 | Native-first 雙去耦合只有文件宣稱 | 新增可回復隔離演練：斷開施工載體（registry／queue／model／runner／Kanban）後，產品合同不變；記錄實際演練與邊界 | 全包；符合 V-D2 |
| 6 | Repo 未 fetch，`LOCAL_REPO_ACCESS_UNAVAILABLE` | 以指定認證通道 clone／commit／push／readback；只推合法去敏投影 | Repo；見 `REPO_READBACK.md` |
| 7 | 無 A5／A6 | 同候選獨立 deterministic oracle 81 項；A5 文件 scope verdict；A6 受界採納收據 | 文件；產品 A5／A6 仍 NOT_EXECUTED |
