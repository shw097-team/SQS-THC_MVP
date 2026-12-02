#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B2.RETURN: real ToolReadSet/1 over all 1,465 B2 units.

1,385 Q rows keep their carrier source_row; 80 non-Q rows carry the adopted typed
DOCUMENT_SPAN locator (spec sha vs parent sha kept separate).  Missing values stay in
`missing` with a named reason; nothing is guessed.  WriteSet=[], no COMMIT.
"""
from __future__ import annotations

import collections
import json
import re
import sys
from pathlib import Path

W = Path(r"~/SQS-THC_MVP_Workspace")
E4 = W / "SST_PLP_PH01_W0_B1-MP_E4_20261201"
E5 = W / "SST_PLP_PH01_W0_B1-MP_E5_20261201"
OUT = W / "SST_PLP_PH01_W0_B1-MP_E5_MIN_CLOSEOUT_20261202"
sys.path.insert(0, str(E4 / "10_CODE" / "e4"))
import e4lib as L  # noqa: E402
from jsonschema import Draft202012Validator  # noqa: E402

SPEC_SHA = L.PINS["B2"]
QUAL = None


def norm(s) -> str:
    return str(s).replace("`", "").replace("**", "").replace("\\", "").strip()


def qual_map() -> dict:
    sys.path.insert(0, str(E5 / "10_CODE" / "e5"))
    import dmp_r1
    return dmp_r1.QUAL


def qual(cell, table) -> tuple[str, str]:
    """Return (original token, PH01 class or ''). The original token is authoritative."""
    tok = norm(cell).split("（")[0].split(" / ")[0].strip()
    q = table.get(tok)
    return tok, (q[1] if q else "")


def locator(ref: str) -> dict | None:
    m = L.REF_RE.match(ref or "")
    if not m:
        return None
    return {"kind": "DOCUMENT_SPAN", "source_sha256": m["sha"],
            "start_line": int(m["a"]), "end_line": int(m["b"])}


def main() -> int:
    table = qual_map()
    units = L.load("B2")["units"]
    entries = []
    for u in units:
        key, kind, p = u["key"], u["kind"], u["source_payload"]
        cells = p if isinstance(p, list) else [str(p)]
        missing = []
        md = {}
        if kind == "Q_SOURCE_ROW":
            m = re.search(r"::ROW=(\d+)$", key)
            if not m:
                missing.append({"field": "source_row", "reason": "ABSENT"})
                row = None
            else:
                row = int(m.group(1))
            tok, cls = qual(cells[2], table)
            md = {"project": norm(cells[1]), "need": norm(cells[3])[:120],
                  "wave": norm(cells[4])[:80], "consumer": norm(cells[5])[:80],
                  "status": norm(cells[6])[:120]}
            ent = {"tool_key": key.split("::ROW=")[0], "kind": kind, "requiredness": tok,
                   "requiredness_class": cls,
                   "requiredness_basis": f"carrier cell '{tok}'", "source_row": row,
                   "metadata": md, "missing": missing, "unit_id": u["unit_id"]}
        else:
            loc = locator(u.get("original_source_ref") or "")
            if loc is None:
                missing.append({"field": "source_locator", "reason": "UNVERIFIED"})
            if kind == "HARD":
                tok, cls = qual(str(cells[1]).split("/")[-1], table)
            elif kind == "E00_TECH":
                tok, cls = qual(cells[2], table)
            else:  # TECH_ROUTE
                tok, cls = "", ""
                missing.append({"field": "requiredness", "reason": "UNVERIFIED"})
            md = {"display": norm(cells[1])[:120] if kind != "HARD" else norm(cells[0])[:120]}
            ent = {"tool_key": key, "kind": kind, "requiredness": tok,
                   "requiredness_class": cls,
                   "requiredness_basis": f"carrier cell '{tok}'", "source_row": None,
                   "source_locator": loc, "spec_sha256": SPEC_SHA,
                   "metadata": md, "missing": missing, "unit_id": u["unit_id"]}
        if (not tok or tok.upper() == "UNKNOWN") and not any(x["field"] == "requiredness" for x in missing):
            missing.append({"field": "requiredness", "reason": "UNVERIFIED"})
        entries.append(ent)

    schema = {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "type": "object", "additionalProperties": False,
        "required": ["wire_version", "subject", "spec_sha256", "entries", "write_set"],
        "properties": {
            "wire_version": {"const": "SST.B2.ToolReadSet/1"},
            "subject": {"type": "object"},
            "spec_sha256": {"type": "string", "pattern": "^[0-9a-f]{64}$"},
            "write_set": {"const": []},
            "entries": {"type": "array", "minItems": 1, "items": {
                "type": "object", "additionalProperties": False,
                "required": ["tool_key", "kind", "requiredness", "missing", "metadata"],
                "properties": {
                    "tool_key": {"type": "string", "minLength": 1},
                    "kind": {"type": "string"},
                    "requiredness": {"type": "string"},
                    "requiredness_class": {"type": "string"},
                    "requiredness_basis": {"type": "string"},
                    "source_row": {"type": ["integer", "null"], "minimum": 1},
                    "source_locator": {"type": ["object", "null"]},
                    "spec_sha256": {"type": "string"},
                    "metadata": {"type": "object"},
                    "missing": {"type": "array"},
                    "unit_id": {"type": "string"},
                }}},
        },
    }
    env = {"wire_version": "SST.B2.ToolReadSet/1",
           "subject": {"project": "SST_PLP_PH01", "wave": "W0", "mp": "B1-MP", "bid": 2},
           "spec_sha256": SPEC_SHA, "write_set": [], "entries": entries}
    Draft202012Validator.check_schema(schema)
    errs = sorted(Draft202012Validator(schema).iter_errors(env), key=lambda e: list(e.path))
    if errs:
        print(json.dumps({"schema_errors": len(errs), "first": errs[0].message}, ensure_ascii=False))
        return 3

    # receivers: presence of each mandatory field; no value guessing
    def ok3(e):  # B2->B3
        return bool(e["tool_key"]) and (e.get("source_row") is not None or e.get("source_locator")) \
            and bool(e["requiredness"])

    def ok5(e):  # B2->B5
        return ok3(e) and "metadata" in e and "missing" in e

    r3 = collections.Counter("ACCEPT" if ok3(e) else "REFUSE" for e in entries)
    r5 = collections.Counter("ACCEPT" if ok5(e) else "REFUSE" for e in entries)
    by_kind = collections.Counter(e["kind"] for e in entries)
    miss = collections.Counter(x["field"] for e in entries for x in e["missing"])
    out = {"schema": "SST.PH01.W0.B2.RETURN/1", "envelope": env,
           "counts": {"total": len(entries), "by_kind": dict(by_kind),
                      "q_rows": by_kind.get("Q_SOURCE_ROW", 0),
                      "non_q": len(entries) - by_kind.get("Q_SOURCE_ROW", 0),
                      "with_row": sum(1 for e in entries if e.get("source_row") is not None),
                      "with_locator": sum(1 for e in entries if e.get("source_locator")),
                      "missing_fields": dict(miss)},
           "receivers": {"B3": dict(r3), "B5": dict(r5)},
           "claim": "real ToolReadSet; UNKNOWN requiredness stays missing; no COMMIT"}
    (OUT / "30_VERIFY").mkdir(parents=True, exist_ok=True)
    (OUT / "30_VERIFY/B2_TOOLREADSET.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    print(json.dumps({"counts": out["counts"], "receivers": out["receivers"]}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
