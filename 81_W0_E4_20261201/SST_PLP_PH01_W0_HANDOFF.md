# SST_PLP_PH01_W0｜HANDOFF（2026-12-01，W0_PARTIAL）

## 1｜一句話狀態

B0 仍 `COMPLETE`（未重跑）；B1 `PARTIAL 31/60`；B2 `2,766 PASS／164 HOLD`；B3 `R-12 HOLD 752/752`；
B4–B7 產品已實作並跑完但 `COMMIT=0`；B8 作者回讀完成、`R16` 未綁。**W0_PARTIAL；W1 未准入。**

## 2｜有序閱讀

1. `00_PREFLIGHT/preflight.json`（pins、census、repos、window）
2. `30_VERIFY/RUN_SUMMARY.json`（逐批分母與判定）
3. `30_VERIFY/EVIDENCE_FREEZE.json`（凍結與 digest 規則）
4. `30_VERIFY/B1..B8_receipt.json` 與對應 `*_cases.jsonl`
5. `30_VERIFY/SELFTEST.json`、`40_OPS/receivers.json`
6. `30_VERIFY/verdict_r1_round1.*`（分離核）
7. 本目錄 `SST_PLP_PH01_W0_CLOSEOUT.md` §4–§5

## 3｜可複製驗證命令（輸出必須 True／0 不符）

```bash
cd C:/Projects/Agent_Workspace/SQS-THC_MVP_Workspace/SST_PLP_PH01_W0_B1-MP_E4_20261201
python - <<'PY'
import json,hashlib,os
f=json.load(open('30_VERIFY/EVIDENCE_FREEZE.json',encoding='utf-8'))
h=lambda b:hashlib.sha256(b).hexdigest()
bad=[m['path'] for m in f['members'] if h(open(m['path'],'rb').read())!=m['sha256']]
print('members',f['member_count'],'mismatch',len(bad))
rows=''.join(f"{m['path']}\t{m['sha256']}\n" for m in f['members'])
print('digest_equal',h(rows.encode())==f['evidence_digest'])
PY
```

## 4｜立即可做（不需新權）

1. B4–B8 收據可被任何唯讀 Checker 重算（凍結清單即工作清單）。
2. B1 BASE-018 只差 4 個 `tests/test_fda_*` 的 allowlist 追加（F02），加完即可把 12→13。
3. B6 的 63 欄／126 NEG 已是可重跑守衛；ABI 綁定後只需把 `SWOF_ABI_HOLD` 換成真 type check。

## 5｜不要碰

- `72_W0_B0_R3_20261127/60_CLOSEOUT/FREEZE_r34.*`、`CANDIDATE_receiver_r34.*`、`10_CODE/**`、`r13_inbound_*`。
- 本輪 `30_VERIFY/EVIDENCE_FREEZE.*`（凍結後不得改成員；新一輪用 `_revN`）。
- B3 兩份 29,624B draft（R-12 reconcile 憑據）。

## 6｜Resume predicate

- Owner 給 F01／F02／F03／F04 任一具名恢復 → 只重跑受影案、重新凍結、再分離核。
- Owner 給 B3 新 SPEC 同候選 A5／A6＋新施工授權 → B3 才可 JOIN／CHILD／ROUTE／COMMIT。
- B2 metadata 綁定（F06）→ B5 receiver 重收、wheel 選型才可離開 HOLD。
