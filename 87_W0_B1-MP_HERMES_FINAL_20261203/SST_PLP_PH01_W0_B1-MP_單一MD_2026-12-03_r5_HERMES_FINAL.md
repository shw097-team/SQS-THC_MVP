# SST_PLP_PH01_W0_B1-MP｜單一實質正文（CODEX 文件定案）

> 版本：`2026-12-03_r5_HERMES_FINAL`（文件級定案；產品效果不隨此升格）  
> 前版：`2026-12-03_r4_CODEX_FINAL`（`d888691a…e7cc`；已受界採納，本版只修導航與版本自指，合同零變更）；更早：`2026-12-03_r3` 候選（`aca5cd68…e2f1`）；`2026-11-30_r2_CODEX_FINAL`（`d31d990a…e2be`；其文件 A5/A6 只屬 r2）  
> 本版派生依據：升級藍圖 r1（`d496af7f…86b3`）、工程方案 r5（`112edce3…8192`）、SΔ（`60993e12…0182`）、DMP r6（`f49d3014…2651`）、J1/J2 及固定 REPO 證據 `f11d26af…bc68`  
> 文件狀態：`DOCUMENT_ADOPTED_BOUNDED`（限 `B1-MP_DOCUMENT_AND_HERMES_NAVIGATION`）；A5 `A5-B1MP-R5-20261203-01`／A6 `A6-B1MP-R5-20261203-01`（r4 的 A5／A6 只屬 r4）。文件採納**不是**產品 A5/A6、Grant 或 R16。  
> 產品現況：`W0_PARTIAL`；`W1_NOT_ADMITTED`；`FIN_ORDER=DENY`；五份 draft 產品存在但**未接受**  
> 效果：`PRODUCT_ACTUAL=NOT_ACCEPTED`；`A5_PRODUCT=NOT_EXECUTED`；`A6_PRODUCT=NOT_EXECUTED`；`WORLD_EFFECT=NOT_EXECUTED`

## 目錄

| 章 | 內容 |
|---|---|
| §0 | 導讀、身份、有效組合、claim ceiling、12 責任域、r3 受影與 r4 定案變更 |
| §1 | 全局施工與治理：八責任、權位與 5 COMMIT、17 邊、四 Ready、單一 OWNER、去耦合、停止／UNKNOWN、T1–T4、首切片、DMP 邊界 |
| §2 | 32 Op 全量合同與 r3 受影施工卡、逐 BID 分母、B1 EDGE/SEC 9、B6 20 Edge／8 Port／63 欄／6 COMPAT／2 Slot、逐 Unit 定位、八批剩餘工作 |
| §3 | OVQP：唯一 AcceptanceBasis、雙來源、五維、逐 BID 矩陣、每案證據、W0 七件、W1 自身准入、A5／A6／R16 分帳 |
| §4 | 證據索引與未決：來源字典、候選實物、finding 與問題閉合、具名 HOLD／Owner／Resume、A5／A6 與發布狀態 |
| §5 | HERMES 續工入口：Goal、啟動核、T1–T4、硬邊界、停止與交付 |
| §6 | 交付形態、版本切換、歷史處分與停止點 |

## 0｜導讀

### 0.1 一句話

本檔是 PH01 W0 的 B1–B8 **唯一完整施工主包（文件主用）**：以 r2 的 §0–6、32 張十一欄原卡、2,165 Unit／4,447 Case、17 邊、5 個獨立 COMMIT 與四 Ready 為不變骨架，把工程方案 r5、已具權差額方向、兩份交接報告的全部已知問題與最新固定實證，原位合流成 HERMES 可直接續工、導向 W0 真結案與 W1 自身准入的文件。它已依本次使用者明示委派完成同候選文件 A5／A6；但不是產品完成，不是產品 A5／A6／Grant／R16，也不是新的產品規格。

**三責任對應：** §0–§1（含 §4 的來源與未決）為 ORSP_INDEX；§1.8＋§2 為 RECP；§3 為 OVQP。三者共用同一 AcceptanceBasis，不另立第二主權。

### 0.2 這是什麼／不是什麼

**是：**

- B1–B8 當期必要工作的單一施工合同與驗收導航；原 Op 名、CaseID、FirstFail、Writer、Reader 不回寫改名。
- r2 全部未受影條款的承接，加上 r3 對真受影段落的實質替換，再加 r4 的定案修補；每一替換可回溯 r2 原段、藍圖 §節、r5 §節或 SΔ 條文。
- 把「已具權／已採納方向／未採納候選／原有效／普通 BUG／歷史」六種法位分開，避免把設計稿冒成已生效規格。
- W0 七件、W1 自身准入、合法 C/H 與發布的分帳判定；缺口具名 Owner／Resume，合法兄弟可續。

**不是：**

- 不是 W0 產品實作、B0 重跑、B3 復工、B7 重算、五產品重簽或世界效果授權。
- 不是新 ORSP、第二 PD、第二 Oracle、第二 Writer、第二 registry、第二 dispatcher、第二 AcceptanceBasis。
- 不是產品 A5／A6、R16 接受、Grant、ACL 變更、產品活動入口切換或 `W0_COMPLETE` 宣告；本次只切換文件主用與 HERMES 導航。
- 不是「所有問題已解」的保證；外部原義、原權位、原 Oracle、真 ABI 與真 Reader 未具時，只如實 HOLD／PARK。

### 0.3 身份與法位

| 項 | 值／上限 |
|---|---|
| 文件 ID | `SST_PLP_PH01_W0_B1-MP`，`2026-12-03_r5_HERMES_FINAL` |
| 前版 | r4 `2026-12-03_r4_CODEX_FINAL`（`d888691a…e7cc`，`DOCUMENT_ADOPTED_BOUNDED`，已被本版取代；合同逐字不變）；r3 `DOCUMENT_CANDIDATE_SELF_CHECKED`（`aca5cd68…e2f1`）；r2 `DOCUMENT_ADOPTED_BOUNDED`（限 r2 文件 scope）；r2 文件 A5 `A5-B1MP-R2-20261130-01`、A6 `A6-B1MP-R2-20261130-01` 不自動延伸至 r4 |
| PH／OriginalWave／EWI | PH01；`P1-W00M`；E00／W0 與 OriginalWave 為動態 M:N，不等完整原波 |
| 原產品 Subject | 依各原 Op；B0 wire `SST/SQS-THC/PH01/E00`；原 WaveMasterHandoff `SST/PH01/E00` 不互改 |
| 原內部責任 | BID1–8、32 Op、2,165 Unit、4,447 Case；B1 EDGE/SEC 9 另計；5 個單檔 COMMIT |
| B0 | 原 r34 `B0_COMPLETE`（Round10 ACCEPT、0 blocking、13/13 receiver、170 evidence）；只承接原 scope，不重跑、不授新權 |
| 文件法位 | `DOCUMENT_ADOPTED_BOUNDED`（限 `B1-MP_DOCUMENT_AND_HERMES_NAVIGATION`）；A5 `A5-B1MP-R5-20261203-01` PASS／A6 `A6-B1MP-R5-20261203-01` |
| 產品法位 | 五份 draft 為工程候選；`PRODUCT_ACTUAL=NOT_ACCEPTED`；`A5_PRODUCT=NOT_EXECUTED`；`A6_PRODUCT=NOT_EXECUTED` |
| 權利 | `FIN_ORDER=DENY`；B3 產品 JOIN／CHILD／ROUTE／COMMIT 在 R12 三前置未具前仍停；B1 live submit 永 DENY |
| 散布 | 正文與合法去敏投影已按原散布權作本次必要增量；`LOCAL_ONLY` 原值、原 maps、秘密不上推；見 §4.5／附件 B |

**法位次序：** 原 PROG/PROJ/PH/W0M 與原 S1–S8 → 原已具權有效 SPEC 與唯一已採納差額 → 本檔受界投影 → r5／藍圖／SΔ 的研究候選。若本檔與原有效 SPEC 有真差額，原 SPEC 優先；本檔只在已具權條款與其精確投影上生效。`CR_OPEN-001` 仍 OPEN，未由本檔宣閉。

### 0.4 有效規格組合與版本配對

| 代號 | 原件 | raw SHA-256 | 本檔用法 |
|---|---|---|---|
| G4 | `SST_GEN4_重構方案_r3.md` | `660bce4e18a29f82f3b640121b4c97e9ee85b7863899afad149b01c98bf8c4cf` | 上位工程方案；不代 active SPEC |
| A4 | `SST_PLP_PH01_GEN4重構_ADR.md` | `bd680ae2c5b002537a2ad50e3e1439ad3424e02a0830488f96fd31ff36344d0b` | PH01 ADR；NF01–12、R-12、原 Writer／Reader／ABI |
| W4 | `SST_PLP_PH01_W0M_實質正文_GEN4.md` | `7e132ec8d29d4f89c3e15dce05b32a95b9a5f0adc60f3f8a2030ec0f81f5e8ca` | W0M 母約；32 Op／17 邊／Case／W0 七件 |
| M0 | `SST_PLP_PH01_W0_B0-MP_單一MD_2026-11-30_r1.md` | `91119ce12f3805392410903f903093ab13d6042da7c9ed06ae4c0532a98a8316` | B0 歷史交接；五組件另核 5/5 |
| BP | `SST_PLP_PH01_W0_B1-MP_升級藍圖.md` | `d496af7f12bfc6cfa675099ac62774dda904df2280f80ae6d627f0b13feb86b3` | 本版派生規格；§02 改編、§05 實作、§09–10 問題、§11–13 驗收交付 |
| P5 | `SST_PH01_W0_B1-MP_工程方案_r5.md` | `112edce31cf2ae9e69101709e7e650f4564ca098709e0e621daedcf747138192` | 實質工程解法；§04–13 受影納入 |
| SΔ | `W0_B1-MP_必要規格差額核證及具權採納.md` | `60993e12b3b0da6938d619e2e499010dc834a91df68cf255021c221721a0e982` | D1–D5 條文、11 Child 判準、F01 五定位、A01–16 導航 |
| D6 | `SST_PLP_PH01_W0_B1-DMP_r6.md` | `f49d30142015f96c60e788c9a7833d4d7883b23a3d37b94205b09b8cae2651f0` | 已有有效差額承接；其 DMP r7 派生建議由本版取代 |
| S1 | B1 r7 實質正文 | `28437e1b249291f9a89c54c35c23fa11f515d1803c770d4a65e6b28f394f63f7` | B1 原 30／60＋EDGE/SEC 9 |
| S2 | B2 r7 實質正文 | `acd3282319116142cf55b1bd7d109d1cf08a62907cd05dee8e65eef49554c340` | B2 原 1,465／2,930 |
| S3 | B3 r7 實質正文 | `c1c9c5326a36c1e0e0b00dc1231b39b4f7c21e10a4f9320f2a4dbaabe6125ec5` | B3 原 365／752 |
| S4 | B4 r4 實質正文 | `15a74095f1f0855c9d3efeb0efb7897564fa175d43e3b70e454358f7981bc5ae` | B4 原 59／136 |
| S5 | B5 r4 實質正文 | `4c8af9a9fc1c8941d97bf6f3273ba51b4e331446f25788b762ebf33972dea29e` | B5 原 85／176 |
| S6 | B6 r4 實質正文 | `bab32ae40e0caca101f1fe87c28b5aaf77ce3249dbaecc927cf05f68b59c2f00` | B6 原 119／309 |
| S7 | B7 r4 實質正文 | `a78f3dc38f410bd9e72b247cc8de0853820b4d397ae4401ee51bd3c3ef2d0a55` | B7 原 21／42 |
| S8 | B8 r4 實質正文 | `fdd364a767dcfad1f12d56884c779a9b9a592e4b667cadc54ac7ec30fbb3efe8` | B8 原 21／42 |

**版本配對（承 r2，未受影）：**

- **B1–B3：** 活動入口 `00_唯一交付入口_W0_B0-B3_2026-11-27_r7.md` 與 `FINAL_SPEC_MANIFEST.tsv`；A5 為機械完整性、`semantic_a5=NOT_RUN`；A6 為 `ACTIVE_BOUNDED_SPEC`，但 B3 產品效果仍 HOLD。
- **B4–B8：** 活動入口 `00_唯一交付入口_2026-11-26_r4_Native-first_HERMES_FINAL.md` 與 manifest `582d7295…ed4497`；A5 round6 為 `ACCEPT_FOR_MAIN_USE_AND_IMPLEMENTATION`；A6 為受界 `ACTIVE_AUTHORIZED_FOR_IMPLEMENTATION_BOUNDED_SPEC`；產品仍非 ACCEPTED。
- **B0：** R72 r34 Round10 `ACCEPT`；只承接原 scope，不重跑。
- **原 active fallback：** G4／A4／W4／M0 與原 SPEC 有真差額時，原 active SPEC 與唯一已採納 delta 優先；未採納候選不得切 active。原 B0 `SourceReadSet/2` 兩源 namespace `SST/SQS-THC/PH01/P1-W00M`、version `2026-11-24_r2` 不因本檔改名。

### 0.5 文件狀態與 claim ceiling

| 狀態 | 本輪值 | 可推出 | 不可推出 |
|---|---|---|---|
| 文件本體 | `DOCUMENT_ADOPTED_BOUNDED` | 可回開、可導航、可停止／復工；A5 100 項文件核證 PASS | 不是產品 A5／A6、不是 R16 |
| 文件採納 | `ADOPT_DOCUMENT_BOUNDED`／`B1-MP_DOCUMENT_AND_HERMES_NAVIGATION` | 本檔作文件主用與 HERMES 導航 | 不是產品或金融效果；不改原產品 active |
| 規格 | B1–B3 r7、B4–B8 r4 原 `ACTIVE_BOUNDED_SPEC` | 可在原 scope 內作施工規格 | 不是產品 READY、不是 W0 完成 |
| 產品 | 五份 draft（B3v2／B4v4／B5v6／B6v3／B7v5）為工程候選 | 已承接的實物與表示法可重用 | 不是 `*_ACCEPTED`、不是 R16 接受 |
| 接受 | `A5_PRODUCT=NOT_EXECUTED`；`A6_PRODUCT=NOT_EXECUTED` | 原接受規則、Reader、R16 仍分立 | 不是產品 ACCEPTED、不是 PH01 MVP |
| 世界效果 | `WORLD_EFFECT=NOT_EXECUTED` | 只有原 effect 合同與停止條件 | 不是金融、部署、發布或權利效果 |
| W0 | `W0_PARTIAL` | 原七件必要項與停止條件已固定 | 不是 `W0_COMPLETE` |
| W1 | `W1_NOT_ADMITTED` | W1 自身四 Ready／HardPred／Reader／ABI 另判 | 不從 W0 自動推出 W1 Execute |

**Claim ceiling：** 本檔能證明「32 Op 合同可精確回開、原 2,165／4,447 與 B6 183＋126 可逆、17 邊與 5 COMMIT 完整、全部已知交接問題有處分／落點／責任／Resume、文件可施工導航；同候選文件 A5 已 PASS、文件 A6 已在明示委派 scope 內成立、必要去敏增量已遠端讀回」。不能證明「產品已實作、已實跑、已接受、W0 已結案、W1 已准入、世界效果已發生」。文件採納 ≠ 產品 READY／ACCEPT。

### 0.6 12 個 ORSP 責任域

| 責任域 | 本檔落地 | 精確主權／入口 |
|---|---|---|
| Mission Intent | PH01 唯一 MVP、原六維、單一外部 Goal、B1–B8 內部責任 | W4 §01.1–01.2；A4 NF01；G4 §07.1 |
| Outcome | 四 Outcome＋獨立 Wheel＋B7／B8；真 W1 readback；不預填完成 | W4 §01.3／§08.2；G4 §11.4 |
| Scope／Exclusions | 原 effect／Writer／不提前金融／後 PH；B3 HOLD；B0 只承接 | W4 §01.6–8／§05–06；A4 原十二紅線 |
| Deliverable | 逐原 32 Op／單一原出站；typed IO／ref／digest／hold_set；原 Consumer | 本檔 §2；S1–S8 §04 |
| Functional／Behavioral | 每 full key、source_row／span、payload、三軸、Requiredness／Polarity、Case／NEG／exception | S1–S8 §05–06 |
| Quality Attributes | 原安全、parity、必要時間／預算／Stop／Resume；不另造全波 performance gate | W4 §02.3–02.4／§03–04；各 S §08 |
| Safety／Security | 原十二紅線、真 rights、same handle、one writer、UNKNOWN、`FIN_ORDER=DENY` | A4；W4 §03.8／§06.11–12 |
| Environment／ABI | 7 HardRoot／20 Edge／8 Port／63 欄／2 Slot／6 COMPAT；原 schema `$id`／Reader | W4 §03.5–6／§04.1–5；S6 |
| Operational Outcome | document ready ≠ effect ready ≠ accepted；真 callable／Consumer | W4 §05.4；各 S §08；R72／R73 |
| Acceptance Criteria | 同唯一 AcceptanceBasis、原 2,165／4,447＋附加安全；不重寫 Oracle | W4 §07；S1–S8 §06；本檔 §3 |
| Testability | 原合法 baseline、原 mutation、exact FirstFail／arms／Reader、雙來源 V&V、原 evidence | W4 §07；各 S §06；B8 合同 |
| Source／Change | 原入口／採納／LastGood、原權位、原 DMP／CR、真 Change Cone | 本檔 §0.4、§4 |

### 0.7 最短閱讀路徑

1. 先讀 §0.3–§0.5，確認身份、法位、版本配對與 claim ceiling；本檔已受界採納，但仍不是產品接受。
2. 施工前讀 §1.3–§1.10，確認真權位、WriteSet、5 COMMIT、17 邊、停止與首切片規則。
3. 選定原 BID／Op：由 §2 的 32 卡進入；先看每卡的「r3 受影合同」列，再依 §2.12 回原 S1–S8。
4. 驗收前讀 §3，確認唯一 AcceptanceBasis、雙來源、五維、Consumer、W0 七件與 W1 准入。
5. 只由 §5 的 HERMES 續工入口啟動；配套薄 PROMPT 是唯一外部入口，不另造控制包。

### 0.8 r3 受影與 r4 定案變更（不新增 Gate）

| # | 變更 | 前版原狀 | 定案處分 | 落點 |
|---:|---|---|---|---|
| C1 | 文件法位 | r3 為候選；r2 A5/A6 只屬 r2 | r4 完成同候選文件 A5／A6，受界採納；r2／r3 收據不延伸 | §0.3、§0.5、§4.5 |
| C2 | 產品狀態 | `PRODUCT_ACTUAL=NOT_EXECUTED` | 改為「五份 draft 存在、未接受」；保留未執行效果 | §0.5、§4.2 |
| C3 | 實作方法 | 32 卡部分只到「按原合同」 | 每卡追加 r3 受影合同（演算法、反證、真 Receiver、權缺） | §2.1–2.8 |
| C4 | 問題閉合 | r2 §4.3 只有 F-01–14 | 合流 J1 §5/§10、J2 RC/H、E4/E5、R85 新缺陷 | §4.3、附件 B |
| C5 | 交易安全 | r2 六條件 | 明確 R85 `dmp_commit.py` 三處 BUG 與修法；readback 失敗不得切 current | §1.3、§2.3 |
| C6 | B7 核證 | r2 只寫「完整 B7」 | 明確 v5 承接、POST 舊 pin、六類假綠、獨立 Expected | §2.7、§3.3 |
| C7 | B8 核證 | r2 只寫 C01／A01–16 | 明確五控制、126 dispatch、A01–16 原義欠件、獨立 Checker | §2.8、§3.6 |
| C8 | 啟動入口 | §5 為 E4 START_PROMPT | 改為 HERMES 續工 T1–T4；薄 PROMPT 獨立 | §5 |
| C9 | 交付 | r2 13 檔 digest／ZIP | 改為「正文＋薄 PROMPT＋兩份證據附件」；舊 13 檔轉歷史 | §6 |
| C10 | W1 | r2 只提 W1 讀回 | 明確 W1 自身四 Ready／OriginalWave／EWI／HardPred／ABI 獨立准入 | §3.7 |
| C11 | B3 保護計數 | 原 r2 卡把 B3 與 B4 的 Protected 合寫為 17 | r4 改為 B3 `11 Protected`＋B4 另 `6 Protected`；不改原 Unit／Case | §2.3、§2.9 |
| C12 | 現地 REPO | r3 編製時網路受限，沿用固定錨 | r4 實查 `main=f11d26af…bc68`；固定 HEAD 實算五產品 5/5；見 §4.1–§4.2 | §4.1、§4.2 |
| C13 | 文件採納與發布 | r3 `NOT_ADOPTED`、未推送 | r4 A5 PASS／A6 受界成立；去敏增量已推送並遠端 raw 讀回 | §4.5、§6、附件 B |
| C14 | 版本與入口 | r3 檔名／HERMES 入口為候選 | r4 檔名／薄 PROMPT／唯一入口統一；r3 轉 `SUPERSEDED_CANDIDATE` | §6.1–§6.3 |
| C15 | HERMES 終審（r5） | r4 三處導航／狀態殘留：§4.4 `REPO_HEAD` 仍寫「本輪無法連線」與 §4.1／§4.2／§4.6 實查 `f11d26a` 矛盾；§4.5 指向不存在的「§6.1 SHA」；§1.5／§1.10 以 `r3` 自指本版 | 只修此三類文字；32 卡合同、全部分母、pins 與 `r3 受影合同` 欄名逐字不動（另有可機檢的區塊不變證明）；A5／A6 另立 r5 收據 | §1.5、§1.10、§2、§4.4、§4.5 |

## 1｜全局施工與治理框架

### 1.1 Goal、Scope 與停止終點

**Goal：** 承接原 B0 r34 已接受 scope，完成原 B1–B8 當期所有剩餘必要產品成果、真實驗跑、必要差額閉合、原獨立接受、真 Consumer 與 W0 CLOSEOUT／HANDOFF；並使 W1 依其自身原合同真讀回、真准入。PH01 唯一 MVP；`FIN_ORDER=DENY`。

**Scope：** 原 32 Op、2,165 Unit／4,447 Case、B1 EDGE/SEC 9、B6 126 欄級 NEG、原 17 邊、5 COMMIT、原 Writer／Reader／Oracle／FirstFail；加上交接報告所列已知缺陷的受影修補。

**終點：** 原所有當期適用必要義務真接受＋四 Outcome＋獨立 Wheel＋B7＋B8＋原 Reader／R16＋同候選 raw／合法交付／W1 真讀回與自身准入。缺一即 `W0_PARTIAL/HOLD`，不以文件完成、Goal done、TODO done、Kanban done、exit 0、fixture 綠、coverage 高、歷史 PASS、公開投影或聊天 ACK 代替。

**不是終點：** 本檔交付、五份 draft 存在、B7 437 keys／453 records、CI 綠、A6 簽章、13/13 checker、OpenSSH 6/6 throwaway、SHA 5/5。

### 1.2 原八責任

| # | 責任 | 本檔落地 |
|---:|---|---|
| 1 | Goal／基準 | 唯一 Goal；同 ORSP pin；scope／exclusion；真成果，不由 TODO done 代接受 |
| 2 | 現況／重用 | R72／R85／LastGood；現地新實際優先；保成功 code／test／receipt／原 finding；只做真差額 |
| 3 | 真權位／寫界 | 合法 W／K／Host／Repo／Reader；原 permission／rights／epoch／OutputRoot；不接觸秘密 |
| 4 | 依賴／effect | 原 17 邊、四 Ready、32 Op、5 COMMIT；原 WorkOrder 准入、WriteSet／preimage／UndoRadius；不合交易 |
| 5 | 原生自治 | 既有 SST 成功資產→native language／OS／HERMES→成熟外部→薄 adapter→必要 domain 自研；工具／並行／排程自主 |
| 6 | 停／修補 | 原 first_fail／root cause／attempts；兩次實質修補；UNKNOWN reconcile；有限暫態重讀；PARK_UNTIL_DELTA；change cone |
| 7 | 替代／待升級／CR／DMP | 真必要阻斷才具名 DMP；原 Owner 裁決；普通 BUG 自治；原 5 種資產處分依原 enum |
| 8 | 交付／證據／發布 | 真實作、原 OPS／Raw／receipt／Consumer／R16、同候選 freeze／LastGood、原 CLOSEOUT／HANDOFF；發布另權 |

### 1.3 真權位、寫界與 5 個獨立 COMMIT

**讀寫界：**

- B1／B2／B8：`SOURCE_READ`；產品 `WriteSet=[]`；`preimage=N/A`。
- B3–B7：準備階段 `[]`；只有各自原 COMMIT 具權 `LOCAL_DRAFT_WRITE`、獨立 Writer／OutputRoot／input digest／`preimage=ABSENT`／安全獨占建立，才寫一檔。
- 不得寫 `.tmp`／lock／sidecar／第二產品檔；既有同名檔先 reconcile，不 overwrite／delete。
- 工程 recorder、receipt、index、publication 另權，不混產品 WriteSet。

| BID | 唯一檔 | 原 Writer | Consumer | Undo |
|---|---|---|---|---|
| B3 | `SourceChildLedger.draft.md` | B3 唯一 Writer | B4／B5／B7 | 同 root／path／sha＋撤回權 |
| B4 | `BrownfieldFitGap.draft.md` | B4 唯一 Writer | B6／B7／E04／E05 | 同上 |
| B5 | `WheelAdmissionPlan.draft.md` | B5 唯一 Writer | B6／B7／E02／E03／E05 | 同上 |
| B6 | `FHSConsumerExitEdge.draft.md` | B6 唯一 Writer | B7／E04／E05／E08 | 同上 |
| B7 | `W0Handoff-TT.draft.md` | B7 唯一 Writer | B8／E01／E04／E08.PLAN | 同上 |

**COMMIT 六條件（原合同，r3 不減）：**

1. 原有效 SPEC／已具權差額及原真 Writer／Scope。
2. 當次具權 `LOCAL_DRAFT_WRITE`；B3 另 R12 三前置。
3. 具權 OutputRoot／containment／ACL／reparse／ADS 安全／真獨占建立；`preimage=ABSENT`。
4. 同候選 input digest；完整 allowed set 或合法 typed missing draft。
5. 完整寫入（短寫檢查）、必要 flush、postimage／raw hash／readback／原 Consumer 同 tuple。
6. 既有同名檔不 overwrite／delete；UNKNOWN 先 reconcile；Undo 只撤本候選同 root／path／sha 且另具撤回權。

**r3 必須修的三個真交易缺陷（R85 `10_CODE/dmp_commit.py`，普通 BUG，不新增平台）：**

| 位置 | 缺陷 | r3 合同 |
|---|---|---|
| L66 附近 | 以 BID substring 判 scope，相似字串可越權 | 以可信 Grant 的完整原 effect／scope／subject／WriteSet／Host／Repo／epoch 精確匹配；拒相似字串 |
| L113 附近 | 單次 `os.write`，短寫未處理 | 以原安全句柄完整寫入，檢查短寫與必要 flush；失敗即 UNKNOWN |
| L116–131 附近 | readback 不符仍切 current | readback 不等／錯誤／UNKNOWN 立即禁止索引切換；保舊合法 current；另具權索引交易；WorldReader reconcile |

**Readback 與索引分離：** 產品 COMMIT 不得順帶寫第二檔或改 index；index 更新須原舊指標／候選 digest／同候選 receipt／原版本核對後安全點切；Undo 只撤本候選，LastGood 不恢復已過期舊權。

### 1.4 17 邊（15 requires＋2 observes）與四 Ready

| # | Producer → Consumer | Type | InputRef | 原 mandatory fields |
|---:|---|---|---|---|
| 1 | B0 → B1 | requires | `SourceReadSet/2` | `source_ref, sha, authority, acl_epoch, rights_epoch` |
| 2 | B0 → B2 | requires | `SourceReadSet/2` | `source_ref, sha, authority, acl_epoch, rights_epoch` |
| 3 | B0 → B3 | requires | `SourceReadSet/2` | `source_ref, sha, authority, missing`；R/P/M |
| 4 | B1 → B4 | requires | `RepoReadSet` | `commit, path, blob, missing` |
| 5 | B1 → B6 | observes | `B4.RepoReadSetRef` | `locator` |
| 6 | B2 → B3 | requires | `ToolReadSet` | `tool_key, source_row, requiredness` |
| 7 | B2 → B5 | requires | `ToolReadSet` | `tool_key, source_row, metadata, missing` |
| 8 | B3 → B4 | requires | `SourceChildLedger` | `atom, owner, scope, source_sha` |
| 9 | B3 → B5 | requires | `SourceChildLedger` | `atom, requiredness, owner` |
| 10 | B3 → B6 | observes | `B4/B5.SourceChildLedgerRef` | `locator` |
| 11 | B3 → B7 | requires | `SourceChildLedger` | `ref, digest, hold_set` |
| 12 | B4 → B6 | requires | `BrownfieldFitGap` | `edge_ref, authority_seam, physical_status` |
| 13 | B4 → B7 | requires | `BrownfieldFitGap` | `ref, digest, hold_set` |
| 14 | B5 → B6 | requires | `WheelAdmissionPlan` | `slot, pin, abi, parity_expectation` |
| 15 | B5 → B7 | requires | `WheelAdmissionPlan` | `ref, digest, hold_set` |
| 16 | B6 → B7 | requires | `FHSConsumerExitEdge` | `edge_ref, digest, hold_set` |
| 17 | B7 → B8 | requires | `W0Handoff-TT` | `input_refs, expected_set, version, digest` |

**DAG 裁適：** B1／B2 可並行；不新增 B1→B2、B1→B3 硬邊；B3 只 B0／B2 requires 且受 R-12；B4／B5 各真 requires 具備即可各自推進；B5 對 B6 §04.EX 是設計引用，非反向 gate；B4 物理證據不倒等 B6；B8 回 Writer 是下一 transaction。observe 不得升 hard；缺 observe 不阻 requires 已具的操作。

| 狀態 | 原必要事實 | 不可推出 |
|---|---|---|
| ReadyDraft | 具權設計 scope、原 pin 或合法 typed missing、無 integrity 錯 | 不授 COMMIT／世界效果 |
| ReadyAtom | 當前 exact key、mandatory、requiredness／polarity、Owner／Oracle／原源齊 | `SOURCE_BOUND≠Atom`；父 PASS 不遮子 |
| ReadyExecute | 自身活動 SPEC＋真 requires＋原 callable＋當期 rights／Host／Repo／preimage／effect 授權 | `B0_COMPLETE`、本檔文件 done 皆不推出 |
| ReadyAccept | 同 subject／scope／Host／candidate／input／output／rights、原 POS／NEG／Reader／raw | 只可送接受，非已 Accepted |

### 1.5 單一 human OWNER & issuer

1. 一位具權的人類 OWNER，原本屬該人的多角色責任可合併決策；這不等於所有權位同一，也不取消獨立性。
2. 原 Source／Data／FDA／Kernel／Repo／Host Owner、原 issuer、原 Reader、R09／R13／R16 若屬不同法律主體或有獨立職責，仍保其權位。
3. 不能改欄位成同一名字、猜 owner、把 OS 可讀當資料權、由 Maker 代簽。
4. 可用同一人類 OWNER＋相互獨立的 agent／原驗證器／只讀 Checker 責任，無需新組織或簽核平台。
5. 原必需密碼／金鑰／簽章由原受信安全機制和真具權者操作；不得要求把秘密貼對話，不得偽造簽章、核證、權利、到期或預授權 receipt。

| 角色 | 原權位 | 可否與其他角色同一人 | 不可合併／不可替代 |
|---|---|---|---|
| 任務 OWNER／issuer | 使用者（本任務具權人） | 可與原專案 OWNER 同一人（若原法位相同） | 不能代替第三方 Source／FDA／Kernel Owner 的法律授權 |
| Source Owner | 原來源 Owner | 可，若原資料權屬同一主體 | 不能以 OS ACL 代替資料用途／散布權 |
| Repo Owner | `shw097-team` 原 Repo Owner | 可，若原權屬同一主體 | 不能以 push 權代替產品接受權 |
| FDA Owner／FDA-XQ-R13 Reader | 原 FDA 權位 | 可，若原權屬同一主體 | 不能以 GUI ACK 代替 BrokerFact |
| Kernel Owner | 原五 Kernel Owner | 可，若原權屬同一主體 | 不能以 AST PASS 代替原義批准 |
| Tool／R17 Owner | 原工具／R17 | 可，若原權屬同一主體 | 不能以 metadata 代替 requiredness |
| Host／OS principal | 原 Host Owner | 技術 principal 可與人類 OWNER 分離 | 不能以 OS 身分代替業務授權 |
| Policy／Issuer | 原 Policy／Issuer | 若原政策允許同一人，可同一人 | 若原政策要兩人，HOLD；不捏第二人 |
| R09 veto／R13 事實 | 原 R09／R13 | 可，若原權位相同 | 不能由 Maker 自我否決或自我通過 |
| R16 接受／原 Reader | 原 R16／各 S §06／§08 | 可，若原權位相同 | 不能由作者自驗代替；不能由本檔作者代簽 |
| 原 Writer／Consumer | 各 BID 唯一 Writer／各 B downstream | 可，若原權位相同 | 不能有第二 Writer；不能以聊天 ACK／交接文字代替 |

**預授權範圍（本版收斂）：** 本檔不發任何預授。HERMES 開工時依原權位查既有可信 Owner Envelope 或原生等價入口；有效且 scope 足夠則沿用，確需新授才由本人集中、有界、一次性授權。預授只覆蓋精確 effect／路徑／Writer／Host／Repo／epoch／有效期／額度／撤權，不覆蓋產品 A5／A6、R16、B3 R12、金融或世界效果、第三方授權。

### 1.6 過重治理與 Native-first 雙去耦合

**保留：** 合格 Owner Envelope（若原法位成立）、三車道 PLAN／EXECUTE／VERIFY_SECURITY 按需、成熟工具、Native Direct 優先、唯一 HERMES dispatcher、原單一 Writer。

**不新增：** registry、queue、board DB、權利服務、CI gate、第二 Oracle、第二 Writer、第二 PD、第二 AcceptanceBasis、第二 task ledger、常駐 Orchestrator、全機 OFF 平台。

**工具處分（不因名稱退役能力）：**

| 對象 | r3 處分 |
|---|---|
| Owner key passphrase envelope／原 signer | 若原法位仍有效，保留合格能力並優先重用；不恢復已撤回的 FHS／SBL／HGK 活動 runtime |
| 三車道 | 保留按需分工／路由；不強制全車道、不固定模型 |
| OpenSSH detached | 可選成熟等價；6/6 只證 throwaway 機制，真 key `KEY_LOCKED`，不列本波強制 |
| Git／Python stdlib／pytest／unittest／既定 jsonschema | 優先已存在、合格且必要者；不重選；實裝資格與設計 pin 分開 |
| 專用 Windows Checker 帳號／Task Scheduler／admin PowerShell | 維持原撤回，不重建；非原唯一合法 SoD 手段 |
| FHS／SBL／HGK wrapper／relay／shim／重複 registry／dispatcher | 逐 `Active ∧ Hard ∧ Applicable` 真阻斷者退出；非阻斷有價值者保留；未知不當 false |
| 多 provider／進階 KG／全機全時 OFF／進階恢復平台 | 非當期且具權才後移 PH02；原當期安全／權責／Consumer 不可後移 |

**邊界：** 本檔的雙去耦合是設計／文件層；B1 EDGE/SEC 9 的 Native OFF 正常 baseline 仍屬 HERMES 實作，本輪 `NOT_EXECUTED`。

### 1.7 停止、修補、UNKNOWN 與 PARK

| 真狀態 | 最小處分 | Stop／Resume |
|---|---|---|
| 普通程式 bug／可自主修 | 原 finding／root cause、真重現、一個有界假設、最薄 diff、受影 case／consumer | 累計最多 2 次實質不同修補；不重置、不換 ID |
| 暫態 READ | 確認前次已終止且無副作用、同 pin／rights／receiver | 最多額外 1 次；權利／格式／完整性／語義拒不 retry |
| UNKNOWN／timeout／取消／ack lost | WorldReader reconcile worker／handle／pre／post／digest／rights／LastGood | 無確認不重入、不盲刪；已生效只回讀 |
| 原 SPEC 欠定／真合同衝突 | 原 SPEC Worker／Owner 定向補編；old／new／Oracle／Reader／NEG | 原 A5／A6／CR 採納後受影執行；其他合法兄弟續 |
| 外部真權利／Reader／ABI 缺 | 指定 Owner／Reader／來源／用途／時效／精確恢復 | 不 fake、不用 substitute；只停相依 |
| 同根因額度盡／無合法 delta | `PARK_UNTIL_DELTA`；保已做與必要未決 | 新可驗證差額＋原具權復工，非新 session |
| 非當期必要進階 | 原 Owner 具名裁決、原條款／非必要理由／實際替代／再研究條件 | 不拿必要成果延期換 COMPLETE |

**原帳繼承：** `C-R1-01`、`fabricated_commit` 已耗兩次；`STATE_CONFLICT` 歷史自報超額；`REV-W0M-01..04` UNKNOWN。不得用本檔文件修補改產品帳，不得造剩餘次數、不得以新 session／新 Goal 清零。

### 1.8 HERMES T1–T4、HARNESS LOOP 與並行

| TODO | 可立即進行 | 依真前置完成 | 真輸出 |
|---|---|---|---|
| T1 核收／裁適／授權 | 現地定位 S1–8、原權位／attempts／LastGood、最新 delta、既有 R16 能力研究、合法預授 | D1–D5 原具權原義、R12、原必要源、R16 可用能力或具名恢復 | 原有效基準及具名 N/D/U、原具權引用；不另台帳 |
| T2 B1–B3 | B0 成功承接、B1／B2 並行普通 bug、真來源定位、B3 reader／DEV | 真原基礎、R12 scope、Child 與真下游、首切片 | 原 RepoReadSet／ToolReadSet、真 Ledger、原受影 receipts |
| T3 B4–B8 | B4 可判別四證、B5 投影、B7 checker、B8 獨立 Expected 及五控制，與 T1／T2 並行 | 真 FIT／AUTH、必要 Wheel、Exit／ABI、TT 及 B8 真全鏈；受影才各自 COMMIT | 原五實物／真 15 edge、B8 暫態 readback／findings |
| T4 接受／交付／W1 | 先定位 W1 原包與真 Reader、準備合法發布及原候選證據 | 最新同候選 R16、W0 七件、W1 真讀回與自身准入、合法發布 | 正式 C/H；PARTIAL 時真 Resume，不假 GoalDone |

T1 不是全域 Gate；T2／T3 可按原 DAG 開工；B1／B2 並行、R16 與 B4 並行、W1 合法研究可並行但不提前 effect。`/goal` 與 `/todo_list` 依現地實際能力使用原生等價；若無 slash 則用原生 todo／goal，不假回報。KANBAN／SWARM／OPENSPEC 按需，OPENSPEC 只用於真規格差額，不寫 K 或變活動規格。

**有界 loop：** 核 finding／root 累計 attempts → 最薄修補（同根因最多 2 次）→ 受影回歸 → 真 Consumer／Reader → 接受或 HOLD／PARK。不以版本數、TODO 勾選、更多結構核證計完成。

### 1.9 真資料流與首切片（Walking Skeleton）

1. 由獨立 Checker 在原 S1–8 選一組可合法閉合、互有原真關係的必要 key／Case／asset／Slot／Edge／TT；不假定任意 BASE-001 與任意 Child 相連，也不強迫同一 Child 經所有 Op。
2. 先由原來源獨立凍結 Expected（不讀待驗 Actual），再依原 DAG：B0 真 READ → B1／B2 → B3 真 atom（R12 scope）→ B4／B5 原功能與資格 → B6 窄合法 SQS_ONLY／必要接口 → B7 真 TT → B8 原獨立接收。
3. 每一受影 requires 由原 Consumer 自己讀 Producer 實物／合法交接，核完整 mandatory、原 subject／scope／rights／time、exact pin、原缺件；producer 內部 filter 或自報 ACK 不算。
4. 首切片成功後擴 N 的完整適用集合；非當期 D 只驗原當期設計／可逆 trace，不強制提前 runtime。
5. 首切片成功不是整波接受；不得用 B7 437／453 單獨當 E2E 成功；不得用 mock 冒已閉。

### 1.10 DMP 邊界與本輪不派生 r7

`SST_PLP_PH01_W0_B1-DMP_r{k}` 是 Delta Multi-pack，不是第四包、不是每 bug 一包。觸發：當期必要、原額度內自主不能收斂／真原義欠定／真外部權位或原 Reader 缺／閉環必要阻斷。內容：base MP／W0M／AcceptanceBasis／active pin／candidate／原 finding／attempts；具名定向方案；old→new／範圍／權責／驗證；`ORSP_DELTA`（真正規格變才有）；`RECP_DELTA`；`OVQP_DELTA`；最薄續工 prompt。

本版不派生大型 DMP r7：r2＋r5＋SΔ＋DMP r6 的活動基準已在本檔合流；未來只有真小差額才走原 DMP，普通 BUG 直接在原權位修。未具權候選不得以「DMP 已完成」冒充生效。

### 1.11 B0 成功方法的直接移植（不是重做 B0）

R72 `verdict_r32_round10.json` 的 ACCEPT 是方法來源，不是新產品權利。可直接重用：

| 方法 | R72 原形 | r3 用法 |
|---|---|---|
| 獨立 Expected | B0 先凍結原 expected，再讀候選 | B1–B8 每受影 Case 先由原 S／父源導 Expected |
| 嚴格 tuple／parser | strict parser、原 13 mandatory、逐源 R/P/M | B0→B1／B2／B3 各自 13 欄；不共用 caller context |
| 安全 same-handle | 同一 handle 讀、返回前重驗 | B1 RepoReadSet、B3 SourceReadSet、B7 上游讀取 |
| 逐源權利 | 每源 authority／ACL／rights epoch；拒絕不洩漏 | B0 真入站；單源失效只拒本列，合法兄弟不被連坐 |
| 真 reverse control | 同 baseline 單變異、真 FirstFail | B1 九臂、B2 欄位、B3 Child、B4 四證、B7 六假綠、B8 五控制 |

**邊界：** B0 歷史 W（`FHS-5_Workspace`）只合法唯讀重用，不搬 secret、不移歷史權位；原 B0 wire `SST.B0.SourceReadSet/2`、namespace／version 原約不因本檔改名。B0 歷史接受不是所有新讀權、不是 R16 新候選接受；B0 不重跑 137／100。

### 1.12 D1–D5 差額與法位（已採納方向 ≠ 已生效原義）

| 差額 | 內容 | 目前法位 | 生效條件／未具時 |
|---|---|---|---|
| D1 | B2 非 Q 80 Unit 的 `source_row` 可受界改為 `DOCUMENT_SPAN`（1-based inclusive、parent raw SHA、full key）；Q 仍保真 row | 原 A6 已採方向；SΔ §04.1 條文為候選補編 | 原 B2／Tool／R17 Writer、B3／B5 Reader 同候選 A5／A6；未具則原 ABI＋受影 HOLD，Q 不受影 |
| D2 | B3 365／752 身份全保；11 主寫 Child 真判準；220 POINTER 續 HOLD；不全量重建歷史 DOC | A6-03 只 90 受界 in-memory；非 365／COMMIT | 原 S3／PH00 Reader；R12 三前置另具；未具只 DEV |
| D3 | B1 F01 五 locator、FDA 七槽、五 Kernel；B5 必要 Slot 資格；native 薄實現 | 設計方向／候選；BASE-017 待 original ratify | 原 Repo／Source／Domain／FDA／R17 Reader；缺原 Oracle／asset 即 HOLD，不造 |
| D4 | B6 20 Edge／8 Port／63 欄／126 NEG／6 COMPAT 身份保；當期窄 SQS_ONLY；必要 ABI 用 DOC14 或雙端具權等價 | A6-D1D5 只設計 scope；非產品 A6／R16／5 COMMIT | 原 Port 雙端／Host／Policy／Reader；缺即 `ABI_UNBOUND`；不宣 OFF／parity |
| D5 | B8 五控制＋適用 A01–16；原生等價測試；獨立 Expected | 設計方向；原 16 Audit 原文／Oracle 未全具 | 原 Source／W0 Reader；缺原目的即 HOLD；不代 R16 |
| Native／R16 | Envelope／三車道按需；OpenSSH 可選；R16 真 principal／四負控；不重建 Windows 帳號／排程 | R84／R85 方向；非已部署、非已接受 | 原 Policy／Issuer／Reader；若原政策要求不同 principal 則遵守或具權等價 CR；否則 HOLD_R16 |

**規則：** 本檔不新增採納。已具權者直接承接；未具權者保原有效值與精確受影 HOLD，不以「文件已寫」升為 ACTIVE。`CR_OPEN-001` 仍 OPEN，交原 PH／W0M／PROJ／PROG 依原收據處理。

## 2｜32 Op 全量合同與施工卡

> 每個 Op 同時給「合同」與「施工卡」：合同固定原欄位、效果、Writer／Reader／Oracle；施工卡固定首切片、完整擴展、權缺與 Resume。所有產品 Case 在真執行前均為 `NOT_EXECUTED`（B3–B7 僅有 draft 實物者亦然）。原十一欄保留，未受影原文不改。「r3 受影合同」是 **r3 引入的欄名**（不是本版版本號，也不表示該欄內容屬 r3 管轄）；r5 對該欄 32 處一字未改，其效力隨本版正文。原欄位名、CaseID、FirstFail 以 S1–S8 原位為準。

### 2.1｜B1：固定 Repo、BASE、FDA、ROOTS
**原分母：** 30 Unit／60 Case；EDGE/SEC 9 另計。  
**原檔：** S1 r7（`28437e1b…`）；§04.OPS L344–544；§05 L545–2197；§06 L2198–2781；§08 L2823–2877。

#### `B1.REPO`

| 欄 | 合同／施工內容 |
|---|---|
| InputRef／mandatory | B0→B1 `SourceReadSet/2`；授權 RepoRoot；固定 commit／tree／blob／path。mandatory：`source_ref, sha, authority, acl_epoch, rights_epoch`（epoch 欄必存在，可依原政策 null）。 |
| 前置 | 原 B1 活動 SPEC；真 RepoRoot／remote／local HEAD 分欄；當期讀權；不 checkout／fetch／import 未知碼。 |
| 算法 | (1) 綁定授權 RepoRoot，核 owner/name、remote HEAD、branch protection、local HEAD/dirty/NON_GIT。 (2) 只執行 `rev-parse`／`ls-tree`／`cat-file` 類唯讀探查；不以工作樹狀態冒充固定 commit。 (3) 逐 target 固定 commit／tree／blob／path；remote-observed 與 local-unknown 分欄；缺身份即 typed missing。 (4) 輸出四 mandatory；任何 remote≠local 或 dirty 只隔離受影 target，不擴張成整批 HOLD。 |
| 輸出 | `RepoReadSet.commit`／`path`／`blob`／`missing`；remote 與 local 分欄。 |
| Effect／WriteSet／Writer | `SOURCE_READ`；`WriteSet=[]`；`preimage=N/A`。 B1 原 Writer（唯讀）。 |
| Consumer／readback | B4 原 Reader（四 mandatory）；B6 只經 B4 observes。 |
| Oracle／Case family | S1 §06 REPO／BASE 家族；F01 三 declared locator、F02 allow-list 四測試讀權；原 18 BASE NEG 不代所有 arm。 |
| 首切片 | 一條具身份 tracked BASE（優先 BASE-001；實際以當期合法原件為準）→ B4 獨立 Expected／readback。 |
| 完整擴展 | 18 BASE＋5 Kernel＋7 FDA＋7 HardRoot／20 Edge；逐原 key／Case／FirstFail。 |
| 權缺／Stop／Resume | F01 BASE-009/017 三 locator；11 個無身份 BASE POS；F02 BASE-018 allow-list 外與 FDA 四測試讀權。缺權只停受影 POS。 |
| 原位 | `S1 r7` §04.OPS L344–544；§05 L545–2197；§06 L2198–2781；§08 L2823–2877；逐 Unit／Case 由 §2.12 回開。 |
| r3 受影合同 | **前置增補：** 先以原 B0 same-handle 取 `SourceReadSet/2`，逐源核 `authority／acl_epoch／rights_epoch` 與返回前重驗；F02 已真讀 23/23（commit `765df6289cfb7730aa56efbd522d76df6ec9809a`），未受影不重跑。**算法增補：** `git ls-tree`／`cat-file` 用固定 ref、literal path、checked exit code；重算 raw SHA；remote 與 local 分欄；合法 untracked 用原真本地 source／rights，不填假 blob。B4 自己由真入口讀 `commit,path,blob,missing`，不從 B1 報表推 Expected。**反證：** 錯 commit／blob、缺 path、跨 root、錯 role、remote≠local 只隔離受影 target，不擴張整批 HOLD。**權缺：** BASE-006／007／008／009／017 具名 HOLD；F01 三 declared locator 與 11 無身份 POS 只停受影，不造 Git 身份。 |

#### `B1.BASE`

| 欄 | 合同／施工內容 |
|---|---|
| InputRef／mandatory | 18 BASE＋5 Kernel 原 declared path；固定 blob；原 AST symbol／span。mandatory 同 B1→B4 四欄。 |
| 前置 | 原 B1 SPEC；真 RepoRoot；AST parser 不 import；當期讀權。 |
| 算法 | (1) 按每原路徑取固定 blob，AST parse、不 import、不執行。 (2) 列 declared／remote／local／symbol／span／來源原 NEG；remote 存在不代表 local 可用。 (3) 5 Kernel 原符號與 10 作者細規分帳；作者細規未 ratified 只列候選。 (4) 輸出 `CommitPathSpan`；缺 path／blob／symbol 逐項 typed missing。 |
| 輸出 | `CommitPathSpan`：path／blob／symbol／span／declared／remote／local／missing。 |
| Effect／WriteSet／Writer | `SOURCE_READ`；`WriteSet=[]`；`preimage=N/A`。 B1 原 Writer（唯讀）。 |
| Consumer／readback | B4 `RepoReadSet` 四 mandatory；B6 observes。 |
| Oracle／Case family | S1 §06 BASE 18＋KERNEL 5；F04 五 Kernel／十作者細規／五 NEG；`KERNEL_FINANCE_ABI_DRIFT` 等原 FirstFail。 |
| 首切片 | BASE-001 單一 tracked path＋原 POS／NEG。 |
| 完整擴展 | 18 BASE＋5 Kernel；逐 BASE／KERNEL Unit 與 Case。 |
| 權缺／Stop／Resume | F04 五 Kernel 原 Oracle／十作者細規／SECOND_WRITER；未 ratified 只 SOURCE_BOUND。 |
| 原位 | `S1 r7` §04.OPS L344–544；§05 L545–2197；§06 L2198–2781；§08 L2823–2877；逐 Unit／Case 由 §2.12 回開。 |
| r3 受影合同 | **r3 五定位決議（候選，仍須原 Owner 具權）：** BASE-006 以現有 native orchestrator／data-analysis／risk 真配置替代空 `.gitkeep`，保 PIPD LITE≠`sqs-risk` 與 `PROFILE_KIND_COLLISION`，無可用者 HOLD 該 profile；BASE-007 以原 M00–15 真必要配置／variant 來源具權替代舊 carrier，不空造 manifest、不啟全部 Module（`RUNTIME_PACK_DRIFT`）；BASE-008 以真工具／Consumer／exit 責任的現有合法配置承擔，tracked 核 commit／blob，untracked 顯示 raw／Owner（`DISPOSITION_ROW_DROPPED`）；BASE-009 先核 `data_plane/src/backfill_daily.py`、`check_daily.py`、`data_plane/config/*.yaml`，不存在不造，258／263 歷史 counts 非 fresh（`DAILY_PIT_UNBOUND`）；BASE-017 以原 namespace／full path 核 `FDA_EXECUTION_BINDING.json`、`governance/FDA_DEFERRED_SEMIAUTO_CONTRACT.yaml`、`governance/FDA_INTEROP_DISPOSITION.yaml` 三份，suffix 匹配不自行採納（`FDA_EFFECT_UNAUTHORIZED`）。**BASE-018：** 以原四測試檔 allowlist 與真合法 baseline 做單變異（刪合法條目／錯 pin），命中原 `CHECKER_RECEIPT_STALE`；不重跑全部 F02。**五 Kernel：** 十條作者細規未 ratified 只列候選；未具原 Oracle 不升 POS。 |

#### `B1.FDA`

| 欄 | 合同／施工內容 |
|---|---|
| InputRef／mandatory | FDA guide 原碼列；7 槽×5 action classes；`GUI ACK≠SimFill≠BrokerFact`。 |
| 前置 | FDA-XQ-R13 真 typed artifact／slot-action M:N；FDA 四測試讀權；live submit 永 DENY。 |
| 算法 | (1) 從原 guide 取 7 槽與 5 action classes，建立 M:N 映射，不強制一對一。 (2) `watch_ui／radar_signal／xs_compile／xs_backtest／at_simulated_order／broker_external_event_read／broker_live_submit` 分型。 (3) GUI ACK、SimFill、BrokerFact 三分，不以一者代另二者。 (4) `broker_live_submit` 只保留 DENY_INVARIANT，不產生 allowed-effect POS。 |
| 輸出 | 7 Slot／action-class 來源與 lease／raw 缺件；FDA typed M:N。 |
| Effect／WriteSet／Writer | `SOURCE_READ`；`WriteSet=[]`。 B1 原 Writer（唯讀）。 |
| Consumer／readback | B4 原 Reader；B6 FDA 槽。 |
| Oracle／Case family | S1 §06 FDA 7 槽；F03 7×5 M:N／12 模擬／2 常數案；live submit 永 DENY。 |
| 首切片 | `watch_ui` 唯讀槽＋原 action class。 |
| 完整擴展 | 7 槽×5 action；逐 Case；live submit 只 DENY。 |
| 權缺／Stop／Resume | F03 原 artefact／typed schema／policy／reader；12 模擬＋2 常數案。 |
| 原位 | `S1 r7` §04.OPS L344–544；§05 L545–2197；§06 L2198–2781；§08 L2823–2877；逐 Unit／Case 由 §2.12 回開。 |
| r3 受影合同 | **r3 分型：** `watch_ui` 保 window／build／SKU／lease／readonly；`radar_signal` 保 signal／time／rights；`xs_compile` 未選 XS 不另造 compiler；`xs_backtest` 現有 Python 僅候選；`at_simulated_order` Sim／Paper 與 BrokerFact 分離；`broker_external_event_read` 真合法 read 且禁模擬冒事實；`broker_live_submit` 永遠 DENY、零 transport。**真反證：** 凍結原 callable／adapter bytes，原合法只讀作對照，真 guard 走 submit／replace／cancel／unknown／expired／revoked 各拒絕臂；隔離無網／spy 觀測 order side effect=0；不得用預先 abort 令全部特異 NEG 假綠，也不得把常數 DENY 改成全案 PASS。**權缺：** 原 FDA-XQ-R13 M:N 表與六外部 artifact 當期必要仍 HOLD；後波依原波次，不為 W0 啟真 GUI／Broker。 |

#### `B1.ROOTS`

| 欄 | 合同／施工內容 |
|---|---|
| InputRef／mandatory | 7 HardRoot／20 Edge；逐 config／import／AST／alias／env／exec／runtime 同 HEAD。 |
| 前置 | 原 B1 SPEC；真 RepoRoot；不運行未知碼。 |
| 算法 | (1) 對 7 HardRoot 逐 consumer chain 找 config／import／AST／alias／env／exec／runtime。 (2) 靜態未見只記 UNKNOWN，不以 grep 空證 OFF。 (3) 20 Edge 逐 ID 保原 scope／Owner／Consumer；缺 physical chain 即 UNKNOWN。 (4) 輸出 `UnknownPhysicalEdgeSet.scope/head/evidence/missing`。 |
| 輸出 | `UnknownPhysicalEdgeSet`：scope／head／evidence／missing。 |
| Effect／WriteSet／Writer | `SOURCE_READ`；`WriteSet=[]`。 B1 原 Writer（唯讀）。 |
| Consumer／readback | B4；B6 經 B4 observes。 |
| Oracle／Case family | S1 §06 ROOTS；F05 B4 最小真 receiver；7 根／20 Edge。 |
| 首切片 | 一條 HardRoot 的 config→import→runtime 靜態鏈。 |
| 完整擴展 | 7 根／20 Edge 全量；逐 Edge 證據。 |
| 權缺／Stop／Resume | F05 真 B4 receiver；缺合法 tracked BASE＋目標 NEG 只停受影。 |
| 原位 | `S1 r7` §04.OPS L344–544；§05 L545–2197；§06 L2198–2781；§08 L2823–2877；逐 Unit／Case 由 §2.12 回開。 |
| r3 受影合同 | **r3 觀測合同：** 逐 7 HardRoot 查 config／import／AST／alias／env／exec／runtime／Host；20 Edge 逐 ID 保原 scope／Owner／Consumer；取一原合法 native baseline，在已具權隔離副本觀測 process／path／argv／import／config／env／network／write；observer 需正控（已知允許事件會被看到）。**九臂：** pin／epoch stale；root 逃逸／reparse／ADS；caller 自授權；假 ACK；跨 subject；rights race；READ 寫；COMMIT 越界；UNKNOWN 重入；每臂同 baseline 單變異，真原 callable／PEP 拒；rights race 返回前重驗且兄弟仍合法、拒絕不洩漏。**反證：** 靜態 grep 空、取樣零、未觀測皆 `NOT_VERIFIED`／UNKNOWN，不證 OFF；不以 20 Edge 替代 7 根；B4 真 JOIN 獨立取四 mandatory。 |

### 2.2｜B2：四 Q、HARD、metadata、真接收
**原分母：** 1465 Unit／2930 Case；80 non-Q／40 限定詞／20 ROUTE。  
**原檔：** S2 r7（`acd32823…`）；§04.OPS L315–467；§05 L468–105019；§06 L105020–131457；§08 L131492–131546。

#### `B2.QROWS`

| 欄 | 合同／施工內容 |
|---|---|
| InputRef／mandatory | 四 Q 全列；namespace＋carrier_SHA＋原 full key＋source_row；原欄序。mandatory：`tool_key, source_row, requiredness`。 |
| 前置 | B2 r7 parser／metadata／tqaep；原 Q1–Q4；原 B0→B2 入站。 |
| 算法 | (1) 以 namespace＋carrier_SHA＋full key＋source_row 識別，不截斷、不用尾碼 join。 (2) 按原欄序保存 JSON payload；獨立重算 Q1=440／Q2=513／Q3=378／Q4=54。 (3) 1,385 是四表列數，不是唯一工具數；Q4 不覆 Q1 HARD。 (4) 輸出 `ToolReadSet`；缺 source_row 保 typed missing，不補 0。 |
| 輸出 | `ToolReadSet.tool_key`／`source_row`／`requiredness`／`payload`。 |
| Effect／WriteSet／Writer | `SOURCE_READ`；`WriteSet=[]`。 B2 原 Writer（唯讀）。 |
| Consumer／readback | B3 三 mandatory；B5 含 metadata／missing。 |
| Oracle／Case family | S2 §06 Q1–Q4；80 non-Q；40 限定詞；原 2,930 Case。 |
| 首切片 | 一列具權 Q＋一 HARD 原 POS／NEG → B3 三欄 receiver。 |
| 完整擴展 | 1,465／2,930；Q 1,385＋80 non-Q。 |
| 權缺／Stop／Resume | 80 non-Q source_row；40 作者限定詞 `AUTHOR_QUALIFIER_UNRATIFIED`；6 E00 Oracle。 |
| 原位 | `S2 r7` §04.OPS L315–467；§05 L468–105019；§06 L105020–131457；§08 L131492–131546；逐 Unit／Case 由 §2.12 回開。 |
| r3 受影合同 | **r3 真欄位合同：** 1385 Q 保原 namespace／carrier_SHA／full key／真 `source_row` 與原欄序；Q1=440／Q2=513／Q3=378／Q4=54；修 `e8produce.py` L66／79 的 `split('（')[0].split(' / ')[0]`，不得丟限定詞或複合值；Q4 第三欄理由（例 `Kubernetes no proven scale gap`）不得當 Requiredness。**真身份：** 以 `tool_key|kind|row/span|unit_id` 複合；同名跨 namespace 拒；重複鍵明拒；`source_row` 必為原 carrier 合法 row，不用渲染行數。**已知殘留：** U0506 row658、U0510 row662 的 Q1 複合截斷保 HOLD，不以 Q2 補 Q1 原值。**反證：** 錯 row、同型錯 qualifier、複合後段被截、跨 namespace、dup／缺 mandatory 真拒；合法兄弟不被錯誤連坐。 |

#### `B2.HARD`

| 欄 | 合同／施工內容 |
|---|---|
| InputRef／mandatory | 18 HARD／9 PH01／8 E00 TECH／54 TECH route；原適用 PH/W/B。 |
| 前置 | B2 r7；原 HARD 表；不因未安裝降級。 |
| 算法 | (1) 分 18 原 HARD、9 PH01、8 E00、54 ROUTE；原適用性不降級。 (2) 差異送 B5，不自行准入；Q4 不覆蓋 Q1 HARD。 (3) 20 ROUTE observed `ROUTE_REQUIREDNESS_DRIFT_DENY` 與原 `TOOL_REQUIREDNESS_HOLD` 分帳，交原 Writer／R17。 (4) 輸出 `RequirednessDelta`。 |
| 輸出 | `RequirednessDelta.original`／`observed`／`missing`／`affected_scope`。 |
| Effect／WriteSet／Writer | `SOURCE_READ`；`WriteSet=[]`。 B2 原 Writer（唯讀）。 |
| Consumer／readback | B3／B5 各原 mandatory。 |
| Oracle／Case family | S2 §06 HARD 18／E00 8／ROUTE 54；9 HARD inner/outer；20 ROUTE FirstFail。 |
| 首切片 | 一 HARD 原合法 POS／NEG。 |
| 完整擴展 | 80 non-Q；18＋9＋8＋54。 |
| 權缺／Stop／Resume | 20 ROUTE drift 具名裁決；18 HARD 原 Oracle。 |
| 原位 | `S2 r7` §04.OPS L315–467；§05 L468–105019；§06 L105020–131457；§08 L131492–131546；逐 Unit／Case 由 §2.12 回開。 |
| r3 受影合同 | **r3 非 Q 定位：** 僅原 80 Unit（18 HARD／8 E00_TECH／54 TECH_ROUTE）在已採納 D1 下可用 `source_locator.kind=DOCUMENT_SPAN`：`source_sha256` 為可信 parent raw SHA，`start_line,end_line` 為 1-based inclusive 且落在原檔真行數內；`spec_sha256` 與 parent SHA 不互代；未採納則保原 ABI 與受影 HOLD，不編 row=0 或假 hash。**分類：** 18 HARD／9 PH01／8 E00／54 ROUTE 原適用性不降級；Q4 不覆 Q1 HARD；34 unresolved ROUTE 與 6 E00 原 Oracle 逐 exact key 查，不猜。**8 E00：** OpenSpec／Spec Kit／Superpowers optional-disabled；gstack `DEFER_NOFIT`；mattpocock reference-only；AGENTS／SKILL 只 document adapter；Spartoi／MARCA／WorkOrder internal design，ABI 未具不啟用；selected≠installed≠bound≠enabled≠invoked≠verified。 |

#### `B2.META`

| 欄 | 合同／施工內容 |
|---|---|
| InputRef／mandatory | 逐 ToolKey 的 version／tag／commit／License／相容性／lock／功能原文；raw hash 與日期分欄。mandatory：`tool_key, source_row, metadata, missing`。 |
| 前置 | B2 r7 metadata；官方 artifact／License；pin mismatch 不採用。 |
| 算法 | (1) 依工具名固定 version／tag／commit；取官方 artifact／License／相容性／lock／功能原文。 (2) 原始 HTTP raw hash 與發布／擷取日期分欄。 (3) 遺失或 pin mismatch 不採用；方法／SKILL／RoleID 不假裝 binary。 (4) 輸出 `WheelMetadataRef`。 |
| 輸出 | `WheelMetadataRef.version`／`license`／`abi`／`lock`／`first_probe`／`TT`。 |
| Effect／WriteSet／Writer | `SOURCE_READ`；`WriteSet=[]`。 B2 原 Writer（唯讀）。 |
| Consumer／readback | B5 選型；B3 不消費 metadata。 |
| Oracle／Case family | S2 §06 META；原 License／lock／pin。 |
| 首切片 | 一 ToolKey 的官方 metadata。 |
| 完整擴展 | 全 ToolKey；逐 metadata。 |
| 權缺／Stop／Resume | License／ABI 未綁即 typed missing；不以名稱補。 |
| 原位 | `S2 r7` §04.OPS L315–467；§05 L468–105019；§06 L105020–131457；§08 L131492–131546；逐 Unit／Case 由 §2.12 回開。 |
| r3 受影合同 | **r3 完整值：** 40 限定詞保完整 raw 條件與 route／owner／Reader；20 drift 與 current 真權威逐 key 對帳；54 typed missing 為「缺件表示」非真值。**Metadata 分型：** 只有真 distribution 才核 version／license／lock／install／ABI／Reader；document adapter、內部設計、外部 future effect 保原真 metadata／missing 及具權不適用原因；不要求每個工具進 PyPI，也不以空 metadata 當合格。**不截斷：** 取消任何字元長度裁切；原 raw 與摘要／SHA 分欄。 |

#### `B2.RETURN`

| 欄 | 合同／施工內容 |
|---|---|
| InputRef／mandatory | 同 session 或原合法通道；大型 Q 原列只存配對附錄一份。 |
| 前置 | B2 r7；原合法通道；producer filter≠ACK。 |
| 算法 | (1) 回 `ToolReadSet` → B3／B5；正文逐 key 保 op／Case。 (2) 大型 Q 原列本次只在配對附錄存一份，不重複散布。 (3) 接收者只取自身 mandatory；不以過濾摘要代 ACK。 (4) 輸出不可變 ToolReadSet refs。 |
| 輸出 | 不可變 `ToolReadSet` refs；B3／B5 各自 receiver。 |
| Effect／WriteSet／Writer | `SOURCE_READ`；`WriteSet=[]`。 B2 原 Writer（唯讀）。 |
| Consumer／readback | B3／B5 真 receiver。 |
| Oracle／Case family | S2 §06 RETURN；原 13 欄接收。 |
| 首切片 | 一 Q 的 B3 receiver＋一 HARD 的 B5 receiver。 |
| 完整擴展 | 全 ToolReadSet；逐 receiver。 |
| 權缺／Stop／Resume | producer filter 不是 ACK；缺真 receiver 只停受影。 |
| 原位 | `S2 r7` §04.OPS L315–467；§05 L468–105019；§06 L105020–131457；§08 L131492–131546；逐 Unit／Case 由 §2.12 回開。 |
| r3 受影合同 | **r3 真接收：** 輸出原 `ToolReadSet/1`（實際有效 wire／version 為準），保留合法 raw；B3 JOIN 真讀 `tool_key,(Q row 或已採納非Q span),requiredness`，B5 JOIN 真讀 `tool_key,(同一條件式定位),metadata,missing`；兩端各自以原獨立 Expected／源權利核實物，不呼叫 producer 驗證函式冒 ACK。**反證：** 錯 row／span、同型錯 requiredness（含複合第二段）、parent／spec hash 錯置、同名跨 namespace、metadata 錯值、dup／缺 composite、typed missing 偽裝 PRESENT；每臂命中原 S2 FirstFail（如 `TOOL_REQUIREDNESS_HOLD`／`ROUTE_REQUIREDNESS_DRIFT_DENY`）。真 B3／B5 收據成立才閉 H9／H16。 |

### 2.3｜B3：JOIN／CHILD／ROUTE／COMMIT
**原分母：** 365 Unit／752 Case；44 NEG；R-12 停工。  
**原檔：** S3 r7（`c1c9c532…`）；§04.OPS L267–408；§05 L409–11145；§06 L11146–11921；§08 L11940–11983。

#### `B3.JOIN`

| 欄 | 合同／施工內容 |
|---|---|
| InputRef／mandatory | B0→B3 `SourceReadSet/2`（`source_ref, sha, authority, missing`＋R/P/M）；B2→B3 `ToolReadSet`（`tool_key, source_row, requiredness`）。 |
| 前置 | R-12 未解前只合法 DEV／fixture／receiver；新 B3 SPEC A5／A6＋新授權＋reconcile 才真 in-memory。 |
| 算法 | (1) 同 tuple 合流；逐 mandatory 驗 source_manifest／scope／epoch／Reader。 (2) typed missing 可作合法 Draft，不當 ReadyAtom。 (3) Q4 不覆 Q1；B2 producer filter 不是 ACK。 (4) 輸出同 pin `SourceReadSet`／`ToolReadSet`。 |
| 輸出 | 同 pin `SourceReadSet`／`ToolReadSet` refs。 |
| Effect／WriteSet／Writer | `READ/IN_MEMORY_TRANSFORM`；`WriteSet=[]`。 B3 唯一 Writer（準備階段唯讀）。 |
| Consumer／readback | B4／B5／B7。 |
| Oracle／Case family | S3 §06 JOIN；44 NEG；R-12。 |
| 首切片 | 一原 key 的 B0／B2 合流（不持久化）。 |
| 完整擴展 | 365 keys；逐 mandatory。 |
| 權缺／Stop／Resume | R-12 三前置；缺新授權只做 DEV。 |
| 原位 | `S3 r7` §04.OPS L267–408；§05 L409–11145；§06 L11146–11921；§08 L11940–11983；逐 Unit／Case 由 §2.12 回開。 |
| r3 受影合同 | **r3 真入站：** B3 真 entry 讀 B0 原 `SourceReadSet/2` envelope（same handle、rights、R/P/M、source_ref／sha／authority／missing）＋B2 實物；D1 只在原雙端已具權時接受非 Q `DOCUMENT_SPAN`。某單條無 tool ID 不代表 B2→B3 hard edge 取消。**R12：** 未復工只做已具權 DEV／研究／合法 fixture；真 JOIN 需三前置（新 S3 同候選 A5/A6、明確新 scope／Host／OutputRoot／`LOCAL_DRAFT_WRITE`、兩份 29,624B 舊 draft／舊 JSON／process／handle／pre／post／rights／transaction reconcile）。 |

#### `B3.CHILD`

| 欄 | 合同／施工內容 |
|---|---|
| InputRef／mandatory | 11 主寫；REQ01 十欄與 REQ12-02 分開；92 DOC→81 H1→90 Child；11 Protected（B3）；B4 另 6 Protected。 |
| 前置 | B3 JOIN 成立；原 Source／PH00 Reader；Owner／requiredness／polarity 原值。 |
| 算法 | (1) REQ01 十欄與 REQ12-02 分別處理，不合併。 (2) 92 DOC→81 H1→90 Child 每 ID 帶原欄／NEG／Owner／Consumer。 (3) B3 11 Protected 不漏；B4 另 6 Protected 由 B4 原責任保全；各有／分別／對應拆開，不以父 PASS 遮子項。 (4) 輸出 `SourceChildLedger` child／source／expected-set／route／disposition。 |
| 輸出 | `SourceChildLedger`：child／source／expected-set／route／disposition。 |
| Effect／WriteSet／Writer | `READ/IN_MEMORY_TRANSFORM`；`[]`。 B3 唯一 Writer。 |
| Consumer／readback | B4／B5／B7。 |
| Oracle／Case family | S3 §06 CHILD／PROTECTED；11 CHILD／92 DOC／81 H1／90 CHILD_ROUTE／11 PROTECTED（B4 另 6）。 |
| 首切片 | 一 Child 的完整欄＋原 NEG。 |
| 完整擴展 | 11／92／81／90／11（另 B4 6 Protected）。 |
| 權缺／Stop／Resume | 62 DOC／10 heading；22/92 child；183/273 owner；`AUTHOR:TRACE_ORPHAN`／`NEG_MISSING`／`CHILD_RULE_HOLD`。 |
| 原位 | `S3 r7` §04.OPS L267–408；§05 L409–11145；§06 L11146–11921；§08 L11940–11983；逐 Unit／Case 由 §2.12 回開。 |
| r3 受影合同 | **r3 11 Child 真判準：** U0001 original_id 為 namespace-qualified 完整精確值；U0002 source_sha256 對原 bytes 重算且等可信 pin；U0003 clause_span 為 1-based inclusive 原句（含原 terminator）；U0004 parent 為原 parent／關係非標題；U0005 child 為原 exact 集合無 orphan／漏子；U0006 polarity 為原 POS／NEG 方向；U0007 requiredness 為原完整值含限定詞、HARD 不降級；U0008 owner 為原 role＋真 authority binding（`B3.FAKE`／BID 字串拒）；U0009 oracle 為可獨立執行 Expected（空／placeholder／self-check 拒）；U0010 case 為原 CaseID exact set（刪／合併拒）；U0011 draft 只原授權新作者 MD、單檔 OutputRoot、`preimage=ABSENT`，不覆 canonical、不授世界效果。**44 NEG：** 33 結構／11 內容分帳；`AUTHOR:TRACE_ORPHAN`、`AUTHOR:NEG_MISSING`、`AUTHOR:CHILD_RULE_HOLD:<key>`、`DIRECT_CLAUSE_SHA_MISMATCH` 依原 S3 precedence。**不批量：** 365 UNBOUND 不造全 Oracle；220 POINTER 保原 HOLD；90 ready flag 不升真 ReadyAtom。 |

#### `B3.ROUTE`

| 欄 | 合同／施工內容 |
|---|---|
| InputRef／mandatory | 16F／18REQ／18CAP／21Skill；按 PH/W/B；非本 B 主寫只 `ROUTE_OUT`。 |
| 前置 | B3 JOIN；原 Source；缺 donor 保 HOLD。 |
| 算法 | (1) 16F／18REQ／18CAP／21Skill 各原義按 PH/W/B 路由。 (2) 非本 B 主寫只 `ROUTE_OUT`；缺 donor 原義保 HOLD。 (3) S1–S5／F14.MIN_STOP 與 FULL_DURABLE 分開。 (4) 輸出唯一來源／ExpectedSet snapshot 與受影 TT。 |
| 輸出 | 唯一來源／`ExpectedSet` snapshot；受影 TT。 |
| Effect／WriteSet／Writer | `READ/IN_MEMORY_TRANSFORM`；`[]`。 B3 唯一 Writer。 |
| Consumer／readback | B4／B5／B7。 |
| Oracle／Case family | S3 §06 ROUTE；44 NEG（33 結構／11 內容）；F14.MIN_STOP≠FULL_DURABLE。 |
| 首切片 | 一 route 的 disposition＋原 NEG。 |
| 完整擴展 | 16F／18REQ／18CAP／21Skill。 |
| 權缺／Stop／Resume | 缺 donor 保 HOLD；不改 `DIRECT_CLAUSE_SHA_MISMATCH`。 |
| 原位 | `S3 r7` §04.OPS L267–408；§05 L409–11145；§06 L11146–11921；§08 L11940–11983；逐 Unit／Case 由 §2.12 回開。 |
| r3 受影合同 | **r3 分區：** 92 DOC_BRIDGE 保原 Doc／ref／PH／W／Reader，當期真必要條文補具權原義，其餘原位 route／延期；81 H1 的 42 primary delta 與 39 readthrough／future hold 分立；90 CHILD_ROUTE 的 24 主寫（B0 1／B3 11／B4 9／B5 3）、6 read-through、60 route-out 與 68／18／4 原關係保；73 BEHAVIOR_ROUTE 不把 behavior 句當 requiredness；11 PROTECTED 與 5 AUTHORITY_SEAM 保原權責；F14.MIN_STOP 與 FULL_DURABLE 分帳（後者原 PH02 候選）。**反證：** 缺 donor 保 HOLD；錯 route／Owner／scope、刪 Protected、`NOT_B4` 冒 consumer 皆拒；typed missing 不升 Atom。 |

#### `B3.COMMIT`

| 欄 | 合同／施工內容 |
|---|---|
| InputRef／mandatory | 完整候選先於記憶體驗 key／payload／逆 trace；原 Writer 受界提交一次。 |
| 前置 | B3 六條件：原有效 SPEC；真 Writer；當次 `LOCAL_DRAFT_WRITE`；具權 OutputRoot／containment／ACL／獨占建立；同候選 input digest；`preimage=ABSENT`。 |
| 算法 | (1) 在記憶體完成 key／payload／逆 trace 自檢。 (2) 原 Writer 綁定後，只在具權 OutputRoot 寫 `SourceChildLedger.draft.md` 一次。 (3) postimage／raw hash／readback／真 Consumer 同 tuple。 (4) 不得寫 `.tmp`／lock／sidecar 或第二產品檔；既有同名檔不 overwrite／delete。 |
| 輸出 | `SourceChildLedger.draft.md`＋`DraftRef`／readback。 |
| Effect／WriteSet／Writer | `LOCAL_DRAFT_WRITE`；`[SourceChildLedger.draft.md]`；`preimage=ABSENT`。 B3 唯一 Writer。 |
| Consumer／readback | B4／B5／B7 原 mandatory。 |
| Oracle／Case family | S3 §06 COMMIT；原 44 NEG；R-12 三前置。 |
| 首切片 | 首切片不佔正式檔位；R-12 未解不 COMMIT。 |
| 完整擴展 | R-12 解除後一次完整原允許集合。 |
| 權缺／Stop／Resume | R-12；兩份 29,624B 歷史 draft／舊 JSON／process／handle／pre／post／rights reconcile。 |
| 原位 | `S3 r7` §04.OPS L267–408；§05 L409–11145；§06 L11146–11921；§08 L11940–11983；逐 Unit／Case 由 §2.12 回開。 |
| r3 受影合同 | **r3 交易：** 先在 in-memory 完成 key／payload／逆 trace 自檢；原 Writer 綁定後只在具權 OutputRoot 寫 `SourceChildLedger.draft.md` 一次；安全獨占建立（containment／ACL／reparse／ADS）、完整寫入、postimage／raw hash／readback／原 Consumer 同 tuple。**失敗：** 短寫／readback 不等／UNKNOWN 即停，不切 index、不刪舊 current；既有同名先 reconcile；Undo 只撤本候選同 root／path／sha。**R12：** 三前置未具不 COMMIT；首切片與工程副本不佔正式檔位。B4／B5／B7 從真 Ledger 自己讀必要欄。 |

### 2.4｜B4：BrownfieldFitGap
**原分母：** 59 Unit／136 Case；8 kind 實測；W4 文字稱 9。  
**原檔：** S4 r4（`15a74095…`）；§04.OPS L162–270；§05 L346–2206；§06 L2207–2366；§08 L2385–2431。

#### `B4.JOIN`

| 欄 | 合同／施工內容 |
|---|---|
| InputRef／mandatory | B1 `RepoReadSet`＋B3 `SourceChildLedger` 同 tuple。mandatory：`commit, path, blob, missing`；`atom, owner, scope, source_sha`。 |
| 前置 | B1／B3 同候選；Repo 未綁只記 affected unknown。 |
| 算法 | (1) 只消費同 tuple B1 RepoReadSet 與 B3 Ledger。 (2) Repo 未綁只記 affected unknown；固定遠端 bytes 不冒 local HEAD。 (3) 輸出原 Repo／Ledger refs／hold_set。 (4) 不以名稱或 KEEP 代真 parity。 |
| 輸出 | 原 Repo／Ledger refs／`hold_set`。 |
| Effect／WriteSet／Writer | `READ/IN_MEMORY_TRANSFORM`；`[]`。 B4 唯一 Writer（準備階段）。 |
| Consumer／readback | B6／B7／E04／E05。 |
| Oracle／Case family | S4 §06 JOIN；59/136。 |
| 首切片 | 一 tracked BASE＋一 Child＋authority seam。 |
| 完整擴展 | 59 Unit／136 Case。 |
| 權缺／Stop／Resume | U02.READER／REPO／HOST／RIGHTS／CHANNEL；U03.DONOR／KERNEL／PHYSICAL。 |
| 原位 | `S4 r4` §04.OPS L162–270；§05 L346–2206；§06 L2207–2366；§08 L2385–2431；逐 Unit／Case 由 §2.12 回開。 |
| r3 受影合同 | **r3 真 JOIN：** B4 由自身入口讀 B1 `RepoReadSet` 與 B3 `SourceChildLedger` 實物，獨立 Expected exact key；git 子程序 checked exit code；只有完整精確 locator／已採納映射能解析，basename／suffix 僅研究候選。**九 ADAPT：** 不等全 Oracle 或 R16，先跑可判別的 git／func／auth／phys 四證；不得固定 `func=false／phys=false`，也不得因 ADAPT 免 hold。**反證：** 錯 blob、缺三 mandatory、錯 authority、假 func／phys、自造 repo path、刪 B4 hold 真拒；B6／B7 各按原 FirstFail。 |

#### `B4.FIT`

| 欄 | 合同／施工內容 |
|---|---|
| InputRef／mandatory | 9 主寫＋18 BASE；REQ06 六＋REQ18 三；5 Kernel。 |
| 前置 | B4 JOIN；原 enum `KEEP/ADAPT/DEFER/HOLD`；18 BASE 原 path／測試／Consumer。 |
| 算法 | (1) REQ06 六＋REQ18 三逐欄判 `KEEP/ADAPT/DEFER/HOLD`。 (2) 18 BASE 保原 path／測試／Consumer；5 Kernel 原符號與 10 作者規則分帳。 (3) 不以畫圖／方法替原 HARD；不以 AST PASS 充原義批准。 (4) 輸出 `BrownfieldFitGap` 逐項功能／delta／POS／NEG。 |
| 輸出 | `BrownfieldFitGap`：逐項原功能、delta、POS／NEG。 |
| Effect／WriteSet／Writer | `READ/IN_MEMORY_TRANSFORM`；`[]`。 B4 唯一 Writer。 |
| Consumer／readback | B6／B7。 |
| Oracle／Case family | S4 §06 FIT；9 CHILD／18 BASE／5 KERNEL／7 FDA／6 PROTECTED／2 RECOVERY／5 SEAM／7 AUTHORITY。 |
| 首切片 | 一 Child 的 FIT POS＋原 NEG。 |
| 完整擴展 | 9／18／5／7／6／2／5／7。 |
| 權缺／Stop／Resume | W4 文字稱 9 kind、實測 8 kind；以原 JSON 為準，不新增種別。 |
| 原位 | `S4 r4` §04.OPS L162–270；§05 L346–2206；§06 L2207–2366；§08 L2385–2431；逐 Unit／Case 由 §2.12 回開。 |
| r3 受影合同 | **r3 八 kind／59：** 9 CHILD 由原 B3 真 route／atom 與原父源映射，非 REQ 前綴或 any Unit；18 BASE 用真 RepoReadSet 四 mandatory＋exact asset＋功能 probe；5 KERNEL 需原領域合同與合法 POS／NEG 真調用，不以 AST／檔存在冒功能；7 FDA 保永久 DENY 與必要 Reader；6 PROTECTED 保原欄／不變量；2 RECOVERY 保 MIN_STOP／UNKNOWN／Undo；5 AUTHORITY_SEAM／7 AUTHORITY 保真 principal／Policy／Grant／Effect。**四證：** git（commit／blob／locator）、func（原真 callable POS／NEG）、auth（真 issuer／rights／Policy）、phys（config／import／exec／path／scope）各自 proof ref；原需求＋真功能＋原權位＋適用物理鏈成立才 KEEP；真可重用且具名薄改才 ADAPT；未證欄保缺件。 |

#### `B4.AUTH`

| 欄 | 合同／施工內容 |
|---|---|
| InputRef／mandatory | 5 Kernel 與 5 金融窄腰；R00／R09／Policy／Issuer；7 FDA／CH59。 |
| 前置 | B4 JOIN；原 authority seam；Human OWNER 唯一、技術 principal 分離。 |
| 算法 | (1) 區分五 Kernel 和五金融窄腰，不互代。 (2) 保原 R00／R09／Policy／Issuer；原政策要兩人則 HOLD，不捏第二人。 (3) 七 FDA 槽／CH59 逐條；不搶 B6 Exit Writer。 (4) 輸出 `AuthorityMap`／scope／rights／NEG／B6 edge_ref。 |
| 輸出 | `AuthorityMap`／scope／rights／NEG／B6 `edge_ref`。 |
| Effect／WriteSet／Writer | `READ/IN_MEMORY_TRANSFORM`；`[]`。 B4 唯一 Writer。 |
| Consumer／readback | B6／B7。 |
| Oracle／Case family | S4 §06 AUTH；R00／R09／Policy／Issuer；7 FDA；CH59。 |
| 首切片 | 一 authority seam 的原 POS／NEG。 |
| 完整擴展 | 5 Kernel／5 窄腰／7 FDA／CH59。 |
| 權缺／Stop／Resume | 原 Reader 未綁只停受影；不代簽、不造 Grant。 |
| 原位 | `S4 r4` §04.OPS L162–270；§05 L346–2206；§06 L2207–2366；§08 L2385–2431；逐 Unit／Case 由 §2.12 回開。 |
| r3 受影合同 | **r3 權責：** 五 Kernel 與五金融窄腰分帳；R00／R09／Policy／Issuer 原值；原政策要兩人則 HOLD，不捏第二人；7 FDA／CH59 逐條；不搶 B6 Exit Writer。**輸出：** B4 自身以合法物理證據形成 `edge_ref,authority_seam,physical_status`；不倒等 B6 造成循環；B7 讀 `ref,digest,hold_set`，不常數 ACCEPT。**反證：** 錯 authority、錯 scope、缺 seam、假 principal、刪 hold 真拒；合法具名 HOLD 可被接收但非 FIT accepted。 |

#### `B4.COMMIT`

| 欄 | 合同／施工內容 |
|---|---|
| InputRef／mandatory | 原 Writer 綁定；Consumer 以精確 SHA 讀回；5 Kernel 需原 Owner 逐作者細規核可。 |
| 前置 | B4 六條件；`preimage=ABSENT`；原 enum。 |
| 算法 | (1) 原 Writer 綁定後只寫 `BrownfieldFitGap.draft.md` 一檔。 (2) Consumer 用精確 SHA 讀回；5 Kernel 需原 Owner 逐作者細規核可。 (3) 不以 AST PASS 充原義批准；不搶 B6 Writer。 (4) postimage／raw hash／readback 同 tuple。 |
| 輸出 | `BrownfieldFitGap.draft.md`＋`DraftRef`／readback。 |
| Effect／WriteSet／Writer | `LOCAL_DRAFT_WRITE`；`[BrownfieldFitGap.draft.md]`；`preimage=ABSENT`。 B4 唯一 Writer。 |
| Consumer／readback | B6／B7／E04／E05。 |
| Oracle／Case family | S4 §06 COMMIT；原 59／136。 |
| 首切片 | FIT／AUTH 首切片後不佔正式檔位。 |
| 完整擴展 | 完整 59／136；5 Kernel 核可後。 |
| 權缺／Stop／Resume | U02／U03；5 Kernel 原 Owner 核可。 |
| 原位 | `S4 r4` §04.OPS L162–270；§05 L346–2206；§06 L2207–2366；§08 L2385–2431；逐 Unit／Case 由 §2.12 回開。 |
| r3 受影合同 | **r3 交易：** 承接 v4（59／136、9 ADAPT／50 HOLD、66 reason records）；去除 basename 首命中與假 KEEP，不重做 59 行格式。原 Writer 只寫 `BrownfieldFitGap.draft.md`；5 Kernel 需原 Owner 逐作者細規核可；Consumer 以精確 SHA 讀回；postimage／readback 同 tuple。**邊界：** B4 可先於 B6 完成 physical 證據；B7 讀實物；未受影不重新 COMMIT。 |

### 2.5｜B5：WheelAdmissionPlan
**原分母：** 85 Unit／176 Case；5 kind 實測；W4 文字稱 6。  
**原檔：** S5 r4（`4c8af9a9…`）；§04.OPS L162–302；§05 L303–2862；§06 L2863–3064；§07.1 L3079–3127；§08 L3128–3173。

#### `B5.JOIN`

| 欄 | 合同／施工內容 |
|---|---|
| InputRef／mandatory | B2 `ToolReadSet`＋B3 `SourceChildLedger`；REQ15 三 Child；Q1 440／Q2 513／Q3 378；Q4 54。mandatory：`tool_key, source_row, metadata, missing`；`atom, requiredness, owner`。 |
| 前置 | B2／B3 同 scope／pin；Q4 不覆 HARD。 |
| 算法 | (1) 依 B2 ToolReadSet＋B3 Ledger 驗同 scope／pin。 (2) REQ15 三 Child 分別核 Q1=440／Q2=513／Q3=378，不互補分母。 (3) Q4 54 不是 HARD 覆蓋權。 (4) 輸出三 Child／Requiredness／來源鍵。 |
| 輸出 | 三 Child／Requiredness／來源鍵。 |
| Effect／WriteSet／Writer | `READ/IN_MEMORY_TRANSFORM`；`[]`。 B5 唯一 Writer（準備）。 |
| Consumer／readback | B6／B7／E02／E03／E05。 |
| Oracle／Case family | S5 §06 JOIN；85／176；3 CHILD／18 HARD／8 E00／54 ROUTE／2 SLOT。 |
| 首切片 | 一 Need／ToolKey／Slot。 |
| 完整擴展 | 85 Unit／176 Case。 |
| 權缺／Stop／Resume | Q2 managed compatibility owner／decision／deadline／undo。 |
| 原位 | `S5 r4` §04.OPS L162–302；§05 L303–2862；§06 L2863–3064；§07.1 L3079–3127；§08 L3128–3173；逐 Unit／Case 由 §2.12 回開。 |
| r3 受影合同 | **r3 真入站：** B5 自身讀 B2／B3 bytes 與原 handoff，核 `tool_key／source row/span／metadata／missing`、`atom／requiredness／owner`；取消 `cands[0]` 與 R83 舊 route 回填。**分母：** 3 CHILD（U0001–0003 REQ-15）／18 HARD／8 E00／54 ROUTE／2 SLOT；Q4 不覆 HARD；缺件保真 HOLD，不把 selected 當 installed。 |

#### `B5.SELECT`

| 欄 | 合同／施工內容 |
|---|---|
| InputRef／mandatory | 每 ToolKey／Need／Slot；Requiredness／PH/W/B／版／License／lock／ABI／Native fit／替代理由／POS-NEG-EDGE-SEC／Consumer／undo。 |
| 前置 | B5 JOIN；2 Slot `CONTRACT-ABI`／`FHS-EXIT`。 |
| 算法 | (1) 逐 ToolKey／Need／Slot 寫 selected_design／Requiredness／PH/W/B。 (2) 核具名版／License／lock／ABI／Native fit／替代理由。 (3) 列功能 POS／NEG／EDGE／SEC、Consumer 與 undo；未知欄明示 TT，不變 optional。 (4) 輸出 `WheelDecision`；selected≠installed。 |
| 輸出 | `WheelDecision`；`CONTRACT-ABI`／`FHS-EXIT` 兩槽。 |
| Effect／WriteSet／Writer | `READ/IN_MEMORY_TRANSFORM`；`[]`。 B5 唯一 Writer。 |
| Consumer／readback | B6／B7。 |
| Oracle／Case family | S5 §06 SELECT；原 R17；2 WHEEL_SLOT。 |
| 首切片 | 一 Slot 的 decision。 |
| 完整擴展 | 全 ToolKey／Need／Slot。 |
| 權缺／Stop／Resume | U04.LICENSE／ABI／CAPTURE；selected≠installed。 |
| 原位 | `S5 r4` §04.OPS L162–302；§05 L303–2862；§06 L2863–3064；§07.1 L3079–3127；§08 L3128–3173；逐 Unit／Case 由 §2.12 回開。 |
| r3 受影合同 | **r3 85／176：** 承接 v6（兩頂層 SLOT key 已修）；56 hold；29 已申報 JOIN 只受界；46 `DEFER_EWI`／8 `E00_DESIGN_ONLY`／2 decision formed 分帳。**兩 Slot：** `SLOT:CONTRACT-ABI`（jsonschema 4.26.0／Draft2020-12）與 `SLOT:FHS-EXIT`（Hermes v0.23.3＋Git）為既定設計 pin；實裝版本／license／NOTICE／lock／ABI／first probe 另核；lock ABSENT／abi UNBOUND／enable false 保真；FHS-EXIT license 未具、B6 pin `as declared`、B7 digest null、nested hold 裸名未證。**反證：** 錯 tool namespace、錯 metadata／lock／license／pin、缺 ABI、未授權 enable、錯 B6／B7 ref 真拒；必要 Slot 無合法 POS 即 HOLD。 |

#### `B5.RECIPE`

| 欄 | 合同／施工內容 |
|---|---|
| InputRef／mandatory | Hermes native Profiles／Kanban／Delegation／Swarm；AGENTS／SKILL／RoleCapsule；OpenSpec／SpecKit／Superpowers；gstack；Matt；B6 §04.EX 20 Edge。 |
| 前置 | B5 JOIN；B6 §04.EX 單一 20 Edge SSOT 釘 filename／SHA。 |
| 算法 | (1) Hermes native Profiles／Kanban／Delegation／Swarm 優先。 (2) AGENTS／SKILL／RoleCapsule 只文件 adapter；OpenSpec／SpecKit／Superpowers optional-disabled；gstack NOFIT；Matt reference-only。 (3) B6 §04.EX 20 Edge 單一 SSOT 釘 filename／SHA 引用，B5 不重造。 (4) 輸出 Wheel recipe／enable predicate／ProviderOFF／HotSwap／LastGood。 |
| 輸出 | Wheel recipe／enable predicate／ProviderOFF／HotSwap／LastGood。 |
| Effect／WriteSet／Writer | `READ/IN_MEMORY_TRANSFORM`；`[]`。 B5 唯一 Writer。 |
| Consumer／readback | B6／B7。 |
| Oracle／Case family | S5 §06 RECIPE；原 R17；Native-first。 |
| 首切片 | 一 recipe 的 enable predicate。 |
| 完整擴展 | 全 recipe；逐 slot。 |
| 權缺／Stop／Resume | ABI／lock 未綁；不提前安裝。 |
| 原位 | `S5 r4` §04.OPS L162–302；§05 L303–2862；§06 L2863–3064；§07.1 L3079–3127；§08 L3128–3173；逐 Unit／Case 由 §2.12 回開。 |
| r3 受影合同 | **r3 資格：** 原 R17 Need／Fit／Scope／Admission／Grant 分開；只有當期真 Need 才進資格；設計選定≠可執行≠已安裝。**Recipe：** 原 pin／license／lock／ABI／parity／enable／undo／Reader；保兩 Slot 並具體裁適；不新 wheel runtime；原生 Profiles／Kanban／Delegation／Swarm 優先，AGENTS／SKILL／RoleCapsule 只文件 adapter；OpenSpec／SpecKit／Superpowers optional-disabled；gstack NOFIT；Matt reference-only。**邊界：** 非當期工具只保設計與 route；不要求全部 E00 或全工具安裝。 |

#### `B5.COMMIT`

| 欄 | 合同／施工內容 |
|---|---|
| InputRef／mandatory | 原 Writer 綁定；只寫 `WheelAdmissionPlan.draft.md`；本輪不安裝、不啟 runtime。 |
| 前置 | B5 六條件；`preimage=ABSENT`；後波 probe→shadow→parity→Reader→Owner scope enable。 |
| 算法 | (1) 原 Writer 綁定後只寫 `WheelAdmissionPlan.draft.md`。 (2) 本輪不安裝、不啟 runtime。 (3) 後波同原權限與 artifact lock 先 probe→shadow→function parity→原 Reader→Owner scope enable。 (4) 任何 unknown 停受影功能；postimage／readback 同 tuple。 |
| 輸出 | `WheelAdmissionPlan.draft.md`＋`DraftRef`／readback。 |
| Effect／WriteSet／Writer | `LOCAL_DRAFT_WRITE`；`[WheelAdmissionPlan.draft.md]`；`preimage=ABSENT`。 B5 唯一 Writer。 |
| Consumer／readback | B6／B7／E02／E03／E05。 |
| Oracle／Case family | S5 §06 COMMIT；85／176。 |
| 首切片 | 設計候選；不安裝。 |
| 完整擴展 | B2／B3 具備後完整 85／176。 |
| 權缺／Stop／Resume | U02.READER／HOST／RIGHTS／CHANNEL；U04.LICENSE／ABI／CAPTURE。 |
| 原位 | `S5 r4` §04.OPS L162–302；§05 L303–2862；§06 L2863–3064；§07.1 L3079–3127；§08 L3128–3173；逐 Unit／Case 由 §2.12 回開。 |
| r3 受影合同 | **r3 交易：** 原 Writer 只寫 `WheelAdmissionPlan.draft.md`；本輪不安裝、不啟 runtime；B6 讀 `slot,pin,abi,parity_expectation`，B7 讀 `ref,digest,hold_set`；product digest 由實際 bytes／外部 receipt 綁定，不用 payload 自 hash；Slot 內 null 不冒真收據；qualified 欄剝前綴須拒。**後波：** probe→shadow→function parity→原 Reader→Owner scope enable；任何 unknown 停受影功能。 |

### 2.6｜B6：七根 20 Exit、8 Port／63 欄、6 COMPAT
**原分母：** 119 Unit／309 Case；183 表列＋126 欄級 NEG。  
**原檔：** S6 r4（`bab32ae4…`）；§04.OPS L161–269；§04.S L270–786；§05 L787–4379；§06 L4380–4712；§08 L4731–4777。

#### `B6.JOIN`

| 欄 | 合同／施工內容 |
|---|---|
| InputRef／mandatory | B4／B5 requires；B1／B3 經 B4／B5 locator observes。mandatory：`edge_ref, authority_seam, physical_status`；`slot, pin, abi, parity_expectation`。 |
| 前置 | B4／B5 同 tuple；observes 不升 hard。 |
| 算法 | (1) 只把 B4／B5 作 requires；B1／B3 經 B4／B5 locator observes。 (2) 驗 edge_ref／authority_seam／physical_status／slot／pin／abi／parity_expectation。 (3) 缺 observes 不阻 requires 已具的操作。 (4) 輸出同 tuple refs。 |
| 輸出 | 同 tuple `BrownfieldFitGap`／`WheelAdmissionPlan` refs。 |
| Effect／WriteSet／Writer | `READ/IN_MEMORY_TRANSFORM`；`[]`。 B6 唯一 Writer（準備）。 |
| Consumer／readback | B7／E04／E05／E08。 |
| Oracle／Case family | S6 §06 JOIN；119／309。 |
| 首切片 | 一 Edge＋一 Port schema。 |
| 完整擴展 | 20 Edge／8 Port／63 欄／6 COMPAT。 |
| 權缺／Stop／Resume | U02.READER／REPO／HOST／RIGHTS／CHANNEL；U03.PHYSICAL；U04.ABI。 |
| 原位 | `S6 r4` §04.OPS L161–269；§04.S L270–786；§05 L787–4379；§06 L4380–4712；§08 L4731–4777；逐 Unit／Case 由 §2.12 回開。 |
| r3 受影合同 | **r3 承接：** v3 的 111 array＋8 prose 已完成表示法，不再解析全 119、不由 `[port,field]` 猜型別；119／309、8 kind 保原身份。**真 JOIN：** 讀 B4 三 mandatory＋B5 四 mandatory；B1／B3 只經原引用 observe，不加硬邊；缺 observe 不阻 requires 已具操作。**51 hold：** 63 欄繼承缺件不可丟；`ABI_UNBOUND`／`SW_FIELD_ORPHAN`／`SWOF_ABI_HOLD` 原 FirstFail 保。 |

#### `B6.EXIT`

| 欄 | 合同／施工內容 |
|---|---|
| InputRef／mandatory | 7 根 20 Consumer Exit；逐 EdgeID Old/NewSymbol／scope／Active×Hard×Applicable／Owner/Consumer／Q02 decision/deadline/undo。 |
| 前置 | B6 JOIN；原 20 Edge SSOT；不把 grep 空當 OFF。 |
| 算法 | (1) 逐 EdgeID 寫 Old/NewSymbol、scope、Active×Hard×Applicable。 (2) 寫原 Owner／Consumer、Q02 decision／deadline／undo。 (3) unknown 原鏈保 unknown；不移 Policy／Issuer。 (4) 輸出 `FHSConsumerExitEdge` 20 列；W0 不切換。 |
| 輸出 | `FHSConsumerExitEdge` 20 列。 |
| Effect／WriteSet／Writer | `READ/IN_MEMORY_TRANSFORM`；`[]`。 B6 唯一 Writer。 |
| Consumer／readback | B7。 |
| Oracle／Case family | S6 §06 EXIT；20 Edge；`EXIT.GENIE.SW-01`…`SW-08` 逐 ID。 |
| 首切片 | 一條有真物理鏈的 Edge。 |
| 完整擴展 | 20 Edge；逐 ID。 |
| 權缺／Stop／Resume | U03.PHYSICAL；未知保 UNKNOWN。 |
| 原位 | `S6 r4` §04.OPS L161–269；§04.S L270–786；§05 L787–4379；§06 L4380–4712；§08 L4731–4777；逐 Unit／Case 由 §2.12 回開。 |
| r3 受影合同 | **r3 20 Edge：** 逐 Edge 保 OldProducer／OldCall／OldSymbol／NewSymbol、Root、Consumer、scope／effect、Owner／Reader、三軸、physical chain、decision／deadline／undo；7 根逐 config／import／alias／exec／runtime／Host 實觀；當期窄合法 READ／Replay／DRAFT（有權才）＋ observer 正控，證明非必要 hard edge 退出。**反證：** `EXIT.startup.CORE` 走 SST 直接入口、不經已退役 HGK wrapper；`EXIT.CI.TEST` CI 不等 release；`EXIT.GENIE.SW-05` UX 後波效果不前移；`SW-08` 無權 HOLD 不造事實。**不宣：** 未觀測全範圍不宣 OFF／parity／cutover；工程 Envelope／三車道不是產品 Core Runtime。 |

#### `B6.PORT`

| 欄 | 合同／施工內容 |
|---|---|
| InputRef／mandatory | 8 Port 63 欄六組；原 DOC14 八契約 required／type／方向／extension。 |
| 前置 | B6 JOIN；DOC14 schema／`$id`／Reader 未知即 `ABI_UNBOUND`。 |
| 算法 | (1) 以原 DOC14 八契約抽 required／type／方向／合法 extension。 (2) 63 欄逐一設 delete／wrong_type 126 原 Case；schema 未知先 ABI_UNBOUND。 (3) 六 SQS×GENIE 組逐對驗 ProviderOFF／parity；七 FDA 槽分型。 (4) 輸出 8 Ports／63 fields／126 NEG refs／6 compatibility。 |
| 輸出 | 8 Ports／63 fields／126 NEG refs／6 compatibility。 |
| Effect／WriteSet／Writer | `READ/IN_MEMORY_TRANSFORM`；`[]`。 B6 唯一 Writer。 |
| Consumer／readback | B7。 |
| Oracle／Case family | S6 §06 PORT／PORT_FIELD；63×delete／wrong_type＝126；6 COMPAT。 |
| 首切片 | SW-01 一個 Port schema。 |
| 完整擴展 | 8 Port／63 欄／126 NEG／6 COMPAT。 |
| 權缺／Stop／Resume | U04.ABI；DOC14 `$id`／schema／Reader 缺即 ABI_UNBOUND。 |
| 原位 | `S6 r4` §04.OPS L161–269；§04.S L270–786；§05 L787–4379；§06 L4380–4712；§08 L4731–4777；逐 Unit／Case 由 §2.12 回開。 |
| r3 受影合同 | **r3 ABI：** 8 Port／63 欄／126 NEG／6 COMPAT 保原身份與欄序；每欄 delete／wrong-type 各一 NEG（126 已含 309）；同型錯語義另驗。**真 schema：** 以原 DOC14 canonical `$id`／type／requiredness／方向／原 scope／Reader 或原 Port 雙端具權等價；未具即 `ABI_UNBOUND`，不按欄名猜型、不以字串包任意 JSON 冒 ABI。**當期：** 必要 Port 具真 schema＋雙端 Reader＋原 POS；非當期保 design／ref／具權 defer 及原後波 ABI／實跑；6 COMPAT（SQS_MVP／SQS_Full × GENIE_OFF／MVP／Full）保原後波 parity，不前移。 |

#### `B6.COMMIT`

| 欄 | 合同／施工內容 |
|---|---|
| InputRef／mandatory | 只規劃 inventory→shadow→parity→原 ACK→受界 cutover→grace→OFF/rollback。 |
| 前置 | B6 六條件；同 HEAD／Policy／Rights／Consumer 才後波切換。 |
| 算法 | (1) 只規劃 inventory→shadow→parity→原 ACK→受界 cutover→grace→OFF/rollback。 (2) 同 HEAD／Policy／Rights／Consumer 均核實才後波切換。 (3) 本輪只由原 Writer 綁後寫 `FHSConsumerExitEdge.draft.md`。 (4) W0 只出計畫，不切換、不宣 parity。 |
| 輸出 | `FHSConsumerExitEdge.draft.md`；B7／E04／E05／E08 refs。 |
| Effect／WriteSet／Writer | `LOCAL_DRAFT_WRITE`；`[FHSConsumerExitEdge.draft.md]`；`preimage=ABSENT`。 B6 唯一 Writer。 |
| Consumer／readback | B7／E04／E05／E08。 |
| Oracle／Case family | S6 §06 COMMIT；119／309。 |
| 首切片 | 一 Edge＋一 Port 的計畫。 |
| 完整擴展 | 20 Edge／8 Port／63 欄／6 COMPAT。 |
| 權缺／Stop／Resume | cutover 需真權；W0 不提前切換。 |
| 原位 | `S6 r4` §04.OPS L161–269；§04.S L270–786；§05 L787–4379；§06 L4380–4712；§08 L4731–4777；逐 Unit／Case 由 §2.12 回開。 |
| r3 受影合同 | **r3 交易：** 原 Writer 只寫 `FHSConsumerExitEdge.draft.md`；B7 真讀 `edge_ref,digest,hold_set`；必要欄級缺件繼承，不因外層 decision=FIELD_IDENTITY_KEPT 省略。**後波：** inventory→shadow→parity→原 ACK→受界 cutover→grace→OFF／rollback 仍保後波；同 HEAD／rights／Policy／Consumer 才切；W0 只出計畫。 |

### 2.7｜B7：W0Handoff-TT、跨波與四 FUO
**原分母：** 21 Unit／42 Case；四 Outcome＋獨立 Wheel。  
**原檔：** S7 r4（`a78f3dc3…`）；§04.OPS L162–281；§05 L282–984；§06 L985–1050；§08 L1069–1110。

#### `B7.JOIN`

| 欄 | 合同／施工內容 |
|---|---|
| InputRef／mandatory | 四 Outcome＝SourceChildLedger／BrownfieldFitGap／FHSConsumerExitEdge／受影 TT；Wheel 獨立；mandatory：`ref, digest, hold_set`。 |
| 前置 | B3–B6 真 ref／digest／hold_set；同候選與 scope／epoch。 |
| 算法 | (1) 四 Outcome 合流；Wheel 獨立引用，不吞入或漏引。 (2) 逐 ref／digest／hold_set，同候選與 scope／epoch。 (3) 輸出 `W0Handoff-TT.input_refs`／`expected_set`。 (4) 不以交接文字／聊天 ACK 代接收。 |
| 輸出 | `W0Handoff-TT.input_refs`／`expected_set`。 |
| Effect／WriteSet／Writer | `READ/IN_MEMORY_TRANSFORM`；`[]`。 B7 唯一 Writer（準備）。 |
| Consumer／readback | B8／E01／E04／E08.PLAN。 |
| Oracle／Case family | S7 §06 JOIN；21／42；四 Outcome＋獨立 Wheel。 |
| 首切片 | 一同 tuple handoff 讀回。 |
| 完整擴展 | 四 Outcome＋Wheel＋6 REQ10＋Q01–03＋四 FUO。 |
| 權缺／Stop／Resume | U02.READER／CHANNEL；U03.DONOR。 |
| 原位 | `S7 r4` §04.OPS L162–281；§05 L282–984；§06 L985–1050；§08 L1069–1110；逐 Unit／Case 由 §2.12 回開。 |
| r3 受影合同 | **r3 承接：** v5 已承接 v4 的 B4 66 records／50 keys（16 Unit 雙記錄）、只重釘 B6 v3，437 keys／453 records；此為 hold 聚合診斷，不是原當期分母。**真 JOIN：** 由原可信唯一 current tuple 取 B3／B4／B5／B6 四實物 locator／version／raw SHA；原安全 Reader same-handle 取 bytes、重算 hash、核 subject／scope／rights／epoch；strict UTF-8／JSON、唯一 marker、拒 duplicate key／NaN；Expected 從四上游 Unit＋B7 自身原 21 Unit 導出，不由待驗 disposition 縮分母。**比對：** `(source BID, UnitID, exact full_key)`＋原逐記錄 multiset；保 B4 兩筆不同 Resume、382 差異、56 Owner 差異逐原映射；Slot 當期 qualified key 嚴格，禁雙側 normalize。**六假綠：** 無關長 Resume、錯 Owner 帶 marker、刪 B7 Unit 及 aggregate、改 FUO disposition 並刪 hold、Slot 去前綴、B4 第二 Resume 錯，皆須 FAIL。**POST：** 現有 `B7_EXACT_SET_V3_POST.json` 仍綁 B6v2／B7v4，須由真 current 重生成；只補證據不改產品 bytes 则不升版。 |

#### `B7.WAVE`

| 欄 | 合同／施工內容 |
|---|---|
| InputRef／mandatory | 只讀 W8M r2 六 REQ10；WaveSliceMap；Q01／Q02／Q03。 |
| 前置 | B7 JOIN；W8M r2 設計 pin；不等 W8 實跑。 |
| 算法 | (1) 只讀 W8M r2 六 REQ10；WaveSliceMap 與 handoff-only。 (2) Q01 提案／Q02 OWNER_PENDING scoped deadline 與 undo／Q03 三條件未批。 (3) Q03 缺 lease／rights 只 `LIVE_READ_HOLD`，不阻 Replay／E08.PLAN。 (4) 輸出六 REQ10 refs／WaveSliceMap／Q01–03 TT。 |
| 輸出 | 六 REQ10 refs／WaveSliceMap／Q01–03 TT。 |
| Effect／WriteSet／Writer | `READ/IN_MEMORY_TRANSFORM`；`[]`。 B7 唯一 Writer。 |
| Consumer／readback | B8／E01／E04／E08.PLAN。 |
| Oracle／Case family | S7 §06 WAVE；6 REQ10；Q01–03。 |
| 首切片 | 一 REQ10 read-through。 |
| 完整擴展 | 六 REQ10；Q01–03。 |
| 權缺／Stop／Resume | W8 實跑未執行；W1 自身 Ready 另核。 |
| 原位 | `S7 r4` §04.OPS L162–281；§05 L282–984；§06 L985–1050；§08 L1069–1110；逐 Unit／Case 由 §2.12 回開。 |
| r3 受影合同 | **r3 真 WAVE：** 6 REQ10 read-through、3 HANDOFF、Q01–03、OriginalWave／EWI／HardPred／WaveSliceMap、原 TT 受影責任／Owner／LastGood／Resume；Q03 缺合法 feed／lease 只 `LIVE_READ_HOLD`，不阻 Replay／E08.PLAN；不把後波逾期當當期必要。**邊界：** W8 實跑未執行；W1 自身 Ready 另核；不以交接文字冒接收。 |

#### `B7.FUO`

| 欄 | 合同／施工內容 |
|---|---|
| InputRef／mandatory | 四 FUO `PH01_CORE_USABLE`／`PH01_LIVE_READ_QUALIFIED`／`PH01_ENGINEERING_QUALIFIED`／`PH01_UX_QUALIFIED` 各原 RequiredSet／Raw；Overall 另算。 |
| 前置 | B7 JOIN；Q03 缺 lease／rights 只 LIVE_READ_HOLD。 |
| 算法 | (1) 四 FUO 各原 RequiredSet／Raw，Overall 另算；原 S7 exact key 為 `PH01_CORE_USABLE`／`PH01_LIVE_READ_QUALIFIED`／`PH01_ENGINEERING_QUALIFIED`／`PH01_UX_QUALIFIED`。 (2) Q03 缺 lease／rights 只 `LIVE_READ_HOLD`，不阻 Replay／E08.PLAN。 (3) `F14.MIN_STOP` 不等 `FULL_DURABLE`。 (4) 輸出四 FUO＋Overall `EXPECTED_NOT_OBSERVED`，不自簽。 |
| 輸出 | 四 FUO＋Overall `EXPECTED_NOT_OBSERVED`。 |
| Effect／WriteSet／Writer | `READ/IN_MEMORY_TRANSFORM`；`[]`。 B7 唯一 Writer。 |
| Consumer／readback | B8／E01／E04／E08.PLAN。 |
| Oracle／Case family | S7 §06 FUO；四 FUO／Overall。 |
| 首切片 | 一 FUO 的 Expected。 |
| 完整擴展 | 四 FUO＋Overall。 |
| 權缺／Stop／Resume | lease／rights；不宣 PH01 FUO qualified。 |
| 原位 | `S7 r4` §04.OPS L162–281；§05 L282–984；§06 L985–1050；§08 L1069–1110；逐 Unit／Case 由 §2.12 回開。 |
| r3 受影合同 | **r3 四 FUO：** 原 S7 exact key `PH01_CORE_USABLE`（=`FUO-F.REPLAY`）／`PH01_LIVE_READ_QUALIFIED`（=`FUO-F.LIVEREAD`）／`PH01_ENGINEERING_QUALIFIED`（=`FUO-E.DEV`）／`PH01_UX_QUALIFIED`（=`FUO-UX.WINDOWS`）＋Overall，各原 RequiredSet／Raw；Overall 另算；`F14.MIN_STOP`≠`FULL_DURABLE`；未觀測保 `EXPECTED_NOT_OBSERVED`，不提前 qualified；原後波真 Reader／owner／Resume／LastGood 另證。 |

#### `B7.COMMIT`

| 欄 | 合同／施工內容 |
|---|---|
| InputRef／mandatory | 只寫 `W0Handoff-TT.draft.md`；B8 findings 回原 Writer 新 transaction。 |
| 前置 | B7 六條件；`preimage=ABSENT`；跨 session 同 pin、拒 stale。 |
| 算法 | (1) 原 Writer 綁定後只寫 `W0Handoff-TT.draft.md`。 (2) B8 findings 回唯一原 Writer 新 transaction，B7 再讀新 input digest 出新版。 (3) 不原地改上游；跨 session 無通道重開同 pin，拒 stale。 (4) postimage／readback／Consumer 同 tuple。 |
| 輸出 | `W0Handoff-TT.draft.md`＋具名 Consumer 回讀通道。 |
| Effect／WriteSet／Writer | `LOCAL_DRAFT_WRITE`；`[W0Handoff-TT.draft.md]`；`preimage=ABSENT`。 B7 唯一 Writer。 |
| Consumer／readback | B8／E01／E04／E08.PLAN。 |
| Oracle／Case family | S7 §06 COMMIT；21／42。 |
| 首切片 | 一同 tuple handoff。 |
| 完整擴展 | 四 Outcome＋Wheel＋B8 回饋。 |
| 權缺／Stop／Resume | B8／R16；跨 session 通道。 |
| 原位 | `S7 r4` §04.OPS L162–281；§05 L282–984；§06 L985–1050；§08 L1069–1110；逐 Unit／Case 由 §2.12 回開。 |
| r3 受影合同 | **r3 交易：** 原 Writer 只寫 `W0Handoff-TT.draft.md`；B8 findings 回原 Writer 新 transaction，B7 讀新 input digest 出新版；不原地改上游；跨 session 無通道重開同 pin、拒 stale。**接收：** B8 與 W1 原 Reader 同候選讀回；四 Outcome＋獨立 Wheel／TT 引用完整；digest 由實際 bytes／外部 receipt，不自引用。 |

### 2.8｜B8：獨立 Expected 與暫態 Finding
**原分母：** 21 Unit／42 Case；C01／F01／F02／F03／C02／A01–16。  
**原檔：** S8 r4（`fdd364a7…`）；§04.OPS L162–279；§05 L280–933；§06 L934–999；§08 L1018–1054。

#### `B8.EXPECTED`

| 欄 | 合同／施工內容 |
|---|---|
| InputRef／mandatory | 父源原條文／原列；exact keys／payload／Case／edges／HARD／requiredness。 |
| 前置 | 讀候選前；10 Kernel 原義與全 donor 語義仍 HOLD；author projection 只比對。 |
| 算法 | (1) 在讀候選前，由父源獨立導出 exact keys／payload／Case／edges／HARD／requiredness。 (2) 10 Kernel 原義與全 donor 語義仍 HOLD。 (3) author projection 只作比對，不當 Expected。 (4) 輸出暫態 ExpectedSet＋來源／算法 digest。 |
| 輸出 | 暫態 `ExpectedSet`＋來源／算法 digest。 |
| Effect／WriteSet／Writer | `SOURCE_READ`；`[]`。 B8 原 Writer（暫態）。 |
| Consumer／readback | 原 W0 Reader；R16 未綁。 |
| Oracle／Case family | S8 §06 EXPECTED；21／42；C01／F01／F02／F03／C02／A01–16。 |
| 首切片 | 一父源的 Expected。 |
| 完整擴展 | 全 21／42。 |
| 權缺／Stop／Resume | 10 Kernel 原義；全 donor 語義；R16。 |
| 原位 | `S8 r4` §04.OPS L162–279；§05 L280–933；§06 L934–999；§08 L1018–1054；逐 Unit／Case 由 §2.12 回開。 |
| r3 受影合同 | **r3 獨立 Expected：** 在讀候選前，由原 S8／父源／原當期 Case 與具權 D1–D5 導出 exact keys／payload／Case／edges／HARD／requiredness；凍來源與算法 digest；不讀 Maker Actual、不由作者 projection 推；10 Kernel 原義與全 donor 語義仍 HOLD；author projection 只作比對。 |

#### `B8.READ`

| 欄 | 合同／施工內容 |
|---|---|
| InputRef／mandatory | B7 exact version／digest／input_refs 及五件引用。 |
| 前置 | 拒 stale／同名異 namespace／source／pin／subject／scope／effect／claim 變異。 |
| 算法 | (1) 只讀 B7 exact version／digest／input_refs 及所引用五件原候選。 (2) 拒 stale／同名異 namespace／source／pin／subject／scope／effect／claim 變異。 (3) 記候選 bytes hash／暫態差額；不自己寫 Ledger／Finding 檔。 (4) 不以 observed 反推 Expected。 |
| 輸出 | 候選 bytes hash／暫態差額。 |
| Effect／WriteSet／Writer | `SOURCE_READ`；`[]`。 B8 原 Writer（暫態）。 |
| Consumer／readback | 原 W0 Reader；受影 Writer。 |
| Oracle／Case family | S8 §06 READ；21／42。 |
| 首切片 | 一候選 readback。 |
| 完整擴展 | 全 21／42。 |
| 權缺／Stop／Resume | B7 真交接；R16。 |
| 原位 | `S8 r4` §04.OPS L162–279；§05 L280–933；§06 L934–999；§08 L1018–1054；逐 Unit／Case 由 §2.12 回開。 |
| r3 受影合同 | **r3 真讀：** 只讀 B7 exact version／digest／input_refs 及所引用五件原候選與 B1／B2 必要讀入／原 raw；Actual 由真正實物；拒 stale／foreign／同名異 namespace／錯 source／subject／scope／effect／claim；記 bytes hash 與暫態差額，不自己寫 Ledger／Finding；不以 observed 反推 Expected。 |

#### `B8.CHECK`

| 欄 | 合同／施工內容 |
|---|---|
| InputRef／mandatory | 固定 pin→subject/scope→claim→effect→sets/Case；C01 四變異；F01 三案；F02 126 dispatch；F03 單 SSOT；C02 R/P/M。 |
| 前置 | Expected 先於 observed；baseline 先成立；NEG 不證 POS。 |
| 算法 | (1) 固定 pin→subject/scope→claim→effect→sets/Case 順序。 (2) C01 四變異各用同有效 baseline；F01 三案／F02 126 dispatch／F03 單 SSOT／C02 R/P/M。 (3) baseline 先成立；NEG 不證 POS；作者測試不是 R16。 (4) 輸出暫態 `AuthorReadback`／`FindingSet`（Expected／Observed 分欄）。 |
| 輸出 | 暫態 `AuthorReadback`／`FindingSet`。 |
| Effect／WriteSet／Writer | `SOURCE_READ`；`[]`。 B8 原 Writer（暫態）。 |
| Consumer／readback | 原 W0 Reader；R16。 |
| Oracle／Case family | S8 §06 CHECK；C01／F01／F02／F03／C02／A01–16。 |
| 首切片 | 一合法 baseline＋一 mutation。 |
| 完整擴展 | 全 21／42。 |
| 權缺／Stop／Resume | R16 未綁；10 Kernel 原義。 |
| 原位 | `S8 r4` §04.OPS L162–279；§05 L280–933；§06 L934–999；§08 L1018–1054；逐 Unit／Case 由 §2.12 回開。 |
| r3 受影合同 | **r3 五控制：** C01 依固定 pin→subject/scope→claim→effect→sets/Case 順序，四變異各同合法 baseline；F01 三真 locator；F02 B6 126 真 dispatch（原 309 內）；F03 單 SSOT／唯一 Writer／§04.EX 唯一物化；C02 R 獨立、P 真 Actual、M=R−P。**A01–16：** 各原 clause／purpose／Case／合法 baseline／Expected／FirstFail／Reader；S8 已定位，先取原內容與父源，不猜 16 原義；具權等價原生測試才替代歷史載體。**反證：** 不以全部 hash 早拒、固定 DENY 或無權 baseline 冒臂；baseline 先成立；NEG 不證 POS；作者測試不是 R16。 |

#### `B8.RETURN`

| 欄 | 合同／施工內容 |
|---|---|
| InputRef／mandatory | 具名 finding／FirstFail／候選 digest／最小 change cone。 |
| 前置 | 不改 B7；同 scope／hash／FirstFail 無 delta 即 PARK。 |
| 算法 | (1) 具名 finding／FirstFail／候選 digest／最小 change cone 回原 Writer。 (2) 不改 B7；下一候選新 digest 再核。 (3) 同 scope／hash／FirstFail 無 delta 即 PARK。 (4) 只暫態回送；產品 `WriteSet=[]`。 |
| 輸出 | 只暫態回送；不改 B7。 |
| Effect／WriteSet／Writer | `SOURCE_READ`；`[]`。 B8 原 Writer（暫態）。 |
| Consumer／readback | 原 W0／Closeout Reader、受影唯一 Writer。 |
| Oracle／Case family | S8 §06 RETURN；21／42。 |
| 首切片 | 一 finding 回送。 |
| 完整擴展 | 全 finding；下一交易。 |
| 權缺／Stop／Resume | R16 未簽；不代 A5。 |
| 原位 | `S8 r4` §04.OPS L162–279；§05 L280–933；§06 L934–999；§08 L1018–1054；逐 Unit／Case 由 §2.12 回開。 |
| r3 受影合同 | **r3 回送：** 具名 finding／Case／FirstFail／candidate digest／最小 change cone 回原 Writer 下一交易；不改 B7；同 scope／hash／FirstFail 無 delta 即 PARK；只暫態回送，產品 `WriteSet=[]`；正式 R16 另權，不由 B8 或 CI 代替。 |

### 2.9 逐 BID 原分母、kind 與額外義務

| BID | Unit／Case | 原 kind（實測 Unit 數） | 額外義務／不可漏 |
|---|---:|---|---|
| B1 | 30／60 | BASE 18、KERNEL 5、FDA 7 | EDGE/SEC 9 另計；18 BASE NEG；5 Kernel 10 作者細規；7 FDA×5 action；F01–F06 |
| B2 | 1,465／2,930 | HARD 18、E00_TECH 8、TECH_ROUTE 54、Q_SOURCE_ROW 1,385 | Q1 440／Q2 513／Q3 378／Q4 54；80 non-Q；40 作者限定詞；20 ROUTE；6 E00 Oracle；9 HARD inner/outer |
| B3 | 365／752 | CHILD 11、DOC_BRIDGE 92、H1_ROUTE 81、CHILD_ROUTE 90、BEHAVIOR_ROUTE 73、PROTECTED 11、RECOVERY 2、AUTHORITY_SEAM 5 | 44 NEG（33 結構／11 內容）；62 DOC／10 heading；22/92 child；183/273 owner；`AUTHOR:TRACE_ORPHAN`／`NEG_MISSING`／`CHILD_RULE_HOLD` |
| B4 | 59／136 | CHILD 9、BASE 18、KERNEL 5、FDA 7、PROTECTED 6、RECOVERY 2、AUTHORITY_SEAM 5、AUTHORITY 7 | 原 enum `KEEP/ADAPT/DEFER/HOLD`；R00／R09／Policy／Issuer；9 主寫（REQ06 六＋REQ18 三）；W4 文字稱 9 kind、實測 8，按原 JSON |
| B5 | 85／176 | CHILD 3、HARD 18、E00_TECH 8、TECH_ROUTE 54、WHEEL_SLOT 2 | REQ15 三 Child；Q2 managed compatibility owner／decision／deadline／undo；selected≠installed；W4 文字稱 6 kind、實測 5，按原 JSON |
| B6 | 119／309 | FDA 7、RECOVERY 2、AUTHORITY_SEAM 5、ORIGINAL_PORT_CLAUSE 8、EXIT 20、PORT 8、PORT_FIELD 63、COMPAT 6 | 183 表列（含 63 `PORT_FIELD` POS）＋126 欄級 NEG；63 欄×delete／wrong_type；7 HardRoot／20 Edge／8 Port／6 COMPAT／2 Slot |
| B7 | 21／42 | RECOVERY 2、AUTHORITY_SEAM 5、READONLY_CHILD 6、FUO_STATE 5、HANDOFF 3 | 四 Outcome＋獨立 Wheel；6 REQ10 read-through；Q01–03；四 FUO／Overall |
| B8 | 21／42 | CONTROL 5、AUDIT_REGRESSION 16 | C01 四變異；F01 三案；F02 126 單欄 dispatch；F03 單 SSOT；C02 R/P/M；A01–16 |
| **合計** | **2,165／4,447** | 43 kind 列 | B1 EDGE/SEC 9 另計；B6 126 已含在 309 |

**B6 309 的算術：** 120 其他 Case＋63 `PORT_FIELD` POS＋126 `PORT_FIELD` NEG＝309；等價於 183 表列（含 63 POS）＋126 欄級 NEG。`63×delete／wrong_type＝126` 不可被 183 吞併。

### 2.10 B1 EDGE/SEC 9

原 S1 §06.0 第 6 條明列 9 個另驗臂，無獨立 CaseID，不得造 ID：

1. pin／epoch stale；
2. root 逃逸／reparse／ADS；
3. caller 自授權；
4. 假 ACK；
5. 跨 subject；
6. 權利 race；
7. READ 寫；
8. COMMIT 越界；
9. UNKNOWN 重入。

每臂需適用 Native OFF 正常 baseline、同候選隔離對照、observer 自測，及必要 process／path／argv／import／config／env／network／write 觀測；觀測不足 `NOT_VERIFIED`，grep 空或取樣零不證 OFF。

### 2.11 B6 20 Edge／8 Port／63 欄／6 COMPAT／2 Slot

**20 Edge：**

| 家族 | Edge ID | 數量 |
|---|---|---:|
| 啟動／建置 | `EXIT.startup.CORE`、`EXIT.startup.POLICY`、`EXIT.build.REPO`、`EXIT.CI.TEST` | 4 |
| 三 Profile／Runtime | `EXIT.profile.sqs-orchestrator`、`EXIT.profile.sqs-data-analysis`、`EXIT.profile.sqs-risk`、`EXIT.runtime.DISPATCH`、`EXIT.runtime.STOP` | 5 |
| Shared Ports | `EXIT.GENIE.SW-01`、`EXIT.GENIE.SW-02`、`EXIT.GENIE.SW-03`、`EXIT.GENIE.SW-04`、`EXIT.GENIE.SW-05`、`EXIT.GENIE.SW-06`、`EXIT.GENIE.SW-07`、`EXIT.GENIE.SW-08` | 8 |
| DEV admission | `EXIT.DEV-admission.POLICY`、`EXIT.DEV-admission.REPO`、`EXIT.DEV-admission.PIPD` | 3 |
| **合計** | — | **20** |

每 Edge 必須有 OldCall／NewSymbol、scope、`Active×Hard×Applicable`、原 Owner／Consumer、decision／deadline／undo、physical chain（config／import／alias／exec／runtime）。未觀測不等 absent；grep 空不等 OFF。

**8 Port／63 欄：**

| Port | 名稱 | 欄數 | 原 payload 原序 |
|---|---|---:|---|
| SW-01 | FinancialDecisionProjection | 7 | `decision_id, finance_subject, as_of, opinion_ref, permitted_evidence_refs, no_trade, financial_decision_status` |
| SW-02 | CapabilityResultEnvelope | 8 | `capability_id, status, result_type, artifact_refs, citations, validation_scope, model_and_validation_refs, known_at` |
| SW-03 | BoundedTaskExchange | 9 | `task_id, origin, destination, message_kind, action, deadline, budget, reply_ref, workorder_ref` |
| SW-04 | RiskSummaryProjection | 5 | `risk_ref, veto_state, observed_at, valid_until, source_receipt_ref` |
| SW-05 | ScreenObservationEnvelope | 10 | `screen_id, capture_hash, observed_at, lease_ref, window_id, ui_fingerprint, route_ref, build_ref, action_class, confidence` |
| SW-06 | DomainOracleProjection | 8 | `oracle_id, source_clause_id, fixture_id, expected_predicate, dataset_hash, expected_result, case_time, maker_id` |
| SW-07 | ContractHandoffEnvelope | 9 | `contract_id, pi_ref, pi_hash, pd_ref, repo_head, admission_ref, admission_state, effect_prohibited, profile_ref` |
| SW-08 | ExternalFactProjection | 7 | `fact_ref, broker_receipt_ref, reconciliation_state, provenance_sha, as_of, ledger_version, broker_origin` |
| **合計** | — | **63** | — |

**6 COMPAT：** `SQS_MVP×GENIE_OFF`、`SQS_MVP×MVP`、`SQS_MVP×Full`、`SQS_Full×GENIE_OFF`、`SQS_Full×MVP`、`SQS_Full×Full`。每組各自 POS／NEG，不得以一組通過補其他組；ProviderOFF→`SQS_ONLY`。

**2 Slot：** `CONTRACT-ABI`（Pydantic 2.14.4／Draft2020-12／jsonschema 4.26.0 設計 pin）與 `FHS-EXIT`（Hermes v0.23.3＋Git＋原 Policy／Issuer 設計 pin）。兩者只是設計 pin，不是 installed／bound／verified；需具權採用及真 Host。

### 2.12 逐 Unit／Case 可逆定位

**S1–S3（1,860／3,742）：**

| 原檔 | §04 OPS | §05 Unit（含原補編） | §06 Case（含原補編） |
|---|---:|---:|---:|
| S1 | 344–544 | 545–2197；`05.R5_PARAMETERS` 1476–2197 | 2198–2781；`06.R5_PARAMETERS` 2293–2781 |
| S2 | 315–467 | 468–105019；`05.R5_PARAMETERS` 44415–105019 | 105020–131457；`06.R5.HARD` 107984、Case parameters 108009 起 |
| S3 | 267–408 | 409–11145 | 11146–11921 |

| BID | Unit 行 | Case 行 | 首 Unit | 末 Unit |
|---|---:|---:|---|---|
| B1 | 599–1472 | 2217–2276 | `B1.U0001 BASE-001` | `B1.U0030 FDA:broker_live_submit` |
| B2 | 534–44411 | 105039–107968 | `B2.U0001 R3-REGISTRY-Q1::ECP_TECH43::TECH-01` | `B2.U1465 R3-REGISTRY-Q4::GOLD-D17-TECH-054::ROW=1638` |
| B3 | 521–11142 | 11165–11916 | `B3.U0001 REQ-01::AUTHOR-SPLIT-01` | `B3.U0365 SEAM:S5 Raw/Oracle／Checker/Publisher` |

**S4–S8（305／705）：**

| 原檔 | §04 OPS | §05 Unit | §06 Case |
|---|---:|---:|---:|
| S4 | 162–270 | 346–2206 | 2207–2366 |
| S5 | 162–302 | 303–2862 | 2863–3064 |
| S6 | 161–269；§04.S 270–786 | 787–4379 | 4380–4712 |
| S7 | 162–281 | 282–984 | 985–1050 |
| S8 | 162–279 | 280–933 | 934–999 |

| BID | Unit 行 | Case 行 | 首 Unit | 末 Unit |
|---|---:|---:|---|---|
| B4 | 458–2203 | 2226–2361 | `B4.U0001 REQ-06::AUTHOR-SPLIT-01` | `B4.U0059 AUTHORITY:R18` |
| B5 | 380–2859 | 2882–3057 | `B5.U0001 REQ-15::AUTHOR-SPLIT-01` | `B5.U0085 SLOT:FHS-EXIT` |
| B6 | 900–4376 | 4399–4707 | `B6.U0001 FDA:watch_ui` | `B6.U0119 COMPAT:SQS_Full:GENIE_Full` |
| B7 | 359–981 | 1004–1045 | `B7.U0001 F14.MIN_STOP` | `B7.U0021 WAVE_SLICE_MAP` |
| B8 | 322–930 | 953–994 | `B8.U0001 AUTHOR:SOURCE_AUTHORITY` | `B8.U0021 A16` |

**逐 Unit 索引：** 完整 `UNIT_CASE_MAP_B1-B3.md`（1,081,710 bytes；SHA-256 `a145bda1b622815fbdbb352b5bb366f5410117a625075acded3c5d744f6df619`）與 `UNIT_CASE_MAP_B4-B8.md`（164,651 bytes；SHA-256 `79d097d0bb9b3bfd97b17f266454b1f254c3eca863c346a6e8597d327a7e0bd4`）為 LOCAL_ONLY 附件；本單一 MD 不內嵌 1.2 MB 索引，但提供逐 BID 邊界與回開規則。B6 126 欄級 NEG 明細見 `B6_PORT_FIELD_NEG.md`（14,161 bytes；SHA-256 `580ba443cb34371552571060c2cb0fd6a45bddfea618c94fd6d3736feb9c819e`）。


### 2.13 八批真正剩餘工作（施工覆蓋檢查，不新增產品任務）

本節只把「正文是否真的足以施工」對回八批；不是新增 Gate，也不要求文件作者實跑。每列的「不可重做」是成功資產保全；「r3 落點」是 §2 卡的受影合同。

| 批 | 原 Op | r3 落點 | 內化重點／不可重做 |
|---|---|---|---|
| B1 | REPO／BASE／FDA／ROOTS | §2.1 四卡 r3 列 | F02 23/23 承接；F01 五定位＋BASE-018 真合法 NEG；FDA 七槽／真 guard／零 transport；五 Kernel 十細規；七根九臂；真 Source／rights／RepoReadSet 給 B4 |
| B2 | QROWS／HARD／META／RETURN | §2.2 四卡 r3 列 | 1465 identity 承接；1385 Q＋80 non-Q 原 exact key／typed locator；兩 Q1 截斷、40 限定詞／20 drift／34 route／6 E00、54 missing 與 Requiredness 分離；真 B3／B5 雙端；repin 原 scope |
| B3 | JOIN／CHILD／ROUTE／COMMIT | §2.3 四卡 r3 列 | 真 B0／B2 入站；11 Child／44 原案；92 DOC／81 H1／90 route／73 behavior／11 protected／2 recovery／5 seam；275 未 Ready 原必要性；R12 三前置、原弱 predicate 與真接收；非全部 365 自動放行 |
| B4 | JOIN／FIT／AUTH／COMMIT | §2.4 四卡 r3 列 | 59 原 8 kind；真 git／func／auth／phys；exact M:N asset→Child；真 authority_seam／edge_ref／physical_status；9 ADAPT 不強改 KEEP；與 R16 合法並行 |
| B5 | JOIN／SELECT／RECIPE／COMMIT | §2.5 四卡 r3 列 | 85 原集合；兩 Slot 真投影／必要 pin／ABI／parity／lock／權位；既有選型與 v6 修補承接；當期必要才資格驗證，不重選或全裝 |
| B6 | JOIN／EXIT／PORT／COMMIT | §2.6 四卡 r3 列 | v3 111 array＋8 string 承接；20 Edge／7 根／8 Port／63 欄／126 NEG／6 COMPAT；當期必要雙端真 ABI（DOC14 或原具權等價）、不猜欄型、不宣 OFF／parity／ABI_BOUND |
| B7 | JOIN／WAVE／FUO／COMMIT | §2.7 四卡 r3 列 | v5、437/453 及已修 digest 承接；以真上游及獨立 S7／原必要集合導 Expected；Owner／Resume／reason 具權等價、exact identity、原 382 差異、16 多記錄與六類假綠；最新同候選 POST；真 Wave／FUO／TT |
| B8 | EXPECTED／READ／CHECK／RETURN | §2.8 四卡 r3 列 | 原獨立 Expected、真產品 Actual、原 C01／F01／F02／F03／C02 及適用 A01–16；反證、真 FirstFail、暫態 Finding 回原 Writer 下一交易，不增產品寫界 |

**首切片必要資料流：** 由原 B0 合法 source → 原 S1 BASE（優先 BASE-001 候選）→ 原 S2 有完整 Requiredness 的真 Q row（及已採納 D1 的 non-Q 另臂）→ 原 S3 的一個真合法必要 Child（例 U0002 `source_sha256`，僅有合法關聯才用）→ B4 真 asset／Child → B5 當期真需 Slot → B6 `EXIT.startup.CORE` → B7 原 TT → B8 真 C01／C02／F01。以上是候選選擇，不臆造實際依賴；由原 Reader 具名確認 exact refs，無真前置可換另一原合法必要關聯。

**禁止：** 把 B7 集合核或結構測試當整條 E2E；把首切片成功當整波接受；把工程副本／mock 當正式檔位；把 producer 自檢當 Consumer 接收。

## 3｜驗收合同（OVQP）

### 3.1 唯一 AcceptanceBasis

唯一主權＝W4 §07＋原各 S1–S8 §06。任何本檔文字、索引、摘要、hash、ZIP、公開投影、AI 自評，均不能替代原條文與原 Case。接受不由文件作者簽發；A5（同候選核證）、A6（具權採納）、Grant（具體 effect）、產品 COMMIT、R16（獨立接受）、發布各自分立。

| 原 Batch | Unit／Case | 額外分母 | 原 Acceptance 入口 | 本輪真實現況（不升接受） |
|---|---:|---|---|---|
| B0 | 6／14＋8 補充／N01–09 | 13 receiver／170 evidence／25 producer；137／100；三端 6/6 | M0／R72 Round10；原 scope 只承接 | 歷史 ACCEPT；當期真權利另核 |
| B1 | 30／60 | EDGE/SEC 9；F01–F06 | S1 §06；R73 狀態 | F02 23/23 已讀；F01 五定位待具權；未接受 |
| B2 | 1,465／2,930 | 80 non-Q；40 限定詞；20 ROUTE；6 E00 Oracle | S2 §06；R71 rev6 歷史 | 1465 identity／54 typed missing 承接；語義與雙端未閉 |
| B3 | 365／752 | 44 NEG（33 結構／11 內容）；R-12 | S3 §06；R71 rev6 歷史 | v2 draft 365；90 受界 in-memory；R12 HOLD |
| B4 | 59／136 | 9 CHILD／18 BASE／5 KERNEL／7 FDA／6 PROTECTED／2 RECOVERY／5 SEAM／7 AUTHORITY | S4 §06 | v4 draft 59；9 ADAPT／50 HOLD；未接受 |
| B5 | 85／176 | 3 CHILD／18 HARD／8 E00／54 ROUTE／2 SLOT | S5 §06 | v6 draft 85；56 hold；未接受 |
| B6 | 119／309 | 183 表列＋126 欄級 NEG；20 Edge／8 Port／63 欄／6 COMPAT／2 Slot | S6 §06 | v3 draft 119；51 hold；未接受 |
| B7 | 21／42 | 四 Outcome＋獨立 Wheel；6 REQ10；Q01–03；四 FUO／Overall | S7 §06 | v5 draft 21；437/453 診斷；POST 舊 pin |
| B8 | 21／42 | C01／F01／F02／F03／C02／A01–16 | S8 §06 | 部分 body reader；原五控制／16 Audit 未閉 |
| **合計** | **2,165／4,447** | B1 EDGE/SEC 9 另計；B6 126 已含 309 | — | **0 件產品正式接受；W0_PARTIAL** |

**B6 309 的算術（不重計）：** 120 其他 Case＋63 `PORT_FIELD` POS＋126 `PORT_FIELD` NEG＝309；等價於 183 表列（含 63 POS）＋126 欄級 NEG。`63×delete／wrong_type＝126` 不可被 183 吞併，也不可再加一次。

### 3.2 雙來源 V&V

| 來源 | 導出方式 | 必要產物 | 不得替代 |
|---|---|---|---|
| 規格導出 | 從原 S1–S8 §05 Unit JSON、§06 Case 表、原 RequiredSetSpec／Oracle／FirstFail 獨立導出 exact keys、payload、Case、edges、HARD、requiredness | ExpectedSet＋來源 raw／span／digest；逐 Case Expected | 作者 projection、observed、歷史 PASS、跨境模型共識 |
| 實作導出 | 從真 callable／CLI／ABI／真 Host 導出 robustness／safety／architecture 反例；必要 mutation 證明不是常數拒絕或早期共同拒絕 | 反例集＋FirstFail＋change cone | fixture 綠、coverage、exit 0、grep 空 |

**順序：** 先由規格導出 Expected，再讀候選／observed；不得從 observed 反推 Expected。兩來源各自成立；一方缺件只停受影，不用另一方補。若無合法 baseline，該 NEG 只有原特異原義允許獨立成立才承接，不能以構造性 NEG 冒全 PASS。

### 3.3 五維不互補

| 維度 | 必要檢測 | 可證 | 不可補 |
|---|---|---|---|
| Outcome & Value | 四 Outcome＋獨立 Wheel＋B7／B8、真受影 Consumer、原使命 | 產品對原 JTBD 的可觀測成果 | 文件數、exit 0、靜態分數 |
| Requirements Conformance | exact sets／三軸／原 mandatory／Reader／IO／Case／FirstFail／arms、合法 applicability | 原合同符合 | 未具權 N/A、少案、摘要 |
| Implementation & Architecture | 真 callable／Native-first／原安全 primitive／Writer／effect／undo／必要 parity 與受影 OFF | 實作與架構符合 | fixture、grep、CI 綠 |
| Governance & Authorization | 原 scope／role／Host／Repo／rights／epoch／R09／R13／R16／R18／SoD、真 enforcement | 權位與隔離成立 | 越權成功、文件宣稱 |
| Evidence Integrity／Freshness／Sufficiency | 同 candidate／subject／scope／Expected／Actual／Raw／時效／Consumer／原分離判定、freeze／LastGood | 證據可回開且新鮮 | 外部／stale／foreign／摘要／self-test |

**判定規則：** 任一 applicable mandatory 未證、拒絕、未知、STALE／FOREIGN、未執行 → 原適用 `HOLD`／`PARTIAL`／`FAIL`，不能平均分。N/A 必有原適用性與具權裁決且可逆。`SOURCE_BOUND`、`FIXTURE_ONLY`、`PASS_EVIDENCE`、`CONTRACT_COMPATIBLE`、原正確拒絕各有 ceiling，不升全部產品 PASS。

### 3.4 逐 BID 驗收矩陣

| BID | Expected（原合同） | Observed（r3 編製時） | FirstFail（原） | 原 Reader／Consumer | 文件層判定 | 產品層 |
|---|---|---|---|---|---|---|
| B1 | 30／60＋EDGE/SEC 9；18 BASE／5 Kernel／7 FDA／7 Root；F01–F05 | F02 23/23；其餘 draft／NOT_EXECUTED | `BASE_ROW_MISSING`、`KERNEL_FINANCE_ABI_DRIFT`、`PIT_LOOKAHEAD` 等 | Repo／FDA-XQ-R13／Kernel Reader → B4 | 合同可回開；`B1_NOT_ACCEPTED_PARTIAL` | 未接受；live submit DENY |
| B2 | 1,465／2,930；Q 1,385；80 non-Q；20 ROUTE；40 限定詞 | 1465 identity／54 typed missing；語義未閉 | `TOOL_REQUIREDNESS_HOLD`／`ROUTE_REQUIREDNESS_DRIFT_DENY` | 原 Tool／R17 → B3／B5 | 合同可回開；歷史不升接受 | 未接受 |
| B3 | 365／752；44 NEG；11 Child／92 DOC／81 H1／90 Child | v2 draft；90 in-memory；R-12 HOLD | `TRACE_ORPHAN`／`NEG_MISSING`／`CHILD_RULE_HOLD` | Original Source／PH00 → B4／B5／B7 | 合同可回開；R-12 未解 | 未復工；不 COMMIT |
| B4 | 59／136；8 kind 實測；KEEP／ADAPT／DEFER／HOLD | v4；9 ADAPT／50 HOLD／66 records | U02／U03 具名 | Kernel／R00／R09／Policy／Issuer → B6／B7 | 合同可回開；kind 文字差額已記 | 未接受 |
| B5 | 85／176；5 kind 實測；2 Slot | v6；56 hold；selected≠installed | U02／U04 | R17／PIPD／Repo → B6／B7 | 合同可回開；不安裝 | 未接受 |
| B6 | 119／309；183＋126；20 Edge／8 Port／63 欄／6 COMPAT | v3；51 hold；OFF／parity／ABI 未證 | `ABI_UNBOUND`、`SW_FIELD_ORPHAN`、`SWOF_ABI_HOLD` | 各 Consumer／Repo／Host／Policy → B7 | 合同可回開；不切換 | 未接受 |
| B7 | 21／42；四 Outcome＋Wheel；6 REQ10；四 FUO | v5；437/453；POST 舊 pin；六假綠未修 | Q01–03、F14.MIN_STOP≠FULL_DURABLE | Original Source／PH00 → B8／E01／E04／E08.PLAN | 合同可回開；不提前後波 | 未接受 |
| B8 | 21／42；C01／F01／F02／F03／C02／A01–16 | 部分 body reader；作者自驗不算 | Expected／Observed 分欄；固定 PASS 已證缺陷 | 原 W0 Reader／R16 → 受影 Writer | 合同可回開；R16 未綁 | 未接受 |

### 3.5 每案最小證據與 Consumer 出站

每個原 Case 真執行時，至少留：

1. **身份：** subject／PH／OriginalWave／EWI／BID／op／CaseID／full key。
2. **來源：** source／ref／raw SHA／span／source_row／Expected。
3. **候選：** candidate／version／digest／Host／rights／epoch／scope。
4. **執行：** command／argv／cwd／input pin／exit／raw stdout／stderr。
5. **觀測：** observed／FirstFail／arms／postimage／readback。
6. **Reader：** 原 Reader／Consumer／獨立 acceptance ref。
7. **時間：** `checked_at` RFC3339。

未知留 typed missing，不填 0／PASS。秘密與受限原件只留合法範圍內的引用；不進 stdout、log、Repo 或對話。

| Producer | 真完成的直接接收 | 不可替代 |
|---|---|---|
| B1 | B4 `RepoReadSet` 四 mandatory（原全適用集合＋獨立 Expected）；B6 only observes | 歷史 6/29、producer summary、B0 receipt |
| B2 | B3 `ToolReadSet` 三 mandatory、B5 `ToolReadSet` metadata／missing 各原集合 | B3／B5 過濾計數互代、自報 ACK |
| B3 | B4／B5／B7 各原 mandatory、完整 ledger ref／digest | in-memory 首切片、舊 draft、`SOURCE_BOUND` |
| B4 | B6 `edge_ref／authority_seam／physical_status`；B7 `ref／digest／hold_set` | KEEP 名稱、空 diff、任意布林 |
| B5 | B6 `slot／pin／abi／parity_expectation`；B7 `ref／digest／hold_set` | selected≠installed／verified |
| B6 | B7 `edge_ref／digest／hold_set` | B0 OFF、grep 空 |
| B7 | B8 `input_refs／expected_set／version／digest`；E01／E04／E08.PLAN 原 Reader | 交接文字、聊天 ACK |
| B8 | 原 W0／Closeout Reader、原 R16（獨立）、受影唯一 Writer 下一交易 | 作者自驗、A5 替代、同候選回圈 |

### 3.6 受影判別線（真 POS／原必要反證）

| 受影線 | 真 POS | 原必要反證／真終點 |
|---|---|---|
| B0→B1／B2／B3 | 同真 `SourceReadSet/2`、各自 13 欄及同原權位 | 錯 tuple／source／hash、epoch／expiry／revoke、R/P/M、拒絕不洩漏、合法兄弟；只受影才回歸 B0 |
| B1 | 真 tracked／具權來源、合法 read／Domain baseline | locator／錯 blob、BASE-018、五 Kernel 原特異 NEG、原九安全臂、F03 true deny／read＋零金融 transport |
| B2 | 真 Q／合法 D1 non-Q 及原 B3／B5 收 | 同名 collision、錯 row／span／parent／qualifier、requiredness／metadata 錯、missing 不得冒值 |
| B3 | 原 11 Child 及當期原 atom、R12 合法 scope | 格式合法錯值／Owner／Case／route，DELETE_CHILD／DELETE_NEG／PROTECTED；B4／B5／B7 原真收 |
| B4 | 原 exact mapped asset、真四證 | 存在但行為不符、錯 authority／physical／edge、錯合法 disposition、B6／B7 各實際真拒 |
| B5 | 必要 Slot 真資格／合法未啟用設計 | 錯 pin／lock／license／ABI／enable、nested Slot identity、真兩端，不以空 legal_pairs 冒 parity |
| B6 | 當期真 SQS_ONLY／必要 Port 具權原 ABI | 原欄級 delete／wrong-type、同型錯值、真 rights、錯 mandatory／Exit、OFF／parity 未知不宣 |
| B7 | 最新真 refs／multiset／原獨立 B7 Expected | 六假綠逐項及缺／extra／dup／stale／ref／body 重 hash；真 B8／W1 Reader |
| B8 | 原五 Control／適用 A01–16、獨立 R/P/M | 原 C01 四臂／F01／F02／F03／C02 真 FirstFail、非固定 PASS；真 RETURN 回原 Writer 下一交易 |
| 交易／授權／R16 | 真有界操作、完整寫入／讀回、具權 Checker | 精確 scope／短寫／錯 readback／index 失敗、四隔離負控、原 Reader 同候選 |

### 3.7 W0 真完成七件

| # | 原七件（W0M §08.2） | 真最低完成證據 | r3 現況 |
|---:|---|---|---|
| 1 | B0–B8 所有當期必要原義務接受 | 原精確適用集合、原受影逐案真結果／原 HOLD 清零（必要者），B0 受界承接 | 未成立 |
| 2 | 四 Outcome | `SourceChildLedger`／`BrownfieldFitGap`／`FHSConsumerExitEdge`／受影 TT 的真原義、原 Writer、Consumer | 僅 draft，未接受 |
| 3 | 獨立 `WheelAdmissionPlan` | 原選型／真必要 Slot 資格、ABI／Reader／計畫原適用 | 僅 v6 draft |
| 4 | B7 `W0Handoff-TT` | 真四產品引用＋原 Outcome／Wheel／TT，完整原 HoldSet、具名 Resume、原 FUO 分帳 | 僅 v5 draft；POST 舊 pin |
| 5 | B8 `AuthorReadback`／`FindingSet` | 原五控制／適用 A01–16、真 Expected／Actual／FirstFail、原 Writer 下一交易／真關閉 | 未成立 |
| 6 | 適用原 Reader／R16 | 最新同候選，原真獨立性與權位，完整適用 Case 真 verdict | 未綁 |
| 7 | 同候選原 raw、合法交付、W1 讀回 | 原真候選凍結／receipts／原合法散布及 W1 原 Reader 實收 | 未成立 |

**判定：** 七件聯合 0/7（非無工程成果）。任何一件不足不宣 `W0_COMPLETE`；不以已設計後波、Goal done 或 4,447 數量替代。正式 W0 真結案需 W1 Reader 真讀回、合法交付、同候選真原始證據；不得先宣 `W0_COMPLETE` 再等第 7 件。W0 真完成才在同一 W0-MP 成熟原 W0M ORSP／RECP／OVQP、原 B0／B1 CLOSEOUT／HANDOFF、LastGood、真未決；不再造另一份 W0M PD。

### 3.8 W1 自身准入（不是自動從 W0 推出）

T4 先定位 W1 原 OriginalWave／EWI、原 MP／active SPEC／AcceptanceBasis、原 HardPred／Reader／Host／Repo／Rights／ABI。原 B7 TT 以真同候選、具權目的／權利／原版本／digest／`expected_set`／`hold_set`／必要 Resume，由原 W1 真 Reader 實讀；W1 不是隨意命名或假定 `P1-W01M`。

| W1 自身條件 | 真證據 | 不可由 W0 推出的部分 |
|---|---|---|
| 四 Ready | 原 `ReadyDraft／ReadyAtom／ReadyExecute／ReadyAccept` 各自真事實 | W0 七件成立不代 W1 ReadyExecute |
| OriginalWave／EWI | 原 W1 包、原波次、原 EWI | 不假定等同 `P1-W00M` |
| HardPred／Host／Repo | 原 HardPred、真 Host／Repo／rights／epoch | 不以 W0 的 Host 推 W1 |
| ABI／Reader | 原 ABI pin、原 W1 Reader、原 schema | 不以 B6 Port 設計 pin 充 W1 ABI |
| 原採納／Grant | 原 W1 A5／A6／Grant／CR | 不因 W0 交付自動具權 |
| 回復能力 | 原 MIN_STOP／UNKNOWN／Undo／LastGood | 不以 W0 的版本充 W1 LastGood |

**判定：** W0 七件全成而 W1 自身額外不足，可 `W0_COMPLETE / W1_NOT_ADMITTED`，具名欠件；不可因 W0 未成而宣 W1 施工。若 W1 對應原金融研究場景，只在真原權位下按原 Source→PIT/AsOf→ICT/Scenario→R09→NO_TRADE/PaperReport 原合同；Q03 live 資料權缺只阻實際 LiveRead，不阻合法 Replay。`FIN_ORDER=DENY` 永不變。W1 准入是整體 goal 終點之一，本輪不提前實作。

### 3.9 A5／A6／R16／文件與產品分帳

| 項 | 本輪 | 可推出 | 不可推出 |
|---|---|---|---|
| 文件 A5 | `A5-B1MP-R5-20261203-01`／PASS；獨立 deterministic oracle，判準與 r4 相同，另有 6 項 r5 身份／修補驗證 | 文件 exact-set、欄位鏈、交付完整性檢查 | 逐案產品 semantic A5、R16 |
| 文件 A6 | `A6-B1MP-R5-20261203-01`／`ADOPT_DOCUMENT_BOUNDED`；scope `B1-MP_DOCUMENT_AND_HERMES_NAVIGATION` | 文件主用與 HERMES 導航 | 產品活動入口切換、產品 A6 |
| 產品 A5 | `NOT_EXECUTED` | 需原分離 Checker 同候選 | 作者自評、第二次自讀、AI 覆核 |
| 產品 A6 | `NOT_EXECUTED` | 需原 A5 合格＋原具權 issuer | 文件採納、聊天同意 |
| R16 | 未綁 | 需原 Reader／獨立 Checker 真簽、四負控、同候選 | 文件 hash、A5 文件 verdict、CI 綠 |
| Grant | 未發 | 需原具權者對 exact effect／scope 授權 | 文件、DMP、`A6` 簽章自動授權 |
| 發布 | 本輪未執行 | 另需合法散布權與發布審批 | 文件交付＝Repo 發布 |

**不做：** 不在本輪代簽、代發、代切活動入口；不把 r3 文件完成寫成產品接受；不把 `W0_PARTIAL` 改寫成 `W0_COMPLETE`。

## 4｜證據索引與未決

### 4.1 來源字典（本輪實算／原申報分欄）

| 代號 | 版本 | bytes | 行 | raw SHA-256 | 本輪核 |
|---|---|---:|---:|---|---|
| G4 | `SST_GEN4_重構方案_r3.md` | 438,999 | 3,824 | `660bce4e18a29f82f3b640121b4c97e9ee85b7863899afad149b01c98bf8c4cf` | **本輪實算相符** |
| A4 | `SST_PLP_PH01_GEN4重構_ADR.md` | 177,268 | 1,544 | `bd680ae2c5b002537a2ad50e3e1439ad3424e02a0830488f96fd31ff36344d0b` | **本輪實算相符** |
| W4 | `SST_PLP_PH01_W0M_實質正文_GEN4.md` | 147,708 | 1,480 | `7e132ec8d29d4f89c3e15dce05b32a95b9a5f0adc60f3f8a2030ec0f81f5e8ca` | **本輪實算相符** |
| M0 | `SST_PLP_PH01_W0_B0-MP_單一MD_2026-11-30_r1.md` | 115,495 | 1,438 | `91119ce12f3805392410903f903093ab13d6042da7c9ed06ae4c0532a98a8316` | **本輪實算相符** |
| BP | `SST_PLP_PH01_W0_B1-MP_升級藍圖.md` | 96,880 | 709 | `d496af7f12bfc6cfa675099ac62774dda904df2280f80ae6d627f0b13feb86b3` | **本輪實算相符** |
| P5 | `SST_PH01_W0_B1-MP_工程方案_r5.md` | 213,774 | 1,437 | `112edce31cf2ae9e69101709e7e650f4564ca098709e0e621daedcf747138192` | **本輪實算相符** |
| SΔ | `W0_B1-MP_必要規格差額核證及具權採納.md` | 118,436 | 815 | `60993e12b3b0da6938d619e2e499010dc834a91df68cf255021c221721a0e982` | **本輪實算相符** |
| D6 | `SST_PLP_PH01_W0_B1-DMP_r6.md` | 57,581 | 358 | `f49d30142015f96c60e788c9a7833d4d7883b23a3d37b94205b09b8cae2651f0` | **本輪實算相符** |
| r2 | `SST_PLP_PH01_W0_B1-MP_r2.md` | 99,765 | 1,219 | `d31d990acd08017a1e51b3aad91dd57e3b7f13293222dba5e747047d1acee2be` | **本輪實算相符** |
| J1 | `SST_PLP_PH01_W0_B1-MP_任務交接報告.md` | 173,872 | — | `82f1bcf7651a0fa9fc190a91a93e36c4dac65559f96afec20cd092a7418b448b` | **本輪實算相符**；讀 §5／§10 |
| J2 | `SST_PLP_PH01_W0_B1-MP_任務交接報告-2.md` | 122,005 | — | `5771358b38b3b75e748ebebcb5edba100880673f3f38f9c4a8ea569d59c220a9` | **本輪實算相符**；讀 §5／§10 |
| S1 | B1 r7 實質正文 | 266,543 | 2,877 | `28437e1b249291f9a89c54c35c23fa11f515d1803c770d4a65e6b28f394f63f7` | **本輪實算相符** |
| S2 | B2 r7 實質正文 | 12,552,061 | 131,547 | `acd3282319116142cf55b1bd7d109d1cf08a62907cd05dee8e65eef49554c340` | **本輪實算相符** |
| S3 | B3 r7 實質正文 | 1,577,104 | 11,984 | `c1c9c5326a36c1e0e0b00dc1231b39b4f7c21e10a4f9320f2a4dbaabe6125ec5` | **本輪實算相符** |
| S4 | B4 r4 實質正文 | 348,822 | 2,432 | `15a74095f1f0855c9d3efeb0efb7897564fa175d43e3b70e454358f7981bc5ae` | **本輪實算相符** |
| S5 | B5 r4 實質正文 | 423,169 | 3,174 | `4c8af9a9fc1c8941d97bf6f3273ba51b4e331446f25788b762ebf33972dea29e` | **本輪實算相符** |
| S6 | B6 r4 實質正文 | 615,677 | 4,777 | `bab32ae40e0caca101f1fe87c28b5aaf77ce3249dbaecc927cf05f68b59c2f00` | **本輪實算相符** |
| S7 | B7 r4 實質正文 | 125,574 | 1,111 | `a78f3dc38f410bd9e72b247cc8de0853820b4d397ae4401ee51bd3c3ef2d0a55` | **本輪實算相符** |
| S8 | B8 r4 實質正文 | 121,378 | 1,064 | `fdd364a767dcfad1f12d56884c779a9b9a592e4b667cadc54ac7ec30fbb3efe8` | **本輪實算相符** |

**原 active 入口：** S1–S3 用 K 的 `W0_B0-B3_r7/00_唯一交付入口_W0_B0-B3_2026-11-27_r7.md`＋`FINAL_SPEC_MANIFEST.tsv`；S4–S8 用 `W0_B0-B8_NATIVE_r4/SST_PLP_PH01_W0_B1-B8_執行控制小包/00_唯一交付入口_2026-11-26_r4_Native-first_HERMES_FINAL.md`＋原 manifest。實際完整位置由現地核。

**REPO 實查：** `git ls-remote https://github.com/shw097-team/SQS-THC_MVP.git refs/heads/main` = `f11d26afecfe3b62f3dd7d975b345a2c3dbfbc68`（2026-12-03 r4 編製時）；以固定 HEAD 克隆後重算五產品 5/5 相符。發布後的實際 commit／readback 見 §4.5 與附件 B；不把固定錨當產品權利。

### 4.2 現行候選實物（工程指標，非 ACCEPT）

固定錨 `f11d26afecfe3b62f3dd7d975b345a2c3dbfbc68`（2026-12-03 01:29:50 +08:00，1,158 tree entries）。r4 編製時 `git ls-remote` 成功且 main 仍為此值；已以固定 HEAD 克隆並重算下列五產品 raw SHA 5/5，bytes 與 R85 申報一致。此為工程實物核收，不是產品 A5／A6／R16。

| BID | 產品（R85 products/） | raw SHA-256 | Git blob | Unit／bytes | 狀態 |
|---|---|---|---:|---:|---|
| B3 | `SourceChildLedger.draft.v2.md` | `b9400813dfe8eae5ca9d6225c0f881bc78739211e08bb90e429a3bf0c8d348c1` | `d4342c8ec1dd6a8ada375127ab43354fe73eb8ee` | 365／565,274 | 工程 draft；R12 HOLD |
| B4 | `BrownfieldFitGap.draft.v4.md` | `914d29415e7dc4c81ac0fdf1d71dd00cd82a37cb27f55741623adf61b3facd80` | `4a4be7a17121240903204d20c01e59c01c22b0f6` | 59／45,938 | 9 ADAPT／50 HOLD |
| B5 | `WheelAdmissionPlan.draft.v6.md` | `f52c7f9f4db162ca712f9f267cb47e0ad3a8be08fbabb46c197af72c4e19e857` | `aea02dd64040662afe778f8c173d9f7264ec0e89` | 85／89,009 | 兩頂層 SLOT 已修；56 hold |
| B6 | `FHSConsumerExitEdge.draft.v3.md` | `c936e936a0945ca83cf94d588361ad0cf9a5936737bc7f343db0f5ed149fa7a5` | `9b6ed56107056ca0ceb706e9c8af9a6eddef286a` | 119／119,418 | 111 array＋8 prose；51 hold |
| B7 | `W0Handoff-TT.draft.v5.md` | `b21074131e0e8ef5f9ef5789d2bfbcb82c42d48c15b452a0313f2a032dc6410a` | `f1615c5bfc57e6ee1629e3219460b82fd503df4d` | 21／136,708 | 437 keys／453 records；POST 舊 pin |

**R85 新交易（原 ID 不改，狀態如原）：**

| 交易 | 原候選身份 | 限界 |
|---|---|---|
| `A6-B5COMMIT-V6-20261203-01` | `f52c7f9f…4e19e857` | 第一波，兩 Slot 頂層 hold key 修復 |
| `A6-B7COMMIT-V4-20261203-01` | `b4ea7469…6ee27a` | 136,703B；B4 66 records 補入；已被 v5 取代 |
| `A6-B6COMMIT-V3-20261203-01` | `c936e936…149fa7a5` | 第二波，111 array／8 prose；不宣 ABI_BOUND |
| `A6-B7COMMIT-V5-20261203-01` | `b2107413…dc6410a` | 第二波，僅 b6 ref 重釘 |

**LastGood：** 15 條歷史登錄，其中 14 條跨舊 wave 路徑須補遠端精確 commit／path／blob／raw SHA；只作導航修補，不複製全歷史，也不把「可定位」當「可恢復資格」。15 條不是 15 個新產品。

**r4 發布另帳：** 下列五產品仍維持原版本／原 bytes；r4 只發布文件與去敏證據，不改產品 current、不改 LastGood、不重簽產品收據。

### 4.3 全部已知問題閉合（原索引 → 處分 → 落點 → 終點）

> 以下不新增 finding ID、額度或永久驗收清單。狀態是「文件處分」，不是產品 PASS。`OPEN` 表示仍需依原權位處理；`DOC_CLOSED` 表示本檔已給可施工處分與真終點，但產品尚未接受。

#### 4.3.1 J1 §10／HO 索引

| 原索引 | 真現況 | 處分 | 原責任 | 落點 | 終點／Resume |
|---|---|---|---|---|---|
| `CR_OPEN-001` | 母約／採納法位未閉；D1D5 只設計 | 保 fallback、不盲切；未採不啟用 | 原 PH/W0M/PROJ/PROG | §0.3、§4.5 | 原 A5/A6/CR 收據；無則 HOLD |
| HO-02（§5.1–5.2） | B2 身份已修；限定詞／54／兩 Q1／真接收未閉 | 真 row／span、完整 qualifier、雙端 Reader | 原 Tool／R17、B3／B5 Reader | §2.2、§3.6 | 1385 Q＋80 non-Q 真雙端；Q1 658/662 原值缺即 HOLD |
| HO-03（§5.3） | B3 弱 predicate、275 未 Ready、R12 | 11 Child 真判準、44 案、三前置 | 原 Source／PH00／R12 Owner | §2.3、§4.4 | 真三端 receipt；R12 未具只 DEV |
| HO-04（§5.4–5.5） | B4 去假 KEEP 但無四證；B5 截斷已修、nested 缺 | 真 git／func／auth／phys；Slot 真資格 | B4／B5 Owner、R17 | §2.4–2.5 | 真 B6／B7 雙端；未具資格不 enable |
| HO-05（§5.6–5.8） | B6 typed／B7 補集合已修；POST 舊 pin、假綠、B8 未閉 | 真 ABI／Exit／TT／原五控制 | B6／B7／B8 Owner | §2.6–2.8、§3.6 | 真 B7 POST、B8 全案、原 Reader |
| HO-06（§5.10） | 原適用性未閉、1388 歷史 | S_U／S_C、N/D/U 互斥 | 原 PH／W0M Owner | §0.4、§4.4 | 逐 key 具權裁適；不削分母 |
| HO-07（§5.12） | C/H 過時、錯 pin | 真 receipts 生成唯一導航；歷史保 | recorder／原 Writer | §6、附件 B | 新 C/H 由真結果生成；不手填 PASS |
| HO-08（§5.13） | R16 真必要缺件 | 既有 VERIFY／Native／外部合格身份優先；四負控 | 原 Source／Reader／Policy／Owner | §1.5、§3.9 | 真 principal＋同候選 verdict；否則 HOLD |
| HO-09 | S1–8 已定位；父源／10 細規／ABI／Audit／FDA raw 未全具 | 只當期必要；精確恢復 | 原 Domain／FDA／Port Reader | §2、§4.4 | 原 Owner 補件；合法兄弟續 |
| HO-10 | 完整逐案帳仍缺 | 原 exact ID、真合法 baseline | 各 Domain Owner | §3.1、§4.4 | 逐 Case ledger；不以摘要充 |
| HO-11（§5.11） | A6-02 已申報；信任鏈／33 freeze／ACL 未全證 | 原有效證承接，差額才重驗 | 原簽署者／Owner | §4.5、§6 | 原 sign-before bytes／公鑰／canonicalization |
| HO-12 | attempts／UNKNOWN／E7 未併 | 原帳、真 scope；舊窗不重放 | 原 Owner | §1.7 | 原 ledger 核實；不造餘額 |
| HO-13 | Git 發布成功；散布權／清冊未全核 | 合法增量、去敏投影 | 原散布權人 | §6 | 原權位核；不重發 R83 |
| HO-14 | W1 原包未具 | 先定位原 W1、不提前 effect | 原 W1 Writer／Reader | §3.8 | 真讀回＋四 Ready；否則 NOT_ADMITTED |
| HO-15 | 無 PR／Actions／check-run | 不新增強制 CI／PR；原要求才取 | 原 Repo Owner | §6 | 原實際要求；不虛構 |
| HO-16 | 遠端已核 `f11d26a`；Host 未實跑 | 只核受影 callable／raw | 原 Host Owner | §4.2、§4.6 | 現地真跑；本輪未連線 |
| HO-17 | A5_D1_D5 公開原件缺 | 不代簽；保候選 | 原 A5 Owner | §4.5 | 原收據；否則 HOLD |

**J1 §5.9／§5.14／§5.15：** §5.9 B1 缺件 → §2.1；§5.14 18 類 1388 → §4.4；§5.15 共同根因（真合同失真、核證缺判別力、活動基準未裁適）→ §2 各卡反證、§3.2、§3.6。原 `HO-*` 只是交接索引，不是新治理 ID。

#### 4.3.2 J2 RC01–10

| 原 RC | 收斂處分（取代舊 blanket 工具退出診斷） | 落點 |
|---|---|---|
| RC01 舊依賴／錯導航 | 保成熟 Envelope／三車道；真非必要硬邊才退出；本檔唯一活動候選 | §1.6、§6 |
| RC02 簽署／REPIN | OpenSSH 可選；原信任鏈／業務 scope；歷史不覆寫 | §1.3、§4.5 |
| RC03 R16 | 保原真權位；既有合格能力優先；舊 Windows 方式不復活 | §1.5、§3.9 |
| RC04 B1 | 保 F02；F01／F03／F04／F05、真 baseline 及原 EDGE/SEC | §2.1 |
| RC05 B2／B3 | 18 collision 已修；真 qualifier／requiredness／Oracle／真入站／R12 | §2.2–2.3 |
| RC06 B4 | 九 ADAPT 可判別並行；真四證／AUTH；不常數 ACCEPT | §2.4 |
| RC07 B5／B6 | 兩 Slot 完整、typed 成果承接；真必要資格／ABI／Exit | §2.5–2.6 |
| RC08 B7／B8 | B4 hold／refs 修補承接；獨立 Expected、真多記錄／POST／B8 控制 | §2.7–2.8 |
| RC09 交易／R12 | 精確原 scope、同候選／A5／權位、short write／readback／index 修 | §1.3、§2.3 |
| RC10 C/H／LOOP | HANDOFF 已發布但舊證據與全外部誤判；更新唯一入口；原累計額度 | §3.7、§4.4、§6 |

#### 4.3.3 J2 H1–H17

| 原 H | 原待決及最小 Resume（不另造 CR ID） | 落點 |
|---|---|---|
| H1／H2 | 原 P/D 正式採納與 D1–D5 受界差額以原收據判；r5／SΔ／D6 有效差額直接合流本版＋薄 PROMPT，原具權採納 | §0.3、§4.5、§6 |
| H3 | A6-02 repin 已申報；原可信驗章／122 vs 124／2 composite／54 refusal 原簽署者 | §4.5 |
| H4 | 原 R16 真權責、獨立 Expected、最新同候選、現地四負控；撤回舊 Windows 方式 | §3.9 |
| H5 | F01 五 locator／BASE-017 ratification，原 Repo／Source | §2.1 |
| H6 | 五 Kernel 十細規／FDA 原 Oracle，原 Domain／FDA Reader | §2.1 |
| H7 | A01–16 原 Audit 或具權等價，原 Source／W0 Reader | §2.8、§3.6 |
| H8 | DOC14、6 FDA artifact、當期必要 ABI／物理／63 欄，Port 雙端／Host／Policy | §2.6 |
| H9 | 54 requiredness、2 composite、34 route／6 E00，S2／R17 | §2.2 |
| H10 | B3 275 未 Ready、11 Child 真 Oracle、R12，原 Source／PH00 Reader | §2.3、§4.4 |
| H11 | 46 deferred EWI 與 5 FUO 及 parity 原適用，原 EWI／Owner | §2.5、§2.7 |
| H12 | W1 自身原包／OriginalWave／四 Ready／真 Reader | §3.8 |
| H13 | 原 278 baseline 缺的當期 Case；各 Domain Owner 具合法 POS | §2、§3.6 |
| H14 | 原 69 source 缺，原 raw／locator／rights、Source Owner | §2、§4.4 |
| H15 | 真 guard raw、合法 read 對照、spy，FDA Reader | §2.1 |
| H16 | 原 15 requires 全 mandatory、真雙端 Reader | §1.4、§3.5 |
| H17 | BASE-018 真 allowlist 後單臂，原 Repo Owner | §2.1 |

**J2 §10 其餘索引：** `CR_OPEN-002` → §1.6／§6 選型與原具權；`-003` → §2.1–2.3；`-004` → §2.4–2.8；`-005` → §1.3／§3.7／§6；僅 `-001` 是原歷史 CR。`MISSING-001` 原件／DOC／Kernel／FDA／Audit／W1 → §2、§3.8；`-002` 採納／R12／REPIN → §4.5；`-003` 原安全簽署與權位 → §1.3（OpenSSH 非必要，不強制產 `.sig`）；`-004` R16 raw／真隔離 → §3.9；`-005` ledger／attempts／LastGood／原接受 → §1.7、§4.4；`UNVERIFIED-006` Host／散布／manifest → §4.6；`-007` PR／Run 及獨立命名 B0 交接原件 → 本檔以 R72＋Round10＋M0 承接，不作假 Gate。

#### 4.3.4 原 18 類歷史 HOLD（合計 1,388，不是當期必做數）

| 原 reason（去 `HOLD_`） | Case | 當期解法／原 H | 落點 |
|---|---:|---|---|
| `R12_NO_NEW_AUTHORISATION` | 752 | R12 三前置；按新 scope 重分類，不全 PASS | §2.3、§4.4 |
| `BASELINE_NOT_VALID` | 278 | 先具權合法 POS、各 Domain Oracle | §2、§3.6 |
| `ABI_UNBOUND` | 73 | DOC14／雙端具權替代；必要欄真欄級 | §2.6 |
| `SOURCE_UNBOUND` | 69 | 原 raw／pin／span／權位 | §2、§4.4 |
| `FIXTURE_CONSTRUCTED` | 63 | 合法原值；fixture 不冒 product | §2.6 |
| `ORACLE_UNBOUND` | 57 | 原領域／Reader 真 Expected | §2、§3.2 |
| `UNCLASSIFIED` | 34 | 原 route 權威 | §2.2 |
| `ORIGINAL_AUDIT_ABSENT` | 16 | 原 S8 或具權等價 | §2.8 |
| `ORIGINAL_ARTEFACT_ABSENT` | 12 | FDA／Port 後波裁適或真 artifact | §2.1、§2.6 |
| `ORACLE_B2F05` | 6 | 8 E00 中真 6 unresolved 精確查 | §2.2 |
| `PARITY_NOT_CLAIMED` | 6 | 當期真 scope／原相容 | §2.6 |
| `TARGET_UNRESOLVED` | 5 | 具名 locator | §2.1 |
| `FUO_NOT_QUALIFIED` | 5 | `EXPECTED_NOT_OBSERVED` 保原後波 | §2.7 |
| `DENY_INVARIANT_CONSTANT` | 4 | 真 guard＋合法 read 對照、零 transport | §2.1 |
| `REQUIRES_INCOMPLETE` | 3 | 原 15 條真接收 | §1.4 |
| `CANDIDATE_NOT_RATIFIED` | 2 | 同候選原 Owner locator 採納 | §2.1 |
| `COMPOSITE_TRUNCATED_IN_SOURCE` | 2 | Q1 658／662 完整原值 | §2.2 |
| `CONSTRUCTIVE_NEG` | 1 | BASE-018 合法 allowlist＋真單變異 | §2.1 |
| **合計** | **1,388** | 不宣全數當期必要，也不全改 PASS | — |

同一 Unit 多原因／同一 Case 多證據不重複計數；每項 exact original ID、原權威與真 FirstFail 可逆。

#### 4.3.5 E4 N1–13／E5 N1–7

| 原 ID | 最小修補／處分 | 受影核證終點 |
|---|---|---|
| E4 N1 | preflight 排除宣告核清，修新 manifest，不改舊 freeze | 實際成員／排除對帳 |
| E4 N2 | 原 B2 carrier locator 修正 | source raw／identity 同候選 |
| E4 N3 | `source_bound` 不由 verdict 反推 | 真獨立 source verification |
| E4 N4／E5 N6 | 12 筆 BASE 構造性 PASS 保舊 observed；受影新結果 supersede | 原 CaseID、合法 baseline、單變異、真 callable／FirstFail；基線仍缺保 HOLD |
| E4 N5 | B5 8 E00 固定 literal／空 `legal_pairs` 改原真 transition predicate | 真合法狀態及非法轉換 |
| E4 N6 | B7 STALE 負例建立原真合法 Handoff baseline | 只變異原失效欄、真拒 |
| E4 N7 | 76 Unit POS HOLD／NEG PASS，依原特異 NEG 是否獨立合法判斷 | 不全撤、不假 PASS；缺必要基線的 NEG HOLD |
| E4 N8 | receiver tally 已修部分承接 | 真 receipts 派生摘要，不重做 |
| E4 N9 | 實際 10_CODE／test／input pin 入新候選 | code／test raw SHA 與 run log 同候選 |
| E4 N10 | regex 讀 PAT 方法退役，原生 Git credential helper／GCM | 只經合法安全認證，不搬憑證；無散布權不 push |
| E4 N11 | 自造 principal 表退役 | 真授權原 issuer／scope／epoch／Reader |
| E4 N12 | 假 `SOURCE_BOUND` 死碼定向清除 | 受影測試及真 source result |
| E4 N13 | Checker window 不可讀，依法提供不含秘密的核證 | 真權位收據／時效可獨立核 |
| E5 N1 | evidence_digest 與 raw manifest SHA 分名 | 重算原規則及 raw bytes，不互換 |
| E5 N2 | 承接新增 F01 binding，核原 basis／raw／ratification | BASE-017 真具權採納後兩受影案 |
| E5 N3 | FDA guard 真否決，adapter／config／code pin | 真 read／deny，不發金融寫入 |
| E5 N4 | PyPI raw 受網路限制，用原可信離線 metadata／artifact；不盲重試 | 真必要選型資格，缺則 HOLD |
| E5 N5 | A5 pointer disjoint／NO_COUNTERPART／H1 acceptance 只承接實際有效部分 | 原 typed semantics、真 JOIN／Oracle／Consumer |
| E5 N7 | 保 `generated_at`，新增 regeneration provenance | 同 scope 新 allowlist／issuer／time |

#### 4.3.6 R85 受影缺陷／交接報告 F-08–14

| 原項 | 真現況 | r3 處分 | 落點 |
|---|---|---|---|
| R85 POST 舊 pin | `B7_EXACT_SET_V3_POST.json` 綁 B6v2／B7v4 | 由真 current 重生成 POST；產品未變不升版 | §2.7、§3.5 |
| R85 `b7_exact_set_v3.py` 假綠 | owner marker substring、resume length≥8、Slot 雙側容錯、Actual 算 pins 等 | 六假綠逐項加嚴；strict multiset；真 B8 入口 | §2.7、§3.6 |
| R85 `dmp_commit.py` | L66 scope substring、L113 短寫、L116–131 readback 不等仍切 index | 精確 scope、完整寫入、失敗先拒保 current | §1.3 |
| B4 九 ADAPT | 真路徑 0、func／phys false、B6／B7 假接收 | 真四證；B4 自身 physical；不強改 KEEP | §2.4 |
| B5 nested／digest | `detail.b7_mandatory` 裸 key、digest null、FHS-EXIT license 未具 | 當期 qualified 嚴格；digest 由外部 receipt；未具不 enable | §2.5 |
| B6 63 欄 | `payload=[port,field]` 是身份非型別；DOC14 canonical 缺 | 原 schema／雙端等價；不猜型；缺即 `ABI_UNBOUND` | §2.6 |
| F-08／F-09 | B4 文字 9 kind vs JSON 8；B5 文字 6 vs JSON 5 | 以原 JSON 為準，摘要定向修訂 | §2.4–2.5 |
| F-10／F-11／F-12／F-13／F-14 | 20 ROUTE drift／R12／FDA 常數案／B0 source_manifest UNVERIFIED／產品語義 A5 | 各交原 Owner；只停受影 | §2.2、§2.1、§4.4、§3.9 |

### 4.4 具名 HOLD／Owner／Resume

| 項 | 只停什麼 | Owner | 最小 Resume |
|---|---|---|---|
| `F01/D-1` | BASE-009／017 三 declared locator；11 個無身份 POS | Repo／Source Owner | 逐 target 核 namespace／root／path／commit／blob／raw／用途／接收權；具身份重讀並重跑受影 11 POS |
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
| `W1` | 自身原包／四 Ready／HardPred／ABI／Reader | 原 W1 Writer／Reader | 先定位原包；真讀回與自身准入；不提前 effect |
| `REPO_HEAD` | 不再是 HOLD：r4 已 `git ls-remote` 實查 `f11d26af…bc68` 並以固定 HEAD 重算五產品 5/5（§4.1／§4.2／§4.6）；R86 文件波後 main 已前進至 `5192f6a8…38f1`（只增 86 文件目錄，產品 bytes 未變） | 原 Repo Owner／合法發布權 | 開工時仍須依 §5.2 第 3 步重核當期 HEAD 與 change cone；不把 r4 錨或 R86 HEAD 當現時產品權利 |

### 4.5 採納與發布狀態（文件 scope）

| 項 | 實際 | r4 處分 |
|---|---|---|
| r2 文件 A5 | `A5-B1MP-R2-20261130-01`／PASS／81 checks | 只屬 r2；不延伸 r4 |
| r2 文件 A6 | `A6-B1MP-R2-20261130-01`／`ADOPT_DOCUMENT_BOUNDED` | 只屬 r2 文件 scope；r4 已另立新收據 |
| r2 核心 digest | `36bded0cb0c0c9daac956ff4d8569efca440d692c13fd1b1a925b4839a90cd97` | 歷史；本檔不沿用 |
| A6-02 repin | 原 pin `6c6b2d47…da7ef`；actual `3f4f8bc9…a9ee49`（87,073B）；124 moved／40 HOLD／164 rows | 承接申報；原 sign-before bytes／公鑰／canonicalization 未具；不批量改 PASS |
| A6-03 | 90 受界 in-memory；220 POINTER HOLD | 不代全 365／COMMIT；R12 另三前置 |
| A6-D1D5 | 設計方向、16 structural checks；排除產品 A6／R16／世界效果／5 COMMIT／F01／F03/F04 Oracle | 只作方向；未採原義仍用原有效值 |
| R84 DECISION／R85 STATUS_R4 | 撤回舊 Windows 部署；Envelope／三車道可用；OpenSSH 6/6 throwaway、真 key locked | 保設計方向；不恢復撤回部署、不新設服務 |
| SΔ | 無新 A5／A6；只是補編候選 | 不把「文件已產出」標 ACTIVE |
| **r4 文件 A5**（歷史） | `A5-B1MP-R4-20261203-01`／PASS／100 checks／`d888691a…e7cc` | 只屬 r4；不延伸 r5 |
| **r5 文件 A5** | `A5-B1MP-R5-20261203-01`／PASS／同一 deterministic file oracle 判準未改（4 項版本／收據常數為 presence 檢查，r5 身份另由 6 項終審檢查證明）／scope `EXACT_SET_FIELD_LINKAGE_A5A6_DELIVERY` | 只證文件 exact-set／欄位鏈／交付；不是產品 A5、不是 R16 |
| **r4 文件 A6**（歷史） | `A6-B1MP-R4-20261203-01`／`ADOPT_DOCUMENT_BOUNDED`／`d888691a…e7cc` | 只屬 r4 |
| **r5 文件 A6** | `A6-B1MP-R5-20261203-01`／`ADOPT_DOCUMENT_BOUNDED`／scope `B1-MP_DOCUMENT_AND_HERMES_NAVIGATION` | 文件主用＋HERMES 可執行施工宣達；不代產品 A6／Grant／R16 |
| **r5 核心候選** | 本檔 bytes／raw SHA-256 由同目錄 `MANIFEST.sha256`、`A5_RESULTS.json.candidate_sha256`、`PUBLISH_RECEIPT.json` 三處獨立記錄（正文不自嵌自身 hash）；A5／A6 綁同候選 | 任何語義改動須重新核受影候選及相應採納 |
| **本檔 r3** | `SUPERSEDED_CANDIDATE`（`aca5cd68…e2f1`） | 保留原 bytes；不再主用、不刪 |

**發布：** 本次以原具權指定 Repo 作合法去敏增量，實際 commit／path／raw SHA／readback 見同目錄 `PUBLISH_RECEIPT.json` 與附件 B；`LOCAL_ONLY` 原值、原 maps、秘密及受限金融資料未上推。r2 歷史投影 `a5188d69…`、`00cc04a0…`、`ef02aac8…` 只作歷史。發布成功不代產品接受，也不改產品 current／LastGood。

### 4.6 本輪核證上限與真缺口

| 項 | 本輪狀態 | 影響 | 恢復 |
|---|---|---|---|
| 網路／遠端 HEAD | `git ls-remote` 成功；`main=f11d26af…bc68`；固定 HEAD 實算五產品 5/5 | 已核 r4 編製時最新；不把固定錨當產品權利 | 發布後再核遠端新 commit／raw readback；見 `PUBLISH_RECEIPT.json` |
| Windows Host／真 callable | 未進入、未實跑 | B1 EDGE/SEC 9、B6 OFF、B7 六假綠、B8 真控制未在真 Host 驗 | HERMES 在原 W 真跑 |
| S1–S8 全 raw | 全文 hash／bytes 與 Unit 計數已實算；逐案語義未全量重讀 | 不宣逐案重驗；依原 pin 與既有定位 | 按需回開精確 §節 |
| 原簽章／公鑰／R16 | 未取得、未驗 | A6-02、A6-03、R16 仍 HOLD | 原簽署者／Reader 具權 |
| 原 Oracle／DOC14／A01–16 原文 | 部分未具 | 相關 Case 只 typed missing／HOLD | 原 Domain／Port／W0 Reader |
| 產品 A5/A6 | 未執行 | 不得宣 ACCEPTED | 原分離 Checker＋issuer |
| W1 原包 | 未取得 | W1_NOT_ADMITTED | 原 W1 Writer／Reader |
| 文件 A5／A6 | 已完成；見 §4.5、附件 B | 只覆蓋文件與導航 | 不改產品 |

**不假造：** 不以本檔 A5、原歷史 PASS、五 draft 存在、B7 437/453、R85 簽收據、CI 綠、OpenSSH 6/6 或 SHA 5/5 代替產品正式接受。

## 5｜HERMES 續工入口

> 本章是 HERMES 的入口摘要，不是第二份合同。施工細節回 §2；驗收回 §3；未決回 §4。配套薄 PROMPT 是唯一外部啟動檔，與本章一致。

### 5.1 Goal

依本檔（文件主用；A6 scope `B1-MP_DOCUMENT_AND_HERMES_NAVIGATION`）承接原 B0 r34 已接受 scope 與 R85 未受影成果，完成原 B1–B8 當期所有剩餘必要產品成果、真實驗跑、原差額閉合、原獨立接受、真 Consumer、W0 CLOSEOUT／HANDOFF，並完成 W1 真讀回與自身准入。PH01 唯一 MVP；`FIN_ORDER=DENY`。

### 5.2 啟動前必核（一次，不是全域 Gate）

1. 核本檔實際版本／SHA-256／A6 `A6-B1MP-R5-20261203-01`；文件主用已成立，但產品 active 仍是 B1–B3 r7、B4–B8 r4、B0 r34。
2. 核原 active：B1–B3 r7、B4–B8 r4、B0 r34；不以本檔文件 hash 冒產品 candidate。
3. 核當期 rights／epoch／Host／Repo／OutputRoot／Reader／Consumer／在途／attempts；缺權只停受影。
4. 核 B0 不重跑；B3 R-12 未解只做合法 DEV／fixture／receiver。
5. 核 `FIN_ORDER=DENY`；B1 live submit／replace／cancel 永 DENY；B6 `broker_live_submit` 永 DENY。
6. 查既有可信 Owner Envelope 或原生等價：有效且 scope 足夠則沿用；確需新授才集中、有界、一次性由本人處理。

### 5.3 T1–T4 與施工順序

| TODO | 入口 | 退出 |
|---|---|---|
| T1 核收／裁適／授權 | §0.4、§1.5、§4 | 原有效基準及具名 N/D/U；缺件只停相依 |
| T2 B1–B3 | §2.1–2.3 | 真 RepoReadSet／ToolReadSet、真 Ledger、原受影 receipts；R12 依原恢復 |
| T3 B4–B8 | §2.4–2.8 | 真 FIT／AUTH、必要 Wheel、Exit／ABI、TT、B8 五控制；受影才各自 COMMIT |
| T4 接受／W0／W1／發布 | §3、§6 | 最新同候選 R16、七件、W1 讀回與自身准入、合法 C/H；否則 PARTIAL＋Resume |

```text
核當期原證／真准入
  → 選原 BID／Op／Unit／Case（§2 → 原 S §04–06）
  → 獨立 Expected（先於 observed）
  → 直接實作原 Op（既有 callable／薄修補，不新平台）
  → 真合法 POS＋原特異 NEG
  → first_fail／root cause／受影 scope
  → 原額度內最小修補（同根因最多 2 次）
  → 受影重驗
  → 真 Consumer／原 Reader／獨立核證
  → 接受退出或具名 HOLD／PARK
```

**平行：** B1／B2 可並行；B4／B5 各自真 requires 具備即可推進；B4 與 R16 能力調查並行；B8 與 T3 並行；不新增 B1→B2、B1→B3 或全批集體門。首切片依 §1.9，不以首切片代完整分母。

### 5.4 硬邊界

| 項 | 規則 |
|---|---|
| B0 | 不重跑 137／100；只承接原 scope；新 delta 才回原受影 |
| B3 | R-12 未解不真 JOIN／CHILD／ROUTE／COMMIT；只 DEV／fixture／receiver |
| 產品 WriteSet | B1／B2／B8 `[]`；B3–B7 準備 `[]`；只有各自 COMMIT 一檔 |
| COMMIT | 原 Writer／OutputRoot／containment／ACL／獨占建立／同候選 input digest／`preimage=ABSENT` 六條件；短寫與 readback 失敗先拒 |
| 既有檔 | 不 overwrite／delete／盲重入；先 reconcile pre／post／rights／sha |
| 秘密 | 不讀入模型、不進文件／Repo／stdout；只走原受信安全通道 |
| 散布 | `LOCAL_ONLY` 不外傳；公開只放合法去敏投影 |
| 接受 | 作者自驗≠A5；文件 A5≠產品 A5；A6≠R16；真 Consumer 才算閉合 |
| 世界效果 | `FIN_ORDER=DENY` 永不變；不恢復已撤回部署；不提前 W1 effect |

### 5.5 停止與修補

依 §1.7。要點：普通 BUG 自治，同根因最多 2 次實質不同修補；暫態 READ 最多額外 1 次；UNKNOWN 先 reconcile；原 SPEC 欠定交原 Owner；外部權利／Reader／ABI 缺只停相依；同根因額度盡且無合法 delta 即 `PARK_UNTIL_DELTA`；非當期進階由原 Owner 具名裁決。

### 5.6 驗收與結案

1. 依 §3 的唯一 AcceptanceBasis、雙來源、五維、逐 BID 矩陣。
2. 每案留 §3.5 的最小證據 tuple；未知留 typed missing。
3. 原 Reader／R16 未綁不簽；真 Consumer 同 tuple 接收才算閉合。
4. W0 七件缺一即 `W0_PARTIAL/HOLD`；W1 自身四 Ready／HardPred／ABI／Reader 另判。
5. 真完成才在同一 W0-MP 成熟；不造第二份 W0M PD。
6. 真接受或具名 HOLD／PARK 即停；不以文件完成、Goal done、Kanban done、exit 0、fixture 綠、coverage 高、歷史 PASS、公開投影或聊天 ACK 代產品完成。

## 6｜交付、版本切換與停止

### 6.1 交付形態

| 類 | 檔案 | 用途 |
|---|---|---|
| 單一正文 | `SST_PLP_PH01_W0_B1-MP_單一MD_2026-12-03_r5_HERMES_FINAL.md` | HERMES 唯一完整施工主包 |
| 薄 PROMPT | `SST_PLP_PH01_W0_B1-MP_r5_啟動續工薄PROMPT.md` | 唯一外部啟動／續工入口 |
| 證據附件 A | `SST_PLP_PH01_W0_B1-MP_r5_證據附件_A_來源與原合同.md` | 來源、身份、原具權、exact 索引 |
| 證據附件 B | `SST_PLP_PH01_W0_B1-MP_r5_證據附件_B_終審修補採納發布.md` | 問題閉合、A5／A6、發布讀回、限制 |

附件是追溯證據，不是必讀的第二控制包；若附件含必要合同，其可施工實質已回正文。HERMES 正常開工只用正文＋薄 PROMPT，附件與原 S0–8／真證按需回開。

### 6.2 版本切換（只由原具權 Writer 執行）

1. **候選凍結：** 四份 MD 的 bytes／SHA 固定；正文與薄 PROMPT 路徑一致。
2. **文件 A5：** 以獨立 deterministic oracle 從原 S1–S8／r2／W0M 導 Expected，對本檔 r5 執行 exact-set／欄位鏈／交付檢查（判準與 r4 相同）；結果見 `A5_VERDICT.md`／`A5_RESULTS.json`。
3. **文件 A6：** 本次使用者明示委派作文件級定案與必要發布；A6 `A6-B1MP-R5-20261203-01` 只覆蓋 `B1-MP_DOCUMENT_AND_HERMES_NAVIGATION`；r4 的 `A6-B1MP-R4-20261203-01` 只覆蓋 r4 候選。
4. **文件入口切換：** 以 Wc 的 `00_唯一入口_主用_20261203_r5.md` 作本次交付唯一入口（r4 入口轉歷史）；HERMES 薄 PROMPT 指向本檔 r5；K 原歷史入口保持唯讀、未改寫；REPO 為去敏鏡像。
5. **在途 reconcile：** 本次不觸產品交易；原產品在途／UNKNOWN／pre／post／rights／index 由 HERMES 原權位核，不因文件切換而重置。
6. **讀回：** 本地以 UTF-8 嚴格解碼／SHA-256；REPO 以固定 commit／raw URL 重算，見 §6.4 與附件 B。

**邊界：** 文件主用已切到 r4；產品 active 未切、產品 A5/A6/R16 未執行。原不相依合法 READ／DEV／普通 BUG 可續工；衝突效果停，不全域 HOLD。

### 6.3 歷史處分

| 原資產 | r4 處分 |
|---|---|
| r2 單一 MD 及其 13 檔 digest／ZIP | 歷史；不刪、不改簽章；其 A5/A6 只屬 r2 |
| 工程方案 r5 | 設計來源；實質已合流；不列 HERMES 常態入口 |
| 升級藍圖 | 設計來源；不列 HERMES 常態入口 |
| SΔ | 補編候選與索引；未受影原義仍用原有效值 |
| DMP r6 | 已有有效差額承接；其 r7 派生建議由本版取代；原收據不刪 |
| r3 候選（`aca5cd68…e2f1`） | `SUPERSEDED_CANDIDATE`；保留原 bytes；不再主用 |
| r4 定案 | 文件主用；A5/A6 同候選；產品 effect 不變 |
| 舊 DMP r1–5／舊 prompt／舊控制包 | 依原受影回開；不作並行活動指令 |
| B0／S1–S8 原規格 | 原主權；不刪、不改、不重簽 |

### 6.4 發布（本次文件 scope 已執行；產品另權）

1. 已核可散布 scope、可信本機 Git 認證（不讀／印秘密）、remote／ref、受控 worktree、staged diff 及本次文件發布授權。
2. 只發布具權可散布的實作／測試／產品與證據投影；不上推 `LOCAL_ONLY`、私有 raw、秘密或受限金融資料；既公開不等自動有權。
3. 合法增量 fast-forward 或原 PR；不 force／reset、不覆寫他人、不刪歷史；沒有真新內容不重發。
4. 本次實際 commit／tree／blob／raw SHA／readback 見同目錄 `PUBLISH_RECEIPT.json` 與附件 B；未在同一 commit 自寫自身 hash；UNKNOWN push 先 reconcile。
5. 發布成功不代產品接受；發布失敗不造接受。

### 6.5 停止點

本檔是 r5 **文件定案**（A5／A6 已完成；相對 r4 只修導航／版本自指，合同零變更），交付即停：不啟動 HERMES、不執行產品施工、不切產品活動入口、不代發產品 A5／A6／Grant／R16、不宣 W0 已結案、不宣 W1 已准入。`FIN_ORDER=DENY` 不變。

**最後一句：** 任何「B1_ACCEPTED／B2_ACCEPTED／B3_ACCEPTED／W0_COMPLETE／PH01 MVP／PRODUCT READY／PRODUCT ACCEPTED／W1_ADMITTED」均未由本檔成立；只有原真施工、真 Reader、真 Consumer、原獨立接受、W0 七件與 W1 自身准入成立後，才可另行宣達。
