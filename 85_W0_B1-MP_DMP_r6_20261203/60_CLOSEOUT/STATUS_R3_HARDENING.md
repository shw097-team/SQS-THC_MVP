# STATUS_R3 — B7 v3 硬化、B6 v3 候選、Native 簽署路徑

> 2026-12-03（Asia/Taipei）｜`LOCAL_ONLY / ENGINEERING_EVIDENCE / W0_PARTIAL / W1_NOT_ADMITTED / FIN_ORDER=DENY`
> 承接 `STATUS_R2_COMMITS.md`。本檔記錄三件事：B7 檢查器六項硬化、B6 typed 解析修復候選、以及退出 localhost broker 的 Native 簽署路徑。
> 本輪**未新增任何 COMMIT**：Native 簽署卡在密鑰未解鎖（見 §4），且 B6 若單獨 COMMIT 會使 B7 的 `input_refs.b6` 失效。

## 1｜B7 exact-set 六項硬化（`b7_exact_set_v3.py`）

依 DMP／你的指令逐項落地，並以 13 臂反證證明「真的會紅」，不是只會綠。

| 項 | 實作 |
|---|---|
| digest 大小寫 | `norm_hex()` 一律小寫比較；任一 nibble 不同仍拒 |
| 獨立 Expected | 期望集合由四生產者 payload ＋**B7 自身 Unit disposition 的規則**導出，**不讀 B7 的 `hold_set`** |
| identity | 主鍵改為 `(source, unit_id)`，key 為屬性；key 不符 → `KEY_MISMATCH`，unit_id 錯綁 → `UNIT_ID_MISMATCH` |
| reason 判別 | 不用「非空」，改為**宣告式規則**（見下），reason 必須等於其生產者欄位所隱含的代碼 |
| 382 筆差異 | 以上述規則全數解析；`A12_RULE_IS_TOTAL` 證明沒有任何宣告 reason 逃出規則字彙（`outside_rule == []`） |
| 假綠漏洞 | 空集合、單一來源、數量相等但鍵錯、reason 清空、reason 看似合法的錯碼、foreign Owner、resume 抄 reason、unit_id 錯綁、重複記錄，全部會紅 |

**宣告式等價規則（逐筆可驗，非人工判讀）**

| source | B7 reason 必須等於 |
|---|---|
| B3 | `EXACT_NOT_READY::<disposition>`；當 disposition 為 `APPLICABLE_DESIGN` 時為 `POINTER_HOLD::<disposition>` |
| B4 | 生產者 hold 的 `reason`，逐字 |
| B5 | `<disposition>` |
| B6 | `<physical_status>`（51/51 實測相符） |
| B7 | `<unit disposition>`；`EXPECTED_NOT_OBSERVED` 必須帶 hold |

Owner 判別：每筆 owner 必須含 `<BID> 唯一 Writer`（五源實測 100% 符合）；Resume 判別：不得為空、長度 ≥ 8、且不得等於 reason。

**結果**：`B7_EXACT_SET_V3.rev2.json` → `EXACT`，437 keys / 453 records，`hard_findings = 0`；`SELFTEST_B7_V3.rev2.json` → **13/13 PASS**。

**本輪自查抓到的真漏洞（值得記錄）**：A02 起初 FAIL，原因是 `input_refs` 的鍵是小寫 `b3..b6` 而 pins 的鍵是大寫 `B3..B7`，`b in pins` 恆為 False，**`input_refs_wrong` 結構上永遠是空的**——一個典型的假綠。已修為 `pin_by_lower`。這正是「六項假綠漏洞」中最隱蔽的一類：檢查器看似在做比對，實際永遠比不到。

## 2｜B6 v3 候選（typed 解析自主修復）

依你的授權：只修原明確的 typed 解析，不猜 63 欄型別、不宣 `ABI_BOUND`。

| 項 | 值 |
|---|---|
| 候選 | `60_CLOSEOUT/candidates/FHSConsumerExitEdge.draft.v3.md` |
| sha256 | `c936e936a0945ca83cf94d588361ad0cf9a5936737bc7f343db0f5ed149fa7a5` |
| bytes | 119,418 |
| 結構核 | `A5_STRUCT_B6_V3.rev2.json` → **18/18 STRUCT_OK** |

變更內容：`detail.payload` 由「Python literal 字串」改為其所指的值——111 個 unit 的 list literal 轉為 JSON 陣列；**RECOVERY 2／COMPAT 6 共 8 個 unit 為散文，保持字串不動**。

明確未做：未新增任何欄位（`no_new_top_keys`／`no_new_unit_keys`／`detail_keys_unchanged` 皆 PASS）、未加入任何 `abi`／`type`／`schema` 欄（`no_type_or_abi_key_added` PASS）、`decision`／`physical_status`／`writer` 全等、`off_claim`／`parity_claim` 未動、`FIELD_PRESERVED_ABI_UNBOUND`／`FIELD_IDENTITY_KEPT` 未動。`value_identity_preserved` 證明轉換前後的資訊內容完全相同。

## 3｜B6 → B7 的重釘義務（不可單獨 COMMIT 的原因）

以 B6 v3 代入現行組合，B7 v4 檢查結果為 `HOLD_SET_NOT_EXACT` 而 `hard_findings = 0`——差異全部落在 `input_refs_wrong: ["b6"]`：B7 v4 的 `input_refs.b6` 仍釘舊值 `e58f8eec…`，而 B6 v3 已是 `c936e936…`。

這是 change cone 的正常作用，也是「B6 單獨 COMMIT 會讓下游引用立刻失效」的實證。依「不因每個小修補反覆升版」，正確批次是：**B6 v3 COMMIT ＋ B7 v5（僅重釘 `input_refs.b6`）COMMIT**，一次到位，之後不再動。兩筆需 2 個簽章。

## 4｜Native 簽署路徑（退出 localhost broker）

| 構件 | 狀態 |
|---|---|
| `~/.ssh/sst_owner_ed25519`（Owner 金鑰，`sst_owner_signing`） | 存在，**有口令保護**（實測 `-P ""` 回 `incorrect passphrase`） |
| `~/.ssh/sst_allowed_signers` | 已建立，內容為 `sst-owner@sqs-thc ssh-ed25519 AAAA…`，**純公鑰、無秘密** |
| principal / namespace | `sst-owner@sqs-thc` / `sst-a6` |
| `native_sign.py selftest` | **6/6 PASS**：POS、錯 namespace、錯 principal、改 bytes、foreign trust root、缺簽章 |
| `native_sign.py sign`（真金鑰） | **`KEY_LOCKED`，fail closed，未產出任何簽章、未接觸口令** |
| Windows `ssh-agent` 服務 | `STOPPED`，啟動需提權；本代理非 admin |

**判決：Native 路徑在機制上已完成並自證可判別，唯一缺口是金鑰解鎖這一個人工動作。** 依 DMP §09.2，口令只能由 OWNER 在可信本機介面輸入，本代理不代輸、不代存、不經聊天接收。

**Resume（單一動作）**：OWNER 在自己的 shell 執行

```
eval $(ssh-agent -s) && ssh-add ~/.ssh/sst_owner_ed25519
```

之後本 session 的 `native_sign.py sign` 即可直接產出 detached 簽章與 receipt，**完全不再需要 localhost broker**。若 OWNER 選擇不開 agent，則本波所有產品 COMMIT 一律 `PARK`，不退回舊 signer。

## 5｜目前具名 HOLD

| ID | 內容 | Resume |
|---|---|---|
| `H-NATIVE-SIGN` | Owner 金鑰未解鎖，Native 簽章不可用；不退回 broker | 上述 `ssh-add` 一行 |
| `H-B6-B7-BATCH` | B6 v3 與 B7 v5 需同批 COMMIT（否則 `input_refs.b6` 失效） | 簽章可用後 2 op 內完成 |
| `H-R16` | 仍只有程序分離，無不同真實 effect principal | 原 Source/Reader/Policy 具名採納一個非 Maker 權限的 Checker，並過四負控 |
| `H-DOC14`／`H-AUDIT16`／`H-ORACLE`／`H-R12`／`H-W1` | 未解 | 見 STATUS_T1 §5 |

## 6｜claim ceiling

可主張：B7 檢查器已具六項硬化並經 13 臂反證（含抓出一個結構性假綠）；B6 v3 候選只改 `detail.payload` 的表示法、資訊內容不變、未斷定任何欄型或 ABI；Native 簽署機制已自證可判別真偽簽章與主體。
不主張：B6 v3 或任何新版本已 COMMIT、已獲接受；R16 成立；W0 或 W1 任何一件成立。
