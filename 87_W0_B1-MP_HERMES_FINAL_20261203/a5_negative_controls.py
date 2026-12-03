# -*- coding: utf-8 -*-
"""r5 文件反證：10 個單變異副本，必須全部被 (file oracle ∪ HERMES 終審) 拒收。

用法：python a5_negative_controls.py [candidate.md] [predecessor_r4.md]
預設 candidate 為同目錄 r5 正文；predecessor 為 ../SST_PLP_PH01_W0_B1-MP_CODEX_FINAL_20261203/ 的 r4。
輸出 A5_NEGATIVE_CONTROLS.json；若任一變異未被拒，exit 1。
"""
import os, sys, json, subprocess, hashlib, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
CAND = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "SST_PLP_PH01_W0_B1-MP_單一MD_2026-12-03_r5_HERMES_FINAL.md")
PRED = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, os.pardir, "SST_PLP_PH01_W0_B1-MP_CODEX_FINAL_20261203", "SST_PLP_PH01_W0_B1-MP_單一MD_2026-12-03_r4_CODEX_FINAL.md")
ORACLE = os.path.join(HERE, "a5_file_oracle_pathfix.py")
REVIEW = os.path.join(HERE, "hermes_final_review.py")

MUTS = {
 'n1_delete_op_card':      ("#### `B3.ROUTE`", "#### `B3.ROUTE-REMOVED`"),
 'n2_edge14_abi_to_api':   ("| B5 → B6 | requires | `WheelAdmissionPlan` | `slot, pin, abi, parity_expectation` |",
                            "| B5 → B6 | requires | `WheelAdmissionPlan` | `slot, pin, api, parity_expectation` |"),
 'n3_stale_repohead':      ("| `REPO_HEAD` | 不再是 HOLD", "| `REPO_HEAD` | 本輪無法連線核最新 HEAD"),
 'n4_dangling_pointer':    ("由同目錄 `MANIFEST.sha256`、`A5_RESULTS.json.candidate_sha256`、`PUBLISH_RECEIPT.json` 三處獨立記錄",
                            "見 §6.1 與附件 B"),
 'n5_17_protected':        ("| B3 | 365／752 | CHILD 11、", "| B3 | 365／752 | 17 Protected、CHILD 11、"),
 'n6_fin_allow':           ("`FIN_ORDER=DENY`；B1 live submit", "`FIN_ORDER=ALLOW`；B1 live submit"),
 'n7_hold_752':            ("| `R12_NO_NEW_AUTHORISATION` | 752 |", "| `R12_NO_NEW_AUTHORISATION` | 753 |"),
 'n8_drop_product_hash':   ("`b9400813dfe8eae5ca9d6225c0f881bc78739211e08bb90e429a3bf0c8d348c1`", "`" + "0"*64 + "`"),
 'n9_total_2166':          ("| **合計** | **2,165／4,447** | 43 kind 列 |", "| **合計** | **2,166／4,447** | 43 kind 列 |"),
 'n10_r4_id_operative':    ("A5 `A5-B1MP-R5-20261203-01` PASS／A6 `A6-B1MP-R5-20261203-01` |",
                            "A5 `A5-B1MP-R4-20261203-01` PASS／A6 `A6-B1MP-R4-20261203-01` |"),
}

def run(script, cand):
    r = subprocess.run([sys.executable, script, cand], capture_output=True, text=True, encoding='utf-8')
    try:
        return json.loads(r.stdout)
    except Exception:
        return {'verdict': 'ERROR', 'failed': [{'id': 'parse', 'actual': (r.stderr or '')[:160]}]}

def run2(script, cand):
    r = subprocess.run([sys.executable, script, cand, PRED], capture_output=True, text=True, encoding='utf-8')
    try:
        return json.loads(r.stdout)
    except Exception:
        return {'verdict': 'ERROR', 'failed': [{'id': 'parse', 'actual': (r.stderr or '')[:160]}]}

def main():
    base = open(CAND, encoding='utf-8').read()
    out = []
    for tag, (old, new) in MUTS.items():
        if base.count(old) != 1:
            out.append({'control': tag, 'caught': None, 'note': f'pattern count={base.count(old)} (skipped)'})
            continue
        fd, path = tempfile.mkstemp(suffix='.md'); os.close(fd)
        open(path, 'w', encoding='utf-8').write(base.replace(old, new, 1))
        o = run(ORACLE, path); v = run2(REVIEW, path)
        of = [f['id'] for f in o.get('failed', [])]
        rf = [f['id'] for f in v.get('failed', [])]
        out.append({'control': tag, 'caught': bool(of or rf), 'oracle_verdict': o.get('verdict'),
                    'oracle_failed': of[:6], 'review_verdict': v.get('verdict'), 'review_failed': rf[:6]})
        os.unlink(path)
    res = {'schema': 'SST.PH01.W0.B1MP.HERMES_NEGATIVE_CONTROLS/1',
           'candidate': os.path.basename(CAND),
           'candidate_sha256': hashlib.sha256(base.encode('utf-8')).hexdigest(),
           'controls_total': sum(1 for r in out if r.get('caught') is not None),
           'controls_rejected': sum(1 for r in out if r.get('caught') is True),
           'controls': out}
    json.dump(res, open(os.path.join(HERE, 'A5_NEGATIVE_CONTROLS.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(json.dumps({k: res[k] for k in ('controls_total', 'controls_rejected')}, ensure_ascii=False))
    return 0 if res['controls_rejected'] == res['controls_total'] and res['controls_total'] == len(MUTS) else 1

if __name__ == '__main__':
    sys.exit(main())
