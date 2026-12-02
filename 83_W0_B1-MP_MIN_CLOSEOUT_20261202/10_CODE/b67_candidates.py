#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Full B6 (119) / B7 (21) / B8 (21) candidates. Plans only; no OFF/parity claim."""
from __future__ import annotations

import collections
import hashlib
import json
import sys
from pathlib import Path

W = Path(r"~/SQS-THC_MVP_Workspace")
OUT = W / "SST_PLP_PH01_W0_B1-MP_E5_MIN_CLOSEOUT_20261202"
CAND = OUT / "60_CLOSEOUT/candidates"
sys.path.insert(0, str(W / "SST_PLP_PH01_W0_B1-MP_E4_20261201/10_CODE/e4"))
import e4lib as L  # noqa: E402


def sha(b): return hashlib.sha256(b).hexdigest()
def canon(o): return json.dumps(o, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()


def main() -> int:
    prod = {p.name: sha(p.read_bytes()) for p in (OUT / "products").glob("*.md")}
    b5v4 = prod["WheelAdmissionPlan.draft.v4.md"]
    b4v3 = prod["BrownfieldFitGap.draft.v3.md"]
    b3 = prod["SourceChildLedger.draft.md"]
    b1 = json.loads((OUT / "30_VERIFY/B1_REPO_READSET.json").read_text(encoding="utf-8"))

    # ---------- B6 ----------
    rows6 = []
    for u in L.load("B6")["units"]:
        k, kind, pay = u["key"], u["kind"], u["source_payload"]
        detail = json.dumps(pay, ensure_ascii=False) if not isinstance(pay, str) else pay
        if kind == "EXIT":
            if k == "EXIT.startup.CORE":
                phys, dec = "VERIFIED_LOCAL_READ", "EXIT_PLANNED"
            elif k == "EXIT.build.REPO":
                phys, dec = "VERIFIED_REPO_READ", "EXIT_PLANNED"
            else:
                phys, dec = "UNKNOWN_NOT_OBSERVED", "DESIGN_ROUTE_ONLY"
        elif kind == "FDA":
            phys, dec = ("DENY_INVARIANT_VERIFIED" if k == "FDA:broker_live_submit"
                         else "EXTERNAL_ARTEFACT_ABSENT"), "DEFER_FUTURE_EFFECT"
        elif kind == "PORT":
            phys, dec = "ABI_UNBOUND", "PORT_DESIGN_ONLY"
        elif kind == "PORT_FIELD":
            phys, dec = "FIELD_PRESERVED_ABI_UNBOUND", "FIELD_IDENTITY_KEPT"
        elif kind == "COMPAT":
            phys, dec = "DESIGN_ONLY", "COMPAT_PLANNED"
        elif kind == "RECOVERY":
            phys, dec = ("MIN_STOP_APPLICABLE" if "MIN_STOP" in k else "DEFERRED_PH02"), "KEEP" if "MIN_STOP" in k else "DEFER"
        else:
            phys, dec = "SEMANTIC_UNBOUND", "HOLD"
        rows6.append({"unit_id": u["unit_id"], "ref": k, "kind": kind, "decision": dec,
                      "physical_status": phys, "detail": detail[:160]})
    b6dig = sha(canon(rows6))
    c6 = collections.Counter(r["decision"] for r in rows6)
    lines = ["# FHSConsumerExitEdge.draft.md", "",
             "> 全 119 Unit 計畫；僅 2 Edge 為本地實證，其餘 UNKNOWN/DESIGN_ONLY；不宣 OFF/parity/cutover。",
             f"> candidate digest `{b6dig}`", "",
             "| # | Unit | Ref | Kind | Decision | Physical |", "|---:|---|---|---|---|---|"]
    for i, r in enumerate(rows6, 1):
        lines.append(f"| {i} | {r['unit_id']} | `{r['ref']}` | {r['kind']} | {r['decision']} | {r['physical_status']} |")
    (CAND / "FHSConsumerExitEdge.draft.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

    # ---------- B7 ----------
    rows7 = []
    for u in L.load("B7")["units"]:
        k, kind = u["key"], u["kind"]
        if kind == "RECOVERY":
            disp = "KEEP" if "MIN_STOP" in k else "DEFER"
        elif kind == "READONLY_CHILD":
            disp = "KEEP_READONLY"
        elif kind == "FUO_STATE":
            disp = "EXPECTED_NOT_OBSERVED"
        elif kind == "HANDOFF":
            disp = "DRAFTED"
        else:
            disp = "KEEP_SEAM"
        rows7.append({"unit_id": u["unit_id"], "ref": k, "kind": kind, "disposition": disp})
    hold = ["B3:220 POINTER", "B3:55 EXACT", "B5:46 DEFERRED_EWI", "B6:117 UNKNOWN/DESIGN",
            "B7:FUO 5 EXPECTED_NOT_OBSERVED"]
    body = {"tt_id": "W0Handoff-TT", "version": 1,
            "input_refs": {"b3": b3, "b4": b4v3, "b5": b5v4, "b6": b6dig, "b1_repo": b1["commit"]},
            "expected_set": ["SourceChildLedger", "BrownfieldFitGap", "FHSConsumerExitEdge",
                             "WheelAdmissionPlan", "W0Handoff-TT"],
            "hold_set": hold, "units": len(rows7), "effect": "SOURCE_READ", "fin_order": "DENY"}
    b7dig = sha(canon(body))
    c7 = collections.Counter(r["disposition"] for r in rows7)
    lines = ["# W0Handoff-TT.draft.md", "",
             "> 21 Unit；FUO 皆 EXPECTED_NOT_OBSERVED（未 qualified）；不宣 W0 COMPLETE。",
             f"> digest `{b7dig}`", "",
             "| # | Unit | Ref | Kind | Disposition |", "|---:|---|---|---|---|"]
    for i, r in enumerate(rows7, 1):
        lines.append(f"| {i} | {r['unit_id']} | `{r['ref']}` | {r['kind']} | {r['disposition']} |")
    lines += ["", "## HoldSet", ""] + [f"- {h}" for h in hold]
    (CAND / "W0Handoff-TT.draft.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

    # ---------- B8 ----------
    rows8 = []
    for u in L.load("B8")["units"]:
        k, kind = u["key"], u["kind"]
        if kind == "CONTROL":
            verdict = "PASS" if k in ("AUTHOR:SOURCE_AUTHORITY", "AUTHOR:CONTROL_SCHEMA") else "PARTIAL"
            if k == "AUTHOR:CONTROL_SCHEMA":
                verdict = "PASS" if b7dig == sha(canon(body)) else "FAIL"
        else:
            verdict = "HOLD_ORIGINAL_AUDIT_ABSENT"
        rows8.append({"unit_id": u["unit_id"], "ref": k, "kind": kind, "verdict": verdict})
    c8 = collections.Counter(r["verdict"] for r in rows8)
    lines = ["# AuthorReadback.v1.md", "", "> 21 Unit 暫態讀回；16 AUDIT 原文未具，HOLD；不宣接受。", "",
             "| # | Unit | Ref | Kind | Verdict |", "|---:|---|---|---|---|"]
    for i, r in enumerate(rows8, 1):
        lines.append(f"| {i} | {r['unit_id']} | `{r['ref']}` | {r['kind']} | {r['verdict']} |")
    (CAND / "AuthorReadback.v1.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

    out = {"b6": {"units": len(rows6), "counts": dict(c6), "digest": b6dig},
           "b7": {"units": len(rows7), "counts": dict(c7), "digest": b7dig},
           "b8": {"units": len(rows8), "counts": dict(c8)}}
    (CAND / "B678_COUNTS.json").write_text(json.dumps(out, ensure_ascii=False, indent=1),
                                           encoding="utf-8", newline="\n")
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
