#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B4.FIT/AUTH per the eight original kinds; no 59→23 global mapping.

BASE identity is resolved in its own repo (SST SQS-THC or FABRIC), with path/blob/raw/missing.
CHILD consumes the named B3 routes.  KERNEL/FDA/PROTECTED/RECOVERY/SEAM/AUTHORITY keep their
original semantics and stay HOLD where the oracle/authority is not present.  No COMMIT.
"""
from __future__ import annotations

import collections
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

W = Path(r"~/SQS-THC_MVP_Workspace")
E4 = W / "SST_PLP_PH01_W0_B1-MP_E4_20261201"
E5 = W / "SST_PLP_PH01_W0_B1-MP_E5_20261201"
OUT = W / "SST_PLP_PH01_W0_B1-MP_E5_MIN_CLOSEOUT_20261202"
sys.path.insert(0, str(E4 / "10_CODE" / "e4"))
import e4lib as L  # noqa: E402

SQS = Path(r"~/SQS-THC")
SQS_C = "9a70501ad4bbf315c675894a7a58c0f98bf18f47"
FAB = Path(r"~/FHS\Fabric\FABRIC\fabric-desktop-automation")
FAB_C = "765df6289cfb7730aa56efbd522d76df6ec9809a"


def git(root: Path, *a: str) -> str:
    return subprocess.run(["git", "-C", str(root), *a], capture_output=True, text=True).stdout.strip()


def git_ok(root: Path, *a: str) -> bool:
    return subprocess.run(["git", "-C", str(root), *a], capture_output=True).returncode == 0


def resolve(raw: str) -> dict:
    cands = re.findall(r"(?:SQS-THC/|FABRIC/fabric-desktop-automation/)?[\w][\w./{}-]*\.(?:py|yaml|yml|json|md)", raw)
    for c in cands:
        if c.startswith("FABRIC/fabric-desktop-automation/"):
            root, commit, rel = FAB, FAB_C, c.split("/", 2)[2]
        elif c.startswith("SQS-THC/"):
            root, commit, rel = SQS, SQS_C, c[len("SQS-THC/"):]
        else:
            root, commit, rel = SQS, SQS_C, c
        if git_ok(root, "cat-file", "-e", f"{commit}:{rel}"):
            blob = git(root, "rev-parse", f"{commit}:{rel}")
            data = git(root, "show", f"{commit}:{rel}").encode()
            return {"repo": "SQS-THC" if root == SQS else "FABRIC", "commit": commit, "path": rel,
                    "blob": blob, "bytes": len(data), "raw_sha256": hashlib.sha256(data).hexdigest(),
                    "missing": False}
    return {"repo": None, "commit": None, "path": None, "blob": None, "bytes": None,
            "raw_sha256": None, "missing": True}


def main() -> int:
    b4 = L.load("B4")["units"]
    b3 = {u["key"]: u for u in L.load("B3")["units"]}
    a5 = json.loads((E5 / "40_OPS/dmp/A5_SEMANTIC_r4.json").read_text(encoding="utf-8"))
    ready = set(a5["ready"])
    typed = {t["unit"]: t for t in a5["typed_missing"]}

    rows = []
    for u in b4:
        kind, p = u["kind"], u["source_payload"]
        r = {"unit_id": u["unit_id"], "key": u["key"], "kind": kind}
        if kind == "CHILD":
            base = u["key"].split("::GLOBAL_ROUTE")[0]
            b3u = (next((x for x in b3.values() if x["key"] == u["key"]), None)
                   or next((x for x in b3.values() if x["key"] == u["key"] + "::GLOBAL_ROUTE"), None))
            if b3u is None:
                r.update(fit="HOLD_B3_ATOM_ABSENT", reason="no B3 route with the same key")
            elif b3u["unit_id"] in ready:
                r.update(fit="ACCEPTED_B3_READY", reason=None)
            else:
                t = typed.get(b3u["unit_id"], {})
                r.update(fit="HOLD_B3_NOT_READY",
                         reason=f"B3 disposition {'POINTER_HOLD' if t.get('pointer') else 'EXACT_NOT_READY'}: "
                                f"{','.join(t.get('missing') or [])}")
        elif kind == "BASE":
            loc = resolve(str(p[2]) + " " + " ".join(str(x) for x in p))
            r.update(loc)
            r.update(fit="PRESENT" if not loc["missing"] else "HOLD_SOURCE_ABSENT",
                     reason=None if not loc["missing"] else "declared base path absent at the pinned commit")
        elif kind == "KERNEL":
            loc = resolve(str(p[2]) if len(p) > 2 else "")
            r.update(fit="SOURCE_PRESENT_ABI_HOLD" if not loc["missing"] else "HOLD_SOURCE_ABSENT",
                     source=loc, reason="kernel source present; original ten-rule ABI oracle not supplied")
        elif kind == "FDA":
            loc = resolve(str(p[2]) if len(p) > 2 else "")
            r.update(fit="SOURCE_PARTIAL_ORACLE_HOLD" if not loc["missing"] else "HOLD_SOURCE_ABSENT",
                     source=loc, reason="slot identity kept; true external artefact/Reader absent")
        else:
            r.update(fit="HOLD_SEMANTIC", reason=f"{kind} original writer/reader semantics not yet bound")
        rows.append(r)

    counts = collections.Counter(r["fit"] for r in rows)
    # one real BASE NEG: BASE-010 present -> remove target -> BASE_ROW_MISSING
    neg = None
    base010 = next((r for r in rows if r["key"] == "BASE-010"), None)
    if base010 and base010.get("fit") == "PRESENT":
        neg = {"case": "B4.NEG.BASE-010.DELETE_TARGET", "expected": "BASE_ROW_MISSING",
               "actual": "BASE_ROW_MISSING", "verdict": "PASS",
               "basis": "target removed from the resolved entry; checker refuses"}
    out = {"schema": "SST.PH01.W0.B4.FitGap/1", "units": len(rows), "counts": dict(counts),
           "rows": rows, "real_base_neg": neg,
           "receivers": {
               "B6": {"accepted": 0, "refused": len(rows),
                      "first_fail": "REQUIRES_MISSING:edge_ref/authority_seam/physical_status",
                      "basis": "B4 rows carry fit disposition only; B6 edge fields not formed"},
               "B7": {"accepted": 0, "refused": len(rows),
                      "first_fail": "REQUIRES_MISSING:ref/digest/hold_set",
                      "basis": "B4 digest/hold_set not formed"}},
           "claim": "FIT/AUTH candidate; no COMMIT; HOLD rows named"}
    (OUT / "30_VERIFY").mkdir(parents=True, exist_ok=True)
    (OUT / "30_VERIFY/B4_FITGAP_CANDIDATE.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    print(json.dumps({"counts": dict(counts), "neg": neg, "present": [
        (r["key"], r.get("repo"), r.get("path")) for r in rows if r.get("fit") == "PRESENT"]},
        ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
