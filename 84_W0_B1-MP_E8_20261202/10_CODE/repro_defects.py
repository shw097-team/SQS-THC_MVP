#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Independent reproduction of the four named R83 defects.

Runs the SHIPPED harness code (e2e_full.py) against a mutated copy of the shipped
products, and replays the SHIPPED predicates of b3_product.py against mutated records.
Nothing here is a new product; this only establishes what the current artefacts can and
cannot discriminate.  Output: 30_VERIFY/REPRO_DEFECTS.json
"""
from __future__ import annotations

import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

W = Path(r"C:\Projects\Agent_Workspace\SQS-THC_MVP_Workspace")
R83 = W / "SST_PLP_PH01_W0_B1-MP_E5_MIN_CLOSEOUT_20261202"
E8 = W / "SST_PLP_PH01_W0_B1-MP_E8_20261202"
OUT = E8 / "30_VERIFY"
PROBE = E8 / "_probe"
CODE = R83 / "10_CODE"


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def fresh(p: Path) -> Path:
    if p.exists():
        shutil.rmtree(p)
    p.mkdir(parents=True)
    return p


def table_rows(path: Path):
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("| ") and not line.startswith("|---") and "| # |" not in line:
            rows.append([c.strip() for c in line.rstrip().strip("|").split("|")])
    return rows


def detail_cells(path: Path):
    """Every markdown table cell that is supposed to carry a machine payload."""
    out = []
    for cells in table_rows(path):
        if len(cells) >= 6:
            out.append(cells[5])
    return out


def repro_b5_parse():
    p = R83 / "products" / "WheelAdmissionPlan.draft.v4.md"
    cells = detail_cells(p)
    ok, errs, lens = 0, {}, []
    for c in cells:
        lens.append(len(c))
        try:
            json.loads(c)
            ok += 1
        except Exception as e:  # noqa: BLE001
            errs.setdefault(type(e).__name__ + ": " + str(e)[:60], 0)
            errs[type(e).__name__ + ": " + str(e)[:60]] += 1
    return {
        "file": p.name, "rows": len(cells), "json_ok": ok,
        "max_len": max(lens) if lens else 0,
        "rows_at_140": sum(1 for x in lens if x == 140),
        "top_errors": sorted(errs.items(), key=lambda kv: -kv[1])[:3],
        "verdict": "FAIL_CONSUMABLE" if ok < len(cells) else "PASS",
    }


def repro_b2_keys():
    b2 = json.loads((R83 / "30_VERIFY" / "B2_TOOLREADSET.json").read_text(encoding="utf-8"))
    ent = b2["envelope"]["entries"]
    keys = [e["tool_key"] for e in ent]
    dup = {k: keys.count(k) for k in set(keys) if keys.count(k) > 1}
    req_empty = [e for e in ent if not e["requiredness"]]
    req_missing_kept = [e for e in req_empty
                        if any(m.get("field") == "requiredness" for m in e.get("missing", []))]
    truncated = [e for e in ent
                 if any(isinstance(v, str) and len(v) == 120 for v in e.get("metadata", {}).values())]
    return {
        "entries": len(ent), "unique_tool_key": len(set(keys)),
        "duplicate_groups": len(dup), "rows_lost_if_keyed_by_tool_key": len(ent) - len(set(keys)),
        "requiredness_empty": len(req_empty),
        "requiredness_missing_reason_kept": len(req_missing_kept),
        "counts_block_claims": b2["counts"]["missing_fields"],
        "cells_truncated_at_120": len(truncated),
        "verdict": ("FAIL_KEY_COLLISION" if dup else "PASS") + "/" +
                   ("FAIL_MISSING_DROPPED" if req_empty and not req_missing_kept else "PASS"),
    }


def repro_b3_predicates():
    """Replay the shipped predicates from b3_product.py on synthetic mutations."""
    import importlib.util
    sys.path.insert(0, str(W / "SST_PLP_PH01_W0_B1-MP_E4_20261201/10_CODE/e4"))
    spec = importlib.util.spec_from_file_location("b3_product_shipped", str(CODE / "b3_product.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    child_field_ok = mod.child_field_ok
    join = mod.join
    real = {"base": "REQ-12::AUTHOR-SPLIT-01", "text": "REQ-12::AUTHOR-SPLIT-01 is defined here",
            "span_status": "OK", "cells": ["x L10–12"], "owner": "B3",
            "oracle_ref": "oracle:REQ-12", "case_ids": ["a", "b", "c", "d"],
            "declared_sha": "0" * 64, "draft": "SourceChildLedger.draft.md",
            "kind": "CHILD", "consumer": "B4"}
    cases = []
    def probe(name, field, mut):
        rec = json.loads(json.dumps(real))
        mut(rec)
        before = child_field_ok(real, field)
        after = child_field_ok(rec, field)
        cases.append({"field": field, "mutation": name,
                      "shipped_verdict": after, "expected_verdict": False,
                      "discriminates": (before and after) is False})
    probe("sha256 := 64 hex of zeros (not the source bytes)", "source_sha256",
          lambda r: r.__setitem__("declared_sha", "0" * 64))
    probe("owner := 'B3.FAKE'", "owner", lambda r: r.__setitem__("owner", "B3.FAKE"))
    probe("oracle := 'x'", "oracle", lambda r: r.__setitem__("oracle_ref", "x"))
    probe("case_ids := 4 unrelated ids", "case",
          lambda r: r.__setitem__("case_ids", ["z1", "z2", "z3", "z4"]))
    probe("span := any other L-range literal", "clause_span",
          lambda r: r.__setitem__("cells", ["L999–1000"]))
    # JOIN substring: base present in the WRONG clause still joins
    wrong = json.loads(json.dumps(real))
    wrong["text"] = "unrelated clause that merely quotes REQ-12::AUTHOR-SPLIT-01 in passing"
    cases.append({"field": "join", "mutation": "base appears in an unrelated span",
                  "shipped_verdict": join(wrong) is None,
                  "expected_verdict": False, "discriminates": False})
    return {"cases": cases,
            "undetected_mutations": sum(1 for c in cases if c["shipped_verdict"]),
            "total": len(cases),
            "verdict": "FAIL_NO_DISCRIMINATION" if any(c["shipped_verdict"] for c in cases) else "PASS"}


def run_e2e(out_dir: Path) -> dict:
    """Run the shipped e2e_full.py against an arbitrary OUT root."""
    runner = PROBE / "e2e_full_asis.py"
    src = (CODE / "e2e_full.py").read_text(encoding="utf-8")
    src = src.replace(
        'OUT = W / "SST_PLP_PH01_W0_B1-MP_E5_MIN_CLOSEOUT_20261202"',
        f'OUT = Path(r"{out_dir}")')
    runner.write_text(src, encoding="utf-8")
    p = subprocess.run([sys.executable, "-B", str(runner)], capture_output=True, text=True)
    try:
        return {"exit": p.returncode, **json.loads(p.stdout)}
    except Exception:
        return {"exit": p.returncode, "stdout": p.stdout[-500:], "stderr": p.stderr[-500:]}


def repro_b8_blindness():
    base = fresh(PROBE / "e2e_base")
    mut = fresh(PROBE / "e2e_mut")
    for root in (base, mut):
        (root / "products").mkdir(exist_ok=True)
        (root / "30_VERIFY").mkdir(exist_ok=True)
        for f in (R83 / "products").glob("*.md"):
            shutil.copy2(f, root / "products" / f.name)
        shutil.copy2(R83 / "30_VERIFY" / "B1_REPO_READSET.json", root / "30_VERIFY")
    # mutate B7 body only: dispositions are replaced, digest header untouched
    p = mut / "products" / "W0Handoff-TT.draft.md"
    t = p.read_text(encoding="utf-8")
    n = 0
    lines = []
    for line in t.splitlines():
        if "| RECOVERY | KEEP |" in line:
            line = line.replace("| RECOVERY | KEEP |", "| RECOVERY | HACKED_WRONG |"); n += 1
        elif "| READONLY_CHILD | KEEP_READONLY |" in line:
            line = line.replace("| READONLY_CHILD | KEEP_READONLY |", "| READONLY_CHILD | DELETED |"); n += 1
        lines.append(line)
    p.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    # independent reader: expected dispositions derived from unit kind, not from the file
    import importlib.util
    spec = importlib.util.spec_from_file_location("e4lib", str(W / "SST_PLP_PH01_W0_B1-MP_E4_20261201/10_CODE/e4/e4lib.py"))
    L = importlib.util.module_from_spec(spec); spec.loader.exec_module(L)
    exp = {}
    for u in L.load("B7")["units"]:
        kind, key = u["kind"], u["key"]
        exp[u["unit_id"]] = ("KEEP" if "MIN_STOP" in key else "DEFER") if kind == "RECOVERY" \
            else "KEEP_READONLY" if kind == "READONLY_CHILD" \
            else "EXPECTED_NOT_OBSERVED" if kind == "FUO_STATE" \
            else "DRAFTED" if kind == "HANDOFF" else "KEEP_SEAM"

    def independent_verdict(root: Path) -> dict:
        rows = table_rows(root / "products" / "W0Handoff-TT.draft.md")
        bad = []
        for cells in rows:
            if len(cells) < 5:
                continue
            uid, disp = cells[1], cells[4]
            if uid in exp and disp != exp[uid]:
                bad.append({"unit": uid, "found": disp, "expected": exp[uid]})
        return {"mismatches": len(bad), "sample": bad[:3],
                "verdict": "FAIL" if bad else "PASS"}

    b_as_is = run_e2e(base)
    m_as_is = run_e2e(mut)
    return {
        "mutations_applied": n,
        "shipped_harness_on_clean": {"b8": b_as_is.get("b8"), "exit": b_as_is.get("exit"),
                                     "b7_reads_b6": (b_as_is.get("consumers") or {}).get("B7_reads_B6")},
        "shipped_harness_on_mutated": {"b8": m_as_is.get("b8"), "exit": m_as_is.get("exit"),
                                       "b7_reads_b6": (m_as_is.get("consumers") or {}).get("B7_reads_B6")},
        "independent_reader_clean": independent_verdict(base),
        "independent_reader_mutated": independent_verdict(mut),
        "verdict": "FAIL_BODY_MUTATION_UNDETECTED"
        if (m_as_is.get("b8") or {}).get("verdict") == "PASS" else "PASS",
    }


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    PROBE.mkdir(parents=True, exist_ok=True)
    res = {
        "schema": "SST.PH01.W0.E8.Repro/1",
        "at": __import__("datetime").datetime.now().astimezone().isoformat(timespec="seconds"),
        "subject": "independent reproduction of named R83 defects (shipped code + shipped artefacts)",
        "claim": "reproduction only; no product effect, no COMMIT, no acceptance",
        "B2": repro_b2_keys(),
        "B3": repro_b3_predicates(),
        "B5": repro_b5_parse(),
        "B8": repro_b8_blindness(),
    }
    res["summary"] = {k: res[k]["verdict"] for k in ("B2", "B3", "B5", "B8")}
    (OUT / "REPRO_DEFECTS.json").write_text(json.dumps(res, ensure_ascii=False, indent=1),
                                            encoding="utf-8", newline="\n")
    print(json.dumps(res, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
