# GOVERNANCE_REVIEW｜單一 human OWNER & issuer、角色分離、過重治理與雙去耦合

> 版本：`2026-11-30_r2_CODEX_FINAL`；範圍：B1-MP 文件定案與 E4 施工合同的治理實質檢查。  
> 不是新權利平台、不是 Approval Board、不是 Grant、不是產品 A5／A6。  
> 方法：掃描本包與上游原文的 owner／issuer／Reader／Writer／approval 角色，逐控制檢查原風險、適用性、等價替代與 change cone，並做「脫離施工載體仍可解析產品合同」的實際演練。

## 0｜結論

| 檢查 | 判定 | 說明 |
|---|---|---|
| 單一 human OWNER & issuer | PASS（文件 scope） | 未新增第二個人類或 Approval Board；原本屬同一具權人的多角色可合併決策；法律／職責分離仍保留 |
| 角色分離 | PASS（合同 scope） | R09 veto、R13 事實、R16 接受、原 Reader、原 Writer、原 Consumer 均分帳；Maker 不代 Checker |
| 過重治理 | PASS（無新產品硬門） | 本包新增者均為交付／導航控制，不是產品 gate；逐項可移除而不改產品合同 |
| Native-first 雙去耦合 | PASS（文件／隔離演練） | 32/32 Op 可在不讀 RECP／START_PROMPT、不依 HERMES／Goal／queue／registry 下解析；產品合同不因施工載體斷開而變 |
| 衝突／阻斷 | 具名 HOLD | B3 R-12、B2 ROUTE drift、B1 F03、B4／B5 kind 文字差額、B0 source_manifest UNVERIFIED 等已具名，不假解 |
| 唯一入口 | PASS | README 為唯一入口；A6 receipt 外部讀回；無雙主用 |

**一句話：** 本包把「誰能決定什麼」與「什麼只是文件導航」分開；沒有為了看起來完整而新增第二個人類、第二個 issuer、第二個 registry 或第二套產品 gate。

## 1｜單一 human OWNER & issuer 映射

### 1.1 原則

1. 一位具權的人類 OWNER，原本屬該人的多角色責任可合併決策；這不等於所有權位同一，也不取消獨立性。
2. 原 Source／Data／FDA／Kernel／Repo／Host Owner、原 issuer、原 Reader、R09／R13／R16 若屬不同法律主體或有獨立職責，仍保其權位。
3. 不能改欄位成同一名字、猜 owner、把 OS 可讀當資料權、由 Maker 代簽。
4. 可用同一人類 OWNER＋相互獨立的 agent／原驗證器／只讀 Checker 責任，無需新組織或簽核平台。
5. 原必需密碼／金鑰／簽章由原受信安全機制和真具權者操作；不得要求把秘密貼對話，不得偽造簽章、核證、權利、到期或預授權 receipt。

### 1.2 角色映射

| 角色 | 原權位 | 本輪是否新增人類 | 可否與其他角色同一人 | 不可合併／不可替代 |
|---|---|---|---|---|
| 任務 OWNER／issuer | 使用者（本任務具權人） | 否 | 可與原專案 OWNER 同一人（若原法位相同） | 不能代替第三方 Source／FDA／Kernel Owner 的法律授權 |
| Source Owner | 原來源 Owner | 否 | 可與任務 OWNER 同一人，若原資料權屬同一主體 | 不能以 OS ACL 代替資料用途／散布權 |
| Repo Owner | `shw097-team` 原 Repo Owner | 否 | 可與任務 OWNER 同一人，若原權屬同一主體 | 不能以 push 權代替產品接受權 |
| FDA Owner／FDA-XQ-R13 Reader | 原 FDA 權位 | 否 | 可與任務 OWNER 同一人，若原權屬同一主體 | 不能以 GUI ACK 代替 BrokerFact |
| Kernel Owner | 原五 Kernel Owner | 否 | 可與任務 OWNER 同一人，若原權屬同一主體 | 不能以 AST PASS 代替原義批准 |
| Tool／R17 Owner | 原工具／R17 | 否 | 可與任務 OWNER 同一人，若原權屬同一主體 | 不能以 metadata 代替 requiredness |
| Host／OS principal | 原 Host Owner | 否 | 技術 principal 可與人類 OWNER 分離 | 不能以 OS 身分代替業務授權 |
| Policy／Issuer | 原 Policy／Issuer | 否 | 若原政策允許同一人，可同一人 | 若原政策要兩人，HOLD；不捏第二人 |
| R09 veto | 原 R09 | 否 | 可與任務 OWNER 同一人，若原權位相同 | 不能由 Maker 自我否決或自我通過 |
| R13 事實 | 原 R13 | 否 | 可與任務 OWNER 同一人，若原權位相同 | 不能以推測代替事實 |
| R16 接受 | 原 R16 | 否 | 可與任務 OWNER 同一人，若原權位相同 | 不能由作者自驗代替 |
| 原 Reader | 各 S §06／§08 | 否 | 可與任務 OWNER 同一人，若原權位相同 | 不能由 B1-MP 作者代簽 |
| 原 Writer | 各 BID 唯一 Writer | 否 | 可與任務 OWNER 同一人，若原權位相同 | 不能有第二 Writer；不能以文件作者代替 |
| 原 Consumer | 各 B 下游 | 否 | 可與任務 OWNER 同一人，若原權位相同 | 不能以聊天 ACK／交接文字代替 |
| 文件 A5 Checker | 本輪獨立 deterministic oracle | 否（程式，不是人類） | 不適用 | 不是產品 A5，不是 human semantic checker |
| 文件 A6 記錄者 | 本輪 CODEX（受委派） | 否 | 不適用 | 不是產品 A6，不是 Grant |

**結論：** 本包沒有新增第二個人類 OWNER、第二個 issuer、Approval Board 或簽核平台。使用者本次的條件式預授權，只在文件 scope 與明示發布 scope 生效；不擴產品／第三方／金融權。

### 1.3 預授權的實際範圍

使用者原話「對於進行『檢測、檢查、修補』後產出的修補升級新版定案，直接升格/授權/宣達為『主用 + 可執行施工』」及必要上推，構成：

| 被授權 | 未被授權 |
|---|---|
| 對新版 B1-MP **文件**做同候選 A6 受界採納 | 產品 A5／A6、R16、W0 COMPLETE |
| 宣達文件主用與 E4 可施工導航 | 任何產品 effect、金融交易、B3 復工 |
| 對指定 Repo 做必要文件增量發布與 readback | 改 branch protection、force push、改 visibility／ACL |
| 以同一 human OWNER 合併原屬其的多角色決策 | 代替第三方 Source／FDA／Kernel Owner 的法律授權 |
| 在合法去敏範圍發布投影 | 散布 LOCAL_ONLY 原值、秘密、個資、第三方限制內容 |

**不重請相同同意：** 本輪不再要求使用者重複確認文件採納；但原政策若要求 cryptographic issuer 或第二人，該動作仍 HOLD，不用自然語言代簽。

## 2｜角色分離與否決／事實／接受

| 機制 | 誰做 | 不能由誰做 | 本包落點 |
|---|---|---|---|
| R09 veto | 原 R09 權位 | Maker、文件作者、A6 記錄者 | ORSP §3 B4.AUTH；RECP §4.3 |
| R13 事實 | 原 R13 權位 | 推測、摘要、模型 | OVQP §3；GOVERNANCE §1 |
| R16 接受 | 原 R16／原 Reader | 作者自驗、A5 文件 verdict、A6 文件採納 | OVQP §8 |
| 產品 A5 | 原分離 Checker | 作者、第二次自讀、另一名號 | OVQP §8 `NOT_EXECUTED` |
| 產品 A6 | 原具權 issuer | 文件 A6 記錄者、聊天同意 | OVQP §8 `NOT_EXECUTED` |
| 文件 A5 | 獨立 deterministic oracle | 產品 Reader、R16 | `A5_VERDICT.md` |
| 文件 A6 | 受委派 CODEX 記錄 | 產品 issuer、Grant | `../ADOPTION/A6_RECEIPT.md` |

**SoD 實質：** 同一 human OWNER 可以同時是任務 OWNER、Repo Owner、Policy 決策者（若原權位相同），但「提出候選」與「獨立核證」不能是同一個執行個體；本輪文件 A5 由獨立 oracle 重導來源，不是作者自讀；產品 A5 仍留給原分離 Checker。

## 3｜過重治理掃描

### 3.1 掃描方法

對本包每一個新增控制，逐項問：

1. 它對應哪個原風險？
2. 它是否 Active ∧ Hard ∧ Applicable？
3. 是否有等價但更薄的替代？
4. 它的 change cone 是什麼？
5. 移除它會不會改變產品合同？

### 3.2 逐控制

| 控制 | 原風險 | Active∧Hard∧Applicable | 等價替代 | Change cone | 判定 |
|---|---|---|---|---|---|
| `README` 唯一入口 | 多入口／雙主用 | 是（文件） | 無更薄替代 | 文件導航 | 保留；非產品 gate |
| `ORSP_INDEX` 32 Op 合同 | 施工者自行推導、漏 mandatory | 是（文件） | 直接讀 S1–S8 但易漏 | 文件導航 | 保留；非產品 gate |
| `RECP` 逐 Op 施工卡 | 首切片／停止／Resume 不明 | 是（文件） | 只寫 BID 卡（r1 已不足） | 文件導航 | 保留；非產品 gate |
| `OVQP` 逐 BID 矩陣 | 驗收者不知道 Expected／FirstFail | 是（文件） | 直接讀 S §06 但易抽樣 | 文件導航 | 保留；非產品 gate |
| `UNIT_CASE_MAP` | 4,447 案不可回開 | 是（文件） | 只列總數（不足） | 文件導航 | 保留；非產品 gate |
| `MANIFEST.sha256` | 交付檔案漂移 | 是（交付） | 無 | 交付完整性 | 保留；非產品 gate |
| `ZIP` | 多檔交付不便 | 是（交付） | 逐檔連結 | 交付 | 保留；非產品 gate |
| 文件 A5 verdict | 作者自評不可信 | 是（文件） | 無獨立核證則 HOLD | 文件採納 | 保留；非產品 A5 |
| 文件 A6 receipt | 無採納記錄 | 是（文件） | 口頭宣達（不足） | 文件採納 | 保留；非產品 A6 |
| `GOVERNANCE_REVIEW` | OWNER／角色／過重無實質檢查 | 是（文件） | 散落在各節（不足） | 文件治理 | 保留；非產品 gate |
| `REPO_READBACK` | 發布無讀回 | 是（交付） | 無 | 發布 | 保留；非產品 gate |
| 發布去敏投影 | LOCAL_ONLY 外洩 | 是（發布） | 只本地交付（不能满足必要上推） | 發布 | 保留；非產品 gate |

**沒有新增的產品控制：** 本包沒有新增 registry、dispatcher、queue、board DB、權利服務、CI gate、第二 Oracle、第二 Writer、第二 PD、第二 AcceptanceBasis。所有新增控制都在文件／交付層，移除後產品合同不變。

### 3.3 過重判定

| 問題 | 判定 |
|---|---|
| 是否把文件核證當產品 gate？ | 否；OVQP §8 明列分帳 |
| 是否把 A6 文件採納當產品接受？ | 否；A6 receipt scope 限文件 |
| 是否要求每個 TODO 重請同意？ | 否；同一 human OWNER 合併決策 |
| 是否新增第二個人類 OWNER？ | 否 |
| 是否新增 Approval Board？ | 否 |
| 是否把 observes 升 hard？ | 否；ORSP §4 明列 |
| 是否新增 B1→B2／B1→B3 硬門？ | 否；ORSP §4 明列 |
| 是否把 B6 W0 計畫當切換？ | 否；B6.COMMIT 明列不切換 |
| 是否把歷史 PASS 當當期接受？ | 否；OVQP §4 全部 `NOT_EXECUTED` |

## 4｜Native-first 雙去耦合實測

### 4.1 測試假設

若產品合同真的與施工載體去耦合，則：

- 只讀 `ORSP_INDEX.md` 的 32 Op 合同，不讀 `RECP`／`START_PROMPT`，仍可解析每個 Op 的 Input／Effect／Writer／Consumer／Oracle／Stop。
- 把 HERMES／Goal／Kanban／queue／registry／model 從施工描述中斷開，產品合同不變。
- 施工端不需要產品 runtime 才能讀／驗文件；產品端不需要施工平台才能定義 callable／IO。

### 4.2 實際演練

| 步驟 | 方法 | 觀測 | 判定 |
|---|---|---|---|
| D1 只讀 ORSP | 以 parser 只載入 `ORSP_INDEX.md`，抽 32 個 `#### \`Bx.OP\`` 塊 | 32/32 塊存在；每塊 11 個合同欄（InputRef、前置、算法、輸出、Effect／Writer、Consumer、Oracle、首切片、完整擴展、權缺、原位）全部存在 | PASS |
| D2 移除施工載體 | 在合同文字中搜尋「必須先有 HERMES／Goal／queue／registry／Kanban」 | 0 命中 | PASS |
| D3 產品合同不變 | 以 ORSP 的 Effect／Writer／Consumer 為準，斷開 RECP 的施工工具段落 | 32 Op 的 Effect／Writer／Consumer 仍完整；無 Op 依賴施工工具才成立 | PASS |
| D4 施工端不依產品 runtime | 只讀 RECP／OVQP，不呼叫任何產品 callable | 文件可完整導航；所有產品 Actual 為 `NOT_EXECUTED` | PASS（文件 scope） |
| D5 無新控制層 | 掃描 registry／queue／dispatcher／board／compiler 新增 | 0 個新增；僅有「不新增」的否定句 | PASS |

### 4.3 邊界

- 本演練是**文件／隔離層**，不是真產品 OFF 測試；沒有真 Host／真 runtime，不能宣「全機 OFF」。
- B1 EDGE/SEC 9 的 Native OFF 正常 baseline 仍屬 E4 真施工，本輪 `NOT_EXECUTED`。
- 若 E4 發現某 Op 的 callable 真的依賴施工載體，應記為耦合缺陷，先移除或 DMP；不得把載體依賴寫成產品必要條件。

## 5｜衝突、阻斷、鏈路與 finding

### 5.1 具名 finding

| ID | 原條款／現物 | 實際不符 | 最小修補／處分 | 受影 | 判定 |
|---|---|---|---|---|---|
| G-01 | W4 §06.6 文字稱 B4「9 kind」；S4 原 JSON 實測 8 kind（9／18／5／7／6／2／5／7） | 文字與 JSON 差 1 | 保留原 JSON 8 kind；在 ORSP §7、OVQP §4 明記文字差額；不改產品 kind | B4 文件導航 | 已記；不改原 |
| G-02 | W4 §06.7 文字稱 B5「6 kind」；S5 原 JSON 實測 5 kind（3／18／8／54／2） | 文字與 JSON 差 1 | 保留原 JSON 5 kind；明記差額 | B5 文件導航 | 已記；不改原 |
| G-03 | B2 20 ROUTE 原 `TOOL_REQUIREDNESS_HOLD` vs observed `ROUTE_REQUIREDNESS_DRIFT_DENY` | 語義衝突 | 不自行裁決；交原 Writer／R17 逐 key 單變異 | B2 20 ROUTE | HOLD；Owner R17 |
| G-04 | B3 R-12 停工 | 產品 JOIN／CHILD／ROUTE／COMMIT 未復工 | 只做合法 DEV／fixture／receiver；新 SPEC A5／A6＋新授權＋reconcile 才復工 | B3 產品 | HOLD；Owner B3 |
| G-05 | B1 F03「常數案」與 H 原 r7 guard 說法差異 | 需真 code／receipt／Checker | 不自行合併；回原 FDA-XQ-R13 Reader／r7 guard | B1 FDA | HOLD；Owner FDA |
| G-06 | B4 歷史 6 ACCEPT／29 REFUSE＝35 入站列 | 不是 136 Case | 只作歷史輸入；不冒 B4 完整 | B4 歷史 | 已分帳 |
| G-07 | B6 309＝183 表列＋126 欄級 NEG | 126 不是額外表列，而是 63 欄×delete／wrong_type | ORSP §7 明列算術；B6_PORT_FIELD_NEG 另表 | B6 | 已閉合 |
| G-08 | B0 `source_manifest` `2012a28f…` UNVERIFIED | 真相依未證 | 只阻真相依 scope；不冒 verified | B0 真相依 | HOLD；Owner Source |
| G-09 | Repo 公開投影 vs local raw | 公開 projection 不是 local raw | 只推去敏投影；local raw 留本地 | 發布 | 已分帳 |
| G-10 | 產品 A5 semantic 未執行 | 無合法分離 Checker | 明列 `A5_PRODUCT=NOT_EXECUTED`；不冒正式產品 A6 | 全包 | HOLD；Owner A5 |

### 5.2 鏈路檢查

| 鏈路 | 必要節點 | 觀測 | 判定 |
|---|---|---|---|
| B0→B1／B2／B3 | `SourceReadSet/2` 五 mandatory＋R/P/M | ORSP §4 逐列；B0 原 scope 只承接 | PASS（合同） |
| B1→B4 | `RepoReadSet` 四 mandatory | ORSP §4；B4.JOIN | PASS（合同） |
| B2→B3／B5 | `ToolReadSet` 三 mandatory；B5 加 metadata／missing | ORSP §4；B3.JOIN／B5.JOIN | PASS（合同） |
| B3→B4／B5／B7 | `SourceChildLedger` 各 mandatory | ORSP §4；R-12 前置 | PASS（合同）；產品 HOLD |
| B4→B6／B7 | `BrownfieldFitGap` edge_ref／authority_seam／physical_status | ORSP §4；B6.JOIN／B7.JOIN | PASS（合同） |
| B5→B6／B7 | `WheelAdmissionPlan` slot／pin／abi／parity_expectation | ORSP §4；B6.JOIN／B7.JOIN | PASS（合同） |
| B6→B7 | `FHSConsumerExitEdge` edge_ref／digest／hold_set | ORSP §4；B7.JOIN | PASS（合同） |
| B7→B8 | `W0Handoff-TT` input_refs／expected_set／version／digest | ORSP §4；B8.READ | PASS（合同） |

**observe 不升 hard：** B1→B6、B3→B6 只經 B4／B5 locator；缺 observes 不阻 requires 已具的操作。ORSP §4 已逐列標 type。

### 5.3 阻斷分帳

| 阻斷 | 只停什麼 | 合法兄弟 | Resume |
|---|---|---|---|
| B3 R-12 | B3 產品 JOIN／CHILD／ROUTE／COMMIT | B1／B2／B4 最小 receiver／DEV | 新 B3 SPEC A5／A6＋新授權＋reconcile |
| B1 F01／F02 | 受影 BASE／FDA POS | 其他 B1 合法 BASE／B2／B4 DEV | 逐 target 具身份重讀／擴 allow-list |
| B2 20 ROUTE | 受影 ROUTE requiredness | 其他 Q／HARD／B5 合法選型 | 原 Writer／R17 逐 key 裁決 |
| B6 ABI | 受影 Port schema | 其他 Edge／Port | DOC14 `$id`／schema／Reader |
| 產品 A5／R16 | 產品接受 | E4 合法施工／DEV | 原分離 Checker／Reader |

## 6｜唯一入口與雙主用

| 檢查 | 觀測 | 判定 |
|---|---|---|
| 唯一入口 | `README.md` 指向 ORSP／RECP／OVQP／START_PROMPT／A6 receipt；無第二入口 | PASS |
| 雙主用 | 本包 r2 與 GPT WORK r1 的關係為 supersedes 文件候選；r1 歷史 raw 不改、不再主用 | PASS |
| A6 外部化 | README 本體不自稱已採納；A6 receipt 外部記錄 candidate hash | PASS |
| 原 active | 原 B1–B3 r7／B4–B8 r4 仍為產品 SPEC active；本包不改其 active pin | PASS |
| 發布投影 | Repo 只放去敏投影；local raw 不因發布改名 | PASS |

## 7｜Claim ceiling

本檔能證明：本包在文件 scope 內沒有新增第二個人類 OWNER／issuer／Approval Board／產品 gate；角色分離、過重控制、雙去耦合、衝突與阻斷均已具名檢查。  
本檔不能證明：任何產品 A5／A6／R16、產品接受、W0 完成、世界效果或第三方授權。
