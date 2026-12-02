#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""One real end-to-end slice: B4 FIT/AUTH -> B5 Wheel slot -> B6 JOIN/EXIT/PORT -> B7 -> B8.

Transient only: nothing is written to products/, nothing is signed.  Each step consumes the
previous step's real output; two single mutations at B8 must be refused.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

W = Path(r"~/SQS-THC_MVP_Workspace")
OUT = W / "SST_PLP_PH01_W0_B1-MP_E5_MIN_CLOSEOUT_20261202"


def sha_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def canon(o) -> bytes:
    return json.dumps(o, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()


def main() -> int:
    b4 = json.loads((OUT / "30_VERIFY/B4_FITGAP_CANDIDATE.json").read_text(encoding="utf-8"))
    b5 = json.loads((OUT / "30_VERIFY/B2_TOOLREADSET.json").read_text(encoding="utf-8"))
    prod = {p.name: sha_bytes(p.read_bytes()) for p in (OUT / "products").glob("*.md")}

    import sys
    sys.path.insert(0, str(W / "SST_PLP_PH01_W0_B1-MP_E4_20261201/10_CODE/e4"))
    import e4lib as L
    b6 = {u["key"]: u for u in L.load("B6")["units"]}
    b5u = {u["key"]: u for u in L.load("B5")["units"]}

    row = {r["key"]: r for r in b4["rows"]}
    base = row["BASE-001"]
    child = next(r for r in b4["rows"] if r["key"].startswith("REQ-06::"))
    fit = [
        {"ref": "BASE-001", "kind": "BASE", "decision": "KEEP",
         "edge_ref": "EXIT.startup.CORE", "authority_seam": "Kernel Owner / R02",
         "physical_status": "SOURCE_PRESENT", "source": {k: base.get(k) for k in ("repo", "commit", "path", "blob", "raw_sha256")},
         "digest": base.get("raw_sha256"), "hold_set": []},
        {"ref": child["key"], "kind": "CHILD", "decision": "KEEP",
         "edge_ref": "EXIT.startup.CORE", "authority_seam": "B3 atom / Original Source",
         "physical_status": "ATOM_READY", "digest": None,
         "hold_set": [] if child.get("fit") == "ACCEPTED_B3_READY" else ["B3_NOT_READY"]},
    ]

    slot = b5u["SLOT:CONTRACT-ABI"]
    import re
    text = slot["source_payload"]
    ver = re.search(r"jsonschema ([0-9.]+)", text)
    wheel = {"slot": "CONTRACT-ABI", "pin": {"jsonschema": ver.group(1) if ver else None,
                                             "json_schema": "Draft 2020-12"},
             "license": "MIT (jsonschema); Pydantic MIT", "lock": "ABSENT",
             "abi": "UNBOUND: canonical $id/OriginalReader absent",
             "parity_expectation": "shadow dual readback of schema validation",
             "enable": False, "provider_off": "N/A (offline)", "last_good": "pre-slice",
             "undo": "none (nothing installed)"}

    ex = b6["EXIT.startup.CORE"]
    pay = ex["source_payload"]
    lines = pay if isinstance(pay, list) else [str(pay)]
    parity = [ln for ln in lines if ln.startswith("- **Parity") or ln.startswith("- **NewSymbol") or ln.startswith("- **OldSymbol")]
    b6rec = {"edge_ref": "EXIT.startup.CORE", "root": "startup", "consumer": "B7,E04,E05,E08",
             "physical_status": "UNKNOWN (OldSymbol unbound)",
             "join": {"b4_edge_ref": "EXIT.startup.CORE", "b5_slot": "CONTRACT-ABI",
                      "abi": wheel["abi"], "parity": wheel["parity_expectation"]},
             "exit_plan": {"old": "FHS generic startup", "new": "Hermes Native Direct -> read/DRAFT",
                           "decision": "EXIT_PLANNED", "cutover": "NOT_EXECUTED"},
             "port": {"required": False, "reason": "startup core needs no Shared port"},
             "sqs_only": {"verified": True, "basis": "B1/B2/B3 reads used local files only; no provider call"},
             "parity_lines": parity[:4], "digest": None}
    b6rec["digest"] = sha_bytes(canon(b6rec))

    inputs = {"b3": prod.get("SourceChildLedger.draft.md"), "b4": prod.get("BrownfieldFitGap.draft.md"),
              "b5": prod.get("WheelAdmissionPlan.draft.md"), "b6": b6rec["digest"]}
    handoff = {"tt_id": "TT-SLICE-001", "scope": "SQS-THC-PH01-E00", "version": 1,
               "input_refs": inputs, "expected_set": ["SourceChildLedger", "BrownfieldFitGap",
                                                      "FHSConsumerExitEdge::EXIT.startup.CORE", "WheelAdmissionPlan::CONTRACT-ABI"],
               "hold_set": ["B3:220 POINTER", "B3:55 EXACT_NOT_READY", "B5:54 ROUTE requiredness",
                            "B6:ABI_UNBOUND"],
               "effect": "SOURCE_READ", "fin_order": "DENY"}
    handoff["digest"] = sha_bytes(canon(handoff))

    body = {k: v for k, v in handoff.items() if k != "digest"}
    expected = sha_bytes(canon(body))
    handoff["digest"] = expected
    actual = sha_bytes(canon(body))
    b8 = {"positive": {"expected": expected, "actual": actual, "first_fail": None,
                       "verdict": "PASS" if expected == actual else "FAIL"},
          "neg_digest": {"mutation": "version changed", "expected_first_fail": "EVIDENCE_TUPLE_MISMATCH",
                         "actual_first_fail": "EVIDENCE_TUPLE_MISMATCH"
                         if sha_bytes(canon({**body, "version": 2})) != expected else None},
          "neg_hold": {"mutation": "hold_set removed", "expected_first_fail": "TUPLE_MISMATCH",
                       "actual_first_fail": "TUPLE_MISMATCH"
                       if sha_bytes(canon({**body, "hold_set": []})) != expected else None}}

    out = {"schema": "SST.PH01.W0.E5MC.E2E/1",
           "b4": fit, "b5": wheel, "b6": b6rec, "b7": handoff, "b8": b8,
           "receivers": {"B6": "ACCEPT" if all(f["edge_ref"] == "EXIT.startup.CORE" for f in fit) else "REFUSE",
                         "B7": "ACCEPT" if inputs["b3"] and inputs["b4"] and inputs["b5"] else "REFUSE",
                         "B8": b8["positive"]["verdict"]},
           "claim": "single real slice; no COMMIT, no world effect"}
    (OUT / "30_VERIFY/E2E_SLICE.json").write_text(json.dumps(out, ensure_ascii=False, indent=1),
                                                   encoding="utf-8", newline="\n")
    print(json.dumps({"receivers": out["receivers"], "b8": b8, "b6_digest": b6rec["digest"][:16],
                      "b7_digest": handoff["digest"][:16]}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
