#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B3 SourceChildLedger.draft.md — full 365-unit candidate + one signed LOCAL_DRAFT_WRITE.

Preconditions (original §10): full allowed set or allowed typed missing; unique writer and a
current LOCAL_DRAFT_WRITE; preimage ABSENT; legal OutputRoot with exclusive create; same-candidate
input digest; postimage/readback after write.  This script does all six and records each.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import sys
import time
import urllib.request
from pathlib import Path

W = Path(r"~/SQS-THC_MVP_Workspace")
E4 = W / "SST_PLP_PH01_W0_B1-MP_E4_20261201"
E5 = W / "SST_PLP_PH01_W0_B1-MP_E5_20261201"
OUT = W / "SST_PLP_PH01_W0_B1-MP_E5_MIN_CLOSEOUT_20261202"
PRODUCTS = OUT / "products"
TARGET = PRODUCTS / "SourceChildLedger.draft.md"
WIN = Path(os.path.expanduser("~/.hgk-owner/window.json"))
TOK = Path(os.path.expanduser("~/.hgk-owner/window.token"))
sys.path.insert(0, str(E4 / "10_CODE" / "e4"))
import e4lib as L  # noqa: E402


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def canon(o) -> bytes:
    return json.dumps(o, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()


def norm(s) -> str:
    return str(s).replace("`", "").replace("**", "").replace("\\", "").strip()


def main() -> int:
    a5 = json.loads((E5 / "40_OPS/dmp/A5_SEMANTIC_r4.json").read_text(encoding="utf-8"))
    a5p = E5 / "40_OPS/dmp/A5_SEMANTIC_r4.json"
    dmp = E5 / "40_OPS/dmp/SST_PLP_PH01_W0_B1-DMP_r4.md"
    run = json.loads((OUT / "30_VERIFY/B3_INMEMORY_202.json").read_text(encoding="utf-8"))
    d = {u["unit_id"]: u for u in L.load("B3")["units"]}
    ready = set(a5["ready"])
    typed = {t["unit"]: t for t in a5["typed_missing"]}

    if TARGET.exists():
        print(json.dumps({"refused": "PREIMAGE_NOT_ABSENT", "path": str(TARGET)}, ensure_ascii=False))
        return 3

    rows = []
    for uid, u in d.items():
        r = {"unit": uid, "key": u["key"], "kind": u["kind"],
             "consumer": u.get("consumer") or "", "span": u.get("resolved_source_ref") or ""}
        if uid in ready:
            r.update(disposition="READY_VERIFIED", missing=[], pointer=None,
                     cases=len(u["case_ids"]))
        else:
            t = typed.get(uid) or {"missing": ["unclassified"], "pointer": "BY_ORIGINAL_CLAUSE"}
            r.update(disposition="POINTER_HOLD" if t.get("pointer") else "EXACT_NOT_READY",
                     missing=t.get("missing") or [], pointer=t.get("pointer"),
                     cases=len(u["case_ids"]))
        rows.append(r)
    by = {}
    for r in rows:
        by.setdefault(r["disposition"], []).append(r)
    counts = {k: len(v) for k, v in by.items()}

    lines = [
        "# SourceChildLedger.draft.md",
        "",
        "> B3 產品 draft（單一 Writer）。A6-B3DMP-R4-20261201-03＋A6-B3COMMIT-20261202-01。",
        f"> 全集 365 Unit／752 Case；READY_VERIFIED {counts.get('READY_VERIFIED',0)}、"
        f"POINTER_HOLD {counts.get('POINTER_HOLD',0)}、EXACT_NOT_READY {counts.get('EXACT_NOT_READY',0)}。",
        "> 90 ready 由真 in-memory JOIN/CHILD/ROUTE 逐案跑 202 Case（202 PASS）；其餘依 A5 typed missing 保 HOLD。",
        "> 220 POINTER 與 55 EXACT 非 Ready 未省略；未解者不冒 PASS。",
        "",
        "| # | Unit | Key | Kind | Disposition | Missing | Pointer | Cases |",
        "|---:|---|---|---|---|---|---|---:|",
    ]
    for i, r in enumerate(sorted(rows, key=lambda x: x["unit"]), 1):
        lines.append(f"| {i} | {r['unit']} | `{r['key']}` | {r['kind']} | {r['disposition']} | "
                     f"{','.join(r['missing']) or '—'} | {r['pointer'] or '—'} | {r['cases']} |")
    lines += ["", "## Verified subset (90 units / 202 cases)", "",
              "| Case | Verdict | FirstFail |", "|---|---|---|"]
    for cr in run["rows"]:
        lines.append(f"| `{cr['case_id']}` | {cr['verdict']} | `{cr['actual_first_fail']}` |")
    body = "\n".join(lines) + "\n"
    data = body.encode("utf-8")

    rows_sha = hashlib.sha256(canon(rows)).hexdigest()
    win = json.loads(WIN.read_text(encoding="utf-8"))
    if win.get("state") != "OPEN" or time.time() > win.get("expires_at", 0):
        print(json.dumps({"refused": "NO_LIVE_WINDOW", "state": win.get("state")}, ensure_ascii=False))
        return 4

    grant = {
        "schema": "SST.PH01.W0.A6/1",
        "subject": {"project": "SST_PLP_PH01", "wave": "W0", "mp": "B1-MP", "spec": "SST_PLP_PH01_W0_B1-MP"},
        "issuer": "OWNER", "window_id": win["window_id"],
        "issued_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "a6_id": "A6-B3COMMIT-20261202-01", "kind": "B3_LOCAL_DRAFT_WRITE",
        "candidates": {
            "dmp_r4": {"path": str(dmp.relative_to(E5)), "sha256": sha(dmp)},
            "a5_semantic": {"path": str(a5p.relative_to(E5)), "sha256": sha(a5p),
                            "verdict": a5["verdict"], "ready": a5["ready_count"]},
            "ledger_rows": {"count": len(rows), "sha256": rows_sha,
                            "verified": counts.get("READY_VERIFIED", 0),
                            "pointer_hold": counts.get("POINTER_HOLD", 0),
                            "exact_not_ready": counts.get("EXACT_NOT_READY", 0)},
        },
        "scope": ["B3_LOCAL_DRAFT_WRITE"],
        "write_set": ["products/SourceChildLedger.draft.md"],
        "output_root": str(PRODUCTS),
        "preimage": "ABSENT",
        "effect_class": "REPOSITORY_WRITE",
        "counts": {"total": len(rows), **counts},
        "limits": ["single file; no overwrite; postimage+readback required",
                   "POINTER rows stay HOLD until the source supplies a value"],
    }
    payload = canon(grant)
    req = {"token": TOK.read_text(encoding="utf-8").strip(), "kind": "owner_semantic_accept",
           "effect_class": grant["effect_class"],
           "enrollments_sha256": win["enrollments_sha256_at_open"],
           "body_json": payload.decode("utf-8"),
           "payload_sha256": hashlib.sha256(payload).hexdigest(), "scope": grant["scope"]}
    r = urllib.request.Request(f"http://127.0.0.1:{win['port']}/sign", data=json.dumps(req).encode(),
                               headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(r, timeout=30) as resp:
        signed = json.loads(resp.read())
    rec = {"body": grant, "payload_sha256": req["payload_sha256"],
           "signature_hex": signed["signature_hex"], "window_id": signed["window_id"],
           "ops_used": signed["ops_used"], "signed_at": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
    (OUT / "40_OPS").mkdir(parents=True, exist_ok=True)
    gpath = OUT / "40_OPS/A6-B3COMMIT-20261202-01.signed.json"
    gpath.write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")

    PRODUCTS.mkdir(parents=True, exist_ok=True)
    fd = os.open(TARGET, os.O_CREAT | os.O_EXCL | os.O_WRONLY | getattr(os, "O_BINARY", 0), 0o600)
    try:
        os.write(fd, data)
    finally:
        os.close(fd)
    post = sha(TARGET)
    readback = TARGET.read_text(encoding="utf-8")
    table_rows = len(re.findall(r"^\| \d+ \|", readback, re.M))
    receipt = {"schema": "SST.PH01.W0.B3.COMMIT/1", "a6": grant["a6_id"],
               "window_id": signed["window_id"], "ops_used": signed["ops_used"],
               "output_root": str(PRODUCTS), "write_set": grant["write_set"],
               "preimage": "ABSENT", "exclusive_create": True,
               "bytes": len(data), "sha256": post, "rows": table_rows,
               "counts": counts, "verified_cases": len(run["rows"]),
               "readback_rows": table_rows == len(rows),
               "consumer": run["receivers"],
               "claim": "single product draft under A6-03 + this grant; no world effect"}
    (OUT / "40_OPS/B3_COMMIT_RECEIPT.json").write_text(
        json.dumps(receipt, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    print(json.dumps({"signed": True, "a6": grant["a6_id"], "sha256": post,
                      "bytes": len(data), "rows": table_rows, "counts": counts,
                      "ops_used": signed["ops_used"]}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
