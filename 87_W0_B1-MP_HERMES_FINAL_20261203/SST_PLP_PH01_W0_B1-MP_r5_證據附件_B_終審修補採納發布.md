# SST_PLP_PH01_W0_B1-MP r5｜證據附件 B：終審、修補、採納與發布

> 配套正文：`SST_PLP_PH01_W0_B1-MP_單一MD_2026-12-03_r5_HERMES_FINAL.md`（`d95604c7…590bf3`）  
> 前版：r4 `d888691a…e7cc`（已受界採納；r5 合同逐字不變）  
> 法位：追溯附件；不是第二控制包、不是新 A5、不是產品接受。  
> `W0_PARTIAL`／`W1_NOT_ADMITTED`／`FIN_ORDER=DENY`

## B.1 本輪做法（可重跑）

| 步 | 實作 |
|---|---|
| 1 核收 | Kc `C:\Users\user\Downloads\FHS-5` 不含新版 B1-MP 正文（只有 W1_B0-MP 系列）；依委派 MP §1.1 從 R86 固定 commit 取得 r4 正文與證據，落在 Wc 新目錄 |
| 2 身份 | r4 正文 5 個獨立副本（Wc、readonly clone、raw_final×3、raw_readback）byte-identical = `d888691a…e7cc` |
| 3 來源 | 以宣告 hash 在 K 內逐一解析 19 個 pin：**19/19 命中**（r2／D6／M0 已移入 `OLD/`，路徑搬移不改身份） |
| 4 產品 | R85 `products/` 5 檔 raw SHA 與正文逐字相符（5/5） |
| 5 判定 | r4 oracle 判準未改（只改 11 行來源路徑常數）重跑 → 100/100；另建 `hermes_final_review.py` 獨立複核 → 63/63 |
| 6 反證 | 10 個變異副本全部被拒（其中 3 個只有第二層抓到） |
| 7 修補 | 只修真問題（§B.2／§B.3），共 15 hunks、+27／−24 行；32 Op 卡與關鍵章節逐字未動 |
| 8 採納 | `A6-B1MP-R5-20261203-01`／`ADOPT_DOCUMENT_BOUNDED`／文件 scope |
| 9 發布 | 增量 commit ＋ git 物件與 raw 雙讀回，見 §B.8 |

## B.2 正文修補：3 類真問題（其餘 22 處為版本／收據一致性）

| # | 位置 | 前（r4） | 後（r5） | 為何是真問題 |
|---|---|---|---|---|
| P1 | §4.4 HOLD 表 `REPO_HEAD` | 「本輪無法連線核最新 HEAD」 | 「不再是 HOLD：r4 已 `git ls-remote` 實查 `f11d26a…` 並重算五產品 5/5；R86 後 main 已前進 `5192f6a…`，只增 86 文件目錄」 | 同一份文件 §4.1／§4.2／§4.6／§0.8 C12 都說已實查，§4.4 卻列為「無法連線」的 HOLD；施工者會照 HOLD 表寫出假 HOLD |
| P2 | §4.5 「核心候選」列 | 「本檔 bytes／SHA-256 見 §6.1 與附件 B」 | 「由 `MANIFEST.sha256`、`A5_RESULTS.json.candidate_sha256`、`PUBLISH_RECEIPT.json` 三處獨立記錄」 | §6.1 只有檔名表，沒有 hash；指針落空，讀者無從核對 |
| P3 | §1.5、§1.10 | 「（r3 收斂）」「r3 不派生大型 DMP r7」 | 「（本版收斂）」「本版不派生…」 | 本版是 r5；§4.5 又寫「本檔 r3 = SUPERSEDED_CANDIDATE」，同一 `r3` 字樣同時代表「被取代的候選」與「現行規則」，語義衝突 |

**P3 的邊界：** 32 張 Op 卡的「`r3 受影合同`」欄名 **不改**。理由：該欄是 r3 引入、r4／r5 原樣承接的合同欄，改名會使 r4 的 A5 判準（以該欄名定位 32 欄內容）失效，屬於「為使新候選通過而修改判準」的反模式。r5 改為在 §2 前言明確界定「這是欄名，不是版本號」，並由 `hermes_final_review.py` 檢查 32 處一字未動。

其餘 22 處：版本字樣（r4→r5）、A5／A6 收據 ID、前版鏈、§0.8 新增 C15（記錄本次三類修補）、四份交付檔名、唯一入口名。全部屬身份／導航，無合同語義。

## B.3 證據層修補（正文未動）

| # | 位置 | 缺陷 | 處分 |
|---|---|---|---|
| E1 | r4 附件 A §A.1「MP」列 | 把 GPT WORK MP（27,723／`3af4ecda…`）標成「本次委派 MP」 | r5 附件 A 分列：委派 MP 37,197／`706a6382…`；GPT WORK 列為歷史 |
| E2 | r4 附件 A §A.1 核收限界 | 「只實算 BP／r2／P5／SΔ／D6／MP，其餘沿用申報值」與正文 §4.1「本輪實算相符」矛盾，且低估已核範圍 | 改為「19／19 hash 命中＋未做逐案語義重讀」的精確限界 |
| E3 | r4 `PUBLISH_RECEIPT.json` | PROMPT／附件 B 的 `local_sha256` 記的是**改稿前**值（`bb530d9b…`／`a945dec6…`），與 `raw_sha256`（`0d2a9146…`／`e763e40b…`）不一致 | r5 收據對每個檔案同時記 local／remote 並逐一讀回；不再混用兩個時刻的值 |

E3 的來源已用 git 物件確認：`f777341` 的 PROMPT blob = `d1c343f5…`（`bb530d9b…`），`8ec1c53`／`5192f6a` 的 PROMPT blob = `a98ac0ce…`（`0d2a9146…`）；正文 blob 三個 commit 都是 `3aa2a510…`（`d888691a…`）。因此正文 pin 穩定，缺陷只在收據的 local 欄。

## B.4 Q1–Q6 終審結果

| 組 | 檢查 | 結果 | 具體依據 |
|---|---|---|---|
| Q1 原義、完整性、內部衝突 | 32 Op × 11 欄、分母、17 邊、12 域、四 Ready、五 COMMIT、18 HOLD；內部矛盾 | **PASS（修 3 後）** | 32/32 卡齊 11 欄＋受影合同；2,165／4,447、183＋126、120＋63＋126、1,388、440＋513＋378＋54 全可重算；修前有 3 處矛盾（§B.2） |
| Q2 鏈路、阻斷、全問題覆蓋 | 15 requires 的 producer→consumer mandatory、2 observes 未硬化、首切片、六活動 HOLD | **PASS** | 17 列逐列對 producer／consumer／type／mandatory；下游卡與 §3.5 均承載 mandatory；observes 明示不升 hard；B8 回原 Writer 下一交易；六缺件具名 Owner／Resume（正文 §4.4） |
| Q3 過重治理、Native-first | 是否新增 registry／queue／gate／平台；是否硬綁施工載體 | **PASS** | 明列「不新增 registry／queue／board DB／權利服務／CI gate／第二 Oracle／第二 Writer／第二 task ledger」；專用 Windows 帳號／排程／提權維持撤回；OpenSSH 可選；T1 明示非全域 Gate |
| Q4 單人 Owner／issuer／交易 | 人類 OWNER=1、真 principal 分位、R12、R16、六條件、index 分離、FIN_ORDER | **PASS** | §1.5 11 角色表；§1.3 六條件＋readback 與 index 分離＋`dmp_commit.py` 三缺陷修法；R12 三前置；R16 四負控且不降；`FIN_ORDER=DENY` 全文一致 |
| Q5 OAEA 可達成性 | 每個 BID 是否有 algorithm／首切片／擴展／權缺；是否有無解循環或假終點 | **PASS（含具名 HOLD）** | 32 卡皆有「算法／首切片／完整擴展／權缺 Stop Resume」；缺件集中於 §4.4 具名 Owner 與最小 Resume；W0 七件誠實 0/7；W1 六條件獨立判 |
| Q6 文件接受與交付 | 同候選核證、採納、唯一入口、發布讀回、claim ceiling | **PASS** | A5 100/100＋63/63、10/10 反證；A6 受界；唯一入口 r5；發布 git＋raw 雙讀回；claim ceiling 明列「不能證明產品已接受／W0 完成」 |

**未解決但已具名（非文件缺陷）：** 原 Oracle／DOC14／A01–16 原文、A6-02 信任鏈、R16 真 principal、W1 原包——皆屬外部權位或原件，正文 §4.4 已逐項給 Owner 與 Resume；本輪不猜、不代簽。

## B.5 承接的未受影真證（不重做）

| 真證 | 值 | 承接方式 |
|---|---|---|
| B0 r34／Round10 | `c1f852cd…4014a` ACCEPT／0 blocking／13/13／167/167／100 relocation／三端 2/2 | 只承接原 scope；不重跑 |
| B1 F02 | 23/23 FABRIC；`765df628…09a` | 未受影不重跑；BASE-018 另臂 |
| R85 五產品 | B3v2／B4v4／B5v6／B6v3／B7v5，raw SHA 5/5 相符 | 工程實物；非接受 |
| A6-02 repin | `3f4f8bc9…a9ee49`／87,073B／124 moved／40 HOLD／164 rows | 承接申報；信任鏈未具不重簽 |
| A6-03 | 90 受界 in-memory；220 POINTER HOLD | 不代 365／COMMIT |
| A6-D1D5 | 16 structural checks／設計方向 | 不代產品 A6／R16／5 COMMIT |

## B.6 全部已知問題的落點

J1 §5.1–5.15／§10（`CR_OPEN-001`、HO-02–17）、J2 RC01–10／H1–H17、18 類 1,388 HOLD、E4 N1–13／E5 N1–7／r2 F-08–14、R85 受影缺陷（POST 舊 pin、`b7_exact_set_v3.py` 六假綠、`dmp_commit.py` 三缺陷、B4 九 ADAPT、B5 nested、B6 63 欄、F-08／F-09 kind 文字）：**逐項落點見正文 §4.3.1–§4.3.6**，本附件不重抄、不改寫，避免兩份清單漂移。

## B.7 狀態

| 項 | 值 |
|---|---|
| W0 七件 | 0／7（非無工程成果；B0 受界接受、五 draft 存在） |
| W1 | `W1_NOT_ADMITTED`（自身四 Ready／OriginalWave／EWI／HardPred／ABI／Reader 另判） |
| 產品 A5／A6／R16／Grant | 全部 `NOT_EXECUTED`／未綁／未發 |
| B3 R12 | 三前置未具，只 DEV／fixture／receiver |

## B.8 採納與發布

| 項 | 值 |
|---|---|
| A5 | `A5-B1MP-R5-20261203-01`／100 checks／0 failed；`A5_RESULTS.json` |
| 第二層 | `hermes_final_review.py`／63 checks／0 failed；`HERMES_FINAL_REVIEW.json` |
| 反證 | 10／10 被拒；`A5_NEGATIVE_CONTROLS.json` |
| A6 | `A6-B1MP-R5-20261203-01`／`ADOPT_DOCUMENT_BOUNDED`／`B1-MP_DOCUMENT_AND_HERMES_NAVIGATION` |
| OWNER 宣達 | `A6-B1MP-R5-20261203-02`／`OWNER_DECLARED_MAIN_USE_AND_EXECUTION`／`2026-12-03T12:35+08`；OWNER 原文「直接升格、宣達為『主用 & 授權可執行施工』」；候選不變（`d95604c7…`），故 A5／終審／反證不重簽 |
| 唯一入口 | `00_唯一入口_主用_20261203_r5.md` |
| 發布 | `87_W0_B1-MP_HERMES_FINAL_20261203/`；實際 commit／raw／readback 見 `PUBLISH_RECEIPT.json` |
| 未上推 | `LOCAL_ONLY` 原 maps（`UNIT_CASE_MAP_*`）、B6 126 明細、原 raw、秘密、受限金融資料 |

## B.9 本輪限界（不誇大）

1. 未進 Windows、未執行任何產品 callable／Case／Consumer；產品 A5、R16、Grant 全未執行。
2. 未驗任何歷史簽章（A6-02 公鑰／sign-before bytes 未具）；未重放舊窗口。
3. S1–S8 只做身份與分母重算，未逐案重讀語義（S2 12.5MB、全量約 1,576 萬 bytes）。
4. 未改 K（唯讀）、未動產品 current／LastGood、未改任何已簽 payload。
5. 文件 A5／A6 只覆蓋文件與 HERMES 導航；`W0_PARTIAL`／`W1_NOT_ADMITTED`／`FIN_ORDER=DENY` 不變。
6. r4 的 K 內投影（`知識庫/.../SST_PLP_PH01_W0_B1-MP_CODEX_FINAL_20261203/`）仍指向 r4；K 為唯讀，r5 歸檔需原 K 寫入權，本輪不做。
7. 本宣達（A6-02）只授予「以 r5 為施工合同開工」，**未啟動產品波**：產品 A5／A6／Grant／R16／R12 仍需在原權位下另行成立；`W0_PARTIAL`（0/7）與 `W1_NOT_ADMITTED` 不因宣達改變。

## B.10 停止點

本輪止於「文件定案＋受界採納＋必要去敏發布＋讀回」。不啟動 HERMES 產品施工、不切產品活動入口、不代發產品 A5／A6／Grant／R16、不宣 W0 已結案或 W1 已准入。
