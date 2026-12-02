#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Discriminating self-test for the B7 exact-HoldSet consumer.

One POS baseline (the shipped v3 payload plus the 50 B4 holds and the b4 input_ref it lacks,
i.e. the repaired state) and N single mutations, each with the exact first-fail it must produce.
A consumer with no failing arm is untested.

Write-once output: 30_VERIFY/SELFTEST_B7.json
"""
from __future__ import annotations

import copy
import hashlib
import json
import shutil
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b7_exact_set as M  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "30_VERIFY"


def build():
    return M.build_expected()


def with_b4(built):
    """Return the shipped v3 payload repaired with what it never joined: B4's 50 holds + b4 ref."""
    p = copy.deepcopy(built["b7_payload"])
    have = {(h["source"], h["full_key"]) for h in p["hold_set"]}
    add = 0
    for (s, k), rec in built["exact"].items():
        if s != "B4" or (s, k) in have:
            continue
        p["hold_set"].append({
            "source": "B4", "full_key": k, "unit_id": rec["unit_id"],
            "reason": rec["reason"],
            "owner": "各原 Repo/Source Owner（B4 唯一 Writer）",
            "resume_input": "real asset/child mapping for this unit",
        })
        add += 1
    p["input_refs"]["b4"] = "914d29415e7dc4c81ac0fdf1d71dd00cd82a37cb27f55741623adf61b3facd80"
    p["hold_set"].sort(key=lambda h: (h["source"], h["full_key"]))
    return p, add


def c(built, payload):
    return M.compare(built, payload)


def main():
    built = build()
    arms = []

    # --- arm 0: shipped v3 as-is (the named defect must reproduce) ---
    r = c(built, built["b7_payload"])
    arms.append({
        "id": "A00_SHIPPED_V3",
        "mutation": "none (shipped W0Handoff-TT.draft.v3.md payload as-is)",
        "got_missing": r["missing_count"], "got_extra": r["extra_count"],
        "got_input_refs_missing": r["input_refs_missing"],
        "expected_first_fail": "HOLD_SET_NOT_EXACT:missing=50:input_refs_missing=['b4']",
        "pass": r["verdict"] == "HOLD_SET_NOT_EXACT" and r["missing_count"] == 50
                and all(m["source"] == "B4" for m in r["missing"])
                and r["input_refs_missing"] == ["b4"],
    })

    # --- repaired baseline ---
    pos, added = with_b4(built)
    rp = c(built, pos)
    arms.append({
        "id": "A01_POS_REPAIRED_BASELINE",
        "mutation": "add the %d B4 holds + input_refs.b4" % added,
        "got_missing": rp["missing_count"], "got_extra": rp["extra_count"],
        "got_duplicates": len(rp["declared_duplicates"]),
        "expected_first_fail": "NONE (EXACT, 437/437)",
        "pass": rp["verdict"] == "EXACT" and rp["expected_count"] == 437
                and rp["declared_count"] == 437 and added == 50,
    })

    # --- arm 2: drop one B4 hold ---
    p = copy.deepcopy(pos)
    victim = next(h for h in p["hold_set"] if h["source"] == "B4")
    p["hold_set"].remove(victim)
    r = c(built, p)
    arms.append({
        "id": "A02_DROP_ONE_B4_HOLD",
        "mutation": "remove B4 %s" % victim["full_key"],
        "got_missing": r["missing_count"], "got_named": [m["full_key"] for m in r["missing"]],
        "expected_first_fail": "MISSING_HOLD:B4:%s" % victim["full_key"],
        "pass": r["missing_count"] == 1 and r["missing"][0]["full_key"] == victim["full_key"],
    })

    # --- arm 3: drop one B3 hold ---
    p = copy.deepcopy(pos)
    victim3 = next(h for h in p["hold_set"] if h["source"] == "B3")
    p["hold_set"].remove(victim3)
    r = c(built, p)
    arms.append({
        "id": "A03_DROP_ONE_B3_HOLD",
        "mutation": "remove B3 %s" % victim3["full_key"],
        "got_missing": r["missing_count"],
        "expected_first_fail": "MISSING_HOLD:B3:%s" % victim3["full_key"],
        "pass": r["missing_count"] == 1 and r["missing"][0]["source"] == "B3",
    })

    # --- arm 4: duplicate one hold entry ---
    p = copy.deepcopy(pos)
    dup = copy.deepcopy(p["hold_set"][0])
    p["hold_set"].append(dup)
    r = c(built, p)
    arms.append({
        "id": "A04_DUPLICATE_HOLD",
        "mutation": "duplicate entry %s/%s" % (dup["source"], dup["full_key"]),
        "got_duplicates": len(r["declared_duplicates"]),
        "expected_first_fail": "DUPLICATE_HOLD:%s" % dup["full_key"],
        "pass": len(r["declared_duplicates"]) == 1,
    })

    # --- arm 5: strip the SLOT: prefix (the shipped B5 producer defect) ---
    p = copy.deepcopy(pos)
    slot = next(h for h in p["hold_set"] if h["full_key"] == "SLOT:CONTRACT-ABI")
    slot["full_key"] = "CONTRACT-ABI"
    r = c(built, p)
    pair = [x for x in r["slot_equivalences"] if x["expected_key"] == "SLOT:CONTRACT-ABI"]
    arms.append({
        "id": "A05_SLOT_PREFIX_STRIPPED",
        "mutation": "B7 declares CONTRACT-ABI instead of SLOT:CONTRACT-ABI",
        "got_missing": r["missing_count"], "got_extra": r["extra_count"],
        "got_equivalence": bool(pair) and pair[0]["equivalent"],
        "expected_first_fail": "MISSING_HOLD:SLOT:CONTRACT-ABI + EXTRA_HOLD:CONTRACT-ABI (equivalent pair)",
        "pass": r["missing_count"] == 1 and r["extra_count"] == 1
                and bool(pair) and pair[0]["equivalent"],
    })

    # --- arm 6: drop input_refs.b4 while holds are correct ---
    p = copy.deepcopy(pos)
    p["input_refs"].pop("b4", None)
    r = c(built, p)
    arms.append({
        "id": "A06_INPUT_REF_B4_ABSENT",
        "mutation": "remove input_refs.b4",
        "got_input_refs_missing": r["input_refs_missing"],
        "got_missing": r["missing_count"],
        "expected_first_fail": "INPUT_REF_MISSING:b4",
        "pass": r["input_refs_missing"] == ["b4"] and r["missing_count"] == 0,
    })

    # --- arm 7: producer byte drift must be refused before any comparison ---
    tmp = Path(tempfile.mkdtemp(prefix="b7pin_"))
    try:
        for bid, (name, _n, _pin) in M.PINS.items():
            b = (M.R83 / "products" / name).read_bytes()
            (tmp / name).write_bytes(b)
        victim_name = M.PINS["B4"][0]
        b = bytearray((tmp / victim_name).read_bytes())
        i = b.find(b"HOLD")
        b[i:i + 4] = b"HOLX"
        (tmp / victim_name).write_bytes(bytes(b))
        try:
            M.load_product("B4", tmp)
            fail = "NOT_RAISED"
        except ValueError as e:
            fail = str(e).split(":")[0]
        arms.append({
            "id": "A07_PRODUCER_SHA_DRIFT",
            "mutation": "flip 4 bytes of B4 body",
            "got_first_fail": fail,
            "expected_first_fail": "PRODUCER_SHA_MISMATCH",
            "pass": fail == "PRODUCER_SHA_MISMATCH",
        })
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    # --- arm 8: the three producer hold shapes must all be read, none silently dropped ---
    recs = built["hold_records"]
    distinct = {}
    for (s, _k) in built["exact"]:
        distinct[s] = distinct.get(s, 0) + 1
    arms.append({
        "id": "A08_ALL_THREE_HOLD_SHAPES_READ",
        "mutation": "none (shape coverage assertion)",
        "got_records": recs,
        "got_distinct_units": distinct,
        "expected_first_fail": (
            "records B3=275 B4=66 B5=56 B6=51 B7=5 ; distinct B3=275 B4=50 B5=56 B6=51 B7=5 "
            "(full_key | key | multi-reason payload all consumed)"),
        "pass": (recs == {"B3": 275, "B4": 66, "B5": 56, "B6": 51, "B7": 5}
                 and distinct == {"B3": 275, "B4": 50, "B5": 56, "B6": 51, "B7": 5}),
    })

    passed = sum(1 for a in arms if a["pass"])
    res = {
        "schema": "SST.PH01.W0.B7.SELFTEST/1",
        "claim": "discriminating self-test of the B7 exact-HoldSet consumer; engineering evidence only",
        "supersedes": "SELFTEST_B7.json",
        "supersede_reason": (
            "arm A08 expectation was written as B4=50 records; B4 v4 carries a machine payload "
            "with 66 reason records over 50 distinct units. Expectation corrected to the "
            "payload-authoritative figures; no consumer code change was needed."),
        "producer_pins": built["bodies"],
        "passed": passed,
        "total": len(arms),
        "arms": arms,
        "verdict": "PASS" if passed == len(arms) else "FAIL",
    }
    OUT.mkdir(parents=True, exist_ok=True)
    target = OUT / "SELFTEST_B7.rev3.json"
    text = json.dumps(res, ensure_ascii=False, indent=1)
    with open(target, "x", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    for a in arms:
        print(("PASS " if a["pass"] else "FAIL ") + a["id"])
    print("%d/%d" % (passed, len(arms)), "->", res["verdict"])
    print("written:", target, hashlib.sha256(text.encode("utf-8")).hexdigest()[:16])
    return 0 if passed == len(arms) else 1


if __name__ == "__main__":
    sys.exit(main())
