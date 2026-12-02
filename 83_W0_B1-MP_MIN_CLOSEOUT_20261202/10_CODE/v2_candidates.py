#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B4/B5 v2 candidates: real FIT/AUTH fields and corrected 5 B5 rows.

Candidates only (60_CLOSEOUT/candidates/*.v2.md). Existing products are LastGood and are not
touched; a v2 COMMIT needs a new grant and the §06.11 version decision.
"""
from __future__ import annotations

import collections
import json
import sys
from pathlib import Path

W = Path(r"~/SQS-THC_MVP_Workspace")
OUT = W / "SST_PLP_PH01_W0_B1-MP_E5_MIN_CLOSEOUT_20261202"
CAND = OUT / "60_CLOSEOUT/candidates"


def main() -> int:
    b4 = json.loads((OUT / "30_VERIFY/B4_FITGAP_CANDIDATE.json").read_text(encoding="utf-8"))
    b2 = json.loads((OUT / "30_VERIFY/B2_TOOLREADSET.json").read_text(encoding="utf-8"))
    import e4lib as L
    b3 = {u["key"]: u for u in L.load("B3")["units"]}
    b5u = L.load("B5")["units"]
    b3led = {r["unit_id"]: r for r in json.loads((OUT / "30_VERIFY/B3_INMEMORY_202.json").read_text(encoding="utf-8"))["ledger"]}

    edge = {}
    for k in ("BASE-001", "BASE-002", "BASE-003", "BASE-004", "BASE-005"):
        edge[k] = ("EXIT.startup.CORE", "Kernel Owner / R02")
    edge["BASE-010"] = ("EXIT.GENIE.SW-05", "FDA/XQ Reader")
    for i in range(12, 19):
        edge[f"BASE-{i:03d}"] = ("EXIT.startup.CORE", "Repo/Host Reader")

    rows4 = []
    for r in b4["rows"]:
        k, kind = r["key"], r["kind"]
        e, seam = edge.get(k, ("EXIT.startup.CORE", "Original Reader"))
        if kind == "BASE":
            dec = "KEEP" if r.get("fit") == "PRESENT" else "HOLD"
            phys = "PRESENT" if r.get("fit") == "PRESENT" else "ABSENT"
        elif kind == "CHILD":
            dec = "KEEP" if r.get("fit") == "ACCEPTED_B3_READY" else "HOLD"
            phys = "ATOM_READY" if r.get("fit") == "ACCEPTED_B3_READY" else "ATOM_HOLD"
        elif kind == "KERNEL":
            dec, phys = "ADAPT", "SOURCE_PRESENT_ABI_UNBOUND" if "PRESENT" in r.get("fit", "") else "ABSENT"
        elif kind == "FDA":
            dec, phys = "DEFER", "ORACLE_ABSENT"
        else:
            dec, phys = "HOLD", "SEMANTIC_UNBOUND"
        hold = [] if dec == "KEEP" and phys in ("PRESENT", "ATOM_READY") else [f"{kind}_HOLD"]
        rows4.append({**r, "decision": dec, "edge_ref": e, "authority_seam": seam,
                      "physical_status": phys, "ref": k,
                      "digest": r.get("raw_sha256"), "hold_set": hold})

    lines = ["# BrownfieldFitGap.draft.v2.md", "",
             "> v2 candidate：真實 FIT/AUTH 欄（decision/edge_ref/authority_seam/physical_status/ref/digest/hold_set）。",
             f"> 59 Unit；v1 保留為 LastGood；未簽。", "",
             "| # | Ref | Kind | Decision | Edge | Seam | Physical | Digest | HoldSet |",
             "|---:|---|---|---|---|---|---|---|---|"]
    for i, r in enumerate(rows4, 1):
        lines.append(f"| {i} | `{r['ref']}` | {r['kind']} | {r['decision']} | {r['edge_ref']} | "
                     f"{r['authority_seam']} | {r['physical_status']} | {(r['digest'] or '—')[:12]} | "
                     f"{','.join(r['hold_set']) or '—'} |")
    (CAND / "BrownfieldFitGap.draft.v2.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    c4 = collections.Counter(r["decision"] for r in rows4)

    entries = {e["tool_key"]: e for e in b2["envelope"]["entries"]}
    rows5, c5 = [], collections.Counter()
    for u in b5u:
        k, kind = u["key"], u["kind"]
        if k in ("REQ-15::AUTHOR-SPLIT-01", "REQ-15::AUTHOR-SPLIT-02", "REQ-15::AUTHOR-SPLIT-03"):
            b3k = k + "::GLOBAL_ROUTE"
            bu = b3.get(b3k)
            disp = "JOIN_ACCEPTED_B3" if bu and b3led.get(bu["unit_id"], {}).get("atom_ok") else "HOLD_B3_ATOM"
            detail = b3k
            row = {"slot": None}
        elif kind == "WHEEL_SLOT":
            slot = k.split(":", 1)[1]
            row = {"slot": slot, "pin": "jsonschema 4.26.0 / Draft 2020-12" if slot == "CONTRACT-ABI" else "Hermes v0.23.3 + Git",
                   "license": "MIT" if slot == "CONTRACT-ABI" else "UNBOUND (per-file)",
                   "lock": "ABSENT", "abi": "UNBOUND", "parity_expectation": "shadow dual readback",
                   "enable": False, "provider_off": "N/A", "last_good": "v1", "undo": "none"}
            disp, detail = "WHEEL_DECISION_FORMED", json.dumps(row, ensure_ascii=False)
        else:
            e = entries.get(k) or entries.get(k.replace("::ROUTE", ""))
            if e and e["requiredness"] and e["requiredness"] != "UNKNOWN":
                disp, detail = "JOIN_ACCEPTED", f"requiredness={e['requiredness']}"
            elif e:
                disp, detail = "HOLD_MISSING_REQUIREDNESS", "B2 entry carries no authoritative requiredness"
            else:
                disp, detail = "HOLD_NO_B2_ROW", "no B2 row"
        c5[disp] += 1
        rows5.append({"unit_id": u["unit_id"], "key": k, "kind": kind, "disposition": disp,
                      "detail": detail, "wheel": row if kind == "WHEEL_SLOT" else None})
    lines = ["# WheelAdmissionPlan.draft.v2.md", "",
             "> v2 candidate：修正 U0001–0003 接 B3.U0260–0262；U0084–0085 由自身 SELECT/RECIPE 形成兩 Slot。",
             f"> 85 Unit；v1 保留 LastGood；未簽。", "",
             "| # | Unit | Key | Kind | Disposition | Detail |",
             "|---:|---|---|---|---|---|"]
    for i, r in enumerate(rows5, 1):
        lines.append(f"| {i} | {r['unit_id']} | `{r['key']}` | {r['kind']} | {r['disposition']} | {r['detail'][:120]} |")
    (CAND / "WheelAdmissionPlan.draft.v2.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

    out = {"b4": {"counts": dict(c4), "rows": len(rows4)},
           "b5": {"counts": dict(c5), "rows": len(rows5)}}
    (CAND / "B45_V2_COUNTS.json").write_text(json.dumps(out, ensure_ascii=False, indent=1),
                                             encoding="utf-8", newline="\n")
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.path.insert(0, str(W / "SST_PLP_PH01_W0_B1-MP_E4_20261201/10_CODE/e4"))
    raise SystemExit(main())
