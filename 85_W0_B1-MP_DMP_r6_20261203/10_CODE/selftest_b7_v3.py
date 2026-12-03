#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Discriminating selftest for b7_exact_set_v3 — one POS baseline and the six fake-green arms.

Each arm mutates only the B7 payload in a scratch copy of the product set and asserts the exact
finding class that must appear. A consumer that still says EXACT after any of these is not
evidence, it is ceremony. Write-once output: 30_VERIFY/SELFTEST_B7_V3.rev2.json
"""
from __future__ import annotations

import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b7_exact_set_v3 as M  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "30_VERIFY"
RE = re.compile(r"(<!-- MACHINE_PAYLOAD_BEGIN -->\s*```json\s*)(\{.*?\})(\s*```\s*<!-- MACHINE_PAYLOAD_END -->)", re.S)


def stage(src=M.PRODUCTS):
    d = Path(tempfile.mkdtemp(prefix="b7v3_"))
    for fn in M.FILES.values():
        shutil.copy(src / fn, d / fn)
    return d


def rewrite_b7(d: Path, mutate):
    p = d / M.FILES["B7"]
    text = p.read_text(encoding="utf-8")
    m = RE.search(text)
    payload = json.loads(m.group(2))
    mutate(payload)
    p.write_text(text[:m.start(2)] + json.dumps(payload, ensure_ascii=False, indent=1) + text[m.end(2):],
                 encoding="utf-8", newline="\n")


def arm(arms, ident, mutation, check, expected):
    d = stage()
    try:
        if mutation:
            rewrite_b7(d, mutation)
        r = M.evaluate(d)
        ok, got = check(r)
        arms.append({"id": ident, "mutation": expected["mutation"], "got": got,
                     "expected_first_fail": expected["first_fail"], "pass": bool(ok),
                     "verdict": r["verdict"]})
    finally:
        shutil.rmtree(d, ignore_errors=True)


def main():
    out_name = "SELFTEST_B7_V3.rev2.json"
    argv = sys.argv[1:]
    for i, a in enumerate(argv):
        if a == "--out":
            out_name = argv[i + 1]
    arms = []

    arm(arms, "A00_POS_BASELINE", None,
        lambda r: (r["verdict"] == "EXACT" and r["hard_findings"] == 0
                   and r["expected_keys"] == 437 and r["expected_records"] == 453,
                   {"verdict": r["verdict"], "hard": r["hard_findings"]}),
        {"mutation": "none (current product set, resolved from PRODUCTS.json)",
         "first_fail": "none — EXACT 437 keys / 453 records"})

    # H1 digest case: uppercase hex must still verify
    arm(arms, "A01_REF_DIGEST_UPPERCASE",
        lambda p: p["input_refs"].__setitem__("b4", p["input_refs"]["b4"].upper()),
        lambda r: (r["verdict"] == "EXACT" and not r["input_refs_wrong"],
                   {"verdict": r["verdict"], "refs_wrong": r["input_refs_wrong"]}),
        {"mutation": "input_refs.b4 upper-cased",
         "first_fail": "none — hex compared case-insensitively"})

    # H1 negative: one nibble differs
    def flip(p):
        v = p["input_refs"]["b4"]
        p["input_refs"]["b4"] = ("0" if v[0] != "0" else "1") + v[1:]

    arm(arms, "A02_REF_DIGEST_WRONG_NIBBLE", flip,
        lambda r: ("b4" in r["input_refs_wrong"], {"refs_wrong": r["input_refs_wrong"]}),
        {"mutation": "input_refs.b4 first nibble changed",
         "first_fail": "input_refs_wrong contains b4"})

    # H6-1 empty set
    arm(arms, "A03_EMPTY_HOLD_SET", lambda p: p.__setitem__("hold_set", []),
        lambda r: (len(r["findings"]["missing"]) == 437,
                   {"missing": len(r["findings"]["missing"])}),
        {"mutation": "hold_set := []", "first_fail": "437 MISSING"})

    # H6-2 single source only
    arm(arms, "A04_SINGLE_SOURCE_ONLY",
        lambda p: p.__setitem__("hold_set", [h for h in p["hold_set"] if h["source"] == "B3"]),
        lambda r: (len(r["findings"]["missing"]) == 437 - 275
                   and all(m["source"] != "B3" for m in r["findings"]["missing"]),
                   {"missing": len(r["findings"]["missing"])}),
        {"mutation": "keep only B3 records", "first_fail": "162 MISSING in B4/B5/B6/B7"})

    # H6-3 count-equal but wrong keys: swap two full_keys between records
    def swap_keys(p):
        hs = p["hold_set"]
        hs[0]["full_key"], hs[1]["full_key"] = hs[1]["full_key"], hs[0]["full_key"]

    arm(arms, "A05_COUNT_EQUAL_WRONG_KEYS", swap_keys,
        lambda r: (r["declared_records"] == 453 and r["declared_keys"] == 437
                   and (r["findings"]["identity"] or r["findings"]["missing"]
                        or r["findings"]["extra"]),
                   {"identity": len(r["findings"]["identity"]),
                    "missing": len(r["findings"]["missing"]),
                    "extra": len(r["findings"]["extra"])}),
        {"mutation": "swap two full_key values", "first_fail": "IDENTITY/MISSING/EXTRA"})

    # H4-1 reason emptied
    def empty_reason(p):
        p["hold_set"][0]["reason"] = ""

    arm(arms, "A06_REASON_EMPTIED", empty_reason,
        lambda r: (bool(r["findings"]["reason"]), {"reason": len(r["findings"]["reason"])}),
        {"mutation": "first record reason := ''", "first_fail": "REASON_RULE_MISMATCH"})

    # H4-2 plausible but wrong code
    def wrong_code(p):
        p["hold_set"][0]["reason"] = "DEFER_EWI"

    arm(arms, "A07_REASON_PLAUSIBLE_BUT_WRONG", wrong_code,
        lambda r: (bool(r["findings"]["reason"]), {"reason": len(r["findings"]["reason"])}),
        {"mutation": "first record reason := DEFER_EWI", "first_fail": "REASON_RULE_MISMATCH"})

    # H6-4 foreign Owner
    def foreign_owner(p):
        p["hold_set"][0]["owner"] = "B9 唯一 Writer"

    arm(arms, "A08_FOREIGN_OWNER", foreign_owner,
        lambda r: (bool(r["findings"]["owner"]), {"owner": len(r["findings"]["owner"])}),
        {"mutation": "first record owner := 'B9 唯一 Writer'", "first_fail": "OWNER_MARKER_MISSING"})

    # H6-5 resume merely repeats the reason
    def echo_resume(p):
        p["hold_set"][0]["resume_input"] = p["hold_set"][0]["reason"]

    arm(arms, "A09_RESUME_ECHOES_REASON", echo_resume,
        lambda r: (bool(r["findings"]["resume"]), {"resume": len(r["findings"]["resume"])}),
        {"mutation": "resume_input := reason", "first_fail": "RESUME_NOT_A_RESUME"})

    # H3 mis-bound unit_id
    def misbind(p):
        hs = p["hold_set"]
        hs[0]["unit_id"], hs[1]["unit_id"] = hs[1]["unit_id"], hs[0]["unit_id"]

    arm(arms, "A10_UNIT_ID_MISBOUND", misbind,
        lambda r: (bool(r["findings"]["identity"]), {"identity": len(r["findings"]["identity"])}),
        {"mutation": "swap two unit_id values", "first_fail": "UNIT_ID_MISMATCH"})

    # H6-6 duplicate identical record
    def dup(p):
        p["hold_set"].append(dict(p["hold_set"][0]))

    arm(arms, "A11_DUPLICATE_IDENTICAL", dup,
        lambda r: (bool(r["findings"]["duplicate"]), {"duplicate": len(r["findings"]["duplicate"])}),
        {"mutation": "duplicate the first record", "first_fail": "DUPLICATE_IDENTICAL"})

    # H5 the rule is total: no declared reason may escape the declared rule vocabulary
    d = stage()
    try:
        r = M.evaluate(d)
        codes = set()
        for alt in M.expected_set(M.load(d)).values():
            codes.add(alt["reason"])
        observed = {(h.get("reason") or "") for h in M.load(d)["B7"][1]["hold_set"]}
        outside = sorted(observed - codes)
        arms.append({"id": "A12_RULE_IS_TOTAL", "mutation": "none (vocabulary check)",
                     "got": {"rule_codes": len(codes), "observed": len(observed),
                             "outside_rule": outside},
                     "expected_first_fail": "outside_rule == [] (all 382 divergences resolved by the rule, none escapes)",
                     "pass": outside == [], "verdict": r["verdict"]})
    finally:
        shutil.rmtree(d, ignore_errors=True)

    passed = sum(1 for a in arms if a["pass"])
    pins = {b: M.sha((M.PRODUCTS / fn).read_bytes()) for b, fn in M.FILES.items()}
    res = {"schema": "SST.PH01.W0.B7.SELFTEST/3",
           "claim": "discriminating selftest of the v3 consumer; one POS + eleven single mutations + a rule-totality check",
           "fixture_pins": pins,
           "fixture_generation": "resolved from PRODUCTS.json (the receipt is only valid for these bytes)",
           "passed": passed, "total": len(arms), "arms": arms,
           "verdict": "PASS" if passed == len(arms) else "FAIL"}
    OUT.mkdir(parents=True, exist_ok=True)
    tgt = OUT / out_name
    text = json.dumps(res, ensure_ascii=False, indent=1)
    with open(tgt, "x", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    for a in arms:
        print(("PASS " if a["pass"] else "FAIL ") + a["id"])
    print("%d/%d %s" % (passed, len(arms), res["verdict"]))
    print("written:", tgt)
    return 0 if passed == len(arms) else 1


if __name__ == "__main__":
    sys.exit(main())
