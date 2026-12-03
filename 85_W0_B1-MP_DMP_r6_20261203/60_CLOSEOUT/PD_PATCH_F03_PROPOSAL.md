# PD_PATCH 提案｜F03：B5 recipe 對 B6 §04.EX 的定位缺 pin

> 狀態：**`PROPOSAL_NOT_ADOPTED`**（HERMES 擬稿，未採納、非規格、不改任何活動 SPEC）
> 依據：`AUDIT …整合破壞性驗收審查報告_2026-11-24_r1.md`（raw sha256 `04a5d0b523cf15e99ed8d3c53d92c9080bca9170617e34c54b6dd800332a1e51`）§F03（P3）
> 判定現況：`30_VERIFY/B8_CONTROL_CHECK.json` → `CTL-F03 = OPEN`（2 次引用、0 個具名 sha）
> 目標文件：`SST_PLP_PH01_W0_B5_執行控制小包_實質正文_2026-11-26_r4_Native-first_HERMES_FINAL.md`（raw sha256 `4c8af9a9fc1c8941d97bf6f3273ba51b4e331446f25788b762ebf33972dea29e`）
> 採納主體：**原 B5 作者**（PD_PATCH）＋ 原 S5 Reader／A5／A6；HERMES 無權自採。

## 1｜缺陷

B5 兩處把「讀 B6 §04.EX 的設計」寫成「**設計 pin**」，但沒有給 pin 值（檔名／raw SHA／行 span／clause SHA）。讀者無法判定當期讀的是哪一份 §04.EX，也無法在 B6 改版時判斷 B5 是否需重釘。

## 2｜既有 pin 就在 B6 正文內（不需外部研究）

`SST_PLP_PH01_W0_B6_執行控制小包_實質正文_2026-11-26_r4_Native-first_HERMES_FINAL.md`（raw sha256 `bab32ae40e0caca101f1fe87c28b5aaf77ce3249dbaecc927cf05f68b59c2f00`）已自帶：

| 項 | 值 |
|---|---|
| 節 | `#### 04.EX｜20條Consumer的實質差額` |
| 行 span | L280–690（下一節 `04.P` 起於 L691） |
| clause SHA | `a198e61a9a9357fd4552b9425b32054304f7043d02e996ee48b80b7182fa1018` |
| 上游 | 直接 r2 SHA `d40ab40b3ae38e500212af475a35d1effda2f155b26513ef8f847a9648b040e0`／clause SHA 同上 |

## 3｜最小變更（僅文字，不動任何 Unit／Case／payload）

**L129 現文**
```
B5 只讀 B6 §04.EX **設計**；不是等待 B6 未來產品。
```
**L129 新文**
```
B5 只讀 B6 §04.EX 的**已釘設計**（`SST_PLP_PH01_W0_B6_…_2026-11-26_r4_Native-first_HERMES_FINAL.md`，raw sha256
`bab32ae4…2f00`，L280–690；clause SHA `a198e61a…1018`）；不是等待 B6 未來產品。
```

**L170（B5.RECIPE 列）現文片段**
```
只讀 B6 §04.EX 設計 pin，非產品 requires
```
**L170 新文片段**
```
只讀 B6 §04.EX 已釘設計（檔名@raw sha256 `bab32ae4…2f00`＋L280–690＋clause SHA `a198e61a…1018`），非產品 requires
```

## 4｜效果與界限

- 只增加定位資訊；`B5.RECIPE` 的 recipe／enable predicate／失敗回復欄位與 85 Unit 皆不動。
- **不**構成 ABI 綁定：§04.EX 的 20 Edge 契約與 DOC14 的 8 Port／63 欄 ABI 是兩件事，`H-DOC14` 不因此解除。
- **不**改 B6 任何字；B6 raw SHA 為引用對象，不因本提案變動。

## 5｜採納後可機檢

採納後重跑 `python 10_CODE/b8_control_check.py --out <新名>`，`CTL-F03` 應由 `OPEN` 轉 `CLOSED_IN_ACTIVE_SPEC`（判準：`B6[^\n]{0,40}§04\.EX[^\n]{0,80}[0-9a-f]{64}` 至少命中一次）。若仍 `OPEN`，代表文字未含 64 hex，不是檢查器問題。

## 6｜Resume

| 項 | 值 |
|---|---|
| Owner | 原 B5 作者（PD_PATCH）＋ 原 S5 Reader |
| 前置 | 規格 A5（同候選）／A6（具權採納）；本提案不得直接改動活動 S5 |
| 撤銷 | 還原上述兩處文字即可；無其他副作用 |
| 現況 | `PARK_UNTIL_DELTA`：等原作者採納，HERMES 不自採、不以產品 COMMIT 冒充規格修補 |
