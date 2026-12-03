# STATUS_R5 — B4 十八個 BASE 定位器全部解出（並更正兩次自身誤判）

> 2026-12-03（Asia/Taipei）｜`LOCAL_ONLY / ENGINEERING_EVIDENCE / W0_PARTIAL / FIN_ORDER=DENY`
> 承接 `HANDOFF_DMP_r6.md` §5「可以不動 HOLD 就做的事」的第一項：B4 自身四證據中**可判別的那一部分**。
> 本輪不需簽章，故未開視窗；產物只在 W，未發布。

## 1｜結論

B4 v4 把 18 個 BASE 全部標成 `PATH_UNBOUND` / `BASENAME_ONLY_LEAD` / `NO_RESOLVABLE_ASSET`，並據此給 50 個 HOLD。
**這是定位缺陷，不是資產不存在。**

| 分類 | 數 |
|---|---:|
| 申報路徑在多根下精確命中（`EXACT_LOCATOR`） | **15** |
| 申報無路徑、以 r4 §04.1 具名候選命中（`EXACT_LOCATOR_VIA_DMP_CANDIDATE`） | **3** |
| 未解 | **0** |
| 合計 | **18** |

## 2｜根假設（必須由 Repo/Source Owner 追認）

申報路徑不成立於波根或 MVP repo，而成立於**指定的兄弟根**：

| root | 路徑 | 用於 |
|---|---|---|
| `SQS_THC` | `C:\Projects\Agent_Workspace\SQS-THC` | BASE-002/003/004/005/007/010/011 |
| `AGENT_WORKSPACE` | `C:\Projects\Agent_Workspace` | BASE-001（宣告帶 `SQS-THC/` 前綴）、012–016 |
| `FDA_PROJECT` | `…\FHS\Fabric\FABRIC\fabric-desktop-automation` | 017、018 |

BASE-012–016 同時命中 `AGENT_WORKSPACE\FABRIC\…` 與 `…\FHS\Fabric\FABRIC\…` 兩棵樹，**五個檔案逐一 byte 相同**（同一 sha256）——依批次規則，這是「同一份資產存在兩處」而非衝突，但仍須 Owner 指名哪一棵為權威。

## 3｜兩次自我誤判（都留下紀錄，不刪）

| 版 | 誤判 | 更正 |
|---|---|---|
| rev1 | 每個 basename 命中都記為 LEAD | BASE-001–005 命中的是 `__init__.py`（每個套件都有一個，零判別力）；BASE-013–016 命中的是 `40_OPS/fda_tests/` 下的測試素材。加入 `BASENAME_NOISE` 與 `FIXTURE_LEAD_NOT_AUTHORITY` |
| v2 | 只掃波根與 MVP repo → 0/18 | 漏了指定兄弟根。v3 起改為多根精確 join，並逐一記錄命中的 root |
| v4 | 只保留第一個命中根 | 改為記錄**所有**命中根，兩個根都命中時判 identical/ambiguous |
| v5 | BASE-006/008/009 無申報路徑 | 以 r4 §04.1 具名候選（三 profile、兩 manifest、`data_plane/src/*.py`）補齊，provenance 標 `EXACT_VIA_DMP_CANDIDATE` |

若當時停在 v2，就會把「0/18 可解」當成 B4 已證的實情上報——那正是 skill 明文警告的「乾淨、可信、錯的牆」。

## 4｜這**不能**推論什麼（claim ceiling）

- **不是**功能證據：每一列的 `function_evidence` 仍是 `NOT_PROBED`、`authority_evidence` 仍 `NOT_BOUND`、`physical_evidence` 仍 `NOT_OBSERVED`。
- **不改 B4 決策**：18 個 BASE 仍應留在 HOLD，只是理由由 `PATH_UNBOUND` 換成 `LOCATED_FUNC_UNPROVEN`。以定位器改寫 decision 就是「結構 PASS 冒充接受」。
- **不改 B4 產品**：本輪未產新 B4 版本、未簽章、未動索引。

## 5｜下一個可做的真步驟（不需新 Oracle）

| 目標 | 需要的真證據 | 現有障礙 |
|---|---|---|
| BASE-001..005 五 Kernel | 從 `SQS-THC/src/kernel/*/__init__.py` 取實際 public 介面，跑一次最小合法呼叫，證明 `func` | 需要原 Kernel 的合法 POS 與 Expected；`auth` 需原 R02/R17 具名 |
| BASE-013..018 七 FDA | 從 FABRIC 樹讀 `fda_router.py`/`fda_lease.py` 的實際守衛，對 `broker_live_submit` 真跑 deny 臂 | 需要原 FDA 的合法只讀對照；`H-DOC14` 未解不影響 deny 臂 |
| BASE-007/008/009 | 讀 manifest 與 daily reader 的實際設定，證明「存在且可解析」 | 需原 FSDT/Data Owner 追認 root |

## 6｜產物

| 檔 | 內容 |
|---|---|
| `30_VERIFY/B4_BASE_LOCATOR_V5.json` | 18 列，逐列 declared／root／path／bytes／sha256／class／provenance |
| `30_VERIFY/B4_BASE_LOCATOR.json`、`.rev2.json`、`_V3.json`、`_V4.json` | 前四版，保留（記錄三次自我更正） |
| `10_CODE/b4_base_locator.py`、`b4_base_locator_v3.py` | 解析器（多根，含 noise/fixture 分類） |
