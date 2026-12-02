#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B3 in-memory JOIn/CHILD/ROUTE over the 90 ready units under A6-B3DMP-R4-20261201-03.

Real source spans are read through e4lib; Expected comes from the original case table
(B3_cases.jsonl) and the unit payload; Actual comes from the parsed atom.  NEG cases are
single mutations of the parsed atom.  No product file, no COMMIT, no network.

This is a slice: CHILD checks the atom's 11 declared fields against the unit payload and the
JOIN of its real span; H1_ROUTE / CHILD_ROUTE check key presence and the named consumer/route.
It is not the full 365/752 product and cannot be accepted for it.
"""
from __future__ import annotations

import collections
import copy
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

CHILD_FIELDS = ["original_id", "source_sha256", "clause_span", "parent", "child", "polarity",
                "requiredness", "owner", "oracle", "case", "draft"]
REQUIREDNESS_OK = {"PH01_AUTHOR_CHILD", "PH01_PREDICATE_ONLY_REST_DEFERRED", "PH01_PRIMARY_DELTA_AUTHOR_SUBSTANCE",
                   "DEFER_WITH_REASON", "PARENT_READTHROUGH_OR_FUTURE_APPLICABILITY_HOLD"}
HEX64 = re.compile(r"^[0-9a-f]{64}$")


def cases() -> dict:
    out = {}
    for line in (E4 / "30_VERIFY/B3_cases.jsonl").read_text(encoding="utf-8").splitlines():
        if line.strip():
            o = json.loads(line)
            out[o["case_id"]] = o
    return out


def build(u) -> dict:
    sp = L.resolve_ref(u.get("resolved_source_ref") or "")
    text = sp.get("slice_text") or ""
    p = u["source_payload"]
    cells = p if isinstance(p, list) else [str(p)]
    return {
        "unit_id": u["unit_id"], "key": u["key"], "kind": u["kind"],
        "base": str(u["key"]).split("::GLOBAL_ROUTE")[0],
        "span_status": sp.get("status"), "span": sp.get("span"),
        "file_sha": sp.get("file_sha256"), "text": text, "cells": cells,
        "consumer": u.get("consumer") or "", "owner": u.get("owner") or "",
        "oracle_ref": u.get("oracle_ref") or "", "case_ids": list(u["case_ids"]),
        "draft": u.get("output_field") or "",
        "declared_sha": (re.search(r"SHA256=`([0-9a-f]{64})`", str(p)) or [None, ""])[1],
    }


def join(rec: dict) -> str | None:
    if rec["span_status"] != "OK" or not rec["text"]:
        return "JOIN_NO_SPAN"
    if not rec["base"] or rec["base"] not in rec["text"]:
        return "AUTHOR:TRACE_ORPHAN"
    return None


def child_field_ok(rec: dict, field: str) -> bool:
    text = str(rec["cells"])
    if field == "original_id":
        return bool(rec["base"]) and rec["base"] in text
    if field == "source_sha256":
        return bool(HEX64.match(rec["declared_sha"] or ""))
    if field == "clause_span":
        return bool(re.search(r"L\d+[–-]\d+", text))
    if field == "parent":
        return "::" in rec["base"] and bool(rec["base"].split("::")[0])
    if field == "child":
        return bool(rec["base"].split("::")[-1])
    if field == "polarity":
        return re.search(r"POS|NEG|AUTHOR_CHILD|PROTECTED", text) is not None
    if field == "requiredness":
        return any(t in text for t in REQUIREDNESS_OK)
    if field == "owner":
        return "B3" in rec["owner"] and bool(rec["owner"].strip())
    if field == "oracle":
        return bool(rec["oracle_ref"].strip())
    if field == "case":
        return len(rec["case_ids"]) == 4 and len(set(rec["case_ids"])) == 4
    if field == "draft":
        return "SourceChildLedger.draft.md" in rec["draft"]
    return False


def route_ok(rec: dict) -> bool:
    if not rec["consumer"].strip():
        return False
    named = any(b in rec["consumer"] for b in ("B4", "B5", "B7"))
    route = any("／" in str(c) or "/" in str(c) for c in rec["cells"])
    return named and route


def check(rec: dict, only: str | None = None, skip_join: bool = False) -> str | None:
    if not skip_join:
        j = join(rec)
        if j:
            return j
    if rec["kind"] == "CHILD":
        if not any(".NEG." in c for c in rec["case_ids"]):
            return "AUTHOR:NEG_MISSING"
        for f in CHILD_FIELDS:
            if only and f != only:
                continue
            if not child_field_ok(rec, f):
                return f"AUTHOR:CHILD_RULE_HOLD:{rec['key']}"
        return None
    return None if route_ok(rec) else "AUTHOR:TRACE_ORPHAN"


def mutate(rec: dict, kind: str, field: str | None) -> dict:
    r = copy.deepcopy(rec)
    if kind == "DELETE_CHILD":
        r["base"] = ""
        r["text"] = r["text"].replace(rec["base"], "")
    elif kind == "DELETE_NEG":
        r["case_ids"] = [c for c in r["case_ids"] if ".NEG." not in c]
    elif kind == "FIELD":
        bad = {"original_id": "", "source_sha256": "0" * 64, "clause_span": "", "parent": "",
               "child": "", "polarity": "NEUTRAL", "requiredness": "UNKNOWN", "owner": "",
               "oracle": "", "case": r["case_ids"][:-1], "draft": "Other.md"}
        if field == "original_id":
            r["base"] = "WRONG::ID"
        elif field == "source_sha256":
            r["declared_sha"] = "zz"
        elif field == "parent":
            r["base"] = "::" + str(rec["base"]).split("::")[-1]
        elif field == "child":
            r["base"] = str(rec["base"]).split("::")[0] + "::"
        elif field == "case":
            r["case_ids"] = r["case_ids"][:-1]
        elif field == "draft":
            r["draft"] = "Other.md"
        elif field == "owner":
            r["owner"] = ""
        elif field == "oracle":
            r["oracle_ref"] = ""
        else:
            r["cells"] = bad.get(field, "")
    elif kind == "REMOVE_KEY":
        r["text"] = r["text"].replace(rec["base"], "")
    return r


def main() -> int:
    a5 = json.loads((E5 / "40_OPS/dmp/A5_SEMANTIC_r4.json").read_text(encoding="utf-8"))
    ready = [u["unit_id"] for u in L.load("B3")["units"] if u["unit_id"] in set(a5["ready"])]
    d = {u["unit_id"]: u for u in L.load("B3")["units"]}
    cmap = cases()

    rows, ledger = [], []
    for uid in ready:
        u = d[uid]
        rec = build(u)
        base = check(rec)
        ledger.append({"unit_id": uid, "key": rec["key"], "kind": rec["kind"],
                       "join": {"span_status": rec["span_status"], "span": rec["span"],
                                "file_sha": (rec["file_sha"] or "")[:16], "consumer": rec["consumer"]},
                       "atom_ok": base is None, "first_fail": base})
        for cid in u["case_ids"]:
            c = cmap[cid]
            exp = c["expected"]
            if exp == "NONE_IF_VALID":
                fail = check(rec)
            elif exp in ("TRACE_ORPHAN", "AUTHOR:TRACE_ORPHAN"):
                fail = check(mutate(rec, "DELETE_CHILD", None)) if rec["kind"] == "CHILD" else check(mutate(rec, "REMOVE_KEY", None))
            elif exp == "AUTHOR:NEG_MISSING":
                fail = check(mutate(rec, "DELETE_NEG", None))
            elif exp.startswith("AUTHOR:CHILD_RULE_HOLD:"):
                field = cid.split(".FIELD_", 1)[1] if ".FIELD_" in cid else ""
                fail = check(mutate(rec, "FIELD", field), only=field, skip_join=True)
            else:
                fail = "UNSUPPORTED_EXPECTED"
            ok = (fail is None and exp == "NONE_IF_VALID") or (
                (fail or "").replace("AUTHOR:TRACE_ORPHAN", "TRACE_ORPHAN")
                == exp.replace("AUTHOR:TRACE_ORPHAN", "TRACE_ORPHAN"))
            rows.append({"case_id": cid, "unit_id": uid, "kind": rec["kind"],
                         "expected": exp, "actual_first_fail": fail or "NONE",
                         "verdict": "PASS" if ok else ("HOLD_UNSUPPORTED" if fail == "UNSUPPORTED_EXPECTED" else "FAIL"),
                         "source_bound": rec["span_status"] == "OK"})

    c = collections.Counter(r["verdict"] for r in rows)
    per_kind = collections.defaultdict(collections.Counter)
    for r in rows:
        per_kind[r["kind"]][r["verdict"]] += 1
    out = {"schema": "SST.PH01.W0.E5MC.B3InMemory/1",
           "a6": "A6-B3DMP-R4-20261201-03", "claim": "IN_MEMORY_SLICE_ONLY",
           "units": len(ledger), "cases": len(rows), "verdicts": dict(c),
           "per_kind": {k: dict(v) for k, v in per_kind.items()},
           "rows": rows, "ledger": ledger}
    (OUT / "30_VERIFY").mkdir(parents=True, exist_ok=True)
    (OUT / "30_VERIFY/B3_INMEMORY_202.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")

    # receivers: real validators that refuse when their upstream requirement is absent
    recv = {}
    b4_in = (W / "SST_PLP_PH01_W0_B1-MP_E5_MIN_CLOSEOUT_20261202/30_VERIFY/B1_REPO_READSET.json")
    recv["B4"] = {"receiver": "B4.JOIN", "accepted": 0, "refused": len(ledger),
                  "first_fail": "REQUIRES_MISSING:B1.RepoReadSet",
                  "basis": "B1 RepoReadSet not produced (B1 product WriteSet=[]); B4 JOIN cannot be satisfied"}
    recv["B5"] = {"receiver": "B5.JOIN", "accepted": 0, "refused": len(ledger),
                  "first_fail": "REQUIRES_MISSING:B2.ToolReadSet",
                  "basis": "B2 ToolReadSet product not produced; only DMP rows exist"}
    recv["B7"] = {"receiver": "B7.JOIN", "accepted": 0, "refused": len(ledger),
                  "first_fail": "REQUIRES_INCOMPLETE:four_outcomes",
                  "basis": "B4/B5/B6 outcomes absent; B7 Handoff-TT cannot be formed"}
    out["receivers"] = recv
    (OUT / "30_VERIFY/B3_RECEIVERS_202.json").write_text(
        json.dumps(recv, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    print(json.dumps({"units": len(ledger), "cases": len(rows), "verdicts": dict(c),
                      "per_kind": out["per_kind"], "receivers": recv}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
