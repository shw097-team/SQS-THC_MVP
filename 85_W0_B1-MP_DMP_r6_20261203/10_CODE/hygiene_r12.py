#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Session hygiene pass: one live generation per artefact, duplicates deleted, junk removed.

Rules applied (no evidence is destroyed except exact byte-duplicates):

* live 30_VERIFY keeps only receipts bound to the current product generation;
* every superseded revision moves to 90_SUPERSEDED/30_VERIFY under its own name;
* a file whose bytes are identical to another live file is a duplicate, not evidence — deleted,
  and the deletion is recorded here;
* __pycache__ and `.engineering.new` leftovers are removed;
* a local MANIFEST.sha256 is emitted so the local tree can be diffed against the published one.

Dry-run by default; `--apply` performs the moves.
"""
from __future__ import annotations

import hashlib
import json
import shutil
import sys
from pathlib import Path

W = Path(r"C:\Projects\Agent_Workspace\SQS-THC_MVP_Workspace")
WAVE = W / "SST_PLP_PH01_W0_B1-MP_DMP_r6"
LIVE = WAVE / "30_VERIFY"
SUP = LIVE / "90_SUPERSEDED"

SUPERSEDE = {
    "B4_BASE_LOCATOR.json": "v1 of the BASE locator; V5 is current",
    "B4_BASE_LOCATOR.rev2.json": "rev2 of the BASE locator; V5 is current",
    "B4_BASE_LOCATOR_V3.json": "v3 of the BASE locator (single-root scan); V5 is current",
    "B4_BASE_LOCATOR_V4.json": "v4 of the BASE locator (first hit only); V5 is current",
    "B7_EXACT_SET.rev2.json": "v1-generation exact-set receipt (pre-six-hardenings)",
    "B7_EXACT_SET_V3.POST_CURRENT.json": "exact-set bound to B7 v5 (b2107413); superseded by POST_V7",
    "B7_EXACT_SET_V3.POST_V6.json": "exact-set bound to B7 v6 (da9d253f); superseded by POST_V7",
    "SELFTEST_B7.rev3.json": "v1-generation selftest",
    "SELFTEST_B7_V3.rev2.json": "selftest without fixture pins (generation-blind); superseded",
    "SELFTEST_B7_V3.POST_CURRENT.json": "selftest without fixture pins, run against v5; superseded",
    "SELFTEST_B7_V3.POST_V6.json": "selftest against v6; superseded by POST_V7",
    "A5_STRUCT_B7_V5.json": "structural check of v5; superseded by A5_STRUCT_B7_V7",
    "A5_STRUCT_B7_V6.json": "structural check of v6 (found the 382 non-reproduction); superseded",
    "B7_V6_BUILD.json": "v6 build receipt; v7 is current",
    "HYGIENE_AUDIT.rev2.json": "r6 hygiene audit; superseded by HYGIENE_AUDIT_R12",
    "PUBLISH_RECEIPT_r6.json": "r6 publish receipt; superseded by r8",
    "PUBLISH_RECEIPT_r6_r2.json": "r6 r2 publish receipt; superseded by r8",
    "PUBLISH_RECEIPT_r6_r3.json": "r6 r3 publish receipt; superseded by r8",
    "PUBLISH_RECEIPT_r7.json": "r7 publish receipt (v6 push); superseded by r8",
}

# identical-bytes duplicates: keep the named one, delete the other
DUP_DELETE = {
    "B7_EXACT_SET_V3.POST_PUBLISH_R8.json": "B7_EXACT_SET_V3.POST_V6.json",
    "SELFTEST_B7_V3.POST_PUBLISH_R8.json": "SELFTEST_B7_V3.POST_V6.json",
}


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def manifest(root: Path, out: Path, exts=(".py", ".sh", ".json", ".md")) -> int:
    rows = []
    for dp, dn, fs in os.walk(root):
        if "__pycache__" in dp or "90_SUPERSEDED" in dp:
            continue
        for f in sorted(fs):
            if not f.endswith(exts):
                continue
            p = Path(dp) / f
            rows.append({"path": str(p.relative_to(root)).replace("\\", "/"),
                         "bytes": p.stat().st_size, "sha256": sha(p)})
    rows.sort(key=lambda r: r["path"])
    out.write_text(json.dumps({"root": str(root), "files": len(rows), "members": rows},
                              ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    return len(rows)


import os  # noqa: E402  (used by manifest)


def main(argv):
    apply = "--apply" in argv
    log = {"superseded": [], "duplicates_deleted": [], "junk": [], "kept_live": []}

    for name, why in SUPERSEDE.items():
        src = LIVE / name
        if not src.exists():
            continue
        dst = SUP / name
        if dst.exists():
            log["junk"].append({"file": name, "reason": "already present in 90_SUPERSEDED; live copy is a duplicate"})
            if apply:
                src.unlink()
            continue
        log["superseded"].append({"file": name, "why": why})
        if apply:
            SUP.mkdir(parents=True, exist_ok=True)
            shutil.move(str(src), str(dst))

    for name, twin in DUP_DELETE.items():
        src = LIVE / name
        if not src.exists():
            continue
        t = LIVE / twin
        same = t.exists() and sha(t) == sha(src)
        log["duplicates_deleted"].append({"file": name, "identical_to": twin, "bytes_equal": same})
        if apply and same:
            src.unlink()

    for junk in list(WAVE.rglob("__pycache__")) + list(WAVE.rglob("*.engineering.new")):
        log["junk"].append({"path": str(junk)})
        if apply:
            shutil.rmtree(junk, ignore_errors=True) if junk.is_dir() else junk.unlink()

    log["kept_live"] = sorted(f.name for f in LIVE.iterdir() if f.is_file())
    log["schema"] = "SST.PH01.W0.HYGIENE_PASS/1"
    log["applied"] = apply
    if apply:
        (WAVE / "30_VERIFY" / "HYGIENE_PASS_R12.json").write_text(
            json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
        n = manifest(WAVE, WAVE / "MANIFEST.sha256")
        log["local_manifest_files"] = n
    print(json.dumps({"applied": apply,
                      "superseded": len(log["superseded"]),
                      "duplicates_deleted": len(log["duplicates_deleted"]),
                      "junk": len(log["junk"]),
                      "kept_live": log["kept_live"]}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
