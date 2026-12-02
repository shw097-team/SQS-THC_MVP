# SESSION_HANDOVER｜W0 B1-MP 最小收斂結案（2026-12-02）

## 1｜狀態

- `W0_PARTIAL`：4447 案＝PASS 3059／HOLD 1388／FAIL 0。
- 五個產品 COMMIT：B3 `4f51b7d2…`、B4 v3 `87a81b9b…`、B5 v4 `6fe5989e…`、B6 `c92eba4d…`、B7 `014ee5ba…`。
- 全鏈讀回 PASS（`30_VERIFY/E2E_FULL.json`）；B8 16 AUDIT 原文缺，仍 HOLD。
- `W1 = NOT_ADMITTED`；`FIN_ORDER = DENY`。

## 2｜分層（本波）

| 層 | 位置 | 內容 |
|---|---|---|
| main | `products/`（5 檔） | B3、B4 v3、B5 v4、B6、B7；`PRODUCTS.json` 為清單 |
| LastGood | `90_SUPERSEDED/products/`（本地）／`products/_superseded/`（repo） | B4 v1/v2、B5 v1/v2/v3 |
| 證據 | `30_VERIFY/`、`30_VERIFY/COUNTS/` | CURRENT、T1、B1/B2/B3/B4、E2E_FULL、Subagent 交叉核 |
| 具權 | `40_OPS/` | A6-D1D5、B3/B4/B5/B6/B7 COMMIT 簽章與收據 |
| 歷史 | `90_SUPERSEDED/e2e/`、`90_SUPERSEDED/candidates/MANIFEST.json` | 舊 E2E、候選層 sha 清單 |
| 丟棄 | — | `_publish_wt_83`、`__pycache__` 已依生命週期移除 |

## 3｜下一個 SESSION 的起點

1. 讀 `30_VERIFY/CURRENT.json` 與 `60_CLOSEOUT/CLOSEOUT.md`、`HANDOFF.md`。
2. 未閉合四項：
   - R16：由 OWNER 指定真獨立 principal（不可自派）。
   - B8：16 AUDIT 原文未具，需原 Source；不得以現有 readback 冒接受。
   - B6：117 條 UNKNOWN/DESIGN，需逐 Edge 物理鏈才可切換；現在只是計畫。
   - W1：待 W0 接受後評自身准入。
3. 新產品版本：`owner_window.py open` → 口令 → 簽 → `products/` 新檔（`preimage=ABSENT`）；舊版移 `90_SUPERSEDED`。
4. 發布：`publish_83.py` 的 inline helper 方式（PAT 只在檔案，不入 argv/log）；或 `publish_update.py` 增量。

## 4｜不可變

- `FIN_ORDER=DENY`；LOCAL_ONLY 不出本地；K 唯讀；不 force push；不改歷史 commit。
- 五 COMMIT 各自獨立交易；不得合併為一筆。
