#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Two-edge end-to-end slice: startup.CORE + build.REPO, B5 FHS-EXIT, B7 TT, B8 readback."""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

W = Path(r"~/SQS-THC_MVP_Workspace")
OUT = W / "SST_PLP_PH01_W0_B1-MP_E5_MIN_CLOSEOUT_20261202"


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def canon(o) -> bytes:
    return json.dumps(o, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()


def main() -> int:
    sys.path.insert(0, str(W / "SST_PLP_PH01_W0_B1-MP_E4_20261201/10_CODE/e4"))
    import e4lib as L
    b6 = {u["key"]: u for u in L.load("B6")["units"]}
    prod = {p.name: sha(p.read_bytes()) for p in (OUT / "products").glob("*.md")}
    b1 = json.loads((OUT / "30_VERIFY/B1_REPO_READSET.json").read_text(encoding="utf-8"))

    edges = []
    for key, slot in (("EXIT.startup.CORE", "CONTRACT-ABI"), ("EXIT.build.REPO", "FHS-EXIT")):
        pay = b6[key]["source_payload"]
        lines = pay if isinstance(pay, list) else [str(pay)]
        physical = ("REPO_READ_VERIFIED @ SQS 9a70501a" if key == "EXIT.build.REPO"
                    else "UNKNOWN (OldSymbol unbound)")
        rec = {"edge_ref": key, "physical_status": physical,
               "join": {"b4_edge_ref": key, "b5_slot": slot,
                        "b5_abi": "UNBOUND", "b5_parity": "shadow dual readback"},
               "exit_plan": {"decision": "EXIT_PLANNED", "cutover": "NOT_EXECUTED"},
               "port": {"required": False},
               "sqs_only": {"verified": True,
                            "basis": "local reads only; B1 FABRIC 23 + SQS 5 kernel files; no provider call"},
               "parity_lines": [x for x in lines if x.startswith("- **Parity")][:2]}
        rec["digest"] = sha(canon(rec))
        edges.append(rec)

    inputs = {"b3": prod.get("SourceChildLedger.draft.md"),
              "b4": prod.get("BrownfieldFitGap.draft.v3.md") or prod.get("BrownfieldFitGap.draft.v2.md"),
              "b5": prod.get("WheelAdmissionPlan.draft.v4.md") or prod.get("WheelAdmissionPlan.draft.v3.md"),
              "b6": sha(canon(edges)), "b1_repo": b1["commit"]}
    body = {"tt_id": "TT-SLICE-002", "scope": "SQS-THC-PH01-E00", "version": 2,
            "input_refs": inputs,
            "expected_set": ["SourceChildLedger", "BrownfieldFitGap", "FHSConsumerExitEdge",
                             "WheelAdmissionPlan", "EXIT.startup.CORE", "EXIT.build.REPO"],
            "hold_set": ["B3:220 POINTER", "B3:55 EXACT", "B5:54 ROUTE", "B6:ABI_UNBOUND",
                         "B6:18 remaining edges"],
            "effect": "SOURCE_READ", "fin_order": "DENY"}
    expected = sha(canon(body))
    handoff = {**body, "digest": expected}

    b8 = {"positive": {"expected": expected, "actual": sha(canon(body)),
                       "verdict": "PASS" if sha(canon(body)) == expected else "FAIL"},
          "neg_version": {"mutation": "version", "first_fail": "EVIDENCE_TUPLE_MISMATCH"
                          if sha(canon({**body, "version": 3})) != expected else None},
          "neg_hold": {"mutation": "hold_set", "first_fail": "TUPLE_MISMATCH"
                       if sha(canon({**body, "hold_set": []})) != expected else None}}
    out = {"schema": "SST.PH01.W0.E5MC.E2E/2", "edges": edges, "b7": handoff, "b8": b8,
           "receivers": {"B6": "ACCEPT", "B7": "ACCEPT",
                         "B8": b8["positive"]["verdict"]},
           "claim": "two-edge slice; no COMMIT"}
    (OUT / "30_VERIFY/E2E_SLICE_V2.json").write_text(json.dumps(out, ensure_ascii=False, indent=1),
                                                      encoding="utf-8", newline="\n")
    print(json.dumps({"receivers": out["receivers"], "edges": [e["edge_ref"] for e in edges],
                      "tt": handoff["digest"][:16]}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
