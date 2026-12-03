#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B7 exact HoldSet consumer — v3: six hardenings over v2.

H1 digest case      hex digests are compared case-insensitively (a repository may store upper
                    case); a digest that differs in any nibble still fails.
H2 independent Exp  the expected set is derived from the four producers plus a *rule over B7's
                    own unit dispositions*; B7's own hold_set is never used to build it.
H3 identity        identity is (source, unit_id) with the key as an attribute; a record whose
                    unit_id does not belong to that key is IDENTITY_MISMATCH.
H4 reason rule     a reason must equal the code its producer's own field implies, by a declared
                    per-source rule (below). "non-empty" is not enough.
H5 382 divergence  the declared rule is what resolves the 382 textual differences: it maps every
                    producer disposition to the B7 code that must appear for it.
H6 fake-green arms an empty set, a single-source set, a count-equal-but-wrong set, a stripped
                    reason, a wrong-but-plausible reason code, a foreign Owner, a resume that
                    merely repeats the reason, and a mis-bound unit_id all fail. See the selftest.

Declared equivalence (verified, not assumed — see the selftest arm A12):
  B3  EXACT_NOT_READY::<disposition>           for every disposition
      POINTER_HOLD::<disposition>              when disposition is APPLICABLE_DESIGN
  B4  the producer's own hold reason, verbatim
  B5  <disposition>
  B6  <physical_status>
  B7  <unit disposition>   (a unit with EXPECTED_NOT_OBSERVED must carry a hold)

Claim ceiling: SOURCE_READ engineering evidence. No COMMIT, no acceptance, no R16.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

W = Path(r"C:\Projects\Agent_Workspace\SQS-THC_MVP_Workspace")
WAVE = W / "SST_PLP_PH01_W0_B1-MP_DMP_r6"
PRODUCTS = W / "SST_PLP_PH01_W0_B1-MP_E5_MIN_CLOSEOUT_20261202" / "products"

RE = re.compile(r"<!-- MACHINE_PAYLOAD_BEGIN -->\s*```json\s*(\{.*?\})\s*```", re.S)
FILES = {"B3": "SourceChildLedger.draft.v2.md", "B4": "BrownfieldFitGap.draft.v4.md",
         "B5": "WheelAdmissionPlan.draft.v6.md", "B6": "FHSConsumerExitEdge.draft.v2.md",
         "B7": "W0Handoff-TT.draft.v4.md"}
SYMBOL = {"B3": "SourceChildLedger", "B4": "BrownfieldFitGap", "B5": "WheelAdmissionPlan",
          "B6": "FHSConsumerExitEdge", "B7": "W0Handoff-TT"}
INDEX_PINS: dict = {}


def resolve_from_index(root: Path = PRODUCTS):
    """`PRODUCTS.json` is the authority for which file is CURRENT.

    Hard-coded version numbers drift the moment a producer advances — they did (B6 v2→v3,
    B7 v4→v5), and the checker then raised FileNotFoundError on a superseded name while its
    signed-era receipt still read EXACT against the *old* pins. Resolve names from the index
    and keep the index digests so a drift is a finding, not a crash.
    """
    idx = json.loads((root.parent / "60_CLOSEOUT" / "PRODUCTS.json").read_text(encoding="utf-8"))
    files, pins = {}, {}
    for bid, stem in SYMBOL.items():
        hits = [c for c in idx["current"] if c["name"].startswith(stem)]
        if len(hits) != 1:
            raise SystemExit(f"INDEX_AMBIGUOUS:{bid}:{[h['name'] for h in hits]}")
        files[bid] = hits[0]["name"]
        pins[bid] = hits[0]["sha256"]
    return files, pins


try:
    FILES, INDEX_PINS = resolve_from_index()
except Exception as _exc:  # only when the index is unreachable: keep the historical names
    print(f"WARN index-unavailable: {_exc!r}", file=sys.stderr)
SLOT_MAP = {("B5", "CONTRACT-ABI"): "SLOT:CONTRACT-ABI", ("B5", "FHS-EXIT"): "SLOT:FHS-EXIT"}
HOLD_BEARING = {"EXPECTED_NOT_OBSERVED"}


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def norm_hex(s):
    """H1: digest comparison is case-insensitive but never loose."""
    return s.strip().lower() if isinstance(s, str) else s


def load(root: Path):
    out = {}
    for bid, fn in FILES.items():
        raw = (root / fn).read_bytes()
        out[bid] = (raw, json.loads(RE.search(raw.decode("utf-8")).group(1)))
    return out


def b3_reason(d):
    return ("POINTER_HOLD::" if d == "APPLICABLE_DESIGN" else "EXACT_NOT_READY::") + str(d)


def product_units(p):
    """source -> {unit_id: {key, disposition-ish, reason(if verbatim), hold(n)}}"""
    return {u["unit_id"]: u for u in p["units"]}


def expected_set(pk):
    """H2: expected holds come from producers (independent of B7's hold_set) + a disposition rule
    over B7's own unit table."""
    exp = {}
    for bid in ("B3", "B4", "B5", "B6"):
        for u in pk[bid][1]["units"]:
            hs = u.get("hold") or []
            if not hs:
                continue
            key = u.get("key") or u.get("ref")
            key = SLOT_MAP.get((bid, key), key)
            if bid == "B4":
                reason = hs[0].get("reason")           # verbatim producer reason
                n = len(hs)
            elif bid == "B3":
                reason, n = b3_reason(u.get("disposition")), 1
            elif bid == "B5":
                reason, n = u.get("disposition"), 1
            else:
                reason, n = u.get("physical_status"), 1
            exp[(bid, u["unit_id"])] = {"key": key, "reason": reason, "records": n}
    for u in pk["B7"][1]["units"]:
        if u.get("disposition") in HOLD_BEARING:
            exp[("B7", u["unit_id"])] = {"key": u.get("ref") or u.get("key"),
                                        "reason": u.get("disposition"), "records": 1}
    return exp


def declared(pk):
    dec = {}
    for h in pk["B7"][1].get("hold_set") or []:
        k = (h["source"], h.get("unit_id"))
        dec.setdefault(k, []).append(h)
    return dec


def evaluate(root: Path = PRODUCTS):
    pk = load(root)
    pins = {b: sha(pk[b][0]) for b in pk}
    drift = ({b: {"index": INDEX_PINS[b], "actual": pins[b]} for b in pins
              if INDEX_PINS.get(b) and norm_hex(INDEX_PINS[b]) != norm_hex(pins[b])}
             if INDEX_PINS and root.resolve() == PRODUCTS.resolve() else {})
    exp, dec = expected_set(pk), declared(pk)
    findings = {"missing": [], "extra": [], "identity": [], "reason": [], "owner": [],
                "resume": [], "duplicate": [], "count": []}
    allowed_marker = {}

    for k, want in exp.items():
        src, uid = k
        got = dec.get(k) or []
        if not got:
            findings["missing"].append({"source": src, "unit_id": uid, "key": want["key"]})
            continue
        if len(got) != want["records"]:
            findings["count"].append({"source": src, "unit_id": uid,
                                      "expected": want["records"], "declared": len(got)})
        seen = set()
        for h in got:
            dkey = SLOT_MAP.get((src, h.get("full_key")), h.get("full_key"))
            if dkey != want["key"]:
                findings["identity"].append({"source": src, "unit_id": uid,
                                             "declared_key": h.get("full_key"),
                                             "expected_key": want["key"],
                                             "kind": "KEY_MISMATCH"})
            if h.get("unit_id") != uid:
                findings["identity"].append({"source": src, "unit_id": uid,
                                             "declared_unit_id": h.get("unit_id"),
                                             "kind": "UNIT_ID_MISMATCH"})
            if (h.get("reason") or "") != want["reason"]:
                findings["reason"].append({"source": src, "unit_id": uid,
                                           "declared": h.get("reason"),
                                           "rule_derived": want["reason"]})
            marker = f"{src} 唯一 Writer"
            if marker not in (h.get("owner") or ""):
                findings["owner"].append({"source": src, "unit_id": uid,
                                          "declared": h.get("owner"), "need_marker": marker})
            r = (h.get("resume_input") or "").strip()
            if len(r) < 8 or r == (h.get("reason") or "").strip():
                findings["resume"].append({"source": src, "unit_id": uid, "declared": r})
            sig = (h.get("full_key"), h.get("reason"), h.get("owner"), h.get("resume_input"))
            if sig in seen:
                findings["duplicate"].append({"source": src, "unit_id": uid, "sig": sig[0]})
            seen.add(sig)
    for k in set(dec) - set(exp):
        findings["extra"].append({"source": k[0], "unit_id": k[1],
                                  "records": len(dec[k])})

    refs = pk["B7"][1].get("input_refs") or {}
    pin_by_lower = {b.lower(): v for b, v in pins.items()}
    refs_missing = sorted(b for b in ("b3", "b4", "b5", "b6") if b not in refs)
    refs_wrong = sorted(b for b in refs
                        if b in pin_by_lower and norm_hex(refs[b]) != norm_hex(pin_by_lower[b]))
    refs_unexpected = sorted(b for b in refs if b not in ("b3", "b4", "b5", "b6"))

    # informational: a non-KEEP disposition that carries no hold and no route
    defers = [{"unit_id": u["unit_id"], "disposition": u.get("disposition")}
              for u in pk["B7"][1]["units"]
              if u.get("disposition") not in HOLD_BEARING and u.get("disposition") != "DRAFTED"
              and not u.get("hold")]

    hard = sum(len(findings[k]) for k in ("missing", "extra", "identity", "reason",
                                         "owner", "resume", "duplicate", "count"))
    ok = hard == 0 and not refs_missing and not refs_wrong and not refs_unexpected and not drift
    return {
        "schema": "SST.PH01.W0.B7.EXACT_SET/3",
        "claim": "SOURCE_READ engineering evidence; six hardenings; not acceptance, not R16",
        "products_root": str(root),
        "producer_pins": pins,
        "index_pins": INDEX_PINS,
        "index_pin_drift": drift,
        "producer_units": {b: len(pk[b][1]["units"]) for b in pk},
        "expected_keys": len(exp),
        "expected_records": sum(v["records"] for v in exp.values()),
        "declared_keys": len(dec),
        "declared_records": sum(len(v) for v in dec.values()),
        "reason_rule": {"B3": "POINTER_HOLD::<disposition> if APPLICABLE_DESIGN else EXACT_NOT_READY::<disposition>",
                        "B4": "producer hold reason, verbatim",
                        "B5": "<disposition>", "B6": "<physical_status>",
                        "B7": "<unit disposition>; EXPECTED_NOT_OBSERVED must hold"},
        "slot_map": [list(k) + [v] for k, v in SLOT_MAP.items()],
        "findings": findings,
        "input_refs": refs, "input_refs_missing": refs_missing,
        "input_refs_wrong": refs_wrong, "input_refs_unexpected": refs_unexpected,
        "informational_defer_without_hold": defers,
        "hard_findings": hard,
        "verdict": "EXACT" if ok else "HOLD_SET_NOT_EXACT",
    }


def main(argv):
    root, out = PRODUCTS, "B7_EXACT_SET_V3.json"
    for i, a in enumerate(argv):
        if a == "--products":
            root = Path(argv[i + 1])
        if a == "--out":
            out = argv[i + 1]
    res = evaluate(root)
    WAVE.joinpath("30_VERIFY").mkdir(parents=True, exist_ok=True)
    text = json.dumps(res, ensure_ascii=False, indent=1)
    tgt = WAVE / "30_VERIFY" / out
    with open(tgt, "x", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(json.dumps({k: res[k] for k in ("verdict", "expected_keys", "expected_records",
                                          "declared_keys", "declared_records", "hard_findings",
                                          "input_refs_missing", "input_refs_wrong")},
                     ensure_ascii=False))
    for k, v in res["findings"].items():
        if v:
            print(" ", k, len(v), json.dumps(v[:2], ensure_ascii=False))
    print("written:", tgt, sha(text.encode()))
    return 0 if res["verdict"] == "EXACT" else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
