#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Structural (A5-shaped) check of B7 v7 against v6, plus a recomputation of the divergence figure.

Author-side structural check, NOT a separated A5 and NOT an acceptance. It answers three
questions:

1. Does v6 change only what it claims (version + hold_reason_rule + header)?
2. Is the embedded rule structurally complete (five sources, identity, totality, measured)?
3. Does `measured.textual_divergences_resolved = 382` reproduce from the bytes, or is it a
   number copied from a previous report? (If it does not reproduce, the receipt says so.)
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

W = Path(r"C:\Projects\Agent_Workspace\SQS-THC_MVP_Workspace")
E5 = W / "SST_PLP_PH01_W0_B1-MP_E5_MIN_CLOSEOUT_20261202"
NEW = E5 / "products" / "W0Handoff-TT.draft.v7.md"
OLD = E5 / "90_SUPERSEDED" / "products" / "W0Handoff-TT.draft.v6.md"
PRODUCTS = E5 / "products"
RE = re.compile(r"<!-- MACHINE_PAYLOAD_BEGIN -->\s*```json\s*(\{.*?\})\s*```", re.S)
FILES = {"B3": "SourceChildLedger.draft.v2.md", "B4": "BrownfieldFitGap.draft.v4.md",
         "B5": "WheelAdmissionPlan.draft.v6.md", "B6": "FHSConsumerExitEdge.draft.v3.md"}


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def payload(p: Path):
    return json.loads(RE.search(p.read_text(encoding="utf-8")).group(1))


def divergence_count(b7, producers) -> dict:
    """Naive textual comparison: B7's reason vs the producer's own hold reason(s)."""
    prod_holds = {}
    for src, pl in producers.items():
        for u in pl["units"]:
            prod_holds[(src, u["unit_id"])] = [h.get("reason") for h in (u.get("hold") or [])]
    unit_disp = {u["unit_id"]: u.get("disposition") for u in b7["units"]}

    same, diff, unbound = 0, 0, 0
    for h in b7["hold_set"]:
        key = (h["source"], h.get("unit_id"))
        reason = h.get("reason")
        if h["source"] == "B7":
            ref = unit_disp.get(h.get("unit_id"))
            candidates = [ref] if ref else []
        else:
            candidates = prod_holds.get(key, [])
        if not candidates:
            unbound += 1
        elif reason in candidates:
            same += 1
        else:
            diff += 1
    return {"records": len(b7["hold_set"]), "textually_equal": same,
            "textually_divergent": diff, "producer_reason_unbound": unbound}


def main(argv):
    out = "A5_STRUCT_B7_V7.json"
    for i, a in enumerate(argv):
        if a == "--out":
            out = argv[i + 1]

    old, new = payload(OLD), payload(NEW)
    checks = []
    checks.append(("v6_and_v7_present", OLD.exists() and NEW.exists()))
    checks.append(("units_count", len(old["units"]) == len(new["units"]) == 21))
    checks.append(("unit_identity_order_equal",
                   [(u["unit_id"], u["ref"], u["kind"]) for u in old["units"]]
                   == [(u["unit_id"], u["ref"], u["kind"]) for u in new["units"]]))
    changed = sorted(k for k in set(old) | set(new) if old.get(k) != new.get(k))
    checks.append(("semantic_delta_is_exactly_version_and_rule",
                   changed == ["hold_reason_rule", "version"]))
    for k in ("hold_set", "units", "expected_set", "input_refs"):
        checks.append((f"{k}_identical", old.get(k) == new.get(k)))
    checks.append(("hold_set_shape", len(new["hold_set"]) == 453
                   and len({(h["source"], h["unit_id"]) for h in new["hold_set"]}) == 437))

    rule = new.get("hold_reason_rule") or {}
    checks.append(("rule_has_identity", "unit" in str(rule.get("identity", ""))))
    checks.append(("rule_covers_five_sources", sorted((rule.get("rule") or {}).keys())
                   == ["B3", "B4", "B5", "B6", "B7"]))
    checks.append(("rule_states_totality", "observed" in str(rule.get("totality", "")).lower()))
    r_old = dict(old.get("hold_reason_rule") or {}); r_new = dict(rule)
    r_old.pop("measured", None); r_new.pop("measured", None)
    checks.append(("rule_unchanged_outside_measured", r_old == r_new))
    m = rule.get("measured") or {}
    checks.append(("rule_measured_matches_body", m.get("hold_records") == 453
                   and m.get("distinct_keys") == 437))

    producers = {b: payload(PRODUCTS / fn) for b, fn in FILES.items()}
    div = divergence_count(new, producers)
    checks.append(("measured_divergence_reproduces",
                   div["textually_divergent"] == m.get("textual_divergences")))

    passed = sum(1 for _, ok in checks if ok)
    res = {"schema": "SST.PH01.W0.A5_STRUCT/1",
           "subject": "W0Handoff-TT.draft.v7.md",
           "claim": ("author-side structural check of v6 vs v5 and of the embedded rule; not a separated A5, "
                     "not an acceptance, not R16"),
           "v7_sha256": sha(NEW.read_bytes()), "v7_bytes": NEW.stat().st_size,
           "v6_sha256": sha(OLD.read_bytes()),
           "semantic_delta": changed,
           "divergence_recomputation": div,
           "rule_measured_declared": m,
           "checks": [{"check": c, "pass": bool(ok)} for c, ok in checks],
           "passed": passed, "total": len(checks),
           "verdict": "PASS" if passed == len(checks) else "FAIL",
           "ceiling": ("structural only: the rule's correctness rests on the exact-set rule-totality arm "
                       "(A12), not on this file")}
    (W / "SST_PLP_PH01_W0_B1-MP_DMP_r6" / "30_VERIFY").mkdir(parents=True, exist_ok=True)
    tgt = W / "SST_PLP_PH01_W0_B1-MP_DMP_r6" / "30_VERIFY" / out
    text = json.dumps(res, ensure_ascii=False, indent=1)
    with open(tgt, "x", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    for c, ok in checks:
        if not ok:
            print("FAIL", c)
    print(json.dumps({"passed": f"{passed}/{len(checks)}", "divergence": div,
                      "declared_382": m.get("textual_divergences_resolved")}, ensure_ascii=False))
    print("written:", tgt, sha(text.encode())[:16])
    return 0 if passed == len(checks) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
