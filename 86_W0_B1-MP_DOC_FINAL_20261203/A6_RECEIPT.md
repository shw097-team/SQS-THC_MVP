# A6_RECEIPT｜SST_PLP_PH01_W0_B1-MP r4 受界文件採納

> 決策 ID：`A6-B1MP-R4-20261203-01`  
> 候選：`SST_PLP_PH01_W0_B1-MP`／`2026-12-03_r4_CODEX_FINAL`  
> 候選 SHA-256：`d888691a391685289a773c9dee817e09ee65a131f7655ab4c977c975cc5ce7cc`  
> A5：`A5-B1MP-R4-20261203-01`／`PASS`／100 checks  
> 決策時間：`2026-12-03T11:08:32+08:00`  
> 決策者：任務具權 human OWNER（本次明示委派）＋CODEX 受委派文件記錄者  
> 性質：**文件採納**；不是產品 A6、不是 Grant、不是 R16、不是世界效果。

## 1｜決策

| 項 | 值 |
|---|---|
| Decision | `ADOPT_DOCUMENT_BOUNDED` |
| 主用 | 是（文件 scope） |
| 可執行施工宣達 | 是（HERMES 導航 scope） |
| Scope | `B1-MP_DOCUMENT_AND_HERMES_NAVIGATION` |
| Candidate | r4 正文（`d888691a…e7cc`）＋薄 PROMPT＋A/B |
| A5 | 同候選文件 A5 `PASS`；見 `A5_VERDICT.md` |
| Old version | r3 `SUPERSEDED_CANDIDATE`；r2 A5/A6 只屬 r2；不刪不改 |
| LastGood | r2（文件 scope，已被 r4 取代）；產品 LastGood 不變 |
| 產品 active | 不變：B1–B3 r7、B4–B8 r4、B0 r34 |

**決策語句：** 在 `B1-MP_DOCUMENT_AND_HERMES_NAVIGATION` scope 內，採納 r4 為 B1-MP 文件主用版本與 HERMES 可執行施工導航；不採納任何產品 effect、產品 A5／A6、R16、B3 復工、金融或世界效果。

## 2｜授權依據

本次使用者明示委派要旨：

> 「使用者已明示授權本次文件級定案『主用＋可執行施工』及必要發布；同候選原文件檢測與原適用採納條件真成後，直接按 MP §4 受界 A5/A6、主用宣達、唯一入口及真讀回，不重複請示已授文件決策，不代簽或冒產品接受。」

此授權是**條件式文件採納與必要發布委派**，條件為：

1. 同候選 A5 合格；
2. 在真具權文件 scope 內；
3. 不代簽、不冒產品接受／R16；
4. 不洩秘密或 `LOCAL_ONLY`；
5. 不繞過保護。

本輪已滿足 1（A5 100/100）與 2（文件 scope）；3–5 以本 receipt 的排除項及 `PUBLISH_RECEIPT.json` 遵守。

## 3｜採納範圍

### 3.1 採納的檔案

| 檔案 | 角色 |
|---|---|
| `SST_PLP_PH01_W0_B1-MP_單一MD_2026-12-03_r4_CODEX_FINAL.md` | 唯一完整正文 |
| `SST_PLP_PH01_W0_B1-MP_r4_啟動續工薄PROMPT.md` | 唯一 HERMES 啟動／續工 |
| `SST_PLP_PH01_W0_B1-MP_r4_證據附件_A_來源與原合同.md` | 來源／身份／原合同索引 |
| `SST_PLP_PH01_W0_B1-MP_r4_證據附件_B_終審修補採納發布.md` | 終審／A5／A6／發布證據 |

### 3.2 採納的效果

| 效果 | 允許 | 限制 |
|---|---|---|
| 文件主用 | 以 r4 正文為唯一完整主包 | 不改原產品 active |
| HERMES 導航 | 施工者依正文 §1–§6 進入原 B1–B8 | 不代產品 A5／A6 |
| 可施工宣達 | 可說「r4 文件已受界採納，可作 HERMES 導航」 | 不可說「產品 READY／ACCEPTED」 |
| 去敏發布 | 可推文件及合法投影到指定 Repo | 不推 `LOCAL_ONLY` 原值／秘密 |
| 歷史處分 | r3 轉 `SUPERSEDED_CANDIDATE` | 不刪 r3／r2 raw |

### 3.3 不採納的項

| 項 | 狀態 |
|---|---|
| 產品 B1–B8 實作／OPS／TQAEP | `NOT_EXECUTED` |
| 產品 A5 | `NOT_EXECUTED` |
| 產品 A6 | `NOT_EXECUTED` |
| R16 | 未綁 |
| B3 復工 | `R-12 HOLD` |
| 金融效果 | `FIN_ORDER=DENY` |
| 第三方／Source／FDA／Kernel 授權 | 未取得 |
| 世界效果 | `NOT_EXECUTED` |
| W0 完成 | `W0_PARTIAL/HOLD` |
| W1 准入 | `W1_NOT_ADMITTED` |

## 4｜唯一入口、LastGood 與歷史

| 項 | 值 |
|---|---|
| 唯一入口 | Wc `00_唯一入口_主用_20261203.md` |
| 入口 readback | 正文 §0.3–§0.5、§4.5、§6；A5_VERDICT；本 receipt |
| 舊入口 | r3 候選；`SUPERSEDED_CANDIDATE` |
| 舊版 raw | 保留在 K；不刪、不改、不再主用 |
| LastGood | r2（文件 scope）；產品 LastGood 不變 |
| 雙主用 | 無；r4 文件主用，r3 歷史候選 |
| 原產品 active | 不變；B1–B3 r7、B4–B8 r4、B0 r34 |

## 5｜發布與讀回

| 項 | 值 |
|---|---|
| Repo | `https://github.com/shw097-team/SQS-THC_MVP` |
| 發布 scope | 合法去敏文件投影；不含 `LOCAL_ONLY` 原值／秘密 |
| 實際 commit／raw | 見同目錄 `PUBLISH_RECEIPT.json` |
| 本地主用 | Wc final 目錄；與遠端投影分帳 |
| 失敗處分 | 若發布失敗，本地文件採納仍有效；遠端主用保持 `PUBLISH_HOLD`，不假稱已上推 |

## 6｜簽署與效力

| 角色 | 記錄 |
|---|---|
| 任務具權 human OWNER | 使用者本次明示委派；本檔不代替其產品簽章 |
| 受委派記錄者 | CODEX |
| A5 判定 | 獨立 deterministic oracle；不是人類 Checker |
| 產品簽章 | 無；本檔不是產品 A5／A6／Grant／R16 |
| 生效時間 | `2026-12-03T11:08:32+08:00` |
| 有效版本 | `2026-12-03_r4_CODEX_FINAL` |

**效力：** 本 receipt 只在文件 scope 內有效；超出 scope 的產品、第三方、金融、世界效果均無效。
