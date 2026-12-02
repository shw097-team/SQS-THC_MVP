# STATUS_R4 — OWNER 裁決落地、B6 v3／B7 v5 批次 COMMIT、第二次發布

> 2026-12-03（Asia/Taipei）｜`LOCAL_ONLY / ENGINEERING_EVIDENCE / W0_PARTIAL / W1_NOT_ADMITTED / FIN_ORDER=DENY`
> 承接 `STATUS_R3_HARDENING.md`。本檔記錄 OWNER 對簽署路徑的裁決、以及依該裁決完成的 B6 v3 ＋ B7 v5 批次。

## 1｜OWNER 裁決（本檔生效）

| 項 | 裁決 |
|---|---|
| owner key passphrase envelope／口令視窗 | **保留**，不因源自 FHS／SBL／HGK 即視為阻斷性殘留；不強制隔離、刪除、遷移或重建 |
| 三車道協作能力 | 保留，僅承擔按需專業協作、模型調用與核證；不新增第二治理層、不強制固定三模型或全車道在線 |
| OpenSSH 等成熟原生工具 | **可選替代，不列本波強制遷移** |
| 修補範圍 | 僅對已證明造成當期必要效果阻斷、越權、不必要硬依賴或安全缺陷者作最小修補；無合法修補才成熟等價替換 |
| 普通 BUG | 自主施工，不重複請示 |
| 缺件 | 只停實際相依效果，合法兄弟續行；`FIN_ORDER=DENY` 不變 |

**對本波的直接影響**：`native_sign.py` 由「替代路徑」降為**已自證的可選件**（6/6 機制自證，金鑰有口令故 `KEY_LOCKED`，不列阻斷）；簽署回到既有口令視窗，`STATUS_R3` §4 的「唯一缺口」宣告失效並撤回。

## 2｜視窗

未重開。`WIN-098188a241a2` 仍 `usable=true`、`broker_alive=true`，scope 已含 `b6_commit`／`b7_commit`／`index_update`／`publish`，ceiling `HOST_OPERATIONS`，本輪用至 **ops 4 / 8**。

**為何不重開**：重開會重寫 rights receipt，使已簽的 B5 v6／B7 v4 之 rights 釘失效；且第二個視窗會被靜默拒絕（OWNER 在畫面上看不到任何視窗）。

## 3｜兩筆批次 COMMIT

| BID | A6 | candidate sha256 | bytes | op |
|---|---|---|---:|---:|
| B6 | `A6-B6COMMIT-V3-20261203-01` | `c936e936a0945ca83cf94d588361ad0cf9a5936737bc7f343db0f5ed149fa7a5` | 119,418 | 3 |
| B7 | `A6-B7COMMIT-V5-20261203-01` | `b21074131e0e8ef5f9ef5789d2bfbcb82c42d48c15b452a0313f2a032dc6410a` | 136,708 | 4 |

**B6 v3**：`detail.payload` 由 Python literal 字串改為其所指的值（111 unit 轉 JSON 陣列；RECOVERY 2／COMPAT 6 共 8 個散文保持字串）。結構核 `A5_STRUCT_B6_V3.rev2.json` **18/18**：units 119、identity/order 全等、`decision`／`physical_status`／`writer` 全等、無新增欄位、無新增 `abi`／`type`／`schema` 欄、`value_identity_preserved`。**未斷定任何欄型、未宣 ABI_BOUND。**

**B7 v5**：僅 `input_refs.b6` 重釘 `e58f8eec…` → `c936e936…`。結構核 `A5_STRUCT_B7_V5.json` **12/12**：units／`hold_set`（453 筆）／其他所有欄位與 v4 全等，diff 恰為 `{b6}`。

**批次理由**：B6 body 一變，B7 的 `input_refs.b6` 立即失效（實測 v4 代入 B6 v3 得 `input_refs_wrong=["b6"]`）。故兩筆同批，之後不再重釘。

## 4｜核證

| 檢查 | 結果 |
|---|---|
| B7 exact-set v3（live current） | **EXACT**：437 keys / 453 records 兩側相等，`hard_findings 0`，`input_refs` 4/4 正確 |
| B7 檢查器反證臂 | **13/13 PASS**（含 refs 鍵大小寫造成的結構性假綠已修） |
| 索引 | current 恰 5 件（B3 v2／B4 v4／B5 v6／B6 v3／B7 v5），15 條 last_good 路徑與 hash 全核；v2／v4 已移 `90_SUPERSEDED/products/` |
| 產品目錄 | `products/` 恰 5 檔，一 BID 一版 |

## 5｜發布（第二次增量）

| 項 | 值 |
|---|---|
| commit | `a147681` → **`547010c`**（fast-forward，無 force） |
| 增量 | 18 項（2 產品、2 A6、6 核證、5 程式、索引、STATUS_R3、v4 歸檔） |
| 遠端讀回 | `main = 547010c95d50200926b31b494b6fe22513a6e9ba`；5 個成員 base64 解碼後重算 **5/5 相符**，兩產品 sha 等於各自 A6 內釘住的 candidate sha |

## 6｜仍未成立

| ID | 內容 |
|---|---|
| `H-R16` | 仍只有程序分離 PASS（4 件、缺 B4、只到 v3），無不同真實 effect principal |
| `H-DOC14` | 63 欄型別仍未具；B6 v3 明確不宣 ABI_BOUND |
| `H-AUDIT16` | A01–16 原文未具 |
| `H-ORACLE` | B3 11 Child 原值、B2 80 non-Q 父源 raw、F04 十細規未具 |
| `H-R12` | B3 三前置未具 |
| `H-W1` | W1 入口包未具 |

**W0 七件：一件未成立。** `W0_PARTIAL`、`W1_NOT_ADMITTED` 維持。

## 7｜claim ceiling

可主張：B6 v3 與 B7 v5 是在 `WIN-098188a241a2` 下、對凍結候選簽章後單檔寫入並逐 byte 讀回的真產品版本；B7 相對四上游 exact（437 keys／453 records）且六項硬化經 13 臂反證；B6 的 typed 化資訊內容不變且未宣任何 ABI。
不主張：任何原 Reader／R16 接受、W0 或 W1 任一條件完成、DOC14 已具。
