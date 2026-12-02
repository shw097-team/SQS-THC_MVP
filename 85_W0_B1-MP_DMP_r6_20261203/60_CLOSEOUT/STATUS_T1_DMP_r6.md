# STATUS_T1 — W0 B1-DMP_r6 T1 核收與首切片實證

> 2026-12-03（Asia/Taipei）｜`LOCAL_ONLY / ENGINEERING_EVIDENCE / NO_ACCEPTANCE / W0_PARTIAL / W1_NOT_ADMITTED / FIN_ORDER=DENY`
> 本檔記錄 DMP r6 §2.1 T1 的實際核收結果，以及 §2.6 首切片中**不需任何簽署即可完成**的那一項（B7 exact HoldSet）。
> 本檔不是 A5／A6、不是 R16、不是產品 COMMIT、不是 W0 完成。

## 1｜T1 核收結果（全部為本次實算，非引用上輪報告）

### 1.1 K 側主文件 raw SHA-256 對 pin

| 文件（K 內路徑） | bytes | 實算 SHA-256 | 對 pin |
|---|---:|---|---|
| `SST_PLP_PH01_W0_B0-B8/SST_PLP_PH01_W0_B1-DMP_r6.md` | 57,581 | `f49d30142015f96c60e788c9a7833d4d7883b23a3d37b94205b09b8cae2651f0` | 無宣告 pin（r6 未自我釘）；存在、可解析 |
| `SST_PLP_PH01_W0_B0-B8/OLD/SST_PH01_W0_B1-MP_工程方案_r4.md` | 194,174 | `1a3429911a8a68bd0106708b3585fef4d8915a517d429de65f86e8a0acc4703e` | **等於 r4 宣告值** |
| `SST_PLP_PH01_W0_B0-B8/W0_B1-MP_必要規格差額核證及具權採納.md` | 118,436 | `60993e12b3b0da6938d619e2e499010dc834a91df68cf255021c221721a0e982` | **等於 DMP 附錄 C 宣告值** |
| `SST_Native-first_重構/GEN4/SST_PLP_PH01_GEN4重構_ADR.md` | 177,268 | `bd680ae2c5b002537a2ad50e3e1439ad3424e02a0830488f96fd31ff36344d0b` | **等於宣告值** |
| `SST_PLP_PH01_WM/SST_PLP_PH01_W0M_實質正文_GEN4/SST_PLP_PH01_W0M_實質正文_GEN4.md` | 147,708 | `7e132ec8d29d4f89c3e15dce05b32a95b9a5f0adc60f3f8a2030ec0f81f5e8ca` | **等於宣告值** |

### 1.2 S1–S8 原活動 SPEC：**全部存在且 raw SHA 逐一等於 DMP 附錄 A 的 pin**

以 pin 反查（非以路徑猜測）在 `K/SST_PLP_PH01_W0_B0-B8/` 全樹掃描 359 檔，八個 pin 各命中恰好一份：

| SPEC | 實際落點 | 實算 SHA 對 pin |
|---|---|---|
| S1 B1 r7 | `W0_B0-B3_r7/` | 等於 `28437e1b…f394f63f7`（266,543 B） |
| S2 B2 r7 | `W0_B0-B3_r7/` | 等於 `acd32823…954c340`（12,552,061 B） |
| S3 B3 r7 | `W0_B0-B3_r7/` | 等於 `c1c9c532…a6125ec5`（1,577,104 B） |
| S4 B4 r4 | `W0_B0-B8_NATIVE_r4/SST_PLP_PH01_W0_B1-B8_執行控制小包/` | 等於 `15a74095…98b1bc5ae` |
| S5 B5 r4 | 同上 | 等於 `4c8af9a9…e972dea29e` |
| S6 B6 r4 | 同上 | 等於 `bab32ae4…05f68b59c2f00` |
| S7 B7 r4 | 同上 | 等於 `a78f3dc3…ef2d0a55` |
| S8 B8 r4 | 同上 | 等於 `fdd364a7…30fbb3efe8` |

**意義：** DMP 附錄 A/B 的「原 S1–8 raw 未掛載」與 SΔ §14「原真來源不足」的敘述，在本次現地**已被否證**——八份原 SPEC 全文都在，且 hash 對 pin。這解除了一整類「只能靠 P/SΔ 二手描述」的限制；B1–B8 的 §05 Unit / §06 Case 現在可直接從原件讀取，不必再以二手索引作業。

### 1.3 W 側五產品與 current 索引

| BID | current 檔 | 實算 raw SHA-256 | 對 PRODUCTS.json |
|---|---|---|---|
| B3 | `SourceChildLedger.draft.v2.md` | `b9400813…0c8d348c1` | 相符 |
| B4 | `BrownfieldFitGap.draft.v4.md` | `914d2941…3f61b3facd80` | 相符 |
| B5 | `WheelAdmissionPlan.draft.v5.md` | `9dedb1e2…f7c18215a` | 相符 |
| B6 | `FHSConsumerExitEdge.draft.v2.md` | `e58f8eec…553abd4e6` | 相符 |
| B7 | `W0Handoff-TT.draft.v3.md` | `2586c442…cde8d8e223` | 相符 |

`60_CLOSEOUT/PRODUCTS.json.current` 五件與上表一一對應；`last_good` **11 條**（B4×3：`.md`/`.v2`/`.v3`；B5×4：`.md`/`.v2`/`.v3`/`.v4`；B6×1；B3×1；B7×2：`.md`/`.v2`），**11 條路徑全部存在、11 條 raw SHA 逐一重算相符**，全部落在 `90_SUPERSEDED/products/`。**無 orphan current、無同名雙版。**

### 1.4 五產品 COMMIT A6 收據（存在性與 payload 綁定）

`40_OPS/` 內六張（B7 兩版並存，V2 已被 V3 取代）：

| 收據 | payload_sha256 | signed_at |
|---|---|---|
| `A6-B3COMMIT-V2-20260812-01.signed.json` | `17729d27faea3c99…` | 2026-12-02T20:15:57+0800 |
| `A6-B4COMMIT-V4-20260812-01.signed.json` | `33c7e3a096e709f7…` | 2026-12-02T20:47:58+0800 |
| `A6-B5COMMIT-V5-20260812-01.signed.json` | `43be97fb723616…` | 2026-12-02T19:45:37+0800 |
| `A6-B6COMMIT-V2-20260812-01.signed.json` | `a7826f58f60f1766…` | 2026-12-02T19:45:37+0800 |
| `A6-B7COMMIT-V3-20260812-01.signed.json` | `4d4c82d0c8d1acf4…` | 2026-12-02T21:05:38+0800 |

`signed_at` 與各產品落盤時間同序（B3 20:15／B4 20:47／B5 19:45／B6 19:45／B7v3 21:05）。
**限制：** 本次只核 `payload_sha256` 與時序，**未以可信歷史 key 重驗簽章**；簽章有效性仍是原簽署者的責任，本檔不宣「已驗簽」。

### 1.5 Owner 簽署視窗

`%USERPROFILE%\.hgk-owner\window.json` 實讀：

```
window_id = WIN-b53469086c03     state = CLOSED     close_reason = CLIENT_CLOSE
task_id   = SST_PLP_PH01_W0_B1-MP_E8_20261202_SIGN2
scope     = ['b7_commit']        effect_class_ceiling = REPOSITORY_WRITE
max_ops   = 2                    ops_used = 1       ttl_hours = 1.0
opened_at = 2026-12-02T21:05:22  closed_at = 2026-12-02T21:05:45
```

**判定：無任何活動權位。** 現存唯一視窗已 CLOSED，且其 scope 僅 `b7_commit`、ceiling 僅 `REPOSITORY_WRITE`，即使未關也不足以覆蓋本波（缺 `HOST_OPERATIONS` 給發布、缺 `USER_DATA_EFFECT`）。

依 DMP §2.2，重開須由 OWNER 在可信本機介面親自輸入口令。**本代理不代輸、不代簽、不建立替代 signer**，故此項為具名 HOLD（見 §5 H-GRANT）。

### 1.6 遠端與發布面

- `_e8_publish_wt` 工作樹：`git status --short` **空**（無未提交內容）。
- 本地 HEAD = `c59b8b1e41cf0628bf5b15dbd93e90b53d01d774`。
- `git ls-remote origin HEAD`（`GIT_TERMINAL_PROMPT=0`、無 credential helper）回 `c59b8b1e41cf0628bf5b15dbd93e90b53d01d774`。
- **推論：本地已與遠端 HEAD 同步，目前沒有未發布增量；且該 repo 可匿名讀取（公開），故 §4.3 的「遠端真讀回」可用不需憑證的讀取完成。** 指定憑證檔 `GITHUB-REPO_SHW097-4.txt` 存在（93 B），本次未讀其內容、未使用。任何未來增量上推仍需 `HOST_OPERATIONS` ceiling 的 Owner 視窗。

### 1.7 R16 實物（修正 SΔ/DMP 的「未見」敘述）

`50_VERIFIER/verdict/R16_codex_verdict.json` **確實存在**（9,439 B，2026-12-02T12:47:06Z）：

- `result = PASS`，B3/B5/B6/B7 四件全 PASS，`first_fail = null`；四份 SPEC pin 全部 `sha_match: true`。
- 五個 mutation 全被語意檢查拒絕（非靠 hash 早拒）——這一臂的品質是好的。
- **自陳限制（逐字）**：「I am nevertheless another LLM-driven process, so correlated model-level blind spots cannot be excluded… does not prove … that the pinned pins were authorized by the right owner.」
- 其 `products` 只 4 件（缺 B4），與 §1.3 的五件 current 不同候選。

**判定：`HOLD_R16` 不變。** 這是程序分離 + 獨立重算的工程證據，不是 PH-NF08.R4 要求的「不同真實 effect principal」。本檔不把它升格，也不因它的存在就宣原接受完成。

## 2｜首切片：B7 exact HoldSet（本次真施工、真跑、真反證）

DMP §2.6 指定 B7 為「不等 D1–D5 全採即可做」的原合同修補。本輪把它做成一個**真 consumer**，不靠摘要。

### 2.1 產出

| 路徑 | bytes | SHA-256 | 性質 |
|---|---:|---|---|
| `30_VERIFY/B7_EXACT_SET.rev2.json` | 9,096 | `0dec0215eb63048e05f03cf40342d69d3757931db6955777f90dd0fc2fbed928` | write-once；**已驗可重現**（同程式再跑 byte-identical） |
| `30_VERIFY/SELFTEST_B7.rev3.json` | 3,267 | `0467e08f605fbd813c5a689a9be33330e42da86c3afbafa5d9038d2949a21222` | write-once；9/9 PASS |
| `10_CODE/b7_exact_set.py` | — | — | consumer：以 pin 讀四產品，拒絕任何 drift |
| `10_CODE/selftest_b7.py` | — | — | 1 POS + 8 單變異臂 |

`B7_EXACT_SET.json`、`SELFTEST_B7.json`、`SELFTEST_B7.rev2.json` 為被取代版，逐一在 rev 內記 `supersedes` 與 `supersede_reason`（原因分別是：newline 平台轉譯使 digest 不可重現；A08 期望值誤寫為 B4=50 筆而實為 payload 66 筆）。**未刪除、未覆寫。**

### 2.2 實算結果

| 項 | 值 |
|---|---|
| 四上游 hold 記錄（B3/B4/B5/B6） | 275 / 66 / 56 / 51 |
| B7 自身 hold | 5 |
| 依（source, 所屬 Unit 自身 key）正規化後 distinct | **437** |
| B7 v3 實際宣告（hold_set） | **387**，distinct 387，無重複 |
| `missing` | **50**，全部為 B4 |
| `extra` | **0** |
| `input_refs` | 只有 `b3/b5/b6`；**缺 `b4`** |

### 2.3 三個真合同缺陷（機制已定位，非猜測）

**D-A — B7 從未 join B4。** `input_refs` 無 `b4`，hold_set 內 50 個 B4 HOLD unit（BASE-001..018、KERNEL×5、FDA×7、PROTECTED×6、RECOVERY×2、SEAM×5、AUTHORITY×7）一個都沒有。這是「下游宣完整、實則少一條上游支線」，屬原 §10 表列「B7 v3 缺 B4 ref、少 50 B4 hold」。

**D-B — B5 的 WHEEL_SLOT hold 掉了 `SLOT:` 前綴（生產者側缺陷）。**
`B5.U0084` 的 unit key 是 `SLOT:CONTRACT-ABI`，但該 unit 的 hold 記錄寫成 `key: "CONTRACT-ABI"`；U0085 同理。B7 v3 宣告的是**正確的**前綴型（`SLOT:CONTRACT-ABI`／`SLOT:FHS-EXIT`）。
凡以「hold 記錄自己的字串」做 join 的消費者（含 DMP §0.3 與 SΔ 附錄 D 的診斷腳本），都會把它算成 missing 2 + extra 2。以「所屬 Unit 自身 key」為權威身份 join，則 missing 0 / extra 0。
**修法在 B5，不在 B7，且不得通用去前綴**（合 DMP §10 明文）。本次 consumer 以 Unit key 為準，故不誤報，也不偷改 B5。

**D-C — B5/B6 的 hold 記錄用 `key` 而非 `full_key`，且不帶 `unit_id`。**
只讀 `full_key` 的消費者會靜默丟掉 56 + 51 = 107 筆。本次 consumer 接受兩種欄名，`unit_id` 取自所屬 Unit。

### 2.4 與 DMP 診斷的差異（須更正 DMP/SΔ 的數字）

| 來源 | missing | extra | 說明 |
|---|---:|---:|---|
| DMP §0.3／SΔ 附錄 D | 52 | 2 | 以 hold 記錄自身字串 join，把兩個 Slot 算成「拼法不一致的對」 |
| 本次（Unit-key 權威 join） | **50** | **0** | 兩 Slot 本已正確；真正的缺口就是 B4 50 筆與 `input_refs.b4` |

**這不是把 52 洗成 50 的算術技巧**：兩者的差集對象不同。本次同時保留了 `slot_equivalences` 欄，把「若以裸名 join 會產生的 2 對等價關係」顯式列出並標 `equivalent: true`，供原 Slot identity Owner 裁決，不自行消除。

### 2.5 反證臂（9/9 PASS）

| 臂 | 變異 | 必須產生的首拒 | 結果 |
|---|---|---|---|
| A00 | shipped v3 原樣 | missing 50（全 B4）＋ `input_refs_missing=['b4']` | PASS |
| A01 | 補上 50 B4 hold ＋ `input_refs.b4`（修復態） | EXACT 437/437 | PASS |
| A02 | 刪一筆 B4 hold | 具名 missing 恰 1 | PASS |
| A03 | 刪一筆 B3 hold | 具名 missing 恰 1 | PASS |
| A04 | 重複一筆 hold | `DUPLICATE_HOLD` | PASS |
| A05 | 把 `SLOT:CONTRACT-ABI` 改成 `CONTRACT-ABI` | missing 1 + extra 1，並識別為等價對 | PASS |
| A06 | 只刪 `input_refs.b4` | `INPUT_REF_MISSING:b4`，missing 仍 0 | PASS |
| A07 | 改 B4 本體 4 bytes | 比較前即 `PRODUCER_SHA_MISMATCH` | PASS |
| A08 | 三種 hold 形狀覆蓋 | 記錄 275/66/56/51/5、distinct 275/50/56/51/5 | PASS |

A05 的意義：consumer 不是「只要字串不同就紅」，而是能判別「同 Unit 的等價拼法」與「真的缺件」——這正是 R16 brief 一類檢查最容易失分處。

### 2.6 本次 B7 工作的 claim ceiling

可主張：B7 v3 相對四上游的 HoldSet **缺 50 筆 B4 與 `input_refs.b4`**，此結論由真元件實跑、可重現、並經 9 臂反證。
不主張：B7 語義正確、hold 理由/Owner/Resume 正確、B4 的 50 筆本就應該進 B7 的當期必要集合（那是 N/D/U 裁決，屬原 Owner）、B7 新版本可 COMMIT（需原 Writer + 新 A6）。

## 3｜W0 七件現況（無一成立）

| # | 七件 | 現況 | 缺什麼 |
|---|---|---|---|
| 1 | B0–B8 全當期必要義務接受 | NOT_MET | 1388 歷史 HOLD 未逐案處置；B3 365 oracle UNBOUND；B8 16 AUDIT 無原文 |
| 2 | 四 Outcome | PARTIAL | Ledger/FitGap/ExitEdge 有 draft，TT 受影；皆非接受 |
| 3 | 獨立 WheelAdmissionPlan | NOT_MET | 兩 Slot `ABI_UNBOUND`（B5 自陳） |
| 4 | B7 W0Handoff-TT | NOT_MET | 本檔 §2：缺 50 B4 hold + `input_refs.b4` |
| 5 | B8 AuthorReadback/FindingSet | NOT_MET | 五 Control 有實作、16 AUDIT 全 `HOLD_ORIGINAL_AUDIT_ABSENT` |
| 6 | 適用原 Reader／R16 | NOT_MET | 只有程序分離 PASS4/4（§1.7），無不同真實 principal |
| 7 | 同候選 raw／合法交付／W1 讀回 | NOT_MET | W1 入口包本身未具 |

`W0_PARTIAL`、`W1_NOT_ADMITTED` 維持。

## 4｜本輪自評的兩處量測誤差（已修正並保留紀錄）

1. **B4 hold 筆數**：起初以 markdown 表列計 50 筆，實則 B4 v4 已帶 machine payload，50 unit 共 **66** 筆 reason 記錄。已改以 payload 為權威，A08 期望值同步更正，舊收據以 `supersedes` 保留。
2. **B7 差集**：起初以 hold 記錄自身字串 join，得 missing 52 / extra 2（與 DMP 同）；改以所屬 Unit 自身 key 為權威後得 50 / 0。兩版都在檔內，差異機制寫明（§2.3 D-B、§2.4）。

這兩處都是「先懷疑自己的讀法，再懷疑資料」；若反向處理，就會把 DMP 的 52/2 當成已核事實繼續施工。

## 5｜具名 HOLD 與 Resume predicate

| ID | 缺件 | 阻擋什麼 | Owner | Resume predicate（可判定） |
|---|---|---|---|---|
| `H-GRANT` | 無活動 Owner 簽署視窗（現存僅 CLOSED，scope 亦不足） | 任何 A6 簽署、B3–B7 新 COMMIT、索引切換、發布 | OWNER（本人於可信本機介面輸入口令） | `owner_window.py status` 回 `usable=true`，且 `scope` 覆蓋本波 effect、`effect_class_ceiling ≥ HOST_OPERATIONS`；然後才可簽已凍結的 exact payload |
| `H-R16` | 不同真實 effect principal | W0 第 6 件、正式接受 | 原 Source/Reader/Policy Authority | 由原權位具名採納一個**非同一 Maker 權限**的 Checker 身份，並能通過 4 負控（Maker 改 Expected／Maker 改 verdict／Checker 改 candidate／Checker 越界讀寫）；否則維持 `HOLD_R16`，不得以新程序或新模型冒充 |
| `H-B4-JOIN` | B7 需吃 B4 的 50 筆 hold | W0 第 4 件 | B7 原 Writer + B4 原 Writer 雙端 | 50 筆的 `(source,key,unit_id,reason,owner,resume)` 由 B4 原 Writer 出具、B7 原 Writer 讀回；且 `input_refs.b4` 綁到 B4 current 的 raw sha |
| `H-B5-SLOT` | B5 hold 記錄掉 `SLOT:` 前綴 | B5 自身可消費性、B7 精確 join | B5 原 Writer | B5 新候選的 hold 記錄 `key` 等於該 Unit 自身 key（前綴保留），並附一臂證明「裸名會被自己的 consumer 拒」 |
| `H-DOC14` | DOC14 canonical ABI | B5 兩 Slot、B6 8 Port／63 欄真 typed ABI | 原 Port 雙端／Host/Policy Reader | 原件或雙端受界採納的等價合同，含每欄 type/requiredness/方向與 delete/wrong-type 反例 |
| `H-AUDIT16` | A01–16 原文 | W0 第 5 件、B8 16 AUDIT | 原 S8／W0 Reader | 逐 A-ID 給原 clause/purpose、CaseID、合法 baseline、Expected/FirstFail、Reader |
| `H-ORACLE` | B3 11 Child 原值／Oracle、B2 80 non-Q 原父源 raw、F04 十細規 | T2 全面施工 | 原 PH00／Source／Domain Owner | 逐 key 給原值或原具權替代，且 slice sha 等於宣告 |
| `H-R12` | B3 三前置（新 S3 A5/A6、新 scope/Host/OutputRoot 權、兩份 29,624 B 舊 draft reconcile） | B3 產品效果 | 原 B3 Writer／WorldReader／OWNER | 三項各有真收據 |
| `H-W1` | W1 自身入口包／四 Ready／OriginalWave/EWI | W1 准入 | 原 W1 Writer／Reader | 原包 + 四 Ready + 原 Reader 真讀回 |

## 6｜結論

- T1 核收**已完成到不需簽署的邊界**：K 五主文件、S1–S8 八份原 SPEC、W 五產品、PRODUCTS.json、六張 COMMIT A6、Owner 視窗狀態、遠端 HEAD、R16 實物，全部以實算／實讀核對。
- 一項真施工已閉環：**B7 exact HoldSet**，結論 missing 50 / extra 0 / `input_refs.b4` 缺，9/9 反證通過，收據可重現。
- 施工可繼續的部分止於此類「純讀取 + 工程證據」；再往前一步（新產品版本、A6、索引、發布、R16 升級）全部卡在 §5 的具名 HOLD，且首要卡點是 `H-GRANT`（Owner 口令視窗）與 `H-R16`（真實 principal）。
- 本檔不宣任何接受、不宣 W0 完成、不改 K、不動已簽 payload、不重放舊窗。
