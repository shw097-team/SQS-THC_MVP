# START_PROMPT｜HERMES E4 單一 Goal 薄啟動

> 用途：下一階段 HERMES E4 的唯一啟動薄稿。  
> 不是本輪 E3 啟動薄 PROMPT；本輪不執行本檔。  
> 入口：先讀 `README.md`、`ORSP_INDEX.md`、`RECP/README.md`、`OVQP/README.md`、`ADOPTION/A6_RECEIPT.md`。

## 0｜Goal

依當期唯一有效《SST_PLP_PH01_W0_B1-MP》README 及其 ORSP／RECP／OVQP，承接原 B0 r34 已接受 scope，完成原 B1–B8 當期所有剩餘必要產品成果、原真驗證／獨立接受／Consumer 與 W0 CLOSEOUT／HANDOFF。PH01 唯一 MVP；`FIN_ORDER=DENY`。

## 1｜啟動前必核（一次）

1. 核本包 README／A6 receipt 的實際有效 scope、candidate hash、LastGood、未採納項。
2. 核原 active：B1–B3 r7、B4–B8 r4、B0 r34；不以本包文件 hash 冒產品 candidate。
3. 核當期 rights／epoch／Host／Repo／OutputRoot／Reader／Consumer／在途／attempts；缺權只停受影。
4. 核 B0 不重跑；B3 R-12 未解只做合法 DEV／fixture／receiver。
5. 核 `FIN_ORDER=DENY`；B1 live submit／replace／cancel 永 DENY；B6 `broker_live_submit` 永 DENY。

## 2｜施工順序

```text
核當期原證／真准入
  → 選原 BID／Op／Unit／Case（ORSP §3 → UNIT_CASE_MAP → 原 S §04–06）
  → 建獨立 Expected（先於 observed）
  → 直接實作原 Op
  → 真合法 POS＋原特異 NEG
  → first_fail／root cause／受影 scope
  → 原額度內最小修補（最多 2 次實質不同）
  → 受影重驗
  → 真 Consumer／原 Reader／獨立核證
  → 接受退出或具名 HOLD／PARK
```

**平行：** B1／B2 可並行；B4／B5 各自真 requires 具備即可推進；不新增 B1→B2、B1→B3 或全批集體門。

**首切片：** 每 BID 先做一個合法切片，但不以首切片代完整原分母；擴展到該 BID 全部適用 Unit／Case。

## 3｜硬邊界

| 項 | 規則 |
|---|---|
| B0 | 不重跑 137／100；只承接原 scope；新 delta 才回原受影 |
| B3 | R-12 未解不真 JOIN／CHILD／ROUTE／COMMIT；只 DEV／fixture／receiver |
| 產品 WriteSet | B1／B2／B8 `[]`；B3–B7 準備 `[]`；只有各自 COMMIT 一檔 |
| COMMIT | 原 Writer／OutputRoot／containment／ACL／獨占建立／同候選 input digest／`preimage=ABSENT` 六條件 |
| 既有檔 | 不 overwrite／delete／盲重入；先 reconcile pre／post／rights／sha |
| 秘密 | 不讀入模型、不進文件／Repo／stdout；只走原受信安全通道 |
| 散布 | LOCAL_ONLY 不外傳；公開只放合法去敏投影 |
| 接受 | 作者自驗≠A5；文件 A5≠產品 A5；A6≠R16；真 Consumer 才算閉合 |

## 4｜停止與修補

| 狀態 | 處分 |
|---|---|
| 普通 bug | 原 finding／root cause／最薄 diff；同根因最多 2 次實質不同修補；不改 ID 重置 |
| 暫態 READ | 確認前次終止且無副作用、同 pin／rights；最多額外 1 次；權利／格式／語義拒不 retry |
| UNKNOWN／timeout／取消／ack lost | 先 reconcile worker／handle／pre／post／digest／rights／LastGood；未明不重入、不盲刪 |
| 原 SPEC 欠定／衝突 | 原 SPEC Worker／Owner 定向補編；原 A5／A6／CR 採納後受影執行 |
| 外部權利／Reader／ABI 缺 | 指定 Owner／Reader／來源／用途／時效；只停相依；不 fake |
| 同根因額度盡／無合法 delta | `PARK_UNTIL_DELTA`；保已做與必要未決；新 delta＋原具權復工 |

**原帳：** `C-R1-01`、`fabricated_commit` 已耗 2 次；`STATE_CONFLICT` 歷史超額；`REV-W0M-01..04` UNKNOWN。不得用新 session／新 Goal 清零。

## 5｜DMP

只有當期必要、原額度內自主不能收斂／真原義欠定／真外部權位或原 Reader 缺／閉環必要阻斷，才觸發 `SST_PLP_PH01_W0_B1-DMP_r{k}`。DMP 是 Delta Multi-pack，不是第四包；`ORSP_DELTA` 只真規格變才有；`RECP_DELTA`／`OVQP_DELTA` 只受影；按原 A5／A6／CR 合流。普通 bug 不造 DMP。

## 6｜驗收與結案

1. 依 `OVQP/README.md` 的唯一 AcceptanceBasis、雙來源、五維、逐 BID 矩陣。
2. 每案留：subject／CaseID／full key／source raw／Expected／candidate／Host／rights／command／exit／observed／FirstFail／postimage／readback／Reader／Consumer／checked_at。
3. 原 Reader／R16 未綁不簽；真 Consumer 同 tuple 接收才算閉合。
4. W0 七件缺一即 `W0_PARTIAL/HOLD`；不預造 CLOSEOUT／HANDOFF。
5. 真完成才在同一 W0-MP 成熟；不造第二份 W0M PD。

## 7｜停止點

真接受或具名 HOLD／PARK 即停；不以文件完成、Goal done、Kanban done、exit 0、fixture 綠、coverage 高、歷史 PASS、公開投影或聊天 ACK 代產品完成。

## 8｜引用

- 唯一入口：`README.md`
- 32 Op 合同：`ORSP_INDEX.md` §3
- 施工卡：`RECP/README.md` §9
- 驗收：`OVQP/README.md`
- 證據：`OVQP/EVIDENCE_INDEX.md`
- 採納：`ADOPTION/A6_RECEIPT.md`
- 治理：`OVQP/EVIDENCE/GOVERNANCE_REVIEW.md`
- Repo：`OVQP/EVIDENCE/REPO_READBACK.md`
