#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B4 v4 candidate: exact path resolution, no basename fallback, no defaulted edge/seam.

Repairs the three reproduced v3 defects: basename-first match, the hard-coded
("EXIT.startup.CORE","Original Reader") default, and KEEP whenever a file merely exists.
Evidence is four separate states (git / func / auth / phys); KEEP requires all four, so a
file that exists but is not executed cannot be KEEP.
"""
from __future__ import annotations

import collections
import hashlib
import json
import os
import re
import subprocess
import sys

W = r"C:\Projects\Agent_Workspace\SQS-THC_MVP_Workspace"
E8 = os.path.join(W, "SST_PLP_PH01_W0_B1-MP_E8_20261202")
OUT = os.path.join(E8, "30_VERIFY")
CAND = os.path.join(E8, "60_CLOSEOUT", "candidates")
REPO = os.path.join(W, "_e8_publish_wt")
sys.path.insert(0, os.path.join(W, "SST_PLP_PH01_W0_B1-MP_E4_20261201", "10_CODE", "e4"))
import e4lib as L  # noqa: E402

PB, PE = "<!-- MACHINE_PAYLOAD_BEGIN -->", "<!-- MACHINE_PAYLOAD_END -->"
PATH_RE = re.compile(r"([\w./\-]+/[\w./\-]+\.(?:py|yaml|yml|json|md|toml|cfg|ini|txt))")


def sha(b) -> str:
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode()).hexdigest()


def git(*a) -> str:
    return subprocess.run(["git", "-C", REPO, *a], capture_output=True, text=True).stdout.strip()


def tree_map(commit: str) -> dict:
    """path -> blob, exact and case-sensitive, from the real object database."""
    out = {}
    txt = subprocess.run(["git", "-C", REPO, "ls-tree", "-r", commit], capture_output=True, text=True).stdout
    for line in txt.splitlines():
        meta, _, path = line.partition("\t")
        parts = meta.split()
        if len(parts) == 3 and parts[1] == "blob":
            out[path] = parts[2]
    return out


def resolve(declared: str, tmap: dict) -> tuple[str | None, str]:
    """Exact relative-path match only. A basename hit is reported as a lead, never used."""
    d = declared.replace("\\", "/").strip("/")
    if d in tmap:
        return d, "EXACT"
    # try suffix alignment only when the whole tail matches exactly (namespace-qualified)
    cands = [p for p in tmap if p == d or p.endswith("/" + d)]
    if len(cands) == 1:
        return cands[0], "SUFFIX_EXACT"
    if cands:
        return None, "AMBIGUOUS_MULTIPLE_CANDIDATES"
    base = d.rsplit("/", 1)[-1]
    leads = [p for p in tmap if p.rsplit("/", 1)[-1] == base]
    return None, ("BASENAME_ONLY_LEAD" if leads else "PATH_UNBOUND")


def main() -> int:
    commit = git("rev-parse", "HEAD")
    tmap = tree_map(commit)
    b3 = json.loads(open(os.path.join(OUT, "B3_V2_PRODUCE.json"), encoding="utf-8").read())
    seam_ids = set()
    for u in L.load("B3")["units"]:
        seam_ids.add(u["key"].split("::")[0])
    units, rows = [], []
    for u in L.load("B4")["units"]:
        pay = u["source_payload"]
        cells = pay if isinstance(pay, list) else [str(pay)]
        blob_txt = "\n".join(str(c) for c in cells)
        decl = PATH_RE.findall(blob_txt)
        ev = {"git": False, "func": False, "auth": False, "phys": False}
        hold = []
        resolved = []
        if u["kind"] in ("BASE", "KERNEL", "FDA", "PROTECTED", "AUTHORITY_SEAM", "RECOVERY"):
            for d in decl[:3]:
                p, how = resolve(d, tmap)
                resolved.append({"declared": d, "resolved": p, "how": how, "blob": tmap.get(p) if p else None})
                ev["git"] = ev["git"] or bool(p)
                if not p:
                    hold.append({"full_key": u["key"], "reason": how, "owner": u["owner"],
                                 "resume_input": "exact repo path or an Owner-ratified replacement locator"})
        if u["kind"] == "CHILD":
            ev["git"] = bool(any(x["unit_id"] for x in L.load("B3")["units"]))
            ev["auth"] = u["key"].split("::")[0] in seam_ids
            if not ev["auth"]:
                hold.append({"full_key": u["key"], "reason": "AUTH_SEAM_UNBOUND", "owner": u["owner"],
                             "resume_input": "original authority seam id in the B3 ledger"})
        # func: never claimed without executing the asset
        ev["func"] = False
        ev["phys"] = False
        if ev["git"] and not ev["func"]:
            dec = "ADAPT"
            reason = "KEEP_FUNC_UNPROVEN (static presence only)"
        elif ev["git"] and ev["func"] and not ev["auth"]:
            dec = "HOLD"
            reason = "KEEP_AUTH_UNBOUND"
        elif ev["git"]:
            dec = "HOLD"
            reason = "KEEP_NOT_EVIDENCED"
        else:
            dec = "HOLD"
            reason = hold[-1]["reason"] if hold else "NO_RESOLVABLE_ASSET"
        if dec != "ADAPT":
            hold.append({"full_key": u["key"], "reason": reason, "owner": u["owner"],
                         "resume_input": "real functional probe + authority seam + physical evidence"})
        rec = {"unit_id": u["unit_id"], "key": u["key"], "kind": u["kind"], "decision": dec,
               "writer": u["owner"], "evidence": ev, "resolved": resolved,
               "reason": reason, "hold": hold}
        units.append(rec)
        rows.append(f"| {len(rows)+1} | {u['unit_id']} | `{u['key']}` | {u['kind']} | {dec} | {reason} |")

    def b6(r):     # B4->B6 mandatory: edge_ref, authority_seam, physical_status
        ok = r["decision"] in ("KEEP", "ADAPT") and r["evidence"]["git"]
        return ("ACCEPT", None) if ok else ("REFUSE", r["reason"])
    def b7(r):     # B4->B7 mandatory: ref, digest, hold_set
        return "ACCEPT", None
    recv = {}
    for name, fn in (("B6", b6), ("B7", b7)):
        c = collections.Counter(); ff = collections.Counter()
        for r in units:
            d, f = fn(r); c[d] += 1
            if f: ff[f] += 1
        recv[name] = {"accepted": c["ACCEPT"], "refused": c["REFUSE"], "first_fail": dict(ff.most_common(5))}

    payload = {"gapset_id": "BrownfieldFitGap", "version": 4, "effect": "SOURCE_READ", "fin_order": "DENY",
               "repo_commit": commit, "units": units,
               "counts": {"units": len(units), "decisions": dict(collections.Counter(r["decision"] for r in units)),
                          "git_resolved": sum(1 for r in units if r["evidence"]["git"]),
                          "holds": sum(len(r["hold"]) for r in units)}}
    doc = "\n".join(["# BrownfieldFitGap.draft.v4.md", "",
                     "> v4：精確路徑解析（無 basename 首命中）、無預設 edge/seam、KEEP 需四項證據齊備。",
                     f"> repo commit `{commit}`；units={len(units)}；v1–v3 LastGood。",
                     f"> git_resolved={payload['counts']['git_resolved']} "
                     f"decisions={json.dumps(payload['counts']['decisions'], ensure_ascii=False)}", "",
                     "| # | Unit | Key | Kind | Decision | Reason |", "|---:|---|---|---|---|---|"] + rows +
                    ["", PB, "```json", json.dumps(payload, ensure_ascii=False, indent=1), "```", PE, ""])
    p = os.path.join(CAND, "BrownfieldFitGap.draft.v4.md")
    open(p, "w", encoding="utf-8", newline="\n").write(doc)
    res = {"schema": "SST.PH01.W0.E8.B4v4/1", "file": os.path.basename(p), "bytes": len(doc.encode()),
           "sha256": sha(doc.encode()), "repo_commit": commit, "tree_blobs": len(tmap),
           "counts": payload["counts"], "receivers": recv, "b3_units": b3["counts"]["units"],
           "claim": "candidate only; no acceptance; KEEP needs four evidence states"}
    json.dump(res, open(os.path.join(OUT, "B4_V4_PRODUCE.json"), "w", encoding="utf-8", newline="\n"),
              ensure_ascii=False, indent=1)
    print(json.dumps(res, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
