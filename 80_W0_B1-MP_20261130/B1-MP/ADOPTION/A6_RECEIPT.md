# A6_RECEIPT｜SST_PLP_PH01_W0_B1-MP 受界文件採納

> 決策 ID：`A6-B1MP-R2-20261130-01`  
> 候選：`SST_PLP_PH01_W0_B1-MP`／`2026-11-30_r2_CODEX_FINAL`  
> 核心候選 digest：`d1a7c2d43e36e65bcb77b803a7c25536d4bd28f8457365355774c2d837fe948a`  
> A5 verdict：`A5-B1MP-R2-20261130-01`／`PASS`／scope `EXACT_SET_FIELD_LINKAGE_DELIVERY_CONTRACT`  
> 決策時間：`2026-11-30T21:31:15+08:00`  
> 決策者：任務具權 human OWNER（本次明示預授權）＋CODEX 受委派記錄  
> 性質：**文件採納**，不是產品 A6、不是 Grant、不是 R16、不是世界效果。

## 1｜決策

| 項 | 值 |
|---|---|
| Decision | `ADOPT_DOCUMENT_BOUNDED` |
| 主用 | 是（文件 scope） |
| 可執行施工宣達 | 是（E4 導航 scope） |
| Scope | `B1-MP_DOCUMENT_AND_E4_NAVIGATION` |
| Candidate | 核心 13 檔，digest `d1a7c2d43e36e65bcb77b803a7c25536d4bd28f8457365355774c2d837fe948a` |
| A5 | 同候選文件 A5 `PASS`；見 `OVQP/EVIDENCE/A5_VERDICT.md` |
| Old version | GPT WORK r1；`SUPERSEDED_HISTORY`，不再主用；歷史 raw 不刪不改 |
| LastGood | r1（文件 scope）；產品 LastGood 不變 |
| 產品 active | 不變：B1–B3 r7、B4–B8 r4、B0 r34 |

**決策語句：** 在 `B1-MP_DOCUMENT_AND_E4_NAVIGATION` scope 內，採納本候選為 B1-MP 文件主用版本與 E4 可施工導航；不採納任何產品 effect、產品 A5／A6、R16、B3 復工、金融或世界效果。

## 2｜授權依據

### 2.1 使用者明示預授權

本次任務訊息原文要旨：

> 「本次使用者已預授權：同候選原必要 A5 合格且真具權範圍內，直接依法 A6/唯一入口主用＋可執行施工宣達，不重請相同同意；不代簽、不冒獨立核證、不擴第三方/產品權。依控制包 §6 使用指定 Repo … 完成合法必要增量上推與遠端讀回；不洩秘密或 LOCAL_ONLY，不繞過保護。」

此授權是**條件式文件採納與發布委派**，條件為：

1. 同候選 A5 合格；
2. 在真具權範圍內；
3. 不代簽、不冒獨立核證、不擴第三方／產品權；
4. 不洩秘密或 LOCAL_ONLY；
5. 不繞過保護。

本輪已滿足 1（文件 A5 PASS）與 2（文件 scope）；3–5 以本 receipt 的排除項與 `REPO_READBACK.md` 的發布紀錄遵守。

### 2.2 控制包依據

| 控制包條 | 本 receipt 落點 |
|---|---|
| §1 使用者預授權：對檢測／修補後新版 B1-MP 直接升格／授權／宣達主用＋可執行施工 | 本 receipt §1 |
| §5 單一 human OWNER & issuer；條件式採納；不代簽 | §2、§5 |
| §5.2 同候選 A5 合格且真預授權 scope 具備，直接執行 A6 | §1、§3 |
| §6 必要 Repo 發布／讀回 | §6；`REPO_READBACK.md` |
| §7 交付形態與停止點 | §7 |

### 2.3 不是什麼授權

| 不是 | 原因 |
|---|---|
| 產品 A6 | 沒有產品 A5、沒有產品 Reader、沒有產品 effect |
| Grant | 沒有新權利窗口、沒有 ACL 變更、沒有第三方授權 |
| R16 | 沒有原 Reader 簽收 |
| B3 復工 | R-12 未解；本 receipt 不解除 |
| 金融效果 | `FIN_ORDER=DENY` |
| 世界效果 | `WORLD_EFFECT=NOT_EXECUTED` |

## 3｜A5 條件與同一候選

| 條件 | 實際 | 判定 |
|---|---|---|
| 同候選 | 核心 digest `d1a7c2d4…`；A5 verdict 同 digest | PASS |
| A5 合格 | `PASS`；81 checks／0 failed；scope `EXACT_SET_FIELD_LINKAGE_DELIVERY_CONTRACT` | PASS |
| 無 blocking | 0 blocking | PASS |
| 真具權範圍 | 文件 scope；使用者預授權 | PASS |
| 不代簽 | 本 receipt 是受委派記錄，不是人類簽章 | PASS |
| 不冒獨立核證 | A5 是 deterministic oracle，不是產品 Checker | PASS |

**A5 不是產品 A5：** 本 receipt 只引用文件 A5；產品 A5 仍 `NOT_EXECUTED`，不得以本 receipt 宣產品合格。

## 4｜採納範圍

### 4.1 採納的檔案

| 檔案 | 角色 | 是否核心 |
|---|---|---|
| `README.md` | 唯一入口、有效組合、狀態 | 是 |
| `ORSP_INDEX.md` | 32 Op 全量合同、12 域、15＋2、5 COMMIT | 是 |
| `RECP/README.md` | 活動施工、逐 Op 卡、停止／Resume | 是 |
| `OVQP/README.md` | 唯一 AcceptanceBasis、五維、逐 BID 矩陣 | 是 |
| `OVQP/EVIDENCE_INDEX.md` | 證據入口、finding、未決 | 是 |
| `START_PROMPT.md` | HERMES E4 薄啟動 | 是 |
| `OVQP/EVIDENCE/UNIT_CASE_MAP_B1-B3.md` | S1–S3 逐 Unit 索引 | 是 |
| `OVQP/EVIDENCE/UNIT_CASE_MAP_B4-B8.md` | S4–S8 逐 Unit 索引 | 是 |
| `OVQP/EVIDENCE/B6_PORT_FIELD_NEG.md` | B6 126 欄級 NEG | 是 |
| `OVQP/EVIDENCE/SOURCE_DICTIONARY.md` | 來源字典 | 是 |
| `OVQP/EVIDENCE/GOVERNANCE_REVIEW.md` | 治理／OWNER／雙去耦合 | 是 |
| `OVQP/EVIDENCE/V-D_RESULTS.md` | V-D1–5 結果 | 是 |
| `OVQP/EVIDENCE/VERIFY_RESULTS.json` | 獨立核驗輸出 | 是 |
| `OVQP/EVIDENCE/A5_VERDICT.md` | A5 判定 | 否（採納證據） |
| `ADOPTION/A6_RECEIPT.md` | 本 receipt | 否（採納記錄） |
| `OVQP/EVIDENCE/REPO_READBACK.md` | Repo 讀回 | 否（發布記錄） |
| `MANIFEST.sha256` | 交付 hash | 否（交付） |

### 4.2 採納的效果

| 效果 | 允許 | 限制 |
|---|---|---|
| 文件主用 | README 為唯一入口 | 不改原產品 active |
| E4 導航 | 施工者可依 ORSP／RECP／OVQP 進入原 B1–B8 | 不代產品 A5／A6 |
| 可施工宣達 | 可說「B1-MP 文件已受界採納，可作 E4 導航」 | 不可說「產品已 READY／ACCEPTED」 |
| 發布投影 | 可推去敏投影到指定 Repo | 不推 LOCAL_ONLY 原值／秘密 |
| 歷史處分 | r1 轉 `SUPERSEDED_HISTORY` | 不刪 r1 raw |

### 4.3 不採納的項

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

## 5｜唯一入口、LastGood 與歷史

| 項 | 值 |
|---|---|
| 唯一入口 | `README.md`（本目錄） |
| 入口 readback | README §3–§5、§11；A6 receipt 本檔；A5 verdict |
| 舊入口 | GPT WORK r1 README；轉 `SUPERSEDED_HISTORY` |
| 舊版 raw | 保留在 K；不刪、不改、不再主用 |
| LastGood | r1（文件 scope）；產品 LastGood 不變 |
| 雙主用 | 無；r2 主用，r1 歷史 |
| 原產品 active | 不變；B1–B3 r7、B4–B8 r4、B0 r34 |

## 6｜發布與讀回

| 項 | 值 |
|---|---|
| Repo | `https://github.com/shw097-team/SQS-THC_MVP` |
| 發布 scope | 合法去敏文件投影；不含 LOCAL_ONLY 原值／秘密 |
| 發布狀態 | 見 `OVQP/EVIDENCE/REPO_READBACK.md` |
| 遠端 commit | 見 `REPO_READBACK.md` |
| 遠端 readback | 見 `REPO_READBACK.md` |
| 本地主用 | 本目錄；與遠端投影分帳 |
| 失敗處分 | 若發布失敗，本地採納仍有效；遠端 active 宣達保持 `PUBLISH_HOLD`，不假稱已上推 |

## 7｜交付與停止

| 項 | 值 |
|---|---|
| 交付 | 六核心 MD＋證據＋A5／A6＋manifest＋ZIP |
| 本地路徑 | `<LOCAL_OUTPUT>` |
| W 路徑 | `<W>` |
| 停止點 | 文件交付與受界採納完成即停；不啟動 E4 |

## 8｜未決

| 項 | Owner | Resume |
|---|---|---|
| 產品 A5／A6／R16 | 原 A5 Owner／issuer／Reader | 原分離 Checker／具權 issuer／Reader |
| B3 R-12 | 原 B3 Owner | 新 SPEC A5／A6＋新授權＋reconcile |
| B2 20 ROUTE | 原 Writer／R17 | 逐 key 單變異 |
| B1 F01–F05 | Repo／FDA／Kernel Owner | 逐 target 具身份重讀 |
| B0 source_manifest | 原 Source Owner | 真 manifest bytes |
| 產品 W0 | 原 W0 Owner | 原七件 |

## 9｜簽署與效力

| 角色 | 記錄 |
|---|---|
| 任務具權 human OWNER | 使用者本次明示預授權（原話見 §2.1）；本檔不代替其簽章 |
| 受委派記錄者 | CODEX（本輪執行者） |
| A5 判定 | 獨立 deterministic oracle；不是人類 Checker |
| 人類簽章 | 無；本檔不是偽造簽章，也不冒充 Owner 親簽 |
| 生效時間 | `2026-11-30T21:31:15+08:00` |
| 有效版本 | `2026-11-30_r2_CODEX_FINAL` |


> 發布讀回：`a5188d696e4b1dba728557baf1781834e044d6bc`／`80_W0_B1-MP_20261130`；見 `OVQP/EVIDENCE/REPO_READBACK.md`。

**效力：** 本 receipt 在文件 scope 內有效；超出 scope 的產品、第三方、金融、世界效果均無效。任何「產品 READY／ACCEPTED／W0 COMPLETE」宣稱均不成立。
