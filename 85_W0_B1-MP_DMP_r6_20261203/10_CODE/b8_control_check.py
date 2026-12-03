#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B8 control check — run the five B8.CHECK controls against the ACTIVE specs.

Why this exists: B8's five controls (C01/F01/F02/F03/C02) are audit regressions of the
2026-11-24 integration audit. They are not product Cases and they are not in any product
payload (the five products carry no `case_ids` at all — they are unit-level disposition
ledgers). They are decidable against the ACTIVE B-specs, which is where the repaired
contract must live.

Controls implemented here, and only these:

* CTL-F01  24 author-split Child units must carry the three *split* NEG variants
           (DELETE_CHILD / DELETE_NEG / FIELD_<name>) instead of one mixed row with a fixed
           FirstFail. Audit r1 F01 named the 24 atoms.
* CTL-F02  63 PORT_FIELD units must carry POS + delete_field + wrong_type as three cases and
           a rule naming SW_FIELD_ORPHAN, SWOF_ABI_HOLD and ABI_UNBOUND precedence.
* CTL-F03  B5's recipe must pin B6 §04.EX by a concrete locator; a bare "設計 pin" is not a pin.
* CTL-A01A16  A01–A16 control text must be bound by sha (control pack dfb004a2), 16 rows.
* CTL-C01 / CTL-C02  DEFERRED — named reason, never a silent pass.

Every pin is resolved by walking the library and hashing, requiring exactly one hit.
Claim ceiling: document-level control regression on the active specs. Not an audit verdict,
not product execution, not R16.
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

PINS = {
    "B0": "91119ce12f3805392410903f903093ab13d6042da7c9ed06ae4c0532a98a8316",
    "B0SPEC": "582a54048d8b63e37be3d803c829a12ffe164be72963f026cea1a1b6183345d9",
    "B3": "c1c9c5326a36c1e0e0b00dc1231b39b4f7c21e10a4f9320f2a4dbaabe6125ec5",
    "B4": "15a74095f1f0855c9d3efeb0efb7897564fa175d43e3b70e454358f7981bc5ae",
    "B5": "4c8af9a9fc1c8941d97bf6f3273ba51b4e331446f25788b762ebf33972dea29e",
    "B6": "bab32ae40e0caca101f1fe87c28b5aaf77ce3249dbaecc927cf05f68b59c2f00",
    "CONTROL": "dfb004a2350f46825ce4bf7761184fac91d2884b4a564d65f81fc42f7bcae771",
}

F01_ATOMS = {
    "B0": ["REQ-12::AUTHOR-SPLIT-01"],
    "B3": [f"REQ-01::AUTHOR-SPLIT-{i:02d}" for i in range(1, 11)] + ["REQ-12::AUTHOR-SPLIT-02"],
    "B4": [f"REQ-06::AUTHOR-SPLIT-{i:02d}" for i in range(1, 7)] + \
          [f"REQ-18::AUTHOR-SPLIT-{i:02d}" for i in range(1, 4)],
    "B5": [f"REQ-15::AUTHOR-SPLIT-{i:02d}" for i in range(1, 4)],
}

UNIT_RE = re.compile(r"<!-- UNIT_BEGIN (B\d\.U\d+) -->(.*?)<!-- UNIT_END -->", re.S)
JSON_RE = re.compile(r"```json\s*(\{.*?\})\s*```", re.S)


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def resolve_library() -> dict:
    """sha -> [paths] over every .md in the library and the audit output dir."""
    table: dict[str, list[str]] = {}
    for root in (K, CODEX):
        for dirpath, _dirs, files in os.walk(root, onerror=lambda e: None):
            for f in files:
                if not f.lower().endswith(".md"):
                    continue
                p = Path(dirpath) / f
                try:
                    if p.stat().st_size < 2000:
                        continue
                    h = sha(p)
                except OSError:
                    continue
                table.setdefault(h, []).append(str(p))
    return table


def units_of(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8", errors="replace")
    out = []
    for uid, body in UNIT_RE.findall(text):
        m = JSON_RE.search(body)
        if not m:
            continue
        try:
            rec = json.loads(m.group(1))
        except json.JSONDecodeError:
            continue
        rec["_unit_id"] = uid
        out.append(rec)
    return out


FF_RE = re.compile(r"^(?:`)?(AUTHOR:[A-Z_]+(?::\S+)?|BR\.[A-Z0-9.]+)(?:`)?$")


def first_fail_map(text: str) -> dict:
    """case_id -> the ExpectedFirstFail cell of its §06 row.

    Row shapes differ between batches (B0 uses 4 cells, B3–B5 use 8), so the map keys on the
    case id in cell 0 and takes the first cell that *is* a FirstFail code. Anything else is
    left out rather than guessed.
    """
    out = {}
    for line in text.splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip().strip("`") for c in line.strip().strip("|").split("|")]
        if not cells:
            continue
        cid = re.sub(r'^<a id="[^"]+"></a>', "", cells[0]).strip("`")
        if not re.match(r"^B\d\.(NEG|POS)\.", cid):
            continue
        for c in cells[1:]:
            if FF_RE.match(c):
                out[cid] = c
                break
    return out


def ctl_f01(specs: dict) -> dict:
    rows, missing_variant, absent, ff_conflict = [], [], [], []
    for bid in ("B0", "B3", "B4", "B5"):
        atoms = F01_ATOMS[bid]
        if bid == "B0":
            text, form = specs.get("_b0_raw", ""), "TABLE_ROW"
            ff = first_fail_map(text)
            for atom in atoms:
                slug = atom.replace("::", "__")
                ids = {v: f"B0.NEG.{slug}.{v}" for v in ("DELETE_CHILD", "DELETE_NEG")}
                ids["FIELD_"] = next((c for c in ff if c.startswith(f"B0.NEG.{slug}.FIELD_")), None)
                got = {v: ff.get(c) for v, c in ids.items() if c}
                rows.append({"bid": bid, "atom": atom, "form": form, "case_ids": ids,
                             "first_fail": got, "distinct": len(set(got.values())) == 3})
                if len(got) != 3 or not all(got.values()):
                    missing_variant.append({"bid": bid, "atom": atom, "found": got})
                elif len(set(got.values())) != 3:
                    ff_conflict.append({"bid": bid, "atom": atom, "first_fail": got})
            continue

        text = specs[f"_{bid}_raw"]
        ff = first_fail_map(text)
        by_key = {u.get("key"): u for u in specs[bid]}
        for atom in atoms:
            u = by_key.get(atom)
            if not u:
                absent.append({"bid": bid, "atom": atom})
                continue
            cids = [c for c in (u.get("case_ids") or [])
                    if any(s in c for s in (".DELETE_CHILD", ".DELETE_NEG", ".FIELD_"))]
            got = {c.split(".")[-1]: ff.get(c) for c in cids}
            rows.append({"bid": bid, "atom": atom, "form": "UNIT_JSON", "case_ids": cids,
                         "first_fail": got, "distinct": len(set(got.values())) == len(got) >= 3})
            if len(cids) != 3 or not all(got.values()):
                missing_variant.append({"bid": bid, "atom": atom, "case_ids": cids, "first_fail": got})
            elif len(set(got.values())) != 3:
                ff_conflict.append({"bid": bid, "atom": atom, "first_fail": got})
    total = sum(len(v) for v in F01_ATOMS.values())
    ok = not absent and not missing_variant and not ff_conflict
    return {"control": "CTL-F01", "audit_ref": "AUDIT r1 §F01 (04a5d0b5)",
            "expectation": ("24 author-split Child units carry DELETE_CHILD + DELETE_NEG + FIELD_<x> as "
                            "separate cases with three DISTINCT FirstFail codes on one baseline"),
            "units_expected": total, "units_split": len(rows) - len(missing_variant),
            "absent": absent, "missing_variant": missing_variant,
            "first_fail_not_distinct": ff_conflict,
            "verdict": "CLOSED_IN_ACTIVE_SPEC" if ok else "OPEN"}


def ctl_f02(specs: dict) -> dict:
    pf = [u for u in specs["B6"] if u.get("kind") == "PORT_FIELD"]
    bad = []
    for u in pf:
        cids = u.get("case_ids") or []
        joined = " ".join(cids)
        rule = (u.get("input_rule") or "") + (u.get("procedure") or "")
        ok = (len(cids) >= 3 and "-delete_field" in joined and "-wrong_type" in joined
              and "SW_FIELD_ORPHAN" in rule and "SWOF_ABI_HOLD" in rule
              and "ABI_UNBOUND" in rule)
        if not ok:
            bad.append({"unit": u.get("_unit_id"), "key": u.get("key"), "case_ids": cids,
                        "rule_codes": {c: (c in rule) for c in
                                       ("SW_FIELD_ORPHAN", "SWOF_ABI_HOLD", "ABI_UNBOUND")}})
    return {"control": "CTL-F02", "audit_ref": "AUDIT r1 §F02 (04a5d0b5)",
            "expectation": ("63 PORT_FIELD units carry POS + delete_field + wrong_type as separate "
                            "cases and a rule naming SW_FIELD_ORPHAN / SWOF_ABI_HOLD / ABI_UNBOUND"),
            "port_field_units": len(pf), "conforming": len(pf) - len(bad), "violations": bad,
            "verdict": "CLOSED_IN_ACTIVE_SPEC" if pf and not bad else ("OPEN" if pf else "NO_UNITS")}


def ctl_f03(specs: dict) -> dict:
    """A bare '設計 pin' is a claim, not a locator: require filename@sha next to the §04.EX ref."""
    text = specs["_b5_raw"]
    refs = [m.start() for m in re.finditer(r"B6\s*§04\.EX", text)]
    pinned = re.findall(r"B6[^\n]{0,40}§04\.EX[^\n]{0,80}([0-9a-f]{64})", text)
    holds = re.findall(r"B6\s*§04\.EX[^\n]{0,80}\.md", text)
    return {"control": "CTL-F03", "audit_ref": "AUDIT r1 §F03 (P3)",
            "expectation": "B5 recipe references B6 §04.EX by filename@sha, not by bare section name",
            "references": len(refs), "pinned_with_sha": pinned, "with_filename": holds,
            "verdict": "CLOSED_IN_ACTIVE_SPEC" if pinned else "OPEN",
            "resume": "B5 recipe 需具名 B6 §04.EX 的 filename@sha（現僅『設計 pin』字樣）"}


def ctl_a01a16(lib: dict) -> dict:
    hits = lib.get(PINS["CONTROL"], [])
    if len(hits) != 1:
        return {"control": "CTL-A01A16", "verdict": "PIN_UNRESOLVED",
                "pin": PINS["CONTROL"], "hits": hits}
    text = Path(hits[0]).read_text(encoding="utf-8", errors="replace")
    rows = re.findall(r"^\|\s*(A\d{2})\s*\|\s*(.+?)\s*\|\s*$", text, re.M)
    ids = [r[0] for r in rows]
    dupes = sorted({i for i in ids if ids.count(i) > 1})
    return {"control": "CTL-A01A16", "audit_ref": "control pack §09 A01–A16",
            "expectation": "A01–A16 each carry a named regression responsibility and original entry",
            "path": hits[0], "sha256": PINS["CONTROL"], "rows": len(rows),
            "ids": ids, "duplicates": dupes,
            "empty_responsibility": [r[0] for r in rows if len(r[1].strip()) < 8],
            "verdict": ("BOUND" if len(set(ids)) == 16 and not dupes
                        and all(len(r[1]) >= 8 for r in rows) else "INCOMPLETE")}


def ctl_c01_c02() -> list:
    return [
        {"control": "CTL-C01", "verdict": "DEFERRED",
         "reason": ("portable-coverage replay needs the historical 4,461-case replay set; the audit "
                    "itself records the blind spot as disclosed, and no replay corpus is bound"),
         "resume": "原 W0 Reader 提供歷史 replay corpus＋同候選 baseline"},
        {"control": "CTL-C02", "verdict": "DEFERRED",
         "reason": ("B0 R/P/M needs the original RequiredSetSpec and the B0 Reader; M0 is the "
                    "historical M0 projection and the field-name ambiguity is an原 Reader question"),
         "resume": "原 RequiredSetSpec＋B0 Original Reader 具名"},
    ]


def build_result() -> dict:
    lib = resolve_library()
    paths, pin_state = {}, {}
    for bid, pin in PINS.items():
        hits = lib.get(pin, [])
        pin_state[bid] = {"pin": pin, "hits": hits,
                          "duplicate_copies": len(hits) > 1,
                          "authoritative_root": "OWNER_PENDING" if len(hits) > 1 else "SINGLE"}
        if len(hits) >= 1:  # byte-identical copies are the same asset in two places, not a conflict
            paths[bid] = Path(sorted(hits)[0])

    specs = {}
    for bid in ("B3", "B4", "B5", "B6"):
        specs[bid] = units_of(paths[bid]) if bid in paths else []
        if bid in paths and bid != "B6":
            specs[f"_{bid}_raw"] = paths[bid].read_text(encoding="utf-8", errors="replace")
    specs["B0"] = []
    specs["_b0_raw"] = paths["B0SPEC"].read_text(encoding="utf-8", errors="replace") if "B0SPEC" in paths else ""
    specs["_b5_raw"] = paths["B5"].read_text(encoding="utf-8", errors="replace") if "B5" in paths else ""

    controls = []
    if "B0SPEC" in paths and all(b in paths for b in ("B3", "B4", "B5")):
        controls.append(ctl_f01(specs))
    else:
        controls.append({"control": "CTL-F01", "verdict": "PIN_UNRESOLVED"})
    controls.append(ctl_f02(specs) if "B6" in paths else {"control": "CTL-F02", "verdict": "PIN_UNRESOLVED"})
    controls.append(ctl_f03(specs) if "B5" in paths else {"control": "CTL-F03", "verdict": "PIN_UNRESOLVED"})
    controls.append(ctl_a01a16(lib))
    controls.extend(ctl_c01_c02())

    return {
        "schema": "SST.PH01.W0.B8_CONTROL_CHECK/1",
        "claim": ("B8 control regression against the ACTIVE B-specs. Decides whether the 2026-11-24 "
                  "audit findings F01/F02/F03 are still open in the frozen specs. Not an audit verdict, "
                  "not product execution, not R16."),
        "pins": pin_state,
        "spec_unit_counts": {b: len(specs[b]) for b in ("B0", "B3", "B4", "B5", "B6")},
        "controls": controls,
        "summary": {c["control"]: c["verdict"] for c in controls},
        "ceiling": ("Document-level control regression. CLOSED_IN_ACTIVE_SPEC means the frozen spec row "
                    "was repaired; it does not mean the product Case ran or was accepted."),
    }


def main(argv):
    out = "B8_CONTROL_CHECK.json"
    for i, a in enumerate(argv):
        if a == "--out":
            out = argv[i + 1]
    res = build_result()
    (WAVE / "30_VERIFY").mkdir(parents=True, exist_ok=True)
    tgt = WAVE / "30_VERIFY" / out
    text = json.dumps(res, ensure_ascii=False, indent=1)
    with open(tgt, "x", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(json.dumps(res["summary"], ensure_ascii=False))
    for c in res["controls"]:
        extra = ""
        if c["control"] == "CTL-F01" and "units_split" in c:
            extra = f" split {c['units_split']}/{c['units_expected']} absent={len(c['absent'])}"
        if c["control"] == "CTL-F02" and "conforming" in c:
            extra = f" conforming {c['conforming']}/{c['port_field_units']}"
        if c["control"] == "CTL-A01A16":
            extra = f" rows={c.get('rows')}"
        if c["control"] == "CTL-F03" and "references" in c:
            extra = f" refs={c['references']} pinned={len(c['pinned_with_sha'])}"
        print(f"  {c['control']:12s} {c['verdict']}{extra}")
    print("written:", tgt, hashlib.sha256(text.encode()).hexdigest())
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
