# A6_RECEIPT｜SST_PLP_PH01_W0_B1-MP r5 受界文件採納

> 決策 ID：`A6-B1MP-R5-20261203-01`  
> 候選：`SST_PLP_PH01_W0_B1-MP`／`2026-12-03_r5_HERMES_FINAL`  
> 候選 SHA-256：`d95604c7ce07426cb14b95ed567b90574d7421011edabf8dcf62a117ef590bf3`／158,781 bytes  
> A5：`A5-B1MP-R5-20261203-01`／PASS／100 checks（＋HERMES 終審 63/63）  
> 決策時間：`2026-12-03T12:06:20+08:00`  
> 決策者：任務具權 human OWNER（本次委派 MP §0 明示授權）＋ HERMES 受委派文件記錄者  
> 性質：**文件採納**；不是產品 A6、不是 Grant、不是 R16、不是世界效果。

## 1｜決策

| 項 | 值 |
|---|---|
| Decision | `ADOPT_DOCUMENT_BOUNDED` |
| 主用 | 是（文件 scope） |
| 可執行施工宣達 | 是（HERMES 導航 scope） |
| Scope | `B1-MP_DOCUMENT_AND_HERMES_NAVIGATION` |
| Candidate | r5 正文（`d95604c7…590bf3`）＋薄 PROMPT＋附件 A／B |
| A5 | 同候選文件 A5 `PASS`；見 `A5_VERDICT.md` |
| 前版 | r4 `d888691a…e7cc` 轉歷史主用；bytes 保留，不刪、不改 |
| 產品 active | 不變：B1–B3 r7、B4–B8 r4、B0 r34 |
| 產品 LastGood | 不變 |

**決策語句：** 在 `B1-MP_DOCUMENT_AND_HERMES_NAVIGATION` scope 內，採納 r5 為 B1-MP 文件主用版本與 HERMES 可執行施工導航；不採納任何產品 effect、產品 A5／A6、R16、B3 復工、金融或世界效果。

## 2｜授權依據與條件

委派 MP §0 原文要旨：使用者已明示授權本次文件級「主用＋可執行施工」及必要發布；同候選原文件檢測與原適用採納條件真成後，直接按 §4 受界 A5/A6、主用宣達、唯一入口及真讀回，不重複請示已授文件決策，不代簽或冒產品接受。

| 條件 | 本輪實況 |
|---|---|
| 1 同候選 A5 合格 | `A5-B1MP-R5-20261203-01` 100/100＋63/63，0 blocking |
| 2 在真具權文件 scope | `B1-MP_DOCUMENT_AND_HERMES_NAVIGATION` |
| 3 不代簽、不冒產品接受／R16 | 本 receipt 明確排除 9 項；R16 未綁 |
| 4 不洩秘密或 `LOCAL_ONLY` | 上推清單只含四份 MD＋證據 JSON；原 maps／raw／秘密未上推 |
| 5 不繞過保護 | 真 principal、R12 三前置、R16 四負控、SoD 均未降 |

## 3｜採納範圍

### 3.1 採納的檔案

| 檔案 | 角色 |
|---|---|
| `SST_PLP_PH01_W0_B1-MP_單一MD_2026-12-03_r5_HERMES_FINAL.md` | 唯一完整正文 |
| `SST_PLP_PH01_W0_B1-MP_r5_啟動續工薄PROMPT.md` | 唯一 HERMES 啟動／續工 |
| `SST_PLP_PH01_W0_B1-MP_r5_證據附件_A_來源與原合同.md` | 來源／身份／原合同索引 |
| `SST_PLP_PH01_W0_B1-MP_r5_證據附件_B_終審修補採納發布.md` | 終審、修補、A5／A6、發布證據 |

證據程式與結果（非採納標的，僅供重現）：`a5_file_oracle_pathfix.py`、`A5_RESULTS.json`、`hermes_final_review.py`、`HERMES_FINAL_REVIEW.json`、`A5_NEGATIVE_CONTROLS.json`、`MANIFEST.sha256`、`PUBLISH_RECEIPT.json`。

### 3.2 採納的效果

| 效果 | 允許 | 限制 |
|---|---|---|
| 文件主用 | 以 r5 正文為唯一完整主包 | 不改原產品 active |
| HERMES 導航 | 施工者依正文 §1–§6 進入原 B1–B8 | 不代產品 A5／A6 |
| 可施工宣達 | 可說「r5 文件已受界採納，可作 HERMES 導航」 | 不可說「產品 READY／ACCEPTED」 |
| 去敏發布 | 可推文件及合法投影到指定 Repo | 不推 `LOCAL_ONLY` 原值／秘密 |
| 歷史處分 | r4 轉歷史主用（bytes 保留） | 不刪 r3／r4／r2 原 raw |

### 3.3 不採納的項

| 項 | 狀態 |
|---|---|
| 產品 B1–B8 實作／OPS／TQAEP | `NOT_EXECUTED` |
| 產品 A5／A6 | `NOT_EXECUTED` |
| R16 | 未綁 |
| B3 復工 | `R-12 HOLD` |
| 金融效果 | `FIN_ORDER=DENY` |
| 第三方／Source／FDA／Kernel 授權 | 未取得 |
| 世界效果 | `NOT_EXECUTED` |
| W0 完成 | `W0_PARTIAL/HOLD`（七件 0/7） |
| W1 准入 | `W1_NOT_ADMITTED` |
| 產品 current／LastGood | 不變 |

## 4｜唯一入口、LastGood 與歷史

| 項 | 值 |
|---|---|
| 唯一入口 | Wc `00_唯一入口_主用_20261203_r5.md` |
| 入口 readback | 正文 §0.3–§0.5、§4.5、§6；A5_VERDICT；本 receipt |
| 舊入口 | r4 `00_唯一入口_主用_20261203.md`（K 與 86 目錄）轉歷史；不刪 |
| LastGood | r4（文件 scope，已被 r5 取代）；r2 為再前一版；產品 LastGood 不變 |
| 雙主用 | 無；r5 為唯一文件主用 |

## 5｜發布與讀回

| 項 | 值 |
|---|---|
| Repo | `https://github.com/shw097-team/SQS-THC_MVP` |
| 目錄 | `87_W0_B1-MP_HERMES_FINAL_20261203/` |
| 實際 commit／raw | 見同目錄 `PUBLISH_RECEIPT.json`（以 git 物件與 raw 雙讀回） |
| 失敗處分 | 若發布失敗，本地文件採納仍有效；遠端保持 `PUBLISH_HOLD`，不假稱已上推 |

## 6｜簽署與效力

| 角色 | 記錄 |
|---|---|
| 任務具權 human OWNER | 本次委派 MP §0 明示授權；本檔不代替其產品簽章 |
| 受委派記錄者 | HERMES |
| A5 判定 | deterministic oracle＋HERMES 終審；不是人類 Checker、不是 R16 |
| 產品簽章 | 無 |
| 生效時間 | `2026-12-03T12:06:20+08:00` |
| 有效版本 | `2026-12-03_r5_HERMES_FINAL` |

**效力：** 本 receipt 只在文件 scope 內有效；超出 scope 的產品、第三方、金融、世界效果均無效。
