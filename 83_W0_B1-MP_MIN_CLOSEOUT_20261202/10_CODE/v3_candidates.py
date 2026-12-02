#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B4 v3 / B5 v3 candidates: FABRIC-targeted BASE, MIN_STOP vs FULL_DURABLE, FDA DENY,
B5 Q evidence refs, and B6/B7 mandatory fields.  Candidates only; no overwrite.
"""
from __future__ import annotations

import collections
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

W = Path(r"~/SQS-THC_MVP_Workspace")
OUT = W / "SST_PLP_PH01_W0_B1-MP_E5_MIN_CLOSEOUT_20261202"
CAND = OUT / "60_CLOSEOUT/candidates"
FAB = Path(r"~/FHS\Fabric\FABRIC\fabric-desktop-automation")
FABC = "765df6289cfb7730aa56efbd522d76df6ec9809a"
sys.path.insert(0, str(W / "SST_PLP_PH01_W0_B1-MP_E4_20261201/10_CODE/e4"))
import e4lib as L  # noqa: E402


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def canon(o) -> bytes:
    return json.dumps(o, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()


def fabfile(rel: str):
    top = subprocess.run(["git", "-C", str(FAB), "rev-parse", "--show-toplevel"],
                         capture_output=True, text=True).stdout.strip()
    prefix = os.path.relpath(FAB, top).replace("\\", "/")
    full = rel if rel.startswith(prefix + "/") else f"{prefix}/{rel}"
    r = subprocess.run(["git", "-C", str(FAB), "cat-file", "-e", f"{FABC}:{full}"], capture_output=True)
    if r.returncode != 0:
        return None
    blob = subprocess.run(["git", "-C", str(FAB), "rev-parse", f"{FABC}:{full}"],
                          capture_output=True, text=True).stdout.strip()
    data = subprocess.run(["git", "-C", str(FAB), "show", f"{FABC}:{full}"],
                          capture_output=True).stdout
    return {"repo": "FABRIC", "commit": FABC, "path": full, "blob": blob,
            "bytes": len(data), "raw_sha256": sha(data)}


def main() -> int:
    allow = json.loads((W / "SST_PLP_PH01_W0_B1-MP_E5_20261201/00_PREFLIGHT/b1_source_allowlist_v2.json")
                       .read_text(encoding="utf-8"))["artefacts"]
    apaths = {a["path"] for a in allow}
    abase = {Path(a["path"]).name: a["path"] for a in allow}
    base = json.loads((OUT / "30_VERIFY/B4_FITGAP_CANDIDATE.json").read_text(encoding="utf-8"))
    b4u = {u["key"]: u for u in L.load("B4")["units"]}
    edge_v2 = {}
    for line in (CAND / "BrownfieldFitGap.draft.v2.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"\| \d+ \| `([^`]+)` \| (\w+) \| (\w+) \| (\S+) \| ([^|]+) \| ([^|]+) \|", line)
        if m:
            edge_v2[m.group(1)] = (m.group(4).strip(), m.group(5).strip())

    rows = []
    for r in base["rows"]:
        k, kind = r["key"], r["kind"]
        e, seam = edge_v2.get(k, ("EXIT.startup.CORE", "Original Reader"))
        dec, phys, hold, digest = "HOLD", "SEMANTIC_UNBOUND", [f"{kind}_HOLD"], None
        src = {x: r.get(x) for x in ("repo", "commit", "path", "blob", "raw_sha256")}
        if kind == "BASE":
            if k in {"BASE-012", "BASE-013", "BASE-014", "BASE-015", "BASE-016", "BASE-017", "BASE-018"}:
                refs = re.findall(r"[\w][\w./-]*\.(?:py|yaml|yml|json|md)", str(b4u.get(k, {}).get("source_payload", "")))
                hit = None
                for ref in refs:
                    rel = ref.split("fabric-desktop-automation/")[-1].lstrip("./")
                    if rel in apaths or Path(rel).name in abase:
                        rel = rel if rel in apaths else abase[Path(rel).name]
                        hit = fabfile(rel)
                        if hit:
                            break
                if hit:
                    dec, phys, src = "KEEP", "PRESENT_FABRIC", hit
                    digest = hit["raw_sha256"]
                    seam = "FABRIC allow-list Reader"
                    e = "EXIT.GENIE.SW-05" if k in ("BASE-013", "BASE-014", "BASE-015", "BASE-016") else "EXIT.startup.CORE"
                else:
                    dec, phys = "HOLD", "FABRIC_REF_UNMATCHED"
            elif r.get("fit") == "PRESENT":
                dec, phys = "KEEP", "PRESENT"
                digest = r.get("raw_sha256")
            else:
                dec, phys = "HOLD", "ABSENT"
        elif kind == "CHILD":
            ok = r.get("fit") == "ACCEPTED_B3_READY"
            dec, phys = ("KEEP", "ATOM_READY") if ok else ("HOLD", "ATOM_HOLD")
        elif kind == "KERNEL":
            dec, phys = "ADAPT", "SOURCE_PRESENT_ABI_UNBOUND"
        elif kind == "FDA":
            if k == "FDA:broker_live_submit":
                dec, phys, hold = "KEEP", "DENY_INVARIANT_VERIFIED", []
                digest = "E5-FDA-38tests-2DENY"
            else:
                dec, phys, hold = "DEFER", "EXTERNAL_ARTEFACT_ABSENT", ["D3_FUTURE_EFFECT"]
        elif kind == "RECOVERY":
            if "MIN_STOP" in k:
                dec, phys, hold = "KEEP", "DESIGN_APPLICABLE_PH01", []
            else:
                dec, phys, hold = "DEFER", "DEFERRED_PH02", ["PH02_P2-W04M"]
        else:
            dec, phys = "HOLD", "SEMANTIC_UNBOUND"
        if dec in ("KEEP",) and phys in ("PRESENT", "PRESENT_FABRIC", "ATOM_READY", "DENY_INVARIANT_VERIFIED", "DESIGN_APPLICABLE_PH01"):
            hold = []
        rows.append({"ref": k, "kind": kind, "decision": dec, "edge_ref": e, "authority_seam": seam,
                     "physical_status": phys, "source": src, "digest": digest, "hold_set": hold})

    lines = ["# BrownfieldFitGap.draft.v3.md", "",
             "> v3 candidate：BASE-012–018 定向 23 FABRIC allow-list；MIN_STOP/FULL_DURABLE 分離；FDA live_submit DENY。",
             "> v1/v2 保留 LastGood；未簽。", "",
             "| # | Ref | Kind | Decision | Edge | Seam | Physical | Digest | HoldSet | Namespace |",
             "|---:|---|---|---|---|---|---|---|---|---|"]
    for i, r in enumerate(rows, 1):
        lines.append(f"| {i} | `{r['ref']}` | {r['kind']} | {r['decision']} | {r['edge_ref']} | "
                     f"{r['authority_seam']} | {r['physical_status']} | {(r['digest'] or '—')[:12]} | "
                     f"{','.join(r['hold_set']) or '—'} | {r['source'].get('repo') or '—'} |")
    (CAND / "BrownfieldFitGap.draft.v3.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    c4 = collections.Counter(r["decision"] for r in rows)

    # B5 v3
    b2 = json.loads((OUT / "30_VERIFY/B2_TOOLREADSET.json").read_text(encoding="utf-8"))
    entries = {e["tool_key"]: e for e in b2["envelope"]["entries"]}
    b3 = {u["key"]: u for u in L.load("B3")["units"]}
    b3led = {r["unit_id"]: r for r in json.loads((OUT / "30_VERIFY/B3_INMEMORY_202.json")
                                                  .read_text(encoding="utf-8"))["ledger"]}
    rows5, c5 = [], collections.Counter()
    for u in L.load("B5")["units"]:
        k, kind = u["key"], u["kind"]
        wheel = None
        if k in ("REQ-15::AUTHOR-SPLIT-01", "REQ-15::AUTHOR-SPLIT-02", "REQ-15::AUTHOR-SPLIT-03"):
            bu = b3.get(k + "::GLOBAL_ROUTE")
            ok = bool(bu and b3led.get(bu["unit_id"], {}).get("atom_ok"))
            disp = "JOIN_ACCEPTED_B3" if ok else "HOLD_B3_ATOM"
            ev = {"b3_unit": bu["unit_id"] if bu else None, "b3_ref": bu.get("original_source_ref") if bu else None,
                  "q_tables": "Q1–Q4 are tool-level in B2; child requiredness comes from the B3 atom"}
            detail = json.dumps(ev, ensure_ascii=False)
        elif kind == "WHEEL_SLOT":
            slot = k.split(":", 1)[1]
            wheel = {"slot": slot,
                     "pin": "jsonschema 4.26.0 / Draft 2020-12" if slot == "CONTRACT-ABI" else "Hermes v0.23.3 + Git",
                     "license": "MIT" if slot == "CONTRACT-ABI" else "UNBOUND (per-file)",
                     "lock": "ABSENT", "abi": "UNBOUND", "parity_expectation": "shadow dual readback",
                     "enable": False, "provider_off": "N/A", "last_good": "v1", "undo": "none"}
            wheel["digest"] = sha(canon(wheel))
            wheel["b6_mandatory"] = {x: wheel[x] for x in ("slot", "pin", "abi", "parity_expectation")}
            wheel["b7_mandatory"] = {"ref": f"WheelAdmissionPlan::{slot}", "digest": wheel["digest"],
                                     "hold_set": ["ABI_UNBOUND"]}
            disp, detail = "WHEEL_DECISION_FORMED", json.dumps(wheel, ensure_ascii=False)
        else:
            e = entries.get(k) or entries.get(k.replace("::ROUTE", ""))
            if e and e["requiredness"] and e["requiredness"] != "UNKNOWN":
                disp, detail = "JOIN_ACCEPTED", f"requiredness={e['requiredness']}"
            elif e:
                disp, detail = "HOLD_MISSING_REQUIREDNESS", "no authoritative requiredness"
            else:
                disp, detail = "HOLD_NO_B2_ROW", "no B2 row"
        c5[disp] += 1
        rows5.append({"unit_id": u["unit_id"], "key": k, "kind": kind, "disposition": disp,
                      "detail": detail, "wheel": wheel})
    lines = ["# WheelAdmissionPlan.draft.v3.md", "",
             "> v3 candidate：U0001–0003 帶 Q 證據參照；U0084–0085 含 b6/b7 mandatory；v1/v2 LastGood。", "",
             "| # | Unit | Key | Kind | Disposition | Detail |", "|---:|---|---|---|---|---|"]
    for i, r in enumerate(rows5, 1):
        lines.append(f"| {i} | {r['unit_id']} | `{r['key']}` | {r['kind']} | {r['disposition']} | {r['detail'][:140]} |")
    (CAND / "WheelAdmissionPlan.draft.v3.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

    out = {"b4": {"counts": dict(c4), "rows": len(rows)},
           "b4_fabric_kept": [r["ref"] for r in rows if r["physical_status"] == "PRESENT_FABRIC"],
           "b5": {"counts": dict(c5), "rows": len(rows5)}}
    (CAND / "B45_V3_COUNTS.json").write_text(json.dumps(out, ensure_ascii=False, indent=1),
                                             encoding="utf-8", newline="\n")
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
