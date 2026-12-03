#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B4 BASE locator resolution v3 — multi-root, root-attributed, no basename binding.

Why v3: v2 concluded 0/18 resolvable. That was a root-assumption defect, not an absence — the
declared BASE paths are relative to designated sibling roots (the SQS-THC source tree and the
FABRIC tree), not to the wave root. A HEAD-only or wave-only scan turns present assets into
"PATH_UNBOUND", which is the clean, believable wall the batch-execution rule warns about.

Resolution is exact-join only: `root / declared`. No basename binding, no prefix stripping, no
case folding. Each hit records which root it came from, because a root is an assumption and the
Repo/Source Owner must ratify it. A hit is a locator, never functional or authority proof.

Claim ceiling: SOURCE_READ.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

W = Path(r"C:\Projects\Agent_Workspace\SQS-THC_MVP_Workspace")
PROD = W / "SST_PLP_PH01_W0_B1-MP_E5_MIN_CLOSEOUT_20261202" / "products"
OUT = W / "SST_PLP_PH01_W0_B1-MP_DMP_r6" / "30_VERIFY"
RE = re.compile(r"<!-- MACHINE_PAYLOAD_BEGIN -->\s*```json\s*(\{.*?\})\s*```", re.S)

# declared-root candidates, in priority order, each explicitly named so a hit can be attributed
ROOTS = [
    ("W", W),
    ("AGENT_WORKSPACE", Path(r"C:\Projects\Agent_Workspace")),
    ("SQS_THC", Path(r"C:\Projects\Agent_Workspace\SQS-THC")),
    ("FABRIC_PARENT", Path(r"C:\Projects\Agent_Workspace\FHS\Fabric")),
    ("FABRIC", Path(r"C:\Projects\Agent_Workspace\FHS\Fabric\FABRIC")),
    ("FDA_PROJECT", Path(r"C:\Projects\Agent_Workspace\FHS\Fabric\FABRIC\fabric-desktop-automation")),
]


def sha(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def resolve(declared: str):
    """Exact join against every declared root. ALL hits are recorded, never just the first:
    two roots can both satisfy one declared path, and a partial copy is not the authority."""
    rel = declared.replace("\\", "/").lstrip("/")
    hits = []
    for rid, root in ROOTS:
        if not root.exists():
            continue
        cand = root / rel
        if cand.is_file():
            hits.append({"root": rid, "path": str(cand), "kind": "FILE",
                         "bytes": cand.stat().st_size, "sha256": sha(cand)})
        elif cand.is_dir():
            hits.append({"root": rid, "path": str(cand), "kind": "DIR",
                         "file_count": sum(1 for x in cand.iterdir() if x.is_file())})
    if not hits:
        return {"class": "ABSENT_ACROSS_DECLARED_ROOTS", "hits": []}
    if len(hits) == 1:
        return {"class": "EXACT_SINGLE_ROOT", "hits": hits, **hits[0]}
    shas = {h.get("sha256") for h in hits if h["kind"] == "FILE"}
    same = len(shas) == 1 and all(h["kind"] == "FILE" for h in hits)
    return {"class": "EXACT_MULTI_ROOT_IDENTICAL" if same else "EXACT_MULTI_ROOT_AMBIGUOUS",
            "hits": hits, **hits[0]}


def main():
    pl = json.loads(RE.search((PROD / "BrownfieldFitGap.draft.v4.md")
                              .read_text(encoding="utf-8")).group(1))
    rows = []
    for u in pl["units"]:
        if u["kind"] != "BASE":
            continue
        declared = [r["declared"] for r in (u.get("resolved") or []) if r.get("declared")]
        hits = [dict(declared=d, **resolve(d)) for d in declared]
        ok = [h for h in hits if h["class"].startswith("EXACT")]
        ambiguous = [h for h in hits if h["class"] == "EXACT_MULTI_ROOT_AMBIGUOUS"]
        rows.append({"unit_id": u["unit_id"], "key": u["key"],
                     "payload_reason": u.get("reason"),
                     "resolved": hits,
                     "new_class": ("ROOT_AMBIGUOUS" if ambiguous else
                                   ("EXACT_LOCATOR" if ok else
                                    ("NO_DECLARED_PATH" if not declared else "UNRESOLVED"))),
                     "function_evidence": "NOT_PROBED", "authority_evidence": "NOT_BOUND",
                     "physical_evidence": "NOT_OBSERVED"})
    res = {
        "schema": "SST.PH01.W0.B4_BASE_LOCATOR/4",
        "claim": "SOURCE_READ locator resolution only. A found file is not functional, authority "
                 "or physical proof; func/auth/phys stay NOT_PROVEN for every unit.",
        "supersedes": "B4_BASE_LOCATOR_V4.json",
        "supersede_reason": (
            "v2 scanned only the wave root and the SQS-THC_MVP repo tree, so it reported 0/18 "
            "resolvable. The declared BASE paths are relative to designated sibling roots "
            "(C:\\Projects\\Agent_Workspace\\SQS-THC and the FABRIC tree). v3 resolves by exact "
            "join against named roots and attributes each hit to the root that produced it; the "
            "root itself remains an assumption pending Repo/Source Owner ratification."),
        "roots": [[rid, str(p), p.exists()] for rid, p in ROOTS],
        "units": len(rows),
        "exact_locator": sum(1 for r in rows if r["new_class"] == "EXACT_LOCATOR"),
        "root_ambiguous": sum(1 for r in rows if r["new_class"] == "ROOT_AMBIGUOUS"),
        "unresolved": sum(1 for r in rows if r["new_class"] == "UNRESOLVED"),
        "no_declared_path": sum(1 for r in rows if r["new_class"] == "NO_DECLARED_PATH"),
        "rows": rows,
    }
    OUT.mkdir(parents=True, exist_ok=True)
    t = json.dumps(res, ensure_ascii=False, indent=1)
    tgt = OUT / "B4_BASE_LOCATOR_V4.json"
    with open(tgt, "x", encoding="utf-8", newline="\n") as fh:
        fh.write(t)
    for r in rows:
        d = r["resolved"][0] if r["resolved"] else {}
        hits = (r["resolved"][0].get("hits") if r["resolved"] else []) or []
        print("%-9s %-28s roots=%s  %s" % (r["key"], r["new_class"],
              [h.get("root") for h in hits], (d.get("path") or "")[-60:]))
    print(json.dumps({k: res[k] for k in ("units", "exact_locator", "root_ambiguous",
                                          "unresolved", "no_declared_path")}, ensure_ascii=False))
    print("written:", tgt, sha(tgt))
    return 0


if __name__ == "__main__":
    sys.exit(main())
