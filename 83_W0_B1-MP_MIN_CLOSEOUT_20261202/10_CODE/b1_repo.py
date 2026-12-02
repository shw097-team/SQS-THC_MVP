#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B1.REPO/BASE: read-only RepoReadSet over the 23 allow-listed FABRIC artefacts.

Product effect is SOURCE_READ, WriteSet=[]. Identity is the pinned commit 765df628… and each
file's raw sha256; blob ids come from the real git object database. No checkout, no write.
"""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
from pathlib import Path

W = Path(r"~/SQS-THC_MVP_Workspace")
E5 = W / "SST_PLP_PH01_W0_B1-MP_E5_20261201"
OUT = W / "SST_PLP_PH01_W0_B1-MP_E5_MIN_CLOSEOUT_20261202"
ALLOW = E5 / "00_PREFLIGHT/b1_source_allowlist_v2.json"


def git(root: str, *args: str) -> str:
    return subprocess.run(["git", "-C", root, *args], capture_output=True, text=True).stdout.strip()


def main() -> int:
    a = json.loads(ALLOW.read_text(encoding="utf-8"))
    root = a["root"]
    top = git(root, "rev-parse", "--show-toplevel")
    head = git(root, "rev-parse", "HEAD")
    commit = a.get("fab_commit") or "765df6289cfb7730aa56efbd522d76df6ec9809a"
    rows, missing, bad = [], [], []
    for it in a["artefacts"]:
        p = Path(root) / it["path"]
        if not p.is_file():
            missing.append(it["path"])
            rows.append({"path": it["path"], "exists": False, "blob": None, "missing": True})
            continue
        raw = hashlib.sha256(p.read_bytes()).hexdigest()
        rel = os.path.relpath(p, top).replace("\\", "/")
        blob = git(top, "rev-parse", f"{commit}:{rel}")
        ok = raw == it["raw_sha256"]
        if not ok:
            bad.append(it["path"])
        rows.append({"path": it["path"], "rel": rel, "blob": blob or None, "raw_sha256": raw,
                     "bytes": p.stat().st_size, "missing": False, "sha_match": ok})
    out = {
        "schema": "SST.PH01.W0.B1.RepoReadSet/1",
        "subject": {"project": "SST_PLP_PH01", "wave": "W0", "mp": "B1-MP", "bid": 1},
        "effect": "SOURCE_READ", "write_set": [],
        "root": root, "repo_toplevel": top, "commit": commit, "head": head,
        "commit_is_head": commit == head,
        "entries": rows, "count": len(rows),
        "missing": missing, "sha_mismatch": bad,
        "claim": "RepoReadSet for B4.JOIN; no checkout, no write, no world effect",
    }
    (OUT / "30_VERIFY").mkdir(parents=True, exist_ok=True)
    (OUT / "30_VERIFY/B1_REPO_READSET.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    print(json.dumps({"commit": commit, "head": head, "count": len(rows),
                      "missing": len(missing), "sha_mismatch": len(bad),
                      "blobs": sum(1 for r in rows if r.get("blob"))}, ensure_ascii=False, indent=1))
    return 0 if not missing and not bad and commit == head else 2


if __name__ == "__main__":
    raise SystemExit(main())
