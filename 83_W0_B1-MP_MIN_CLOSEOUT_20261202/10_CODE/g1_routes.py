#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""G1: 54 TECH_ROUTE dispositions (8 E00 design-only, 46 DEFERRED_EWI) + B5 v4 candidate."""
from __future__ import annotations

import collections
import json
import re
import sys
from pathlib import Path

W = Path(r"~/SQS-THC_MVP_Workspace")
OUT = W / "SST_PLP_PH01_W0_B1-MP_E5_MIN_CLOSEOUT_20261202"
CAND = OUT / "60_CLOSEOUT/candidates"
sys.path.insert(0, str(W / "SST_PLP_PH01_W0_B1-MP_E4_20261201/10_CODE/e4"))
import e4lib as L  # noqa: E402


def main() -> int:
    p = OUT / "30_VERIFY/B2_TOOLREADSET.json"
    b2 = json.loads(p.read_text(encoding="utf-8"))
    c = collections.Counter()
    for e in b2["envelope"]["entries"]:
        if e["kind"] != "TECH_ROUTE":
            continue
        e00 = bool(re.search(r"TOOL_R2_TECH54::TECH-00[1-8]::ROUTE$", e["tool_key"]))
        e["applicable_now"] = False
        e["disposition"] = "E00_DESIGN_ONLY" if e00 else "DEFERRED_EWI"
        e["disposition_basis"] = ("S2 E00 selection; DesignSelection is not Requiredness"
                                  if e00 else "S2 U0027-0080 common input_rule; non-E00 route deferred to original EWI")
        e["requiredness"] = e.get("requiredness") or ""
        e["missing"] = [m for m in e.get("missing", []) if m.get("field") != "requiredness"]
        e["join_status"] = "DEFERRED" if not e00 else "NOT_APPLICABLE_NOW"
        c[e["disposition"]] += 1
    b2["route_dispositions"] = dict(c)
    b2["route_note"] = "Q1 raw truncated rows (TECH-040/044) untouched; no guess"
    p.write_text(json.dumps(b2, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")

    rows5, c5 = [], collections.Counter()
    for line in (CAND / "WheelAdmissionPlan.draft.v3.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"\| \d+ \| (B5\.U\d+) \| `([^`]+)` \| (\w+) \| (\w+) \| (.*) \|$", line)
        if m:
            rows5.append({"unit_id": m.group(1), "key": m.group(2), "kind": m.group(3),
                          "disposition": m.group(4), "detail": m.group(5)})
    disp = {e["tool_key"]: e["disposition"] for e in b2["envelope"]["entries"] if e["kind"] == "TECH_ROUTE"}
    for r in rows5:
        if r["kind"] == "TECH_ROUTE":
            k = r["key"] if r["key"] in disp else r["key"] + "::ROUTE"
            d = disp.get(k)
            if d:
                r["disposition"] = "DEFER_EWI" if d == "DEFERRED_EWI" else "E00_DESIGN_ONLY"
                r["detail"] = f"{d}: {r['detail']}"
        c5[r["disposition"]] += 1

    lines = ["# WheelAdmissionPlan.draft.v4.md", "",
             "> v4 candidate：54 TECH_ROUTE 依 S2 原 input_rule 分 8 E00（設計選型）／46 DEFERRED_EWI；不猜尾端。",
             "> v1–v3 LastGood；未簽。", "",
             "| # | Unit | Key | Kind | Disposition | Detail |", "|---:|---|---|---|---|---|"]
    for i, r in enumerate(rows5, 1):
        lines.append(f"| {i} | {r['unit_id']} | `{r['key']}` | {r['kind']} | {r['disposition']} | {r['detail'][:140]} |")
    (CAND / "WheelAdmissionPlan.draft.v4.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

    out = {"b2": {"route_dispositions": dict(c)},
           "b5": {"counts": dict(c5), "rows": len(rows5)}}
    (CAND / "B45_V4_COUNTS.json").write_text(json.dumps(out, ensure_ascii=False, indent=1),
                                             encoding="utf-8", newline="\n")
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
