# SST_PLP_PH01_W0_B1-MP｜E8 第二輪（B3 v2 ＋ R16 能力）

> 2026-12-02｜承接第一輪 E8（commit `eb37136`）｜`FIN_ORDER=DENY`
> 本輪兩件事：(1) B3 v2 逐 key 補定並 COMMIT；(2) R16 獨立驗收能力建到「只差 OWNER 提權一步」。
> 不作 A5／A6 文件採納、不宣 W0 COMPLETE、不宣 W1 ADMITTED。

## 1｜B3 v2（已 COMMIT，A6 已簽）

| 項 | 值 |
|---|---|
| 產品 | `SourceChildLedger.draft.v2.md` |
| bytes／raw SHA-256 | 565,274／`b9400813dfe8eae5ca9d6225c0f881bc78739211e08bb90e429a3bf0c8d348c1` |
| A6 | `A6-B3COMMIT-V2-20260812-01`（`WIN-c90e89d5b05a`，Ed25519 已驗） |
| 交易 | preimage ABSENT、`O_EXCL` 單次建立、readback 位元相同、`PRODUCTS.json.current` 已換指標 |

**逐 key 補定的內容**（取代舊 7 種泛用 token）：

| 欄 | 365 Unit 的實際狀態 |
|---|---|
| `missing[]` | 每 unit 皆帶 `{field, reason, provenance, detail}`；三種理由：`ORACLE_NOT_BOUND`(365)、`UNVERIFIED`(365，欄值未由原源重取)、`NOT_EXECUTED`(365，`product_actual`) |
| `oracle_status` | **BOUND 0／UNBOUND 365**——原 `author_argument_bindings.original_oracle` 全為 null，故不得以任何值充作 Oracle |
| `disposition` | 原 SPEC 的 unit JSON **不攜帶** disposition；本檔以 `disposition_source=E4_DERIVED_NOT_SPEC_CARRIED` 明示其為衍生分類，不得當 SPEC 事實 |
| `declared_source` | 11 個 CHILD 的 `Source／Requiredness` 原文 path＋SHA＋span；宣告路徑 `PHASE 00~04` 不存在、實檔在 `PHASE 01-04` 且 SHA 相同 → `DECLARED_PATH_ABSENT_REBIND_BY_SHA` |
| `requiredness` | 只取 payload 實際攜帶的 token；未攜帶者 `NOT_CARRIED`，不由 disposition 推論 |
| `hold` | 275 個未 Ready unit 逐 key 帶 reason／owner／resume_input |

**真 Consumer 結果**（B3→B4／B5／B7 原 mandatory）：

| 接收端 | ACCEPT | REFUSE | 首拒 |
|---|---:|---:|---|
| B4（atom, owner, scope, source_sha） | 365 | 0 | — |
| B5（atom, requiredness, owner） | 111 | 254 | `REQUIREDNESS_TYPED_MISSING` |
| B7（ref, digest, hold_set） | 365 | 0 | — |

> 接收 ≠ 接受：365 unit 全部 `ORACLE_UNBOUND`，故**沒有一個 POS 可以憑 merit 成 PASS**。

## 2｜R16 獨立驗收能力（已建，差提權一步）

| 已具備 | 證據 |
|---|---|
| 相異 principal | `B1-CHECKER` SID `…-1006`，`PasswordRequired=False`，描述「never log in」；Maker 為 `…-1000` |
| 隔離 ACL | candidate `(RX)`＋deny `(W)`；expected `(R)`＋deny `(W)`；tools `(RX)`；verdict `(M)`（僅 checker 可寫） |
| 獨立 verifier | `50_VERIFIER/tools/verify_e8.mjs`（Node v24，因 Python 位於 Maker profile 而 B1-CHECKER 讀不到——已記錄此偏離）；Expected **由原 SPEC unit 獨立重導**，不讀產品、不 import Maker 生成器 |
| 判別力 | 對 4 個產品 48 檢查：identity／spec identity／clean／九類變異；B3 的 `SWAP_DISPOSITIONS` 因 SPEC 不攜帶 disposition 而誠實標 `N_A`（不計為 PASS） |
| 實跑結果（Maker 身分） | `verdict/node_sanity.json` → **PASS**，48 checks |

**未成立的最後一步**：以 `B1-CHECKER` 執行需要「提權註冊排程」或「該帳號密碼」，兩者皆 OWNER 專屬：

1. 空白密碼註冊 → 系統拒絕：`使用者名稱或密碼不正確`（Windows 不允許空白密碼帳號跑排程工作）。
2. `Register-ScheduledTask -LogonType S4U`（不需密碼、不存憑證）→ `REGISTER_FAIL: 存取被拒`（非管理員）。

**Resume（一鍵）**：以**管理員** PowerShell 執行
`50_VERIFIER\register_verifier_task.ps1`
→ 以 S4U 註冊 `SST_E8_VERIFIER`、啟動、驗 principal 與 `result=PASS`、跑 Maker 端負控，最後印 `R16_READY`。產出 `verdict/R16_verdict.json` 即為同候選 R16 收據。

## 3｜本輪未動（如實）

B1（F01–F05）、B4（FIT/AUTH）、B6/B7 的 15 requires 全鏈、B8 原五控制與 16 AUDIT、A5 文件、W0 七件、W1 准入——皆未於本輪推進，仍依第一輪 STATUS 的 E8-H1…H8 具名 HOLD。

## 4｜Claim ceiling

本輪可宣：B3 v2 已同候選 A6 落盤並通過獨立 verifier 的 48 檢查（Maker 身分）；R16 的 principal／ACL／Expected／判別力已具備。
本輪**不可**宣：R16 已成立（缺提權那一步）、B3 產品已接受（365 unit 全 ORACLE_UNBOUND）、W0 完成、W1 准入。
