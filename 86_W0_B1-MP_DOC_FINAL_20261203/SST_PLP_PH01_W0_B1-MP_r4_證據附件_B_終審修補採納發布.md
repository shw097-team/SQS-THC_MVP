# SST_PLP_PH01_W0_B1-MP r4｜證據附件 B：終審、修補、採納與發布

> 配套正文：`SST_PLP_PH01_W0_B1-MP_單一MD_2026-12-03_r4_CODEX_FINAL.md`  
> 法位：追溯與執行證據；本附件不是第二控制包、不是產品 A5／A6、不是 R16、不是 Grant。  
> 狀態：`DOCUMENT_ADOPTED_BOUNDED`（限 `B1-MP_DOCUMENT_AND_HERMES_NAVIGATION`）；`W0_PARTIAL`；`W1_NOT_ADMITTED`；`FIN_ORDER=DENY`。

## B.1 方法、工具與界線

| 項 | 實際 |
|---|---|
| 底稿 | GPT WORK 實際候選 `2026-12-03_r3`（152,955 bytes；`aca5cd68baf9987a956b8edb3d86bdb107b215113ac880d5b2440d0e91dde2f1`） |
| 委派 MP | `SST_PLP_PH01_W0_B1-MP_升級_CODEX_MP.md`（27,723 bytes；`3af4ecda56ffaf8465357aa8fbfe3ddf1e8f0c1e0e09d78c86953b6f92c74733`） |
| 設計來源 | 升級藍圖 r1、工程方案 r5、SΔ、DMP r6、r2、J1／J2、原 S1–S8、W0M／ADR／GEN4 |
| 工具 | Python 3.11 stdlib（re／hashlib／json／pathlib／subprocess）、PowerShell、Git；無新框架、無 CI、無外部審查平台 |
| 資料界 | K 唯讀；所有 CODEX 新工件落 Wc；未改 K、未改產品 current／LastGood、未改原產品收據 |
| 網路 | `git ls-remote` 成功；main=`f11d26af…bc68`；固定 HEAD clone 後五產品 raw SHA 5/5 相符 |

## B.2 C1–C4 執行紀錄

| TODO | 實際完成 | 產物／證據 |
|---|---|---|
| C1 核收及定位 | 定位 GPT WORK r3 正文、薄 PROMPT、A/B；讀 MP、BP、r5、J1／J2、r2、SΔ、DMP r6；實算原 S1–S8／上游／產品 pins | §4.1–§4.3、附件 A |
| C2 全面終審及定向修補 | 對 32 卡、11 欄、17 邊、5 COMMIT、12 域、4 Ready、2165／4447、B6 309、1,388 HOLD 等做真檢測；修 B3 保護計數、B7 FUO 命名、r4 狀態／REPO／A5-A6／入口 | §0.8、§2、§4.3 |
| C3 同候選驗收與定案 | A5 100 項 PASS；8 個反證全部被拒；A6 受界成立；四份 MD 凍結 | §4.5、B.6、B.7 |
| C4 合法發布與交付 | 去敏增量推送指定 REPO；固定 commit／raw 讀回；交付四 MD＋A5／A6＋manifest | B.8、B.9、B.11 |

## B.3 Q1–Q6 終審結果

| 檢查 | 結果 | 主要證據／限制 |
|---|---|---|
| Q1 原義、完整性、內部衝突 | PASS（文件層） | 32/32 Op 與 r2 同集合；11 欄＋受影合同齊；2165／4447、17 邊、5 COMMIT、12 域、4 Ready、B6 309 均可回開；B3 保護計數與 B7 FUO 名稱已校正 |
| Q2 鏈路、阻斷與全問題覆蓋 | PASS（文件層） | J1 HO-02–17、J2 RC01–10/H1–17、18 類 1,388、E4 N1–13/E5 N1–7、R85 六組均有處分／落點／Owner／Resume；未假閉真外部 |
| Q3 過重治理與 Native-first | PASS | 無新增大型 DMP／registry／dispatcher／第二 Writer；Envelope／三車道按需；OpenSSH 可選；非必要硬邊只停受影 |
| Q4 單一 Owner、issuer、安全與交易 | PASS（文件層） | 一位 human OWNER；原 effect principal／SoD／Reader／R16 分位保留；A6 只文件；R12／FIN_ORDER 未鬆動 |
| Q5 OAEA 可行性與實質施工 | PASS（設計層） | 每卡有真 InputRef／算法／輸出／Consumer／Oracle／反證／首切片／擴展／Resume；無解外部只停相依；不以文件保證世界效果 |
| Q6 文件接受、交付與真入口 | PASS（文件層） | 同候選 A5／A6；UTF-8／SHA；四 MD 實物；Wc 唯一入口；REPO 去敏鏡像＋raw 讀回 |

**界限：** Q1–Q6 是本輪文件終審，不是產品逐案 A5、不是 R16、不是原 Reader 接受。產品 Case 仍為 `NOT_EXECUTED`／原 HOLD。

## B.4 真問題與定向修補

| # | 真問題 | 根因 | r4 修補 | 受影回歸 |
|---:|---|---|---|---|
| 1 | B3.CHILD 把 B3 11 Protected 與 B4 6 Protected 合寫成「17 Protected」 | r2 歷史摘要混用 B3／B4 分母 | B3 改 `11 Protected`，明列 B4 另 6；不改 Unit／Case | §2.3、§2.9、A5 `b3.kind.protected11`、`b3.no_17_protected` |
| 2 | B7 FUO 卡在 S7 exact key 與 r5 別名間混用 | 原 S7 用 `PH01_*`，r5 用 `FUO-F.*` 別名 | 以 S7 exact key 為主，括號列 r5 等價；避免四個假 key | §2.7、A5 `fuo.exact_keys_all` |
| 3 | r3 仍自稱候選／未採納／未發布，與本次委派終點不符 | GPT WORK 只交候選 | r4 完成 A5／A6、文件主用、Wc 入口、REPO 去敏增量 | §0.3、§0.5、§4.5、§6 |
| 4 | r3 稱 `git ls-remote` 失敗，未核最新 REPO | 編製端網路受限 | r4 實查 main=`f11d26a`；clone 後五產品 5/5；發布後再核新 commit | §4.1、§4.2、B.8 |
| 5 | 舊文件把「文件 A5/A6」與「產品 A5/A6」易混 | 同名不同 scope | r4 每處明列 scope 與排除項；A6 只覆蓋文件／HERMES 導航 | §0.5、§3.9、§4.5 |

**未修：** 原 Oracle／DOC14／A01–16／R16／W1 原包等真外部缺件；不由文件造值，保 HOLD／Resume。

## B.5 全問題覆蓋

| 索引群 | 原數量 | 正文覆蓋 | 判定 |
|---|---:|---|---|
| J1 `CR_OPEN`＋HO-02–17 | 17 | §4.3.1 逐列 | 文件覆蓋 |
| J1 §5.1–5.15 | 15 | §4.3.1 末段分組承接 | 合併同根因 |
| J2 RC01–10 | 10 | §4.3.2 逐列 | 文件覆蓋 |
| J2 H1–H17 | 17 | §4.3.3 16 列（H1／H2 同列） | ID 全覆蓋 |
| 18 類 HOLD | 18 類／1,388 | §4.3.4 18 列 | 合計 1,388 |
| E4 N1–13 | 13 | §4.3.5 | 文件覆蓋 |
| E5 N1–7 | 7 | §4.3.5（N6 與 E4 N4 同列） | 文件覆蓋 |
| R85 受影缺陷 | 6 組 | §4.3.6 | 文件覆蓋 |
| r2 F-08–14 | 7 | §4.3.6（合併根因） | 文件覆蓋 |

**不新增 finding ID、不重置 attempts、不把文件覆蓋當產品 PASS。**

## B.6 文件 A5：獨立 deterministic oracle

| 項 | 值 |
|---|---|
| A5 ID | `A5-B1MP-R4-20261203-01` |
| Scope | `EXACT_SET_FIELD_LINKAGE_A5A6_DELIVERY`（文件） |
| Oracle | `a5_file_oracle.py`（Wc；不 import Maker；Expected 由原 S1–S8／r2／W0M 導出） |
| Checks | 100／100 PASS；0 failed |
| Candidate | r4 正文 bytes／SHA 見 B.9 |
| Negative controls | 8／8 被拒；見 B.6.1 |
| 不是 | 產品 A5、R16、原 Reader 接受 |

### B.6.1 反證清單

| 變異 | 期望 | 實際 |
|---|---|---|
| 刪 `B4.FIT` 整卡 | FAIL | FAIL（`ops.set`） |
| 2,165 改 2,166 | FAIL | FAIL（`denominator.no_2166`） |
| `FIN_ORDER=DENY` 改 ALLOW | FAIL | FAIL（`status.no_fin_allow`） |
| 全量 `W0_PARTIAL` 改 `W0_COMPLETE` | FAIL | FAIL（3 項） |
| 17 邊改 16 requires | FAIL | FAIL（`edges.heading_formula`） |
| B4 受影合同縮成「略」 | FAIL | FAIL（`ops.affected_contract_substantive`） |
| 四 FUO 的 exact key 改錯 | FAIL | FAIL（2 項） |
| A6 ID 改 `A6-MISSING` | FAIL | FAIL（`a6.no_missing_token`） |

## B.7 文件 A6：受界採納

| 項 | 值 |
|---|---|
| A6 ID | `A6-B1MP-R4-20261203-01` |
| Decision | `ADOPT_DOCUMENT_BOUNDED` |
| Scope | `B1-MP_DOCUMENT_AND_HERMES_NAVIGATION` |
| Candidate | r4 正文（同 B.9；A5 同候選） |
| A5 | `A5-B1MP-R4-20261203-01`／PASS／100 checks |
| 授權來源 | 使用者本次明示委派：文件級「主用＋可執行施工」及必要發布；見 MP §0／§4 |
| 記錄者 | CODEX（受委派文件 Writer／記錄者） |
| 生效時間 | `2026-12-03T11:08:32+08:00` |
| 舊版 | r3 `SUPERSEDED_CANDIDATE`；r2 A5/A6 只屬 r2；不刪不改 |
| Fallback | 原產品 active B1–B3 r7、B4–B8 r4、B0 r34；文件衝突時原 SPEC 優先 |
| 排除 | 產品 A5／A6、Grant、R16、B3 R12、金融效果、世界效果、W0_COMPLETE、W1 准入 |

**宣達：** 在 `B1-MP_DOCUMENT_AND_HERMES_NAVIGATION` scope 內，r4 為文件主用與可執行施工導航；不代產品接受。

## B.8 合法發布與遠端讀回

| 項 | 實際 |
|---|---|
| Repo | `https://github.com/shw097-team/SQS-THC_MVP` |
| 分支／起點 | `main`；起點 `f11d26afecfe3b62f3dd7d975b345a2c3dbfbc68` |
| 發布目錄 | `86_W0_B1-MP_DOC_FINAL_20261203/` |
| 推送方式 | 合法增量；不 force／reset；不刪歷史 |
| 實際 commit | `PUBLISH_RECEIPT.json.commit` |
| 遠端讀回 | raw URL 逐檔取回＋SHA-256 比對；見 `PUBLISH_RECEIPT.json` 與 B.11 |
| 產品影響 | 無；產品 current／LastGood／收據不變 |

**已掃描：** 不含 token／PAT／私鑰／口令；不推 `LOCAL_ONLY` 原 maps、原 S1–S8 raw、受限金融資料。正文中的本機路徑只作來源導航，不包含秘密。

## B.9 交付物與指紋

| 檔案 | bytes | SHA-256 | 狀態 |
|---|---:|---|---|
| 正文 r4 | 156,991 | `d888691a391685289a773c9dee817e09ee65a131f7655ab4c977c975cc5ce7cc` | UTF-8 實讀 |
| 薄 PROMPT r4 | 2,534 | `0d2a9146f6eebdd0f4deebcd4941287ff5eb9c0a050854066dbedba1454aed72` | UTF-8 實讀 |
| 附件 A r4 | 13,167 | `c71785b1c427e70e12146d31bc0a5ca142d88fe99dacb0000e937d3d6dbdc29a` | UTF-8 實讀 |
| 附件 B r4 | 由最終回報記錄 | 由最終回報記錄（避免自引用） | UTF-8 實讀 |

**方法：** 嚴格 UTF-8 解碼、重算 SHA-256、檢查 U+FFFD；正文與薄 PROMPT 路徑一致；四份 MD 均為獨立實物，不以摘要替代。

## B.10 真限制與 Resume

| 項 | 狀態 | 影響 | 恢復 |
|---|---|---|---|
| Windows Host／真 callable | 未執行 | B1 九臂、B6 OFF、B7 六假綠、B8 真控制未在真 Host 驗 | HERMES 在原 W 真跑 |
| 原 Oracle／DOC14／A01–16 | 部分未具 | 相關 Case 只 typed missing／HOLD | 原 Domain／Port／W0 Reader |
| 原簽章／公鑰／R16 | 未取得、未驗 | A6-02／A6-03／R16 仍 HOLD | 原簽署者／Reader 具權 |
| 產品 A5／A6 | 未執行 | 不得宣 PRODUCT ACCEPTED | 原分離 Checker＋issuer |
| W1 原包／四 Ready | 未取得 | W1_NOT_ADMITTED | 原 W1 Writer／Reader |
| 文件範圍 | 已完成 | 只覆蓋文件與導航 | 不改產品 |

## B.11 發布 commit、raw 與檔案指紋

> 本節不自寫同 commit 的自身 hash。實際 commit、tree、四檔 path／raw SHA／readback 由同目錄 `PUBLISH_RECEIPT.json` 記錄；該 receipt 於推送後的下一個合法增量承載，四份 MD 本身不再改動。

| 檔 | 遠端 path | 本地 SHA-256 | raw SHA-256 | 讀回 |
|---|---|---|---|---|
| 正文 | `86_W0_B1-MP_DOC_FINAL_20261203/SST_PLP_PH01_W0_B1-MP_單一MD_2026-12-03_r4_CODEX_FINAL.md` | 見 B.9 | 見 `PUBLISH_RECEIPT.json` | 見 `PUBLISH_RECEIPT.json` |
| 薄 PROMPT | `86_W0_B1-MP_DOC_FINAL_20261203/SST_PLP_PH01_W0_B1-MP_r4_啟動續工薄PROMPT.md` | 見 B.9 | 見 `PUBLISH_RECEIPT.json` | 見 `PUBLISH_RECEIPT.json` |
| 附件 A | `86_W0_B1-MP_DOC_FINAL_20261203/SST_PLP_PH01_W0_B1-MP_r4_證據附件_A_來源與原合同.md` | 見 B.9 | 見 `PUBLISH_RECEIPT.json` | 見 `PUBLISH_RECEIPT.json` |
| 附件 B | `86_W0_B1-MP_DOC_FINAL_20261203/SST_PLP_PH01_W0_B1-MP_r4_證據附件_B_終審修補採納發布.md` | 見 B.9 | 見 `PUBLISH_RECEIPT.json` | 見 `PUBLISH_RECEIPT.json` |

**Remote raw base：** 以 `PUBLISH_RECEIPT.json.commit` 為前綴的 `https://raw.githubusercontent.com/shw097-team/SQS-THC_MVP/<receipt.commit>/86_W0_B1-MP_DOC_FINAL_20261203/`；實際 commit／hash 只由該 receipt 記錄。

## B.12 r3→r4 定案差異

| 項 | r3 | r4 |
|---|---|---|
| 法位 | 候選／`NOT_ADOPTED` | 受界採納／`DOCUMENT_ADOPTED_BOUNDED` |
| A5 | 未執行 | `A5-B1MP-R4-20261203-01` PASS／100 checks |
| A6 | 未執行 | `A6-B1MP-R4-20261203-01` |
| B3 保護 | 17（混 B3／B4） | 11 B3＋6 B4 分列 |
| B7 FUO | S7 key 與 r5 別名混用 | S7 exact key 為主，r5 別名括號對照 |
| REPO | 網路失敗／未核 | 成功核 main；五產品 5/5；發布後 raw 讀回 |
| 入口 | 候選路徑 | Wc 唯一入口＋REPO 去敏鏡像 |

**停止點：** 文件工程完成即停；不啟動 HERMES、不施工產品、不切產品 active、不宣 W0_COMPLETE／W1_ADMITTED、不代產品 A5/A6/Grant/R16。
