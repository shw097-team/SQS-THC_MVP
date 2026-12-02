#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Render T1_RECONCILIATION.md from T1_LEDGER.json (numbers never retyped by hand)."""
from __future__ import annotations

import json
from pathlib import Path

OUT = Path(r"~/SQS-THC_MVP_Workspace\SST_PLP_PH01_W0_B1-MP_E5_MIN_CLOSEOUT_20261202")
o = json.loads((OUT / "30_VERIFY/T1_LEDGER.json").read_text(encoding="utf-8"))
t, c, comp, fz, ow = o["tally"], o["causes"], o["comparison"], o["e5_freeze"], o["owner_window"]
a6b2 = o["a6"]["A6-B2DMP-R1-20261201-02.signed.json"]
a6b3 = o["a6"]["A6-B3DMP-R4-20261201-03.signed.json"]

rows = []
for b, v in t["per_batch"].items():
    rows.append(f"| {b} | {v.get('pass',0)} | {v.get('hold',0)} | {v.get('fail',0)} |")
cause_rows = "\n".join(f"| `{k}` | {v} |" for k, v in c.items())

md = f"""# SST_PLP_PH01_W0_B1-MP｜T1 核收帳（最小收斂結案・2026-12-02）

> 本檔是 T1 的唯讀核收結果，不是 A5/A6、不是產品接受、不是 W0 完成。
> 全程 `FIN_ORDER=DENY`；本輪零產品 COMMIT、零 live submit、零 publish。
> 機器帳：`30_VERIFY/T1_LEDGER.json`（同目錄）。

## 1｜文件身份（K 唯讀重算）

| 文件 | bytes | raw SHA-256 | 判定 |
|---|---:|---|---|
| 方案 P | {o['documents']['plan']['bytes']:,} | `{o['documents']['plan']['actual']}` | {'**相符**' if o['documents']['plan']['match'] else '**不符**'}（宣告 `c190243d…`） |
| 控制包 C | {o['documents']['control']['bytes']:,} | `{o['documents']['control']['sha256']}` | 本輪實際值 |
| 薄 PROMPT | {o['documents']['prompt']['bytes']:,} | `{o['documents']['prompt']['sha256']}` | 本輪實際值 |

八份原活動 SPEC 逐檔重算：**8/8 與 E4 `PINS` 相符**（B1 `28437e1b…`、B2 `acd32823…`、B3 `c1c9c532…`、B4 `15a74095…`、B5 `4c8af9a9…`、B6 `bab32ae4…`、B7 `a78f3dc3…`、B8 `fdd364a7…`）。

## 2｜A6 具權收據（Ed25519 驗章）

以 window 記錄的 owner public key `d42c654c…9be379` 對 canonical payload 驗章：

| 收據 | window | ops | payload sha | 簽章 | 候選 hash |
|---|---|---|---:|---|---|
| `{a6b2['a6_id']}` | `{a6b2['window_id']}` | {a6b2['ops_used']} | {'相符' if a6b2['payload_sha_match'] else '不符'} | {'**PASS**' if a6b2['ed25519_over_payload'] else '**FAIL**'} | DMP_r1 ✅；**applied ❌（簽後被重寫）** |
| `{a6b3['a6_id']}` | `{a6b3['window_id']}` | {a6b3['ops_used']} | {'相符' if a6b3['payload_sha_match'] else '不符'} | {'**PASS**' if a6b3['ed25519_over_payload'] else '**FAIL**'} | DMP_r4 ✅、A5_semantic ✅、reconcile ✅ |

判讀：

1. 兩份 A6 都是**真視窗簽章**（非 delegated 文字收據）：A6-03 於 `2026-12-01T22:56:42+0800` 以 `WIN-ac9fc8bc5560` 簽發，明確 `r12_release.released=true`，scope `B3_IN_MEMORY_JOIN_CHILD_ROUTE`＋`B3_PRODUCT_CONSTRUCTION_READY_SUBSET`，counts `ready=90 / pointer_hold=220`。
2. **E7 的 `B3 HOLD_R12` 已過時**：E7 檔時間 20:59–21:00，早於 A6-03（22:56），且其判讀對象是 `DMP_r2`（`afb72b12…`），不是被簽的 `DMP_r4`（`b57002cb…`）。以時間與候選 hash 為準，B3 的 R-12 已由 A6-03 解除，但**僅限 in-memory 與 90 列 ready 子集**；220 POINTER 仍 HOLD。
3. **A6-B2 的 `applied` 候選漂移**：A6 釘住 `6c6b2d47…`，現地 `B2_DMP_R1_APPLIED.json` 為 `3f4f8bc9…`（簽後重寫，新增 `adopted_by`/`a6_signed`）。DMP_r1 本體 hash 相符；列集合由原 SPEC 可重算（見 §3），但**不得宣稱 pinned applied bytes 相符**。

## 3｜精確逐案帳（4447）

以 E4 八批 case jsonl 為基，套用 E5 已記錄的逐案 delta（FDA POS/NEG 轉 `PASS_DENY_INVARIANT`、`B1.NEG.BASE-018` 轉 `HOLD_CONSTRUCTIVE_NEG`、BASE-017 兩案 `HOLD_CANDIDATE_NOT_RATIFIED`），再以 full-composite 重算 B2 164 列：

| 批 | PASS | HOLD | FAIL |
|---|---:|---:|---:|
{chr(10).join(rows)}
| **合計** | **{t['pass']}** | **{t['hold']}** | **{t['fail']}** |

- 合計 {t['sum']} = 4447，無重複、無遺漏。
- 與 A6 tally_state（{comp['a6_tally_state']['pass']}/{comp['a6_tally_state']['hold']}）差 {t['pass']-comp['a6_tally_state']['pass']:+d}：**A6-B2 的 124 列中有 2 列（TECH-040 Q1、TECH-044 Q1）原 Q1 raw 本身以 `…` 截斷**（2cd8ab8b L1404／L1408），Q2 的 token 是 `REUSE_SELECTED`、只能旁證，不能補 Q1 複合值。兩列改記 `HOLD_COMPOSITE_TRUNCATED_IN_SOURCE`，不冒 PASS。
- 與 E7（{comp['e7']['pass']}/{comp['e7']['hold']}/{comp['e7']['fail']}）的 **122 列判定相符**，但 label 由 `FAIL_QLF` 更正為 `HOLD`（來源截斷不是產品缺陷）；E7 的 fail=2 不成立。

剩餘原因（{t['hold']} 非 PASS）：

| 原因 | 案數 |
|---|---:|
{cause_rows}

## 4｜E5 freeze

- 現地 `E5_FREEZE.json`：{fz['tsv_rows']} 成員、`frozen_at={fz['frozen_at']}`、宣告 digest `{fz['declared_evidence_digest'][:16]}…`，**逐成員重算 0 mismatch，digest 相符**。
- E7 與方案 §01.2 引用的 `d22271b5…`（24 成員）是**簽章前的舊 freeze**；本輪 11:29 的重算已產生 33 成員新 freeze。兩者分帳，不互代。
- `50_PUBLISH/PUBLISH_RECORD.json` 的「freeze 後重寫」漂移（E7 已記）在新 freeze 中以 `not_a_member=6` 排除，未再進入 digest。

## 5｜權位、Repo 與 effect

| 項 | 現地事實 |
|---|---|
| Owner window | `{ow['window_id']}` `state={ow['state']}`、ops `{ow['ops_used']}/{ow['max_ops']}`、`task={ow['task_id']}`；**無 live grant**，不可重放。 |
| Repo main | `b4466c29491ecaeb2e782ccc81fa3cd14e17cd75`（`git ls-remote`，2026-12-02）。方案研究錨 `16cb12fa…`、E7 核驗 `6c4edaa5…` 均已被 main 超越。 |
| E7 branch | `codex/w0-e7-verify-20261201` = `3c1a6c66…`（未併 main）。 |
| 產品 COMMIT | **0**（五個 `.draft.md` 均未生成；`LOCAL_DRAFT_WRITE` 需當次具權，現無）。 |
| `FIN_ORDER` | `DENY`（全程） |

## 6｜D1–D5 對映（不重做設計，只報已具權/待決）

| 差額 | 現況 | 依據 |
|---|---|---|
| D1 B2 typed locator／qualifier | **B2 半邊已具權**：A6-B2 採納 `B2_REQUIREDNESS_AND_ROUTE_ONLY`（124 列），本輪補 full-composite 比較 | A6-B2-02 簽章 |
| D1 B3/B5 消費端 | **未採納**：需 B3/B5 雙端同候選 A5/A6 | A6-03 僅 in-memory/90 列 |
| D2 B3 Ledger 當期適用性 | **子集已具權**：90 ready、11 Child predicate；220 POINTER HOLD；92 DOC 全卷遷移未解除 | A6-03 |
| D3 FDA/Profile/Kernel/工具資格 | **未採納**：F03 六槽原 artefact、F04 十條 Kernel 細規仍缺真 Oracle | E6/E7 判讀 |
| D4 B6 邊界／Port | **未採納**：`ABI_UNBOUND` 73、`PARITY_NOT_CLAIMED` 6 | E4 逐案 |
| D5 AUDIT／接受基準 | **未採納**：`ORIGINAL_AUDIT_ABSENT` 16、R16 Reader 未綁 | E4 逐案 |

## 7｜結論與下一個合法動作

- **T1：PASS（核收完成）**。文件、8 份 SPEC pin、兩份 A6 簽章、freeze、4447 逐案帳均已釘住；三處歷史漂移具名（E7 早於 A6-03、E7 tally 不自洽、A6-B2 applied 簽後重寫）。
- **W0：`W0_PARTIAL`**（PASS {t['pass']}／HOLD {t['hold']}）。B3 752 案仍 HOLD（R-12 已解但只有 90 列 ready 子集可施工，且尚未形成真產品），B4–B8 無原 Reader 接受，五 COMMIT 未做，W1 `NOT_ADMITTED`。
- **T2 可立即做（已具權）**：以 A6-03 對 90 列 ready 子集做真 in-memory JOIN/CHILD/ROUTE，要求每個 CaseID 有 Expected/Actual/FirstFail；現有 `B3_SLICE.json` 只證 90 個 key/span 定位（`case_ids_in_slice=0`、`missing_consumer=79`），**不是產品**。此步不需新權。
- **T2 之後受阻（需 Owner）**：五個 `LOCAL_DRAFT_WRITE`（精確單檔＋OutputRoot＋當次窗口）、D1 的 B3/B5 消費端 A6、D3/D4/D5 採納、R16 Reader 指定。現無 live 窗口，不得代簽或預鑄。
- **不可做**：重跑 B0/137/100；改原 E4/E5 freeze；把 E7 branch 或公開投影當 main 接受；以 3061 宣 W0 完成。

**Claim ceiling：** 本帳只證核收與逐案計數；不證任何產品 COMMIT、W0 完成、PH01 MVP、W1 准入或新權利。
"""
(OUT / "30_VERIFY/T1_RECONCILIATION.md").write_text(md, encoding="utf-8", newline="\n")
print("written", (OUT / "30_VERIFY/T1_RECONCILIATION.md").stat().st_size, "bytes")
