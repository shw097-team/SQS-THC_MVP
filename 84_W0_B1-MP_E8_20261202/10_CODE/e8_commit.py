#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""E8 product COMMIT: sign one product version under the live OWNER window, write it once.

Usage: python e8_commit.py B5|B6|B7 [--dry-run]

Hard conditions (all checked, any failure refuses before any write):
  * a live window (state OPEN, now < expires_at) whose scope names this bid
  * candidate exists, target does NOT exist (preimage=ABSENT)
  * the body pins the candidate sha256; the broker signs the canonical body bytes
  * after the write: readback byte-equal, then the programme index is updated by this
    engineering writer (a separate effect from the product commit, recorded separately)
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import time

W = r"C:\Projects\Agent_Workspace\SQS-THC_MVP_Workspace"
E8 = os.path.join(W, "SST_PLP_PH01_W0_B1-MP_E8_20261202")
R83 = os.path.join(W, "SST_PLP_PH01_W0_B1-MP_E5_MIN_CLOSEOUT_20261202")
CAND = os.path.join(E8, "60_CLOSEOUT", "candidates")
OPS = os.path.join(E8, "40_OPS")
WIN = os.path.join(os.path.expanduser("~"), ".hgk-owner", "window.json")
TOK = os.path.join(os.path.expanduser("~"), ".hgk-owner", "window.token")

PLAN = {
    "B5": {"candidate": "WheelAdmissionPlan.draft.v5.md", "target": "WheelAdmissionPlan.draft.v5.md",
           "a6": "A6-B5COMMIT-V5-20260812-01", "supersedes": "WheelAdmissionPlan.draft.v4.md",
           "counts": {"units": 85}},
    "B6": {"candidate": "FHSConsumerExitEdge.draft.v2.md", "target": "FHSConsumerExitEdge.draft.v2.md",
           "a6": "A6-B6COMMIT-V2-20260812-01", "supersedes": "FHSConsumerExitEdge.draft.md",
           "counts": {"units": 119}},
    "B7": {"candidate": "W0Handoff-TT.draft.v2.md", "target": "W0Handoff-TT.draft.v2.md",
           "a6": "A6-B7COMMIT-V2-20260812-01", "supersedes": "W0Handoff-TT.draft.md",
           "counts": {"units": 21}},
}


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def canon(o) -> bytes:
    return json.dumps(o, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()


def main(argv: list[str]) -> int:
    if len(argv) < 2 or argv[1] not in PLAN:
        print(json.dumps({"usage": "e8_commit.py B5|B6|B7 [--dry-run]"}))
        return 2
    bid = argv[1]
    dry = "--dry-run" in argv
    p = PLAN[bid]
    win = json.loads(open(WIN, encoding="utf-8").read())
    live = win.get("state") == "OPEN" and time.time() < float(win.get("expires_at", 0))
    if not live:
        print(json.dumps({"refused": "NO_LIVE_WINDOW", "state": win.get("state"),
                          "expires_at": win.get("expires_at"), "now": int(time.time())}, ensure_ascii=False))
        return 4
    scope = win.get("scope") or []
    if isinstance(scope, str):
        scope = [s for s in scope.replace("[", "").replace("]", "").replace("'", "").split(",") if s.strip()]
    if not any(bid.lower() in str(s).lower() for s in scope):
        print(json.dumps({"refused": "SCOPE_NOT_COVERED", "window_scope": scope, "need": f"{bid.lower()}_commit"},
                         ensure_ascii=False))
        return 4
    cand = os.path.join(CAND, p["candidate"])
    target = os.path.join(R83, "products", p["target"])
    if not os.path.exists(cand):
        print(json.dumps({"refused": "CANDIDATE_ABSENT", "candidate": cand}, ensure_ascii=False))
        return 4
    if os.path.exists(target):
        print(json.dumps({"refused": "PREIMAGE_NOT_ABSENT", "target": target}, ensure_ascii=False))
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
            "supersedes": p["supersedes"],
            "version_note": "machine payload complete; predecessors stay LastGood"}
    payload = canon(body)
    out = {"bid": bid, "a6": p["a6"], "candidate_sha256": sha(data), "bytes": len(data),
           "payload_sha256": sha(payload), "target": target, "dry_run": dry}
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
    open(os.path.join(OPS, f"{p['a6']}.signed.json"), "w", encoding="utf-8", newline="\n").write(
        json.dumps(rec, ensure_ascii=False, indent=1))
    fd = os.open(target, os.O_CREAT | os.O_EXCL | os.O_WRONLY | getattr(os, "O_BINARY", 0), 0o600)
    try:
        os.write(fd, data)
    finally:
        os.close(fd)
    readback = open(target, "rb").read()
    out.update({"signed": True, "ops_used": s["ops_used"], "readback_equal": readback == data,
                "written_sha256": sha(readback)})
    # programme index: separate engineering effect, recorded in the E8 wave
    idx_p = os.path.join(R83, "60_CLOSEOUT", "PRODUCTS.json")
    idx = json.loads(open(idx_p, encoding="utf-8").read())
    idx["current"] = [c for c in idx["current"] if c["name"] != p["supersedes"]]
    idx["current"] = [c for c in idx["current"] if c["name"] != p["target"]]
    idx["current"].append({"name": p["target"], "sha256": sha(readback), "status": "CURRENT",
                           "a6": p["a6"], "supersedes": p["supersedes"]})
    idx.setdefault("history", []).append({"at": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "wave": "E8_20261202",
                                          "action": "CURRENT_POINTER", "name": p["target"],
                                          "sha256": sha(readback), "a6": p["a6"]})
    open(idx_p, "w", encoding="utf-8", newline="\n").write(json.dumps(idx, ensure_ascii=False, indent=1))
    out["index_updated"] = True
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return 0 if readback == data else 5


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
