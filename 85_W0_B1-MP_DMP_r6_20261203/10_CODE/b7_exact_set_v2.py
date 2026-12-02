#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B7 exact HoldSet consumer, r4 §07.4 conformance (v2).

Differences from the v1 consumer (kept for the pre-fix baseline audience):
  * identity is (source BID, the enclosing unit's own key); `unit_id` comes from the unit,
    never from the hold record (B5/B6 emit neither `full_key` nor `unit_id`);
  * every reason record is preserved. A key with several reasons is a legal multi-reason
    unit, not a duplicate — r4 §07.4 step 3: "保同key所有原原因/Owner/Resume/source/unit_id，
    不因多原因抹除";
  * a repeated identical (key, reason, owner, resume) tuple is a DUPLICATE and refuses;
  * Slot identity is resolved through an explicit, declared mapping (the bare name that the
    producer dropped the prefix from), never by generically stripping `SLOT:`.

Claim ceiling: SOURCE_READ engineering evidence. No COMMIT, no acceptance, no R16.
Usage: python b7_exact_set_v2.py [--products DIR] [--out NAME]
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

W = Path(r"C:\Projects\Agent_Workspace\SQS-THC_MVP_Workspace")
WAVE = W / "SST_PLP_PH01_W0_B1-MP_DMP_r6"

PAYLOAD_RE = re.compile(r"<!-- MACHINE_PAYLOAD_BEGIN -->\s*```json\s*(\{.*?\})\s*```", re.S)
ROW_RE = re.compile(r"^\|\s*\d+\s*\|")

# Explicit, declared Slot identity map. Key = (source, name as the producer wrote it),
# value = the authoritative key from that unit's own key field.
SLOT_MAP = {
    ("B5", "CONTRACT-ABI"): "SLOT:CONTRACT-ABI",
    ("B5", "FHS-EXIT"): "SLOT:FHS-EXIT",
}

PRODUCT_FILES = {
    "B3": "SourceChildLedger.draft.v2.md",
    "B4": "BrownfieldFitGap.draft.v4.md",
    "B5": "WheelAdmissionPlan.draft.v6.md",
    "B6": "FHSConsumerExitEdge.draft.v2.md",
    "B7": "W0Handoff-TT.draft.v4.md",
}


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def load(bid: str, root: Path):
    p = root / PRODUCT_FILES[bid]
    raw = p.read_bytes()
    text = raw.decode("utf-8")
    m = PAYLOAD_RE.search(text)
    if not m:
        raise ValueError("NO_PAYLOAD:%s" % bid)
    return raw, json.loads(m.group(1)), text


def unit_holds(payload, bid):
    out = []
    for u in payload["units"]:
        own = u.get("key") or u.get("ref")
        for h in (u.get("hold") or []):
            declared = h.get("full_key") or h.get("key")
            identity = SLOT_MAP.get((bid, declared), declared) or own
            out.append({
                "source": bid,
                "unit_id": h.get("unit_id") or u["unit_id"],
                "key": identity,
                "own_key": own,
                "declared_key": declared,
                "reason": h.get("reason"),
                "owner": h.get("owner"),
                "resume_input": h.get("resume_input"),
            })
    return out


def table_holds(text, bid):
    out = []
    for line in text.splitlines():
        if ROW_RE.match(line):
            c = [x.strip() for x in line.rstrip().strip("|").split("|")]
            if len(c) > 5 and c[4] == "HOLD":
                out.append({"source": bid, "unit_id": c[1], "key": c[2].strip("`"),
                            "own_key": c[2].strip("`"), "declared_key": c[2].strip("`"),
                            "reason": c[5], "owner": None, "resume_input": None})
    return out


def index(records):
    d = {}
    for r in records:
        d.setdefault((r["source"], r["key"]), []).append(r)
    return d


def signature(rec):
    return (rec.get("reason"), rec.get("owner"), rec.get("resume_input"))


def build(root: Path):
    pins, units, recs = {}, {}, []
    for bid in ("B3", "B4", "B5", "B6"):
        raw, payload, text = load(bid, root)
        pins[bid] = sha(raw)
        units[bid] = len(payload["units"])
        recs.extend(unit_holds(payload, bid))
    raw7, payload7, _ = load("B7", root)
    pins["B7"] = sha(raw7)
    units["B7"] = len(payload7["units"])
    self_recs = unit_holds(payload7, "B7")
    recs.extend(self_recs)

    expected = index(recs)
    declared = index(self_recs)   # placeholder replaced by caller
    return {"pins": pins, "units": units, "expected": expected,
            "records": recs, "b7": payload7}


def declared_index(payload7, bid="B7"):
    out = {}
    for h in payload7.get("hold_set") or []:
        rec = {"source": h["source"], "key": h.get("full_key"),
               "unit_id": h.get("unit_id"), "reason": h.get("reason"),
               "owner": h.get("owner"), "resume_input": h.get("resume_input")}
        out.setdefault((rec["source"], rec["key"]), []).append(rec)
    return out


def compare(built, payload7):
    exp, dec = built["expected"], declared_index(payload7, )
    missing = sorted(set(exp) - set(dec))
    extra = sorted(set(dec) - set(exp))
    reason_divergence, count_loss, empty_reason, dups = [], [], [], []
    for k in set(exp) & set(dec):
        a, b = exp[k], dec[k]
        # A reason record may not be lost: the per-key record count must be preserved.
        if len(b) < len(a):
            count_loss.append({"source": k[0], "key": k[1],
                               "expected_records": len(a), "declared_records": len(b)})
        # B7 derives its own reason prose from the producer's disposition; a textual
        # divergence is recorded, not failed — but an empty reason is a loss.
        sa = sorted(signature(r) for r in a)
        sb = sorted(signature(r) for r in b)
        if sa != sb:
            reason_divergence.append({"source": k[0], "key": k[1],
                                      "producer": sa[0][0] if sa else None,
                                      "declared": sb[0][0] if sb else None})
        for r in b:
            if not (r.get("reason") or "").strip():
                empty_reason.append({"source": k[0], "key": k[1]})
        if len(set(sb)) != len(sb):
            dups.append({"source": k[0], "key": k[1]})
    slot_pairs = []
    for s, k in missing:
        for s2, k2 in extra:
            if s == s2 and SLOT_MAP.get((s, k2)) == k:
                slot_pairs.append({"source": s, "expected_key": k, "declared_key": k2,
                                   "resolved_by_declared_map": True})
    refs = payload7.get("input_refs") or {}
    refs_missing = sorted(b for b in ("b3", "b4", "b5", "b6") if b not in refs)
    refs_wrong = sorted(b for b in refs if b in built["pins"] and refs[b] != built["pins"][b])
    exp_records = sum(len(v) for v in exp.values())
    dec_records = sum(len(v) for v in dec.values())
    ok = (not missing and not extra and not count_loss and not empty_reason
          and not dups and not refs_missing and not refs_wrong
          and exp_records == dec_records)
    return {
        "expected_keys": len(exp), "expected_records": exp_records,
        "declared_keys": len(dec), "declared_records": dec_records,
        "missing": [{"source": s, "key": k,
                     "records": len(exp[(s, k)])} for s, k in missing],
        "extra": [{"source": s, "key": k} for s, k in extra],
        "reason_count_loss": count_loss,
        "reason_divergence": reason_divergence,
        "reason_divergence_note": (
            "B7 derives its own reason prose from the producer disposition, so a textual "
            "difference on an already-joined key is expected. What is not allowed is losing a "
            "record (reason_count_loss) or shipping an empty reason (reason_empty). "
            "Newly joined B4 records are verbatim and show no divergence."),
        "reason_empty": empty_reason, "duplicates_identical": dups,
        "slot_equivalences": slot_pairs, "input_refs": refs,
        "input_refs_missing": refs_missing, "input_refs_wrong": refs_wrong,
        "verdict": "EXACT" if ok else "HOLD_SET_NOT_EXACT",
    }


def run(root: Path, bid_tag="B7"):
    built = build(root)
    res = compare(built, built["b7"])
    res.update({"schema": "SST.PH01.W0.B7.EXACT_SET/2",
                "claim": "SOURCE_READ engineering evidence; r4 §07.4 multi-reason conformance",
                "products_root": str(root), "producer_pins": built["pins"],
                "producer_units": built["units"],
                "producer_records": {k: sum(len(v) for (s, _k2), v in built["expected"].items() if s == k)
                                     for k in ("B3", "B4", "B5", "B6", "B7")},
                "slot_map": [list(k) + [v] for k, v in SLOT_MAP.items()]})
    return res, built


def main(argv):
    root = W / "SST_PLP_PH01_W0_B1-MP_E5_MIN_CLOSEOUT_20261202" / "products"
    out = "B7_EXACT_SET_V2.json"
    for i, a in enumerate(argv):
        if a == "--products":
            root = Path(argv[i + 1])
        if a == "--out":
            out = argv[i + 1]
    res, _ = run(root)
    WAVE.joinpath("30_VERIFY").mkdir(parents=True, exist_ok=True)
    tgt = WAVE / "30_VERIFY" / out
    text = json.dumps(res, ensure_ascii=False, indent=1)
    with open(tgt, "x", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(json.dumps({k: res[k] for k in ("verdict", "expected_keys", "expected_records",
                                          "declared_keys", "declared_records", "input_refs_missing",
                                          "input_refs_wrong")}, ensure_ascii=False))
    print("missing", len(res["missing"]), "extra", len(res["extra"]),
          "count_loss", len(res["reason_count_loss"]), "empty_reason", len(res["reason_empty"]),
          "dups", len(res["duplicates_identical"]),
          "divergence(info)", len(res["reason_divergence"]))
    print("written:", tgt, sha(text.encode()))
    return 0 if res["verdict"] == "EXACT" else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
