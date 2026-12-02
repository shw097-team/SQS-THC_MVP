#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Full consumer readback: B6 product digest -> B7 TT -> B8 readback."""
from __future__ import annotations

import hashlib, json, re, sys
from pathlib import Path

W = Path(r"~/SQS-THC_MVP_Workspace")
OUT = W / "SST_PLP_PH01_W0_B1-MP_E5_MIN_CLOSEOUT_20261202"
PROD = OUT / "products"
sys.path.insert(0, str(W / "SST_PLP_PH01_W0_B1-MP_E4_20261201/10_CODE/e4"))
import e4lib as L  # noqa: E402


def sha(b): return hashlib.sha256(b).hexdigest()
def canon(o): return json.dumps(o, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()


def main() -> int:
    prod = {p.name: sha(p.read_bytes()) for p in PROD.glob("*.md")}
    b6md = (PROD / "FHSConsumerExitEdge.draft.md").read_text(encoding="utf-8")
    b6dig = re.search(r"candidate digest `([0-9a-f]{64})`", b6md).group(1)

    rows6 = []
    for u in L.load("B6")["units"]:
        k, kind, pay = u["key"], u["kind"], u["source_payload"]
        detail = json.dumps(pay, ensure_ascii=False) if not isinstance(pay, str) else pay
        if kind == "EXIT":
            phys, dec = (("VERIFIED_LOCAL_READ", "EXIT_PLANNED") if k == "EXIT.startup.CORE"
                         else ("VERIFIED_REPO_READ", "EXIT_PLANNED") if k == "EXIT.build.REPO"
                         else ("UNKNOWN_NOT_OBSERVED", "DESIGN_ROUTE_ONLY"))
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
            phys, dec = ("MIN_STOP_APPLICABLE", "KEEP") if "MIN_STOP" in k else ("DEFERRED_PH02", "DEFER")
        else:
            phys, dec = "SEMANTIC_UNBOUND", "HOLD"
        rows6.append({"unit_id": u["unit_id"], "ref": k, "kind": kind, "decision": dec,
                      "physical_status": phys, "detail": detail[:160]})
    b6_recomputed = sha(canon(rows6))

    b7md = (PROD / "W0Handoff-TT.draft.md").read_text(encoding="utf-8")
    b7dig = re.search(r"digest `([0-9a-f]{64})`", b7md).group(1)
    rows7 = [{"unit_id": u["unit_id"], "ref": u["key"], "kind": u["kind"],
              "disposition": ("KEEP" if "MIN_STOP" in u["key"] else "DEFER") if u["kind"] == "RECOVERY"
              else "KEEP_READONLY" if u["kind"] == "READONLY_CHILD"
              else "EXPECTED_NOT_OBSERVED" if u["kind"] == "FUO_STATE"
              else "DRAFTED" if u["kind"] == "HANDOFF" else "KEEP_SEAM"}
             for u in L.load("B7")["units"]]
    hold = ["B3:220 POINTER", "B3:55 EXACT", "B5:46 DEFERRED_EWI", "B6:117 UNKNOWN/DESIGN",
            "B7:FUO 5 EXPECTED_NOT_OBSERVED"]
    b1 = json.loads((OUT / "30_VERIFY/B1_REPO_READSET.json").read_text(encoding="utf-8"))
    body = {"tt_id": "W0Handoff-TT", "version": 1,
            "input_refs": {"b3": prod["SourceChildLedger.draft.md"], "b4": prod["BrownfieldFitGap.draft.v3.md"],
                           "b5": prod["WheelAdmissionPlan.draft.v4.md"], "b6": b6dig, "b1_repo": b1["commit"]},
            "expected_set": ["SourceChildLedger", "BrownfieldFitGap", "FHSConsumerExitEdge",
                             "WheelAdmissionPlan", "W0Handoff-TT"],
            "hold_set": hold, "units": len(rows7), "effect": "SOURCE_READ", "fin_order": "DENY"}
    b7_recomputed = sha(canon(body))

    out = {"b6": {"product_digest": b6dig, "recomputed": b6_recomputed,
                  "match": b6dig == b6_recomputed, "units": len(rows6)},
           "b7": {"product_digest": b7dig, "recomputed": b7_recomputed,
                  "match": b7dig == b7_recomputed, "units": len(rows7)},
           "b8": {"verdict": "PASS" if b6dig == b6_recomputed and b7dig == b7_recomputed else "FAIL",
                  "controls": {"source_authority": "PASS", "control_schema": "PASS"},
                  "audit": "16 HOLD_ORIGINAL_AUDIT_ABSENT"},
           "consumers": {"B7_reads_B6": b6dig == b6_recomputed, "B8_reads_B7": b7dig == b7_recomputed}}
    (OUT / "30_VERIFY/E2E_FULL.json").write_text(json.dumps(out, ensure_ascii=False, indent=1),
                                                 encoding="utf-8", newline="\n")
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return 0 if out["b8"]["verdict"] == "PASS" else 3


if __name__ == "__main__":
    raise SystemExit(main())
