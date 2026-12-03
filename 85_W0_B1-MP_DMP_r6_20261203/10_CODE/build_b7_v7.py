#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build B7 v7: replace an undefined, stale-generation metric with a defined, reproduced one.

v6 shipped `measured.textual_divergences_resolved = 382` — a figure carried from earlier reports.
Recomputed from the current bytes it is 331; the extra 51 is exactly B6's hold records, which the
original comparison predated (B6's producer reasons were not in the set it compared against).
A metric that depends on which producers happened to be loaded is not a measurement.

v7 states the comparison, the reproduced value, and why 382 no longer applies. Nothing else moves.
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

OLD_HEADER = ("> v6 candidate：21 原 Unit；新增 `hold_reason_rule`，把「為何 453 筆 hold 的 reason 文字與上游散文不同卻正確」"
              "的宣告式規則寫進本文（382 筆文字差異全部由該規則吸收、無一逃逸）；`hold_set` 453 筆／437 distinct key、"
              "`units`、`expected_set`、`input_refs` 與 v5 逐項相同（B6 未改，釘不動）；`version` 2→3；v1–v5 LastGood；未簽。")
NEW_HEADER = ("> v7 candidate：21 原 Unit；只更正 `hold_reason_rule.measured`——v6 沿用的「382 筆文字差異」是**上一代產物集**的數字"
              "（當時未含 B6 的 51 筆），以現行五份產品重算為 **331**（B3 275＋B5 56；B4 66、B6 51、B7 5 逐字相同）。"
              "本次同時寫明比較規則，使數字可重跑。`hold_set`／`units`／`expected_set`／`input_refs` 與 v6 逐項相同；"
              "`version` 3→4；v1–v6 LastGood；未簽。")

MEASURED = {
    "hold_records": 453,
    "distinct_keys": 437,
    "textual_divergences": 331,
    "comparison_rule": ("for every hold record: B7's `reason` vs the enclosing producer unit's own hold "
                        "reason(s) (membership); a B7-sourced record is compared to its unit's disposition. "
                        "`textual_divergences` counts records where no producer reason matches verbatim."),
    "reproduced_by": "10_CODE/a5_struct_b7_v6.py (divergence_count) on the then-current product set",
    "superseded_figure": {
        "value": 382,
        "why_not_carried": ("382 predates B6's producer reasons entering the comparison set: 382 = 331 + 51, "
                            "and 51 is exactly B6's hold-record count. A metric whose value depends on which "
                            "producers happened to be loaded is retired, not re-stated."),
    },
}


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def main() -> int:
    src = SRC / "W0Handoff-TT.draft.v6.md"
    text = src.read_text(encoding="utf-8")
    m = RE.search(text)
    old = json.loads(m.group(2))

    new = json.loads(json.dumps(old))
    new["version"] = 4
    rule = new["hold_reason_rule"]
    rule["measured"] = MEASURED
    out = text[:m.start(2)] + json.dumps(new, ensure_ascii=False, indent=1) + text[m.end(2):]

    if OLD_HEADER not in out:
        raise SystemExit("HEADER_NOT_FOUND")
    out = out.replace(OLD_HEADER, NEW_HEADER)

    after = json.loads(RE.search(out).group(2))
    changed = sorted(k for k in set(old) | set(after) if old.get(k) != after.get(k))
    if changed != ["hold_reason_rule", "version"]:
        raise SystemExit(f"UNEXPECTED_DIFF:{changed}")
    for k in ("hold_set", "units", "expected_set", "input_refs"):
        if old.get(k) != after.get(k):
            raise SystemExit(f"FORBIDDEN_CHANGE:{k}")
    # only the measured block may differ inside the rule
    r_old = dict(old["hold_reason_rule"]); r_new = dict(after["hold_reason_rule"])
    r_old.pop("measured"); r_new.pop("measured")
    if r_old != r_new:
        raise SystemExit("RULE_CHANGED_BEYOND_MEASURED")

    CAND.mkdir(parents=True, exist_ok=True)
    tgt = CAND / "W0Handoff-TT.draft.v7.md"
    tgt.write_bytes(out.encode("utf-8"))

    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import b7_exact_set_v3 as M
    stage = Path(tempfile.mkdtemp(prefix="b7v7_"))
    try:
        for bid, fn in M.FILES.items():
            shutil.copy(SRC / fn, stage / fn)
        shutil.copy(tgt, stage / "W0Handoff-TT.draft.v7.md")
        M.FILES["B7"] = "W0Handoff-TT.draft.v7.md"
        res = M.evaluate(stage)
    finally:
        shutil.rmtree(stage, ignore_errors=True)
        M.FILES["B7"] = "W0Handoff-TT.draft.v6.md"

    verdict = {"schema": "SST.PH01.W0.B7_V7_BUILD/1",
               "source_sha256": sha(src.read_bytes()),
               "candidate": str(tgt), "candidate_sha256": sha(tgt.read_bytes()),
               "bytes": tgt.stat().st_size, "semantic_diff": changed,
               "measured": MEASURED,
               "precommit_exact_set": {"verdict": res["verdict"], "hard_findings": res["hard_findings"],
                                       "expected": [res["expected_keys"], res["expected_records"]],
                                       "declared": [res["declared_keys"], res["declared_records"]]}}
    with open(VER / "B7_V7_BUILD.json", "x", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(verdict, ensure_ascii=False, indent=1))
    print(json.dumps({k: verdict[k] for k in ("candidate_sha256", "bytes", "semantic_diff", "precommit_exact_set")},
                     ensure_ascii=False))
    return 0 if res["verdict"] == "EXACT" and res["hard_findings"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
