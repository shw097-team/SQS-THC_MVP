# SST_PLP_PH01_W0｜正式 HANDOFF（2026-12-03）

> 唯一現行 HANDOFF（明細版：同目錄 `HANDOFF_DMP_r6.md`，含 §10 R7 續接）
> `W0_PARTIAL`｜`W1_NOT_ADMITTED`｜`FIN_ORDER=DENY`｜產品接受 0 件

## 1｜可直接消費（不重做）

| 產物 | 位置 | 身份 |
|---|---|---|
| 五份產品 current | `…E5_MIN_CLOSEOUT_20261202/products/` | B3 `b9400813`／B4 `914d2941`／B5 `f52c7f9f`／B6 `c936e936`／B7 `03b530f4`（v7） |
| 產品索引 | 同根 `60_CLOSEOUT/PRODUCTS.json` | current 5／last_good 15，逐筆 path＋sha＋a6 |
| A6 收據 | `SST_PLP_PH01_W0_B1-MP_DMP_r6/40_OPS/*.signed.json` | B5 V6／B6 V3／B7 V4／V5／V6／V7 |
| B7 exact-set | `30_VERIFY/B7_EXACT_SET_V3.POST_V7.json` | `EXACT 437/453`、`hard_findings 0` |
| B7 自測 | `30_VERIFY/SELFTEST_B7_V3.POST_V7.json` | 13/13（含 `fixture_pins`，與產物世代綁定） |
| B7 結構 | `30_VERIFY/A5_STRUCT_B7_V7.json` | 15/15（含 331 重算） |
| B4 探針 | `30_VERIFY/B4_FUNC_PROBE.json` | 7 資產 `FUNC_POS_NEG_EXECUTED`、零副作用（正控＋元控制） |
| B8 五控制 | `30_VERIFY/B8_CONTROL_CHECK.json` | F01 24/24、F02 63/63、F03 OPEN、A01A16 BOUND |
| B8 審計矩陣 | `30_VERIFY/B8_AUDIT_MATRIX.json` | A01–A16 16/16 綁定、0/16 執行；F02 dispatch 126 |
| F03 提案 | `60_CLOSEOUT/proposals/PD_PATCH_F03_PROPOSAL.md` | `PROPOSAL_NOT_ADOPTED`（規格層，非產品） |
| 發布收據 | `30_VERIFY/PUBLISH_RECEIPT_r7.json`、`_r8.json`、`_r9.json` | commit 固定連結見檔內 |

## 2｜新 session 開工順序

1. `skill_view('sst-w0-batch-execution')`＋`references/hold-set-join.md`、`references/controls-and-drift.md`。
2. 讀本檔與 `HANDOFF_DMP_r6.md`（§5 具名 HOLD、§10 R7 續接）。
3. 核現地：`products/` 5 檔 sha、`PRODUCTS.json` current、`40_OPS` 5 張 A6。
4. `python 10_CODE/b7_exact_set_v3.py --out <新名>` → 應得 `EXACT 437/453`；`selftest_b7_v3.py --out <新名>` → 13/13。**兩者都吃 `--out`**，且檔名由 index 解析（勿改回寫死版本號）。
5. `owner_window.py status`；不足再請 OWNER 開窗（一次成批，勿為文字單開）。
6. 才動 §5 的具名 HOLD；其餘合法 READ／DEV 可並行。

## 3｜不要做

- 不重跑 B0（137／100）、不重簽未受影版本、不為更新日期開窗。
- 不以 hold 記錄自身字串 join（會得 52/2 假數）；以所屬 unit 的 key 為權威。
- 不以「case id 存在」代替「三個 FirstFail 互異」（F01 的真 predicate）。
- 不以結構 PASS／COMMIT／程序分離／局部切片冒充接受。
- 不把 A01–A16 的「原文已綁」讀成「已審結」（0/16 執行）。

## 4｜下一步（依可動性）

| 序 | 工作 | 需窗口 | 前置 |
|---:|---|---|---|
| 1 | F03 PD_PATCH 採納（原 B5 作者） | 否（規格層） | 規格 A5／A6 |
| 2 | B2 80 non-Q 父源 raw／B3 11 Child 原值 | 否 | 原 Domain／Source Reader |
| 3 | DOC14 或雙端等價 ABI | 否 | 原 Port 雙端具權 |
| 4 | R16 真分離 Checker | 否 | 非同一 Maker 權限＋四負控 |
| 5 | C02 B0 R/P/M | 否 | 原 `RequiredSetSpec`＋B0 Reader |
| 6 | W1 讀回與自身准入 | 否 | W1 入口包＋四 Ready |

## 5｜claim ceiling

同 `CLOSEOUT.md` §6：可主張實物、pins、控制與綁定；不主張任何接受、審結、R16、W0 完成或 W1 准入。
