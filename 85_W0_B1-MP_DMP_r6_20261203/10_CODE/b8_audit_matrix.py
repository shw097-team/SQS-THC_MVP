#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B8 audit matrix — bind A01–A16 to their original text and dispatch the 126 field NEGs.

Two things the previous rounds could not claim, and can now:

1. A01–A16 used to be recorded as "original text absent" (`H-AUDIT16`). The control pack
   (sha dfb004a2…) is in the library with §09 carrying all sixteen rows — regression
   responsibility, affected batches and original entry. This script binds them by sha and joins
   them to B8's own case table, so a reader can open both ends.
2. `F02`'s real predicate at the *case* level is "63 units x (delete_field, wrong_type) = 126
   case rows that each exist and are individually named". Unit-level `case_ids` presence is a
   proxy; here the §06 case table itself is counted.

What this does NOT do: execute any audit. Verdicts stay `NOT_EXECUTED` — the original Reader
(Audit) is still unbound. Binding text is not accepting it.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import sys
from pathlib import Path

W = Path(r"C:\Projects\Agent_Workspace\SQS-THC_MVP_Workspace")
WAVE = W / "SST_PLP_PH01_W0_B1-MP_DMP_r6"
K = Path(r"C:\Projects\Agent_Workspace\知識庫\SQS\【1】SST_PLP_PH01-04")
CODEX = Path(r"C:\Users\user\Documents\Codex\2026-11-24\sbl-tpm-sp-plugin-sbl-tpm-9\outputs")

P_CONTROL = "dfb004a2350f46825ce4bf7761184fac91d2884b4a564d65f81fc42f7bcae771"
P_AUDIT = "04a5d0b523cf15e99ed8d3c53d92c9080bca9170617e34c54b6dd800332a1e51"
P_B8 = "fdd364a767dcfad1f12d56884c779a9b9a592e4b667cadc54ac7ec30fbb3efe8"
P_B6 = "bab32ae40e0caca101f1fe87c28b5aaf77ce3249dbaecc927cf05f68b59c2f00"


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def resolve_library() -> dict:
    table: dict[str, list[str]] = {}
    for root in (K, CODEX):
        for dirpath, _d, files in os.walk(root, onerror=lambda e: None):
            for f in files:
                if not f.lower().endswith(".md"):
                    continue
                p = Path(dirpath) / f
                try:
                    if p.stat().st_size < 2000:
                        continue
                    table.setdefault(sha(p), []).append(str(p))
                except OSError:
                    continue
    return table


def parse_a_rows(text: str) -> list[dict]:
    rows = []
    for line in text.splitlines():
        m = re.match(r"^\|\s*(A\d{2})\s*\|\s*(.+?)\s*\|\s*$", line)
        if not m:
            continue
        body = m.group(2)
        batches, _, rest = body.partition("：")
        entry = ""
        # the row ends with the original entry, e.g. "；r2 §07" or "；§06.1"
        tail = re.split(r"[；;]\s*", rest)
        if len(tail) > 1 and re.search(r"[§L]", tail[-1]):
            entry = tail[-1].strip()
        rows.append({"id": m.group(1), "batches": batches.strip(),
                     "responsibility": rest.strip(), "entry_ref": entry})
    return rows


def main(argv):
    out = "B8_AUDIT_MATRIX.json"
    for i, a in enumerate(argv):
        if a == "--out":
            out = argv[i + 1]
    lib = resolve_library()
    pins = {}
    for name, pin in (("CONTROL", P_CONTROL), ("AUDIT", P_AUDIT), ("B8", P_B8), ("B6", P_B6)):
        hits = lib.get(pin, [])
        pins[name] = {"pin": pin, "hits": hits, "resolved": bool(hits),
                      "authoritative_root": "OWNER_PENDING" if len(hits) > 1 else "SINGLE"}
    missing = [k for k, v in pins.items() if not v["resolved"]]
    if missing:
        print(json.dumps({"refused": "PIN_UNRESOLVED", "missing": missing}, ensure_ascii=False))
        return 2

    control = Path(pins["CONTROL"]["hits"][0]).read_text(encoding="utf-8", errors="replace")
    b8 = Path(pins["B8"]["hits"][0]).read_text(encoding="utf-8", errors="replace")
    b6 = Path(pins["B6"]["hits"][0]).read_text(encoding="utf-8", errors="replace")

    a_rows = {r["id"]: r for r in parse_a_rows(control)}
    matrix = []
    for i in range(1, 17):
        aid = f"A{i:02d}"
        row = a_rows.get(aid, {})
        pos = f"B8.POS.{aid}" in b8
        neg = f"B8.NEG.{aid}" in b8
        matrix.append({
            "id": aid,
            "control_text_bound": bool(row),
            "batches": row.get("batches", ""),
            "responsibility": row.get("responsibility", ""),
            "entry_ref": row.get("entry_ref", ""),
            "b8_cases": {"POS": pos, "NEG": neg},
            "expected_first_fail": "AUTHOR:AUDIT_REGRESSION_HOLD" if neg else None,
            "verdict": "NOT_EXECUTED",
            "resume": "原 AUDIT Reader（非 Maker 權限）逐 A 回原條文取 Expected 後方可判",
        })

    # F02 case-level dispatch: 63 fields x 2 = 126 named case rows in S6 §06
    del_ids = sorted(set(re.findall(r"AUTHOR-W0-R2::SW-(\d{2})-([a-z0-9_]+)-delete_field", b6)))
    typ_ids = sorted(set(re.findall(r"AUTHOR-W0-R2::SW-(\d{2})-([a-z0-9_]+)-wrong_type", b6)))
    port_units = len(re.findall(r'"kind":\s*"PORT_FIELD"', b6))
    f02 = {
        "control": "CTL-F02-DISPATCH",
        "expectation": "63 PORT_FIELD units x (delete_field, wrong_type) = 126 individually named NEG cases",
        "port_field_units": port_units,
        "delete_field_cases": len(del_ids),
        "wrong_type_cases": len(typ_ids),
        "distinct_pairs": len(set(del_ids) & set(typ_ids)),
        "total_named_neg": len(del_ids) + len(typ_ids),
        "verdict": ("DISPATCH_COMPLETE" if port_units == 63 and len(del_ids) == 63
                    and len(typ_ids) == 63 else "DISPATCH_INCOMPLETE"),
        "ceiling": "case rows exist and are individually named; the schema that would judge them is DOC14/H-DOC14, still unbound",
    }

    bound = sum(1 for r in matrix if r["control_text_bound"])
    res = {
        "schema": "SST.PH01.W0.B8_AUDIT_MATRIX/1",
        "claim": ("A01–A16 control text bound by sha and joined to B8's own case table; F02 case-level "
                  "dispatch counted. No audit executed — every verdict stays NOT_EXECUTED."),
        "pins": pins,
        "a_rows_parsed": len(a_rows),
        "matrix": matrix,
        "f02_dispatch": f02,
        "summary": {"control_text_bound": f"{bound}/16",
                    "b8_cases_present": f"{sum(1 for r in matrix if r['b8_cases']['POS'] and r['b8_cases']['NEG'])}/16",
                    "audit_executed": "0/16",
                    "f02": f02["verdict"]},
        "ceiling": ("Binding the control text and counting the 126 named cases is not an audit verdict, "
                    "not R16, not acceptance. H-AUDIT16 narrows from 'original text absent' to "
                    "'text bound, original AUDIT Reader unbound'."),
    }
    (WAVE / "30_VERIFY").mkdir(parents=True, exist_ok=True)
    tgt = WAVE / "30_VERIFY" / out
    text = json.dumps(res, ensure_ascii=False, indent=1)
    with open(tgt, "x", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(json.dumps(res["summary"], ensure_ascii=False))
    print("written:", tgt, hashlib.sha256(text.encode()).hexdigest()[:16])
    return 0 if bound == 16 and res["summary"]["b8_cases_present"] == "16/16" else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
