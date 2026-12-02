#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""T1 exact-key reconciliation for the B1-MP minimal-closeout wave.

Read-only over K / E4 / E5. Writes only under this wave directory.
Produces:
  30_VERIFY/T1_LEDGER.json      machine ledger + verification results
  30_VERIFY/T1_RECONCILIATION.md human-readable account

No product effect, no COMMIT, no network.
"""
from __future__ import annotations

import collections
import hashlib
import json
import os
import re
import sys
from pathlib import Path

W = Path(r"~/SQS-THC_MVP_Workspace")
OUT = W / "SST_PLP_PH01_W0_B1-MP_E5_MIN_CLOSEOUT_20261202"
E4 = W / "SST_PLP_PH01_W0_B1-MP_E4_20261201"
E5 = W / "SST_PLP_PH01_W0_B1-MP_E5_20261201"
K = Path(r"~/知識庫\SQS\【1】SST_PLP_PH01-04")
SPEC = K / "SST_PLP_PH01_W0_B0-B8"

sys.path.insert(0, str(E4 / "10_CODE" / "e4"))
import e4lib as L  # noqa: E402

PLAN = SPEC / "SST_PH01_W0_B1-MP_全量阻斷清查_成熟技術替代_必要性取捨暨最小收斂結案工程_方案.md"
CONTROL = SPEC / "SST_PH01_W0_B1-MP_最小收斂結案_HERMES_最小執行控制包.md"
PROMPT = SPEC / "SST_PH01_W0_B1-MP_最小收斂結案_HERMES_啟動薄PROMPT.md"
PLAN_SHA = "c190243db19355b7e560243991049b0d809302a9fc0c147b96d1f1a3f4eb27f2"
OWNER_PUB = "d42c654cd1afba803ef78bee501aa3e2a3d33ff1305c52f914d3ff27bb9be379"


def sha(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def canon(o) -> bytes:
    return json.dumps(o, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def verify_a6(p: Path) -> dict:
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

    rec = json.loads(p.read_text(encoding="utf-8"))
    body = rec["body"]
    payload = canon(body)
    pk = Ed25519PublicKey.from_public_bytes(bytes.fromhex(OWNER_PUB))
    sig_ok = True
    try:
        pk.verify(bytes.fromhex(rec["signature_hex"]), payload)
    except Exception:  # noqa: BLE001
        sig_ok = False
    cands = {}
    for name, c in (body.get("candidates") or {}).items():
        rel = c.get("path")
        if not rel:
            continue
        f = E5 / rel
        cands[name] = {
            "recorded": c.get("sha256"),
            "actual": sha(f) if f.exists() else None,
            "exists": f.exists(),
            "match": f.exists() and sha(f) == c.get("sha256"),
        }
    return {
        "file": str(p.relative_to(W)),
        "a6_id": body.get("a6_id"),
        "window_id": rec.get("window_id"),
        "ops_used": rec.get("ops_used"),
        "signed_at": rec.get("signed_at"),
        "payload_sha_match": hashlib.sha256(payload).hexdigest() == rec.get("payload_sha256"),
        "ed25519_over_payload": sig_ok,
        "candidates": cands,
        "scope": body.get("scope"),
        "counts": body.get("counts"),
        "r12_release": body.get("r12_release"),
    }


def freeze_check() -> dict:
    tsv = E5 / "30_VERIFY/E5_FREEZE.tsv"
    fz = json.loads((E5 / "30_VERIFY/E5_FREEZE.json").read_text(encoding="utf-8"))
    rows, missing, bad = [], [], []
    joined = b""
    for line in tsv.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        rel, digest = line.split("\t")
        f = E5 / rel
        rows.append(rel)
        if not f.exists():
            missing.append(rel)
            continue
        actual = sha(f)
        if actual != digest:
            bad.append({"path": rel, "recorded": digest, "actual": actual})
        joined += f"{rel}\t{digest}\n".encode("utf-8")
    digest_rule = hashlib.sha256(joined.rstrip(b"\n")).hexdigest()
    return {
        "tsv_rows": len(rows),
        "missing": missing,
        "mismatch": bad,
        "freeze_json_member_count": fz.get("member_count"),
        "declared_evidence_digest": fz.get("evidence_digest"),
        "recomputed_digest": digest_rule,
        "digest_match": digest_rule == fz.get("evidence_digest"),
        "frozen_at": fz.get("frozen_at"),
    }


def load_ledger() -> dict:
    led = {}
    for b in range(1, 9):
        for line in (E4 / "30_VERIFY" / f"B{b}_cases.jsonl").read_text(encoding="utf-8").splitlines():
            if line.strip():
                o = json.loads(line)
                led[o["case_id"]] = {"batch": f"B{b}", "verdict": o["verdict"]}
    return led


def norm_cell(s) -> str:
    s = str(s).replace("**", "").replace("`", "").replace("\\", "").strip()
    s = s.split("（")[0].strip()
    return re.sub(r"\s+", " ", s)


def cell_of(unit) -> str | None:
    p2 = unit.get("source_payload")
    ns = str(unit.get("key")).split("::")[0]
    idx = 2 if ns.endswith("Q1") else (5 if ns.endswith("Q2") else None)
    if isinstance(p2, list) and idx is not None and len(p2) > idx:
        return str(p2[idx])
    return None


def b2_recheck() -> dict:
    applied = json.loads((E5 / "30_VERIFY/B2_DMP_R1_APPLIED.json").read_text(encoding="utf-8"))
    tqaep = json.loads((E4 / "30_VERIFY/b2/b2_r7_tqaep.json").read_text(encoding="utf-8"))
    units = {u["unit_id"]: u for u in L.load("B2")["units"]}
    bytool = collections.defaultdict(list)
    for u in units.values():
        bytool[str(u["key"]).split("::")[-1]].append(u)

    rows, changed = [], []
    for r in applied["rows"]:
        cid = r["case_id"]
        if not r["verdict"].startswith("PASS_DMP_QLF"):
            rows.append({**r, "recheck": "UNCHANGED"})
            continue
        uid = tqaep["cases"][cid]["unit_id"]
        u = units[uid]
        cell = cell_of(u)
        parts = [p.strip() for p in norm_cell(cell).split(" / ")] if cell else []
        carrier = re.search(r"cell '([^']+)'|holds '([^']+)'",
                            (tqaep["cases"][cid].get("actual") or {}).get("requiredness_basis") or "")
        raw_carrier = (carrier.group(1) or carrier.group(2)) if carrier else r.get("token")
        cparts = [p.strip() for p in norm_cell(raw_carrier).split(" / ")]
        truncated = any(p.endswith("…") for p in parts) or any(p.endswith("…") for p in cparts)
        same_full = parts == cparts
        same_first = parts[:1] == cparts[:1]
        if truncated:
            # the Q1 raw itself truncates the composite (L1404/L1408); Q2 carries a DIFFERENT
            # token (REUSE_SELECTED) and may only corroborate, so the full condition is unproven.
            verdict = "HOLD_COMPOSITE_TRUNCATED_IN_SOURCE"
        elif same_full:
            verdict = "PASS_DMP_QLF_FULL_COMPOSITE"
        else:
            verdict = "FAIL_QLF"
        rows.append({**r, "verdict": verdict, "recheck": "FULL_COMPOSITE",
                     "unit_cell_full": norm_cell(cell), "carrier_cell_full": norm_cell(raw_carrier),
                     "recovered_from": None, "source_truncated": truncated,
                     "same_first_token_only": same_first,
                     "first_fail": "NONE" if same_full and not truncated else "COMPOSITE_TRUNCATED"})
        if verdict != r["verdict"]:
            changed.append({"case_id": cid, "before": r["verdict"], "after": verdict,
                            "unit_cell": norm_cell(cell), "carrier_cell": norm_cell(raw_carrier)})
    c = collections.Counter(x["verdict"] for x in rows)
    return {"rows": rows, "verdicts": dict(sorted(c.items())), "changed": changed,
            "moved_to_pass": sum(1 for x in rows if x["verdict"].startswith("PASS"))}


def main() -> int:
    (OUT / "10_CODE").mkdir(parents=True, exist_ok=True)
    (OUT / "30_VERIFY").mkdir(parents=True, exist_ok=True)

    pins = {}
    for b, digest in L.PINS.items():
        p = Path(L.SPEC_FILES[b])
        pins[b] = {"path": p.name, "bytes": p.stat().st_size if p.exists() else None,
                   "expected": digest, "actual": sha(p) if p.exists() else None,
                   "match": p.exists() and sha(p) == digest}

    a6 = {}
    for f in ("A6-B2DMP-R1-20261201-02.signed.json", "A6-B3DMP-R4-20261201-03.signed.json"):
        a6[f] = verify_a6(E5 / "40_OPS/dmp" / f)

    fz = freeze_check()
    ledger = load_ledger()
    base = collections.Counter(v["verdict"] for v in ledger.values())

    # E5 per-case delta actually recorded (not the summary)
    ledger["B1.POS.FDA_broker_live_submit"]["verdict"] = "PASS_DENY_INVARIANT"
    ledger["B1.NEG.FDA_broker_live_submit"]["verdict"] = "PASS_DENY_INVARIANT"
    ledger["B1.NEG.BASE-018"]["verdict"] = "HOLD_CONSTRUCTIVE_NEG"
    ledger["B1.POS.BASE-017"]["verdict"] = "HOLD_CANDIDATE_NOT_RATIFIED"
    ledger["B1.NEG.BASE-017"]["verdict"] = "HOLD_CANDIDATE_NOT_RATIFIED"

    b2 = b2_recheck()
    for r in b2["rows"]:
        ledger[r["case_id"]]["verdict"] = r["verdict"]

    def bucket(v: str) -> str:
        if v.startswith("PASS"):
            return "pass"
        if "FAIL" in v:
            return "fail"
        return "hold"

    tally = collections.Counter(bucket(v["verdict"]) for v in ledger.values())
    per_batch = collections.defaultdict(collections.Counter)
    for cid, v in ledger.items():
        per_batch[v["batch"]][bucket(v["verdict"])] += 1

    window = json.loads(Path(os.path.expanduser("~/.hgk-owner/window.json")).read_text(encoding="utf-8"))
    causes = collections.Counter(v["verdict"] for v in ledger.values()
                                if bucket(v["verdict"]) != "pass")
    state = {
        "schema": "SST.PH01.W0.E5MC.T1Ledger/1",
        "checked_at": __import__("time").strftime("%Y-%m-%dT%H:%M:%S%z"),
        "pins": pins,
        "documents": {
            "plan": {"path": str(PLAN.relative_to(K)), "bytes": PLAN.stat().st_size,
                     "expected": PLAN_SHA, "actual": sha(PLAN), "match": sha(PLAN) == PLAN_SHA},
            "control": {"bytes": CONTROL.stat().st_size, "sha256": sha(CONTROL)},
            "prompt": {"bytes": PROMPT.stat().st_size, "sha256": sha(PROMPT)},
        },
        "a6": a6,
        "e5_freeze": fz,
        "base_e4": dict(sorted(base.items())),
        "causes": dict(causes.most_common()),
        "b2_recheck": {"verdicts": b2["verdicts"], "moved_to_pass": b2["moved_to_pass"],
                       "changed": b2["changed"]},
        "tally": {"cases": len(ledger), "pass": tally["pass"], "hold": tally["hold"],
                  "fail": tally["fail"], "sum": sum(tally.values()),
                  "per_batch": {k: dict(v) for k, v in sorted(per_batch.items())}},
        "comparison": {
            "a6_tally_state": {"pass": 3061, "hold": 1386},
            "e7": {"pass": 3060, "hold": 1385, "fail": 2},
            "delta_vs_a6": {"pass": tally["pass"] - 3061, "nonpass": tally["hold"] + tally["fail"] - 1386},
        },
        "owner_window": {"window_id": window.get("window_id"), "state": window.get("state"),
                         "ops_used": window.get("ops_used"), "max_ops": window.get("max_ops"),
                         "expires_at": window.get("expires_at"), "task_id": window.get("task_id")},
        "claim": "read-only reconciliation; no product effect, no COMMIT, no adoption",
    }
    (OUT / "30_VERIFY/T1_LEDGER.json").write_text(
        json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    print(json.dumps({"tally": state["tally"], "b2": state["b2_recheck"]["verdicts"],
                      "changed": b2["changed"], "a6_sig": {k: v["ed25519_over_payload"] for k, v in a6.items()},
                      "freeze": {"digest_match": fz["digest_match"], "mismatch": len(fz["mismatch"]),
                                 "declared": fz["declared_evidence_digest"], "members": fz["tsv_rows"]}},
                     ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
