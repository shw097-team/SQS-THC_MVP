#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""COMMIT one DMP-r6 candidate under the live OWNER window. Same contract as e8_commit.py.

Usage: python dmp_commit.py B5|B7 [--dry-run]

Preconditions checked before any write: live window (state OPEN, now < expires_at); the
window scope names this bid; candidate exists; target absent (preimage=ABSENT). The broker
signs the canonical A6 body that pins the candidate sha256 — this process never sees, stores
or transmits the passphrase. After the write: readback byte-equal, then the programme index
pointer is updated as a separate engineering effect recorded in history.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import time

W = r"C:\Projects\Agent_Workspace\SQS-THC_MVP_Workspace"
WAVE = os.path.join(W, "SST_PLP_PH01_W0_B1-MP_DMP_r6")
R83 = os.path.join(W, "SST_PLP_PH01_W0_B1-MP_E5_MIN_CLOSEOUT_20261202")
CAND = os.path.join(WAVE, "60_CLOSEOUT", "candidates")
OPS = os.path.join(WAVE, "40_OPS")
WIN = os.path.join(os.path.expanduser("~"), ".hgk-owner", "window.json")
TOK = os.path.join(os.path.expanduser("~"), ".hgk-owner", "window.token")

PLAN = {
    "B5": {"candidate": "WheelAdmissionPlan.draft.v6.md", "target": "WheelAdmissionPlan.draft.v6.md",
           "a6": "A6-B5COMMIT-V6-20261203-01", "supersedes": "WheelAdmissionPlan.draft.v5.md",
           "counts": {"units": 85},
           "version_note": "producer repair: B5.U0084/U0085 hold key restored to SLOT:-prefixed "
                           "original key; dispositions, table, units unchanged"},
    "B7": {"candidate": "W0Handoff-TT.draft.v4.md", "target": "W0Handoff-TT.draft.v4.md",
           "a6": "A6-B7COMMIT-V4-20261203-01", "supersedes": "W0Handoff-TT.draft.v3.md",
           "counts": {"units": 21, "hold_set_records": 453, "distinct_hold_keys": 437},
           "version_note": "B4 joined: 66 reason records over 50 distinct units appended verbatim; "
                           "input_refs gains b4 and re-pins b5 to v6; multi-reason records preserved"},
}


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def canon(o) -> bytes:
    return json.dumps(o, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()


def main(argv: list[str]) -> int:
    if len(argv) < 2 or argv[1] not in PLAN:
        print(json.dumps({"usage": "dmp_commit.py B5|B7 [--dry-run]"}))
        return 2
    bid, dry = argv[1], "--dry-run" in argv
    p = PLAN[bid]
    win = json.loads(open(WIN, encoding="utf-8").read())
    live = win.get("state") == "OPEN" and time.time() < float(win.get("expires_at", 0))
    if not live:
        print(json.dumps({"refused": "NO_LIVE_WINDOW", "state": win.get("state"),
                          "expires_at": win.get("expires_at"), "now": int(time.time())}))
        return 4
    scope = win.get("scope") or []
    if isinstance(scope, str):
        scope = [s for s in scope.replace("[", "").replace("]", "").replace("'", "").split(",") if s.strip()]
    if not any(bid.lower() in str(s).lower() for s in scope):
        print(json.dumps({"refused": "SCOPE_NOT_COVERED", "window_scope": scope,
                          "need": f"{bid.lower()}_commit"}, ensure_ascii=False))
        return 4
    cand = os.path.join(CAND, p["candidate"])
    target = os.path.join(R83, "products", p["target"])
    if not os.path.exists(cand):
        print(json.dumps({"refused": "CANDIDATE_ABSENT", "candidate": cand}))
        return 4
    if os.path.exists(target):
        print(json.dumps({"refused": "PREIMAGE_NOT_ABSENT", "target": target}))
        return 4
    data = open(cand, "rb").read()
    body = {"schema": "SST.PH01.W0.A6/1",
            "subject": {"project": "SST_PLP_PH01", "wave": "W0", "mp": "B1-MP", "spec": "SST_PLP_PH01_W0_B1-MP"},
            "issuer": "OWNER", "window_id": win["window_id"],
            "issued_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "a6_id": p["a6"],
            "kind": "PRODUCT_LOCAL_DRAFT_WRITE",
            "candidates": {"candidate": {"path": f"60_CLOSEOUT/candidates/{p['candidate']}",
                                         "sha256": sha(data), "bytes": len(data)}},
            "scope": ["LOCAL_DRAFT_WRITE"], "write_set": [f"products/{p['target']}"],
            "output_root": os.path.join(R83, "products"), "preimage": "ABSENT",
            "effect_class": "REPOSITORY_WRITE", "counts": p["counts"],
            "supersedes": p["supersedes"], "version_note": p["version_note"]}
    payload = canon(body)
    out = {"bid": bid, "a6": p["a6"], "candidate_sha256": sha(data), "bytes": len(data),
           "payload_sha256": sha(payload), "target": target, "dry_run": dry,
           "window": win["window_id"], "ops_used": win.get("ops_used")}
    if dry:
        print(json.dumps(out, ensure_ascii=False, indent=1))
        return 0
    import urllib.request
    req = {"token": open(TOK, encoding="utf-8").read().strip(), "kind": "owner_semantic_accept",
           "effect_class": body["effect_class"], "enrollments_sha256": win["enrollments_sha256_at_open"],
           "body_json": payload.decode("utf-8"), "payload_sha256": sha(payload), "scope": body["scope"]}
    r = urllib.request.Request(f"http://127.0.0.1:{win['port']}/sign", data=json.dumps(req).encode(),
                               headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(r, timeout=60) as resp:
        s = json.loads(resp.read())
    os.makedirs(OPS, exist_ok=True)
    rec = {"body": body, "payload_sha256": req["payload_sha256"], "signature_hex": s["signature_hex"],
           "window_id": s["window_id"], "ops_used": s["ops_used"],
           "signed_at": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
    with open(os.path.join(OPS, f"{p['a6']}.signed.json"), "x", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(rec, ensure_ascii=False, indent=1))
    fd = os.open(target, os.O_CREAT | os.O_EXCL | os.O_WRONLY | getattr(os, "O_BINARY", 0), 0o600)
    try:
        os.write(fd, data)
    finally:
        os.close(fd)
    readback = open(target, "rb").read()
    out.update({"signed": True, "ops_used": s["ops_used"], "readback_equal": readback == data,
                "written_sha256": sha(readback)})
    idx_p = os.path.join(R83, "60_CLOSEOUT", "PRODUCTS.json")
    idx = json.loads(open(idx_p, encoding="utf-8").read())
    idx["current"] = [c for c in idx["current"] if c["name"] not in (p["supersedes"], p["target"])]
    idx["current"].append({"name": p["target"], "sha256": sha(readback), "status": "CURRENT",
                           "a6": p["a6"], "supersedes": p["supersedes"]})
    idx.setdefault("history", []).append({"at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
                                          "wave": "DMP_r6_20261203", "action": "CURRENT_POINTER",
                                          "name": p["target"], "sha256": sha(readback), "a6": p["a6"]})
    with open(idx_p, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(idx, ensure_ascii=False, indent=1))
    out["index_updated"] = True
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return 0 if readback == data else 5


if __name__ == "__main__":
    sys.exit(main(sys.argv))
