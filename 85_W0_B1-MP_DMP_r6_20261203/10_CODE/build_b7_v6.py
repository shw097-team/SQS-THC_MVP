#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build B7 v6: record the hold-reason rule in the product body.

The 382 textual divergences between B7's hold reasons and its producers' prose are correct by a
declared per-source rule — that rule has so far lived only inside the checker. A reader of the
product cannot tell why `EXACT_NOT_READY::DEFER` is not the producer's sentence, so the rule
belongs in the body it governs.

What changes: `hold_reason_rule` (new key) and `version` (2 -> 3) plus the header line.
What must NOT change: `hold_set` (453 records / 437 distinct keys), `units`, `expected_set`,
`input_refs` (B6 is untouched, so its pin stays valid).
"""
from __future__ import annotations

import hashlib
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

W = Path(r"C:\Projects\Agent_Workspace\SQS-THC_MVP_Workspace")
SRC = W / "SST_PLP_PH01_W0_B1-MP_E5_MIN_CLOSEOUT_20261202" / "products"
CAND = W / "SST_PLP_PH01_W0_B1-MP_DMP_r6" / "60_CLOSEOUT" / "candidates"
VER = W / "SST_PLP_PH01_W0_B1-MP_DMP_r6" / "30_VERIFY"
RE = re.compile(r"(<!-- MACHINE_PAYLOAD_BEGIN -->\s*```json\s*)(\{.*?\})(\s*```\s*<!-- MACHINE_PAYLOAD_END -->)", re.S)

OLD_HEADER = ("> v5 candidate：21 原 Unit；僅將 `input_refs.b6` 重釘至 B6 v3（`detail.payload` typed 化後的實物），"
              "其餘與 v4 逐項相同（hold_set 453 筆／437 distinct key 不動）；v1–v4 LastGood；未簽。")
NEW_HEADER = ("> v6 candidate：21 原 Unit；新增 `hold_reason_rule`，把「為何 453 筆 hold 的 reason 文字與上游散文不同卻正確」"
              "的宣告式規則寫進本文（382 筆文字差異全部由該規則吸收、無一逃逸）；`hold_set` 453 筆／437 distinct key、"
              "`units`、`expected_set`、`input_refs` 與 v5 逐項相同（B6 未改，釘不動）；`version` 2→3；v1–v5 LastGood；未簽。")

RULE = {
    "schema": "SST.PH01.W0.B7.HOLD_REASON_RULE/1",
    "purpose": ("B7 re-derives its hold reason from the producer's disposition instead of copying the "
                "producer's prose, so 382 of 453 records differ textually while every one is correct. "
                "This is the rule that makes the difference decidable."),
    "identity": ("(source, enclosing unit_id); the key is taken from the enclosing unit, never from the "
                 "hold record itself (one producer drops the `SLOT:` prefix; joining on the record's own "
                 "string turns 1 unit into 1 MISSING + 1 EXTRA and reports a false 52/2 residual)"),
    "rule": {
        "B3": "EXACT_NOT_READY::<disposition>; POINTER_HOLD::<disposition> when disposition == APPLICABLE_DESIGN",
        "B4": "the producer's own hold reason, verbatim",
        "B5": "<disposition>",
        "B6": "<physical_status>",
        "B7": "<unit disposition>; a unit with EXPECTED_NOT_OBSERVED must carry a hold",
    },
    "totality": ("the rule must cover every observed code: observed_codes - rule_vocabulary == []. "
                 "A plausible-but-wrong code from another source (e.g. DEFER_EWI on a ledger key) fails."),
    "verified_by": {
        "checker": "10_CODE/b7_exact_set_v3.py (H4/H5 reason rule, A12 rule totality)",
        "selftest": "10_CODE/selftest_b7_v3.py (13 arms incl. A06 reason emptied, A07 plausible-but-wrong)",
        "note": ("rule totality is re-proved on every checker run against the then-current product set; "
                 "no receipt hash is embedded here because a receipt pinned to these bytes would go stale "
                 "the moment this candidate is committed"),
    },
    "measured": {"hold_records": 453, "distinct_keys": 437, "textual_divergences_resolved": 382,
                 "codes_outside_rule": 0},
}


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def main() -> int:
    src = SRC / "W0Handoff-TT.draft.v5.md"
    text = src.read_text(encoding="utf-8")
    m = RE.search(text)
    old = json.loads(m.group(2))

    new = json.loads(json.dumps(old))
    new["version"] = 3
    new["hold_reason_rule"] = RULE
    body = json.dumps(new, ensure_ascii=False, indent=1)
    out = text[:m.start(2)] + body + text[m.end(2):]

    if OLD_HEADER not in out:
        raise SystemExit("HEADER_NOT_FOUND")
    out = out.replace(OLD_HEADER, NEW_HEADER)

    # semantic diff must be exactly the two intended keys
    after = json.loads(RE.search(out).group(2))
    changed = sorted(k for k in set(old) | set(after) if old.get(k) != after.get(k))
    if changed != ["hold_reason_rule", "version"]:
        raise SystemExit(f"UNEXPECTED_DIFF:{changed}")
    for k in ("hold_set", "units", "expected_set", "input_refs"):
        if old.get(k) != after.get(k):
            raise SystemExit(f"FORBIDDEN_CHANGE:{k}")
    if len(after["hold_set"]) != 453 or len({(h["source"], h.get("unit_id")) for h in after["hold_set"]}) != 437:
        raise SystemExit("HOLD_SET_SHAPE_MOVED")

    CAND.mkdir(parents=True, exist_ok=True)
    tgt = CAND / "W0Handoff-TT.draft.v6.md"
    tgt.write_bytes(out.encode("utf-8"))

    # pre-commit proof: the checker must still say EXACT against a staging set holding this candidate
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import b7_exact_set_v3 as M
    stage = Path(tempfile.mkdtemp(prefix="b7v6_"))
    try:
        for bid, fn in M.FILES.items():
            shutil.copy(SRC / fn, stage / fn)
        shutil.copy(tgt, stage / "W0Handoff-TT.draft.v6.md")
        M.FILES["B7"] = "W0Handoff-TT.draft.v6.md"
        res = M.evaluate(stage)
    finally:
        shutil.rmtree(stage, ignore_errors=True)
        M.FILES["B7"] = "W0Handoff-TT.draft.v5.md"

    verdict = {"schema": "SST.PH01.W0.B7_V6_BUILD/1",
               "source": str(src), "source_sha256": sha(src.read_bytes()),
               "candidate": str(tgt), "candidate_sha256": sha(tgt.read_bytes()),
               "bytes": tgt.stat().st_size, "semantic_diff": changed,
               "precommit_exact_set": {"verdict": res["verdict"], "hard_findings": res["hard_findings"],
                                       "expected": [res["expected_keys"], res["expected_records"]],
                                       "declared": [res["declared_keys"], res["declared_records"]]}}
    VER.mkdir(parents=True, exist_ok=True)
    with open(VER / "B7_V6_BUILD.json", "x", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(verdict, ensure_ascii=False, indent=1))
    print(json.dumps({k: verdict[k] for k in ("candidate_sha256", "bytes", "semantic_diff", "precommit_exact_set")},
                     ensure_ascii=False, indent=1))
    return 0 if res["verdict"] == "EXACT" and res["hard_findings"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
