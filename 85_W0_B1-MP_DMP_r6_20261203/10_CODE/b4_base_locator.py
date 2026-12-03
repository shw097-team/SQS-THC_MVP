#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B4 BASE locator resolution — three surfaces, documented order, no guessing.

The 18 BASE units of B4 v4 carry declared paths marked PATH_UNBOUND / BASENAME_ONLY_LEAD /
NO_RESOLVABLE_ASSET. This resolves each declared path against
  (1) the tracked tree at the B4 payload's own pinned commit,
  (2) the tracked tree at current HEAD,
  (3) the working tree on disk (one os.walk index),
in the documented order tracked-exact -> disk-exact -> tracked-basename -> disk-basename -> absent.

A basename hit is recorded as a LEAD, never as a resolution: per the batch-execution rule, a
suffix or basename match may propose a candidate but cannot bind a unit.

Claim ceiling: SOURCE_READ. Resolution of a path is not functional proof, not an authority
binding, and not an acceptance. `func`/`auth`/`phys` stay unproven.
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
WT = W / "_e8_publish_wt"
PROD = W / "SST_PLP_PH01_W0_B1-MP_E5_MIN_CLOSEOUT_20261202" / "products"
OUT = W / "SST_PLP_PH01_W0_B1-MP_DMP_r6" / "30_VERIFY"
RE = re.compile(r"<!-- MACHINE_PAYLOAD_BEGIN -->\s*```json\s*(\{.*?\})\s*```", re.S)
SKIP = {".git", "__pycache__", "node_modules", "dist", ".tmp_run"}
# A basename with no discriminative power cannot be a lead: there is one __init__.py per package.
NOISE_BASENAMES = {"__init__.py", "index.js", "index.ts", "readme.md", "manifest.json",
                   "config.yaml", "config.json", "__main__.py", "setup.py", "pyproject.toml"}
# A hit under a test/fixture directory is test material, never the authority artefact.
FIXTURE_SEGMENTS = ("/fda_tests/", "/tests/", "/test/", "/fixtures/", "/_probe/", "/_r16_scratch/")


def sha(b):
    return hashlib.sha256(b).hexdigest()


def git(*args):
    p = subprocess.run(["git", "-C", str(WT)] + list(args),
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return p.returncode, p.stdout, p.stderr.decode("utf-8", "replace")


def tracked(ref):
    rc, out, err = git("ls-tree", "-r", "--name-only", "-z", ref)
    if rc != 0:
        raise SystemExit("git ls-tree failed at %s: %s" % (ref, err.strip()))
    return [p for p in out.decode("utf-8", "surrogateescape").split("\0") if p]


def disk_index(root=W):
    idx = {}
    for dirpath, dirnames, filenames in os.walk(root, onerror=lambda e: None, followlinks=False):
        dirnames[:] = [d for d in dirnames if d not in SKIP]
        for fn in filenames:
            idx.setdefault(fn, []).append(os.path.relpath(os.path.join(dirpath, fn), root))
    return idx


def build():
    pl = json.loads(RE.search((PROD / "BrownfieldFitGap.draft.v4.md")
                              .read_text(encoding="utf-8")).group(1))
    pin = pl["repo_commit"]
    head_rc, head_out, _ = git("rev-parse", "HEAD")
    head = head_out.decode().strip()
    t_pin, t_head = set(tracked(pin)), set(tracked(head))
    didx = disk_index()
    rows = []
    for u in pl["units"]:
        if u["kind"] != "BASE":
            continue
        declared = [r["declared"] for r in (u.get("resolved") or []) if r.get("declared")]
        per = []
        for d in declared:
            base = d.rsplit("/", 1)[-1]
            cls, ev = "ABSENT", {}
            if d in t_pin:
                cls, ev = "TRACKED_EXACT_AT_PIN", {"ref": pin}
            elif d in t_head:
                cls, ev = "TRACKED_EXACT_AT_HEAD", {"ref": head}
            elif (W / d).exists():
                cls, ev = "DISK_EXACT", {"path": str(W / d)}
            elif base.lower() in NOISE_BASENAMES:
                cls = "BASENAME_NOISE"
                ev = {"why": "basename carries no discriminative power", "basename": base}
            else:
                cands = sorted([p for p in (t_pin | t_head) if p.rsplit("/", 1)[-1] == base])
                src = "tracked"
                if not cands:
                    cands = sorted(didx.get(base, []))
                    src = "disk"
                if cands:
                    fixture = [c for c in cands if any(s in "/" + c.replace(os.sep, "/") for s in FIXTURE_SEGMENTS)]
                    cls = "FIXTURE_LEAD_NOT_AUTHORITY" if fixture else ("TRACKED_BASENAME_LEAD" if src == "tracked" else "DISK_BASENAME_LEAD")
                    ev = {"candidates": cands[:5], "surface": src,
                          "fixture_paths": fixture[:5]}
                else:
                    cls, ev = "ABSENT", {}
            per.append({"declared": d, "class": cls, "evidence": ev})
        resolved_any = any(p["class"].startswith(("TRACKED_EXACT", "DISK_EXACT")) for p in per)
        rows.append({"unit_id": u["unit_id"], "key": u["key"],
                     "payload_reason": u.get("reason"),
                     "payload_evidence": u.get("evidence"),
                     "declared": per,
                     "exact_resolution": resolved_any,
                     "new_class": ("EXACT_LOCATOR" if resolved_any else
                                   ("NO_DECLARED_PATH" if not declared else "NO_RESOLUTION"))})
    return {"pin": pin, "head": head, "rows": rows,
            "tree_sizes": {"at_pin": len(t_pin), "at_head": len(t_head),
                           "disk_files": sum(len(v) for v in didx.values())}}


def main():
    b = build()
    rows = b["rows"]
    summary = {
        "schema": "SST.PH01.W0.B4_BASE_LOCATOR/1",
        "supersedes": "B4_BASE_LOCATOR.json",
        "supersede_reason": ("rev1 classified every basename hit as a LEAD. Two defects: BASE-001..005 matched "
                             "__init__.py (one per package, zero discriminative power), and BASE-013..016 matched "
                             "files under 40_OPS/fda_tests/ which are test material, not the FABRIC authority. "
                             "rev2 adds BASENAME_NOISE and FIXTURE_LEAD_NOT_AUTHORITY so neither can be read as progress."),
        "claim": "SOURCE_READ locator resolution only; a found path is not functional, authority or physical proof",
        "pin": b["pin"], "head": b["head"], "tree_sizes": b["tree_sizes"],
        "units": len(rows),
        "exact_locator": sum(1 for r in rows if r["new_class"] == "EXACT_LOCATOR"),
        "fixture_lead": sum(1 for r in rows for p in r["declared"] if p["class"] == "FIXTURE_LEAD_NOT_AUTHORITY"),
        "basename_lead": sum(1 for r in rows for p in r["declared"] if p["class"].endswith("BASENAME_LEAD")),
        "basename_noise": sum(1 for r in rows for p in r["declared"] if p["class"] == "BASENAME_NOISE"),
        "absent_paths": sum(1 for r in rows for p in r["declared"] if p["class"] == "ABSENT"),
        "no_declared_path": sum(1 for r in rows if r["new_class"] == "NO_DECLARED_PATH"),
        "rows": rows,
    }
    OUT.mkdir(parents=True, exist_ok=True)
    t = json.dumps(summary, ensure_ascii=False, indent=1)
    tgt = OUT / "B4_BASE_LOCATOR.rev2.json"
    with open(tgt, "x", encoding="utf-8", newline="\n") as fh:
        fh.write(t)
    for r in rows:
        cls = ",".join(sorted({p["class"] for p in r["declared"]})) or "-"
        print("%-9s %-22s %-12s %s" % (r["key"], r["new_class"], cls,
                                       "; ".join(p["declared"] for p in r["declared"])[:70]))
    print(json.dumps({k: summary[k] for k in ("units", "exact_locator", "fixture_lead",
                                              "basename_lead", "basename_noise", "absent_paths",
                                              "no_declared_path", "tree_sizes")},
                     ensure_ascii=False))
    print("written:", tgt, sha(t.encode()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
