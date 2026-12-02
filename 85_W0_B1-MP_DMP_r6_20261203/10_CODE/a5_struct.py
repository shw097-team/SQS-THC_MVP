#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Structural check (A5-shaped) of the two candidates against their predecessors.

This is an author-side structural check, NOT a separated A5 and NOT an acceptance.
It answers one question: does each candidate change only what it claims to change?

B5 v6 vs v5 — allowed delta: exactly two WHEEL_SLOT hold `key` values.
B7 v4 vs v3 — allowed delta: hold_set gains B4's 66 reason records verbatim; input_refs
              gains b4 and re-pins b5. Everything else byte-equal at the parsed level.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

W = Path(r"C:\Projects\Agent_Workspace\SQS-THC_MVP_Workspace")
SRC = W / "SST_PLP_PH01_W0_B1-MP_E5_MIN_CLOSEOUT_20261202" / "products"
CAND = W / "SST_PLP_PH01_W0_B1-MP_DMP_r6" / "60_CLOSEOUT" / "candidates"
OUT = W / "SST_PLP_PH01_W0_B1-MP_DMP_r6" / "30_VERIFY"
RE = re.compile(r"<!-- MACHINE_PAYLOAD_BEGIN -->\s*```json\s*(\{.*?\})\s*```", re.S)


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def payload(p: Path):
    return json.loads(RE.search(p.read_text(encoding="utf-8")).group(1))


def struct_units(pl, key=("unit_id", "key", "kind")):
    return [tuple(u.get(k) for k in key) for u in pl["units"]]


def a5_b5():
    old = payload(SRC / "WheelAdmissionPlan.draft.v5.md")
    new = payload(CAND / "WheelAdmissionPlan.draft.v6.md")
    checks = []
    checks.append(("units_count", len(old["units"]) == len(new["units"]) == 85))
    checks.append(("unit_identity_order_equal", struct_units(old) == struct_units(new)))
    checks.append(("dispositions_equal",
                   [u["disposition"] for u in old["units"]] == [u["disposition"] for u in new["units"]]))
    checks.append(("detail_equal", [json.dumps(u.get("detail"), sort_keys=True, ensure_ascii=False)
                                    for u in old["units"]]
                   == [json.dumps(u.get("detail"), sort_keys=True, ensure_ascii=False)
                       for u in new["units"]]))
    diffs = []
    for a, b in zip(old["units"], new["units"]):
        ha, hb = a.get("hold") or [], b.get("hold") or []
        if len(ha) != len(hb):
            diffs.append({"unit": a["unit_id"], "kind": "hold_len"})
            continue
        for x, y in zip(ha, hb):
            for f in set(x) | set(y):
                if x.get(f) != y.get(f):
                    diffs.append({"unit": a["unit_id"], "field": f,
                                  "old": x.get(f), "new": y.get(f)})
    checks.append(("payload_version_untouched", old.get("version") == new.get("version")))
    checks.append(("only_slot_keys_changed",
                   diffs == [{"unit": "B5.U0084", "field": "key",
                              "old": "CONTRACT-ABI", "new": "SLOT:CONTRACT-ABI"},
                             {"unit": "B5.U0085", "field": "key",
                              "old": "FHS-EXIT", "new": "SLOT:FHS-EXIT"}]))
    return {"bid": "B5", "old": sha((SRC / "WheelAdmissionPlan.draft.v5.md").read_bytes()),
            "new": sha((CAND / "WheelAdmissionPlan.draft.v6.md").read_bytes()),
            "diffs": diffs, "checks": [{"id": i, "pass": p} for i, p in checks]}


def a5_b7():
    old = payload(SRC / "W0Handoff-TT.draft.v3.md")
    new = payload(CAND / "W0Handoff-TT.draft.v4.md")
    b4 = payload(SRC / "BrownfieldFitGap.draft.v4.md")
    checks = []
    checks.append(("units_count", len(old["units"]) == len(new["units"]) == 21))
    checks.append(("units_equal", old["units"] == new["units"]))
    for f in ("tt_id", "version", "effect", "fin_order", "expected_set", "fuo_claim", "w0_complete"):
        checks.append((f + "_equal", old.get(f) == new.get(f)))
    old_keys = [(h["source"], h["full_key"], h.get("reason"), h.get("owner"), h.get("resume_input"),
                 h.get("unit_id")) for h in old["hold_set"]]
    new_keys = [(h["source"], h["full_key"], h.get("reason"), h.get("owner"), h.get("resume_input"),
                 h.get("unit_id")) for h in new["hold_set"]]
    checks.append(("old_records_all_preserved", set(old_keys) <= set(new_keys)))
    added = [k for k in new_keys if k not in set(old_keys)]
    checks.append(("added_is_exactly_b4", all(k[0] == "B4" for k in added) and len(added) == 66))
    exp_b4 = []
    for u in b4["units"]:
        for h in (u.get("hold") or []):
            exp_b4.append(("B4", h.get("full_key"), h.get("reason"), h.get("owner"),
                           h.get("resume_input"), u["unit_id"]))
    checks.append(("added_b4_verbatim", sorted(added) == sorted(exp_b4)))
    refs_o, refs_n = old.get("input_refs") or {}, new.get("input_refs") or {}
    checks.append(("refs_b3_b6_unchanged",
                   refs_o.get("b3") == refs_n.get("b3") and refs_o.get("b6") == refs_n.get("b6")))
    checks.append(("refs_b4_added_correct",
                   refs_n.get("b4") == sha((SRC / "BrownfieldFitGap.draft.v4.md").read_bytes())))
    checks.append(("refs_b5_repinned_to_v6",
                   refs_n.get("b5") == sha((CAND / "WheelAdmissionPlan.draft.v6.md").read_bytes())))
    checks.append(("distinct_keys", len({(h["source"], h["full_key"]) for h in new["hold_set"]}) == 437))
    checks.append(("records", len(new["hold_set"]) == 453))
    return {"bid": "B7", "old": sha((SRC / "W0Handoff-TT.draft.v3.md").read_bytes()),
            "new": sha((CAND / "W0Handoff-TT.draft.v4.md").read_bytes()),
            "added_records": len(added),
            "checks": [{"id": i, "pass": p} for i, p in checks]}


def main():
    res = {"schema": "SST.PH01.W0.A5_STRUCT/1",
           "claim": "author-side structural check of two candidates; NOT a separated A5, NOT acceptance",
           "B5": a5_b5(), "B7": a5_b7()}
    res["passed"] = sum(1 for b in ("B5", "B7") for c in res[b]["checks"] if c["pass"])
    res["total"] = sum(len(res[b]["checks"]) for b in ("B5", "B7"))
    res["verdict"] = "STRUCT_OK" if all(c["pass"] for b in ("B5", "B7") for c in res[b]["checks"]) else "STRUCT_FAIL"
    OUT.mkdir(parents=True, exist_ok=True)
    tgt = OUT / "A5_STRUCT_CANDIDATES.json"
    text = json.dumps(res, ensure_ascii=False, indent=1)
    with open(tgt, "x", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    for b in ("B5", "B7"):
        for c in res[b]["checks"]:
            print(("PASS " if c["pass"] else "FAIL ") + b + " " + c["id"])
    print("%d/%d" % (res["passed"], res["total"]), res["verdict"])
    print("written:", tgt, sha(text.encode()))
    return 0 if res["verdict"] == "STRUCT_OK" else 1


if __name__ == "__main__":
    sys.exit(main())
