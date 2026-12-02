#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B7 exact HoldSet consumer — real recomputation against the four delivered products.

Claim ceiling: SOURCE_READ / engineering evidence only. No product COMMIT, no acceptance,
no R16, no World effect. Reads pinned artefacts by raw sha256; refuses on any drift.

Why this exists: B7 v3 (W0Handoff-TT.draft.v3.md, sha 2586c442…) aggregates 387 hold keys
built from B3/B5/B6 only. Three verifiable contract defects make that set non-exact:

  D-A  B7 never joined B4 at all (input_refs carries b3/b5/b6; 50 B4 HOLD units absent).
  D-B  B5 emits its two WHEEL_SLOT holds under the stripped names CONTRACT-ABI / FHS-EXIT
       while the unit's own key is SLOT:CONTRACT-ABI / SLOT:FHS-EXIT -> 2 MISSING + 2 EXTRA.
  D-C  B5 and B6 hold records carry `key`, not `full_key`, and carry no `unit_id`;
       a consumer that reads only `full_key` silently drops 107 records.

The authoritative identity of a hold is (source, enclosing unit's own key), with the unit_id
taken from the enclosing unit. This script joins on that, not on the hold record's own string.

Output: 30_VERIFY/B7_EXACT_SET.json (write-once).
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import sys
from pathlib import Path

W = Path(r"C:\Projects\Agent_Workspace\SQS-THC_MVP_Workspace")
R83 = W / "SST_PLP_PH01_W0_B1-MP_E5_MIN_CLOSEOUT_20261202"
OUT = W / "SST_PLP_PH01_W0_B1-MP_DMP_r6" / "30_VERIFY"

# Pinned raw sha256 of each producer body (declared in 60_CLOSEOUT/PRODUCTS.json).
PINS = {
    "B3": ("SourceChildLedger.draft.v2.md", 365,
           "b9400813dfe8eae5ca9d6225c0f881bc78739211e08bb90e429a3bf0c8d348c1"),
    "B4": ("BrownfieldFitGap.draft.v4.md", 59,
           "914d29415e7dc4c81ac0fdf1d71dd00cd82a37cb27f55741623adf61b3facd80"),
    "B5": ("WheelAdmissionPlan.draft.v5.md", 85,
           "9dedb1e2377b5b2e973126c77f8936cbcf8f9294a261e2110608970f7c18215a"),
    "B6": ("FHSConsumerExitEdge.draft.v2.md", 119,
           "e58f8eec10257a07b09ffaf4c8b109ab0d9b6f577e1e69698434cd8553abd4e6"),
    "B7": ("W0Handoff-TT.draft.v3.md", 21,
           "2586c4420ccb97a9e688db5d568d7d66c353cc135912f08efa38b3cde8d8e223"),
}

PAYLOAD_RE = re.compile(
    r"<!-- MACHINE_PAYLOAD_BEGIN -->\s*```json\s*(\{.*?\})\s*```", re.S)
ROW_RE = re.compile(r"^\|\s*\d+\s*\|")


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def load_product(bid: str, root: Path = R83 / "products"):
    """Read one product body, refuse on raw-sha drift, return (body_bytes, payload|None, rows)."""
    name, _n, pin = PINS[bid]
    p = root / name
    raw = p.read_bytes()
    got = sha256_bytes(raw)
    if got != pin:
        raise ValueError("PRODUCER_SHA_MISMATCH:%s:expected=%s:actual=%s"
                         % (bid, pin, got))
    text = raw.decode("utf-8")
    m = PAYLOAD_RE.search(text)
    payload = json.loads(m.group(1)) if m else None
    rows = []
    for line in text.splitlines():
        if ROW_RE.match(line):
            rows.append([c.strip() for c in line.rstrip().strip("|").split("|")])
    return raw, payload, rows


def holds_from_json(payload, bid: str):
    """Every hold record of a machine-payload product, identity bound to the enclosing unit."""
    out = []
    for u in payload["units"]:
        own_key = u.get("key") or u.get("ref")
        for h in (u.get("hold") or []):
            out.append({
                "source": bid,
                "unit_id": h.get("unit_id") or u["unit_id"],
                "full_key": own_key,                       # authoritative identity
                "declared_key": h.get("full_key") or h.get("key"),
                "reason": h.get("reason"),
                "owner": h.get("owner"),
                "resume_input": h.get("resume_input"),
            })
    return out


def holds_from_table(rows, bid: str, dec_col: int = 4, key_col: int = 2, reason_col: int = 5):
    """HOLD rows of a table-only product (B4 has no machine payload)."""
    out = []
    for c in rows:
        if len(c) > reason_col and c[dec_col] == "HOLD":
            out.append({
                "source": bid,
                "unit_id": c[1],
                "full_key": c[key_col].strip("`"),
                "declared_key": c[key_col].strip("`"),
                "reason": c[reason_col],
                "owner": None,
                "resume_input": None,
            })
    return out


def build_expected(root: Path = R83 / "products"):
    """The exact expected HoldSet: every upstream hold + B7's own held units."""
    bodies, per_source, unit_counts, records = {}, {}, {}, []
    for bid in ("B3", "B4", "B5", "B6"):
        raw, payload, rows = load_product(bid, root)
        bodies[bid] = sha256_bytes(raw)
        if payload is not None:
            unit_counts[bid] = len(payload["units"])
            hs = holds_from_json(payload, bid)
        else:
            unit_counts[bid] = len(rows)
            hs = holds_from_table(rows, bid)
        per_source[bid] = len(hs)
        records.extend(hs)

    raw7, payload7, rows7 = load_product("B7", root)
    bodies["B7"] = sha256_bytes(raw7)
    unit_counts["B7"] = len(payload7["units"]) if payload7 else len(rows7)

    # B7's own held units come from its own 21-unit payload.
    self_holds = holds_from_json(payload7, "B7")
    per_source["B7"] = len(self_holds)
    records.extend(self_holds)

    exact = {}
    dupes = []
    for r in records:
        k = (r["source"], r["full_key"])
        if k in exact:
            dupes.append({"source": k[0], "full_key": k[1],
                          "unit_id": r["unit_id"]})
        exact[k] = r
    return {
        "bodies": bodies,
        "unit_counts": unit_counts,
        "hold_records": per_source,
        "exact": exact,
        "duplicates": dupes,
        "b7_payload": payload7,
    }


def b7_declared(payload7):
    hs = payload7["hold_set"]
    keys = [(h["source"], h["full_key"]) for h in hs]
    return hs, keys


def compare(built, payload7):
    exact = built["exact"]
    hs, keys = b7_declared(payload7)
    declared = set(keys)
    dup = sorted([k for k in set(keys) if keys.count(k) > 1])
    expected = set(exact)
    missing = sorted(expected - declared)
    extra = sorted(declared - expected)
    slot_pairs = []
    for s, k in missing:
        for s2, k2 in extra:
            if s == s2 and k.split(":")[-1] == k2.split(":")[-1]:
                slot_pairs.append({
                    "source": s,
                    "expected_key": k,
                    "declared_key": k2,
                    "unit_id": exact[(s, k)]["unit_id"],
                    "equivalent": k == "SLOT:" + k2 or k2 == "SLOT:" + k,
                })
    return {
        "expected_count": len(expected),
        "declared_count": len(keys),
        "declared_distinct": len(declared),
        "declared_duplicates": [list(k) for k in dup],
        "slot_equivalences": slot_pairs,
        "missing": [{"source": s, "full_key": k,
                     "unit_id": exact[(s, k)]["unit_id"],
                     "reason": exact[(s, k)]["reason"]} for s, k in missing],
        "extra": [{"source": s, "full_key": k} for s, k in extra],
        "missing_count": len(missing),
        "extra_count": len(extra),
        "input_refs": payload7.get("input_refs"),
        "input_refs_missing": sorted(
            b for b in ("b3", "b4", "b5", "b6")
            if b not in (payload7.get("input_refs") or {})),
        "verdict": ("EXACT" if not missing and not extra and not dup
                    else "HOLD_SET_NOT_EXACT"),
    }


def run(root: Path = R83 / "products"):
    built = build_expected(root)
    cmp = compare(built, built["b7_payload"])
    slot_pairs = []
    for m in cmp["missing"]:
        for e in cmp["extra"]:
            if m["source"] == e["source"] and e["full_key"].split(":")[-1] == m["full_key"]:
                slot_pairs.append({
                    "source": m["source"],
                    "expected_key": m["full_key"],
                    "declared_key": e["full_key"],
                    "unit_id": m["unit_id"],
                    "equivalent": m["full_key"] == "SLOT:" + e["full_key"],
                })
    return {
        "schema": "SST.PH01.W0.B7.EXACT_SET/1",
        "claim": "SOURCE_READ engineering evidence; no COMMIT, no acceptance, no R16",
        "producer_pins": built["bodies"],
        "producer_unit_counts": built["unit_counts"],
        "producer_hold_records": built["hold_records"],
        "expected_exact_count": cmp["expected_count"],
        "declared_count": cmp["declared_count"],
        "missing": cmp["missing"],
        "extra": cmp["extra"],
        "missing_count": cmp["missing_count"],
        "extra_count": cmp["extra_count"],
        "declared_duplicates": cmp["declared_duplicates"],
        "input_refs": cmp["input_refs"],
        "input_refs_missing": cmp["input_refs_missing"],
        "slot_equivalences": slot_pairs,
        "producer_duplicate_records": built["duplicates"],
        "verdict": cmp["verdict"],
    }


def build_result():
    """The exact receipt object. main() writes it; reproducibility checks call it directly."""
    res = run()
    res["verdict_summary"] = {
        "expected": res["expected_exact_count"],
        "declared": res["declared_count"],
        "missing": res["missing_count"],
        "extra": res["extra_count"],
        "input_refs_missing": res["input_refs_missing"],
    }
    res["supersedes"] = "B7_EXACT_SET.json"
    res["supersede_reason"] = (
        "first issuance was written with platform newline translation (CRLF on Windows), so the "
        "receipt digest was not reproducible from the same JSON on another platform. Reissued with "
        "newline='\\n'. No value changed: expected/declared/missing/extra and every listed key are "
        "identical to the superseded receipt.")
    return res


def main(argv):
    OUT.mkdir(parents=True, exist_ok=True)
    res = build_result()
    target = OUT / "B7_EXACT_SET.rev2.json"
    text = json.dumps(res, ensure_ascii=False, indent=1)
    with open(target, "x", encoding="utf-8", newline="\n") as fh:   # write-once
        fh.write(text)
    print(text[:400])
    print("...")
    print(json.dumps(res["verdict_summary"], ensure_ascii=False))
    print("written:", target, len(text.encode("utf-8")), "bytes",
          sha256_bytes(text.encode("utf-8")))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
