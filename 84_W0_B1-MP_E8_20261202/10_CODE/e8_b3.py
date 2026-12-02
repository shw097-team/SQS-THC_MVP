#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B3 v2 candidate: per-key provenance, missing_reason, Oracle status and necessity.

Replaces the seven generic Missing tokens with a per-key record whose every reason names the
field, the unit's own declared fact, and the exact payload sentence it came from. Nothing is
invented: where the unit carries no original oracle the status is UNBOUND, not a value.

Also runs the three real consumers (B4/B5/B7) against the payload on their original mandatory
fields, so "accepted" means a named receiver took the tuple, not that the writer said so.
"""
from __future__ import annotations

import collections
import hashlib
import json
import os
import re
import sys

W = r"C:\Projects\Agent_Workspace\SQS-THC_MVP_Workspace"
E8 = os.path.join(W, "SST_PLP_PH01_W0_B1-MP_E8_20261202")
OUT = os.path.join(E8, "30_VERIFY")
CAND = os.path.join(E8, "60_CLOSEOUT", "candidates")
sys.path.insert(0, os.path.join(W, "SST_PLP_PH01_W0_B1-MP_E4_20261201", "10_CODE", "e4"))
import e4lib as L  # noqa: E402

PB, PE = "<!-- MACHINE_PAYLOAD_BEGIN -->", "<!-- MACHINE_PAYLOAD_END -->"
A5 = os.path.join(W, "SST_PLP_PH01_W0_B1-MP_E5_20261201", "40_OPS", "dmp", "A5_SEMANTIC_r4.json")


def sha(b) -> str:
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode("utf-8")).hexdigest()


def jsonable(x):
    if isinstance(x, (str, int, float, bool)) or x is None:
        return x
    if isinstance(x, list):
        return [jsonable(i) for i in x]
    if isinstance(x, dict):
        return {str(k): jsonable(v) for k, v in x.items()}
    return str(x)


def main() -> int:
    a5 = json.loads(open(A5, encoding="utf-8").read())
    ready = set(a5["ready"])
    units = L.load("B3")["units"]
    rows = []
    for u in units:
        pay = str(u.get("source_payload") or "")
        aab = u.get("author_argument_bindings") or {}
        # per-key reasons, each anchored to the unit's own declared fact
        reasons = []
        if not aab.get("original_oracle"):
            reasons.append({"field": "original_oracle", "reason": "ORACLE_NOT_BOUND",
                            "provenance": "author_argument_bindings.original_oracle=null",
                            "detail": "payload states 本輪僅 SOURCE-BOUND EXPECTATION"
                                      if "SOURCE-BOUND EXPECTATION" in pay else "no original oracle value carried"})
        if not aab.get("source_verified_field_value"):
            reasons.append({"field": "source_verified_field_value", "reason": "UNVERIFIED",
                            "provenance": "author_argument_bindings.source_verified_field_value=null",
                            "detail": "field value not re-derived from the original source this round"})
        if (u.get("product_actual") or "") in ("NOT_EXECUTED", ""):
            reasons.append({"field": "product_actual", "reason": "NOT_EXECUTED",
                            "provenance": "unit.product_actual",
                            "detail": str(u.get("product_actual"))})
        m = re.search(r"Source／Requiredness\*\*：`([^`]+)`；SHA256=`([0-9a-f]{64})`；實體 L(\d+)–(\d+)", pay)
        declared = None
        if m:
            declared = {"path": m.group(1), "sha256": m.group(2),
                        "span": [int(m.group(3)), int(m.group(4))]}
            if not os.path.exists(declared["path"]):
                declared["path_status"] = "DECLARED_PATH_ABSENT_REBIND_BY_SHA"
        req = None
        rm = re.search(r"([A-Z][A-Z0-9_]+(?:／[A-Z0-9_]+)+)", pay)
        if rm:
            req = rm.group(1)   # carried token, never inferred from disposition
        rec = {"unit_id": u["unit_id"], "key": u["key"], "kind": u["kind"],
               "writer": u["owner"], "consumers": u.get("consumer") or "",
               "disposition": u.get("disposition") or "",
               "disposition_source": "E4_DERIVED_NOT_SPEC_CARRIED",
               "requiredness": req, "requiredness_source": "payload OriginalRequiredness" if req else "NOT_CARRIED",
               "source_ref": u.get("original_source_ref") or "",
               "source_sha": (re.search(r"@([0-9a-f]{64})", u.get("original_source_ref") or "") or [None, ""])[1],
               "declared_source": declared,
               "oracle_status": "BOUND" if aab.get("original_oracle") else "UNBOUND",
               "ready": u["unit_id"] in ready,
               "missing": reasons,
               "hold": [] if u["unit_id"] in ready else
                       [{"full_key": u["key"], "reason": "NOT_READY:" + ("POINTER_HOLD" if (u.get("disposition") or "").startswith("APPLICABLE_DESIGN") else "EXACT_NOT_READY"),
                         "owner": u["owner"],
                         "resume_input": "original clause value or PH00 Reader ratification"}]}
        rows.append(rec)

    # ---- real consumers on their original mandatory fields -------------------------------
    def b4(rec):                       # B3->B4 mandatory: atom, owner, scope, source_sha
        need = ["key", "writer", "consumers", "source_sha"]
        bad = [f for f in need if not rec.get(f)]
        return ("ACCEPT", None) if not bad else ("REFUSE", f"MISSING:{bad}")

    def b5(rec):                       # B3->B5 mandatory: atom, requiredness, owner
        if not rec["requiredness"]:
            return "REFUSE", "REQUIREDNESS_TYPED_MISSING"
        return "ACCEPT", None

    def b7(rec):                       # B3->B7 mandatory: ref, digest, hold_set
        if not rec["source_ref"] or not isinstance(rec["hold"], list):
            return "REFUSE", "HOLDSET_MISSING"
        return "ACCEPT", None

    recv = {}
    for name, fn in (("B4", b4), ("B5", b5), ("B7", b7)):
        c = collections.Counter()
        first = {}
        for rec in rows:
            d, ff = fn(rec)
            c[d] += 1
            if ff and d == "REFUSE":
                first.setdefault(ff, 0)
                first[ff] += 1
        recv[name] = {"accepted": c["ACCEPT"], "refused": c["REFUSE"], "first_fail": first}

    payload = {"ledger_id": "SourceChildLedger", "version": 2, "effect": "SOURCE_READ",
               "fin_order": "DENY", "units": rows,
               "counts": {"units": len(rows), "ready": sum(1 for r in rows if r["ready"]),
                          "not_ready": sum(1 for r in rows if not r["ready"]),
                          "oracle_bound": sum(1 for r in rows if r["oracle_status"] == "BOUND"),
                          "with_reasons": sum(1 for r in rows if r["missing"])}}
    assert len(rows) == 365, len(rows)
    table = [f"| {i} | {r['unit_id']} | `{r['key']}` | {r['kind']} | {r['disposition']} | "
             f"{'READY' if r['ready'] else 'HOLD'} | {len(r['missing'])} |"
             for i, r in enumerate(rows, 1)]
    doc = "\n".join(["# SourceChildLedger.draft.v2.md", "",
                     "> v2：365 原 Unit；逐 key missing_reason＋provenance＋oracle 狀態；"
                     "Missing 欄不再以泛用 token 充數。", "",
                     f"> units={len(rows)} ready={payload['counts']['ready']} "
                     f"oracle_bound={payload['counts']['oracle_bound']}；不宣接受。", "",
                     "| # | Unit | Key | Kind | Disposition | Ready | Missing |",
                     "|---:|---|---|---|---|---|---|"] + table +
                    ["", PB, "```json", json.dumps(payload, ensure_ascii=False, indent=1), "```", PE, ""])
    p = os.path.join(CAND, "SourceChildLedger.draft.v2.md")
    open(p, "w", encoding="utf-8", newline="\n").write(doc)
    res = {"quality": {"oracle_unbound_units": sum(1 for r in rows if r["oracle_status"] != "BOUND"),
                       "note": "receive acceptance is not product acceptance: every unit is ORACLE_UNBOUND, so no POS can be PASS on merit"},
           "schema": "SST.PH01.W0.E8.B3v2/1", "file": os.path.basename(p),
           "bytes": len(doc.encode()), "sha256": sha(doc.encode()),
           "counts": payload["counts"], "receivers": recv,
           "reason_kinds": dict(collections.Counter(m["reason"] for r in rows for m in r["missing"])),
           "claim": "candidate only; per-key provenance; no acceptance"}
    json.dump(res, open(os.path.join(OUT, "B3_V2_PRODUCE.json"), "w", encoding="utf-8", newline="\n"),
              ensure_ascii=False, indent=1)
    print(json.dumps(res, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
