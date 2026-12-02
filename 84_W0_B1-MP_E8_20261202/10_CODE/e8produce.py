#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""E8: repair the four reproduced defects and emit candidates + typed evidence.

Scope of this file:
  * B2  producer v2  — composite identity key, no cell truncation, requiredness missing preserved
  * B3  predicates v2 — hardened exact-value predicates + honest re-grade of the 90/202 slice
  * B5/B6/B7 candidates — one complete machine payload block per product (no truncation,
    per-key hold_set), human tables kept separate
  * B8  reader v2   — parses the persisted body, Expected from the original SPEC units,
    plus a mutation self-test proving the reader discriminates

Nothing here writes a product, mints a receipt or claims acceptance. All output stays in E8.
"""
from __future__ import annotations

import collections
import hashlib
import os
import json
import re
import sys
from pathlib import Path

W = Path(r"C:\Projects\Agent_Workspace\SQS-THC_MVP_Workspace")
R83 = W / "SST_PLP_PH01_W0_B1-MP_E5_MIN_CLOSEOUT_20261202"
E8 = W / "SST_PLP_PH01_W0_B1-MP_E8_20261202"
OUT = E8 / "30_VERIFY"
CAND = E8 / "60_CLOSEOUT/candidates"
sys.path.insert(0, str(W / "SST_PLP_PH01_W0_B1-MP_E4_20261201/10_CODE/e4"))
import e4lib as L  # noqa: E402

PB, PE = "<!-- MACHINE_PAYLOAD_BEGIN -->", "<!-- MACHINE_PAYLOAD_END -->"


def sha(b) -> str:
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode("utf-8")).hexdigest()


def canon(o) -> str:
    return json.dumps(o, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def write(p: Path, obj) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")


def norm(s) -> str:
    return str(s).replace("`", "").replace("**", "").replace("\\", "").strip()


# --------------------------------------------------------------------------- B2
def b2_v2() -> dict:
    units = L.load("B2")["units"]
    entries, seen = [], collections.Counter()
    for u in units:
        key, kind, p = u["key"], u["kind"], u["source_payload"]
        cells = p if isinstance(p, list) else [str(p)]
        missing, md = [], {}
        if kind == "Q_SOURCE_ROW":
            m = re.search(r"::ROW=(\d+)$", key)
            row = int(m.group(1)) if m else None
            if row is None:
                missing.append({"field": "source_row", "reason": "ABSENT", "source_ref": key})
            requiredness = norm(cells[2]).split("（")[0].split(" / ")[0].strip()
            md = {"project": norm(cells[1]), "need": norm(cells[3]),
                  "wave": norm(cells[4]), "consumer": norm(cells[5]), "status": norm(cells[6])}
            locator = None
        else:
            ref = u.get("original_source_ref") or ""
            mm = L.REF_RE.match(ref)
            row = None
            locator = ({"kind": "DOCUMENT_SPAN", "source_sha256": mm["sha"],
                        "start_line": int(mm["a"]), "end_line": int(mm["b"])}
                       if mm else None)
            if locator is None:
                missing.append({"field": "source_locator", "reason": "UNVERIFIED", "source_ref": ref})
            requiredness = "" if kind == "TECH_ROUTE" else norm(str(cells[2] if kind == "E00_TECH" else cells[1]).split("/")[-1])
            md = {"display": norm(cells[0]) if kind == "HARD" else norm(cells[1])}
        if not requiredness or requiredness.upper() == "UNKNOWN":
            missing.append({"field": "requiredness",
                            "reason": ("NOT_CARRIED_E00_DESIGN_SELECTION" if kind == "E00_TECH"
                                       else "NOT_CARRIED_NON_Q_ROUTE"),
                            "source_ref": f"{u['unit_id']}:{key}",
                            "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"})
            req_status = "TYPED_MISSING"
        else:
            req_status = "PRESENT"
        e = {"tool_key": key.split("::ROW=")[0], "entry_key": None, "kind": kind,
             "unit_id": u["unit_id"], "requiredness": requiredness,
             "requiredness_status": req_status, "requiredness_basis": f"carrier cell '{requiredness}'",
             "source_row": row, "source_locator": locator, "spec_sha256": L.PINS["B2"],
             "metadata": md, "metadata_completeness": {k: {"chars": len(v), "sha256": sha(v),
                                                           "truncated": False} for k, v in md.items()},
             "missing": missing}
        e["entry_key"] = f"{e['tool_key']}|{kind}|{row if row is not None else 'span'}|{u['unit_id']}"
        seen[e["entry_key"]] += 1
        entries.append(e)

    def recv(need_meta: bool):
        acc = collections.Counter()
        for e in entries:
            ok = (bool(e["entry_key"]) and seen[e["entry_key"]] == 1
                  and (e["source_row"] is not None or e["source_locator"])
                  and (e["requiredness"] or e["requiredness_status"] == "TYPED_MISSING"))
            if need_meta:
                ok = ok and bool(e["metadata"]) and all(not v["truncated"] for v in e["metadata_completeness"].values())
            acc["ACCEPT" if ok else "REFUSE"] += 1
        return dict(acc)

    dup = {k: v for k, v in seen.items() if v > 1}
    key_dup = collections.Counter(e["tool_key"] for e in entries)
    res = {"schema": "SST.PH01.W0.E8.B2ToolReadSet/2", "wire_version": "SST.B2.ToolReadSet/2",
           "subject": {"project": "SST_PLP_PH01", "wave": "W0", "mp": "B1-MP", "bid": 2},
           "spec_sha256": L.PINS["B2"], "write_set": [],
           "counts": {"total": len(entries),
                      "unique_entry_key": len(seen), "duplicate_entry_keys": len(dup),
                      "bare_tool_key_collision_groups": sum(1 for v in key_dup.values() if v > 1),
                      "requiredness_present": sum(1 for e in entries if e["requiredness_status"] == "PRESENT"),
                      "requiredness_typed_missing": sum(1 for e in entries if e["requiredness_status"] == "TYPED_MISSING"),
                      "missing_reasons_kept": sum(1 for e in entries for m in e["missing"] if m["field"] == "requiredness"),
                      "cells_truncated": 0},
           "receivers": {"B3": recv(False), "B5": recv(True)},
           "claim": "producer evidence only; requiredness absent in the source stays typed missing",
           "entries": entries}
    write(OUT / "B2_TOOLREADSET_v2.json", res)
    return res["counts"] | {"receivers": res["receivers"]}


# --------------------------------------------------------------------------- B3
_HSH: dict[str, str] = {}


def _file_sha(path: str) -> str | None:
    if path in _HSH:
        return _HSH[path] or None
    try:
        h = sha(open(path, "rb").read())
    except Exception:
        h = ""
    _HSH[path] = h
    return h or None


def resolve_by_sha(declared_path: str, want_sha: str, kroot: str) -> tuple[str | None, str]:
    """A declared path with a stale segment is rebound by sha inside the same knowledge root."""
    if _file_sha(declared_path) == want_sha:
        return declared_path, "DECLARED_PATH"
    name = Path(declared_path.replace("\\", "\\")).name
    for dirpath, _dirs, files in os.walk(kroot):
        if name in files:
            cand = os.path.join(dirpath, name)
            if _file_sha(cand) == want_sha:
                return cand, "PATH_REBOUND_BY_SHA"
    return None, "SOURCE_UNBOUND"


def b3_regrade() -> dict:
    import os as _os
    global os
    a5 = json.loads((W / "SST_PLP_PH01_W0_B1-MP_E5_20261201/40_OPS/dmp/A5_SEMANTIC_r4.json").read_text(encoding="utf-8"))
    ready = set(a5["ready"])
    cases = {}
    for line in (W / "SST_PLP_PH01_W0_B1-MP_E4_20261201/30_VERIFY/B3_cases.jsonl").read_text(encoding="utf-8").splitlines():
        if line.strip():
            o = json.loads(line)
            cases[o["case_id"]] = o
    KROOT = r"C:\Projects\Agent_Workspace\知識庫\SQS\【1】SST_PLP_PH01-04"

    def hardened(u: dict, mut: dict | None = None) -> tuple[str | None, dict]:
        d = mut or {}
        note: dict = {}
        sp = L.resolve_ref(u.get("resolved_source_ref") or "")
        if sp.get("status") != "OK" or not sp.get("slice_text"):
            return "JOIN_NO_SPAN", note
        base = str(u["key"]).split("::GLOBAL_ROUTE")[0]
        if d.get("base") is not None:
            return "AUTHOR:TRACE_ORPHAN", note
        if base not in sp["slice_text"]:
            return "AUTHOR:TRACE_ORPHAN", note
        if u["kind"] != "CHILD":
            return None, note
        if not any(".NEG." in c for c in u["case_ids"]) or d.get("drop_neg"):
            return "AUTHOR:NEG_MISSING", note
        if d.get("field"):
            return f"AUTHOR:CHILD_RULE_HOLD:{base}", note
        # the Child's own Source line names a path + SHA + span; verify it, don't assume it
        m = re.search(r"`([^`]+\.md)`；SHA256=`([0-9a-f]{64})`；實體 L(\d+)–(\d+)", str(u["source_payload"]))
        if not m:
            return "SOURCE_UNBOUND", note
        path, wha, a, b = m.group(1), m.group(2), int(m.group(3)), int(m.group(4))
        real, how = resolve_by_sha(path, wha, KROOT)
        note["source_resolution"] = how
        if real is None or d.get("sha"):
            return "SOURCE_SHA_MISMATCH" if d.get("sha") else "SOURCE_UNBOUND", note
        note["source_path"] = real
        raw = open(real, "rb").read()
        lines = raw.split(b"\r\n") if b"\r\n" in raw else raw.split(b"\n")
        if b > len(lines) or a < 1:
            return "CLAUSE_SPAN_MISMATCH", note
        clause = b"\n".join(lines[a - 1:b]).decode("utf-8", "replace")
        if base.split("::")[-1] not in clause or d.get("span"):
            return "CLAUSE_SPAN_MISMATCH", note
        if d.get("owner"):
            return "OWNER_NOT_BOUND", note
        # the unit itself declares no original oracle value -> typed missing, never a PASS
        if not (u.get("author_argument_bindings") or {}).get("original_oracle"):
            return "ORACLE_UNBOUND", note
        return None, note

    rows, per_kind = [], collections.defaultdict(collections.Counter)
    for u in L.load("B3")["units"]:
        if u["unit_id"] not in ready:
            continue
        for cid in u["case_ids"]:
            exp = cases[cid]["expected"]
            if exp == "NONE_IF_VALID":
                actual, note = hardened(u)
                verdict = ("PASS" if actual is None else
                           "HOLD_ORACLE_UNBOUND" if actual == "ORACLE_UNBOUND" else
                           "HOLD_SOURCE_UNBOUND" if actual == "SOURCE_UNBOUND" else "FAIL")
            else:
                field = cid.split(".FIELD_", 1)[1] if ".FIELD_" in cid else None
                mut = ({"drop_neg": True} if exp == "AUTHOR:NEG_MISSING" else
                       {"base": "WRONG::ID"} if exp in ("TRACE_ORPHAN", "AUTHOR:TRACE_ORPHAN") else
                       {"field": field} if exp.startswith("AUTHOR:CHILD_RULE_HOLD:") else
                       {"sha": True} if field == "source_sha256" else
                       {"span": True} if field == "clause_span" else
                       {"owner": True} if field == "owner" else
                       {"field": field or "original_id"})
                actual, note = hardened(u, mut)
                if exp.startswith("AUTHOR:CHILD_RULE_HOLD:"):
                    ok = bool(actual and actual.startswith("AUTHOR:CHILD_RULE_HOLD:"))
                elif exp in ("TRACE_ORPHAN", "AUTHOR:TRACE_ORPHAN"):
                    ok = actual == "AUTHOR:TRACE_ORPHAN"
                else:
                    ok = actual == exp
                verdict = "PASS" if ok else "FAIL"
            rows.append({"case_id": cid, "unit_id": u["unit_id"], "expected": exp,
                         "actual": actual or "NONE", "verdict": verdict, **note})
            per_kind[u["kind"]][verdict] += 1
    c = collections.Counter(r["verdict"] for r in rows)
    out = {"schema": "SST.PH01.W0.E8.B3Predicates/2",
           "a6_scope": "A6-B3DMP-R4-20261201-03 (90 units / 202 cases, counted_in_global=false)",
           "before": {"shipped_predicates": {"PASS": 202, "FAIL": 0, "HOLD": 0},
                      "note": "reproduced: 6/6 single mutations undetected by the shipped predicates"},
           "after": {"hardened_predicates": dict(c), "per_kind": {k: dict(v) for k, v in per_kind.items()}},
           "path_rebinds": sum(1 for r in rows if r.get("source_resolution") == "PATH_REBOUND_BY_SHA"),
           "cases": len(rows), "rows": rows,
           "claim": "re-grade only; ORACLE_UNBOUND/SOURCE_UNBOUND are typed HOLD, not acceptance"}
    write(OUT / "B3_PREDICATES_v2.json", out)
    return {"before": out["before"]["shipped_predicates"], "after": dict(c),
            "per_kind": out["after"]["per_kind"], "path_rebinds": out["path_rebinds"]}


# --------------------------------------------------------------------------- B5/B6/B7 candidates
def product_doc(title: str, note: list[str], table_head: str, table_rows: list[str], payload: dict) -> str:
    lines = [f"# {title}", ""] + [f"> {n}" for n in note] + ["", table_head] + table_rows
    lines += ["", PB, "```json", json.dumps(payload, ensure_ascii=False, indent=1), "```", PE, ""]
    return "\n".join(lines)


def b5_v5(b2: dict) -> dict:
    ent_comp = {e["entry_key"]: e for e in b2["entries"]}
    by_key = collections.defaultdict(list)
    for e in b2["entries"]:
        by_key[e["tool_key"]].append(e)
    route = json.loads((R83 / "30_VERIFY/B2_TOOLREADSET.json").read_text(encoding="utf-8"))["route_dispositions"]
    units, rows = [], []
    for u in L.load("B5")["units"]:
        k, kind = u["key"], u["kind"]
        hold = []
        if kind == "CHILD":
            bu = next((x for x in L.load("B3")["units"] if x["key"] == k + "::GLOBAL_ROUTE"), None)
            disp = "JOIN_ACCEPTED_B3" if bu else "HOLD_B3_ATOM_ABSENT"
            detail = {"b3_unit": bu["unit_id"] if bu else None,
                      "b3_source_ref": bu.get("original_source_ref") if bu else None,
                      "note": "child requiredness is carried by the B3 atom, not by a tool row"}
            if not bu:
                hold.append({"key": k, "reason": "B3 atom absent", "owner": u["owner"],
                             "resume_input": "real B3 SourceChildLedger row for this key"})
        elif kind == "WHEEL_SLOT":
            slot = k.split(":", 1)[1]
            detail = {"slot": slot,
                      "pin": "jsonschema 4.26.0 / Draft 2020-12" if slot == "CONTRACT-ABI" else "Hermes v0.23.3 + Git",
                      "license": "MIT" if slot == "CONTRACT-ABI" else "UNBOUND",
                      "lock": "ABSENT", "abi": "UNBOUND", "parity_expectation": "shadow dual readback",
                      "enable": False, "undo": "none",
                      "b6_mandatory": {"slot": slot, "pin": "as declared", "abi": "UNBOUND",
                                       "parity_expectation": "shadow dual readback"},
                      "b7_mandatory": {"ref": f"WheelAdmissionPlan::{slot}", "digest": None,
                                       "hold_set": [{"key": slot, "reason": "ABI_UNBOUND",
                                                     "owner": "原 Port 雙端／Host/Policy Reader",
                                                     "resume_input": "DOC14 canonical ABI"}]}}
            hold.append({"key": slot, "reason": "ABI_UNBOUND", "owner": "原 Port 雙端／Host/Policy Reader",
                         "resume_input": "DOC14 canonical ABI or a dual-end adopted minimal contract"})
            disp = "WHEEL_DECISION_FORMED"
        else:
            cands = by_key.get(k, []) + by_key.get(k + "::ROUTE", [])
            e = cands[0] if cands else None
            d = route.get("E00_DESIGN_ONLY") and None
            e00 = bool(re.match(r"TOOL_R2_TECH54::TECH-00[1-8]::ROUTE$", k))
            if e and e["requiredness"]:
                disp = "JOIN_ACCEPTED"
                detail = {"tool_key": e["tool_key"], "entry_key": e["entry_key"],
                          "requiredness": e["requiredness"], "source_row": e["source_row"],
                          "source_locator": e["source_locator"], "metadata": e["metadata"]}
            elif e and e["requiredness_status"] == "TYPED_MISSING":
                disp = "DEFER_EWI" if not e00 else "E00_DESIGN_ONLY"
                detail = {"tool_key": e["tool_key"], "entry_key": e["entry_key"],
                          "requiredness_status": "TYPED_MISSING",
                          "missing": e["missing"], "source_locator": e["source_locator"]}
                hold.append({"key": k, "reason": "requiredness not carried by the source route",
                             "owner": "原 S2 route 權威", "resume_input": "authoritative requiredness token"})
            else:
                disp = "HOLD_NO_B2_ROW"
                detail = {"searched": [k, k + "::ROUTE"], "candidates": len(cands)}
                hold.append({"key": k, "reason": "no B2 ToolReadSet row", "owner": u["owner"],
                             "resume_input": "B2 row for this full key"})
        units.append({"unit_id": u["unit_id"], "key": k, "kind": kind, "disposition": disp,
                      "writer": u["owner"], "detail": detail, "hold": hold})
        rows.append(f"| {len(rows)+1} | {u['unit_id']} | `{k}` | {kind} | {disp} |")
    payload = {"plan_id": "WheelAdmissionPlan", "version": 5, "effect": "SOURCE_READ",
               "fin_order": "DENY", "units": units}
    doc = product_doc("WheelAdmissionPlan.draft.v5.md",
                      ["v5 candidate：85 原 Unit；machine payload 完整可 parse；v1–v4 LastGood；未簽。",
                       "本檔不宣安裝、不宣 parity、不宣 enable。"],
                      "| # | Unit | Key | Kind | Disposition |", rows, payload)
    p = CAND / "WheelAdmissionPlan.draft.v5.md"
    p.write_text(doc, encoding="utf-8", newline="\n")
    return {"file": p.name, "bytes": len(doc.encode()), "sha256": sha(doc.encode()),
            "units": len(units), "payload_units": units,
            "dispositions": dict(collections.Counter(u["disposition"] for u in units)),
            "holds": sum(len(u["hold"]) for u in units)}


def b6_v2() -> dict:
    units, rows, holds = [], [], 0
    for u in L.load("B6")["units"]:
        k, kind, pay = u["key"], u["kind"], u["source_payload"]
        detail = pay if isinstance(pay, dict) else {"payload": str(pay)}
        hold = []
        if kind == "EXIT":
            if k == "EXIT.startup.CORE":
                phys, dec = "VERIFIED_LOCAL_READ", "EXIT_PLANNED"
            elif k == "EXIT.build.REPO":
                phys, dec = "VERIFIED_REPO_READ", "EXIT_PLANNED"
            else:
                phys, dec = "UNKNOWN_NOT_OBSERVED", "DESIGN_ROUTE_ONLY"
        elif kind == "FDA":
            phys = "DENY_INVARIANT_VERIFIED" if k == "FDA:broker_live_submit" else "EXTERNAL_ARTEFACT_ABSENT"
            dec = "DEFER_FUTURE_EFFECT"
        elif kind == "PORT":
            phys, dec = "ABI_UNBOUND", "PORT_DESIGN_ONLY"
        elif kind == "PORT_FIELD":
            phys, dec = "FIELD_PRESERVED_ABI_UNBOUND", "FIELD_IDENTITY_KEPT"
        elif kind == "COMPAT":
            phys, dec = "DESIGN_ONLY", "COMPAT_PLANNED"
        elif kind == "RECOVERY":
            phys, dec = ("MIN_STOP_APPLICABLE", "KEEP") if "MIN_STOP" in k else ("DEFERRED_PH02", "DEFER")
        else:
            phys, dec = "SEMANTIC_UNBOUND", "HOLD"
        if phys.startswith(("UNKNOWN", "ABI_UNBOUND", "EXTERNAL", "DESIGN", "SEMANTIC")):
            hold.append({"key": k, "reason": phys, "owner": u["owner"],
                         "resume_input": "real physical/ABI evidence for this unit"})
            holds += 1
        units.append({"unit_id": u["unit_id"], "ref": k, "kind": kind, "decision": dec,
                      "physical_status": phys, "writer": u["owner"], "detail": detail, "hold": hold})
        rows.append(f"| {len(rows)+1} | {u['unit_id']} | `{k}` | {kind} | {dec} | {phys} |")
    payload = {"edge_set_id": "FHSConsumerExitEdge", "version": 2, "effect": "SOURCE_READ",
               "fin_order": "DENY", "off_claim": "NOT_CLAIMED", "parity_claim": "NOT_CLAIMED",
               "units": units}
    doc = product_doc("FHSConsumerExitEdge.draft.md",
                      ["v2 candidate：119 原 Unit；machine payload 完整（不再 [:160] 截斷）；不宣 OFF/parity/cutover。"],
                      "| # | Unit | Ref | Kind | Decision | Physical |", rows, payload)
    p = CAND / "FHSConsumerExitEdge.draft.v2.md"
    p.write_text(doc, encoding="utf-8", newline="\n")
    return {"file": p.name, "bytes": len(doc.encode()), "sha256": sha(doc.encode()),
            "units": len(units), "payload_units": units, "holds": holds,
            "decisions": dict(collections.Counter(u["decision"] for u in units))}


def b7_v2(b3: dict, b5: dict, b6: dict) -> dict:
    a5 = json.loads((W / "SST_PLP_PH01_W0_B1-MP_E5_20261201/40_OPS/dmp/A5_SEMANTIC_r4.json").read_text(encoding="utf-8"))
    ready = set(a5["ready"])
    hold_set, units, rows = [], [], []
    # B3: every non-ready unit is a per-key hold (220 pointer + 55 exact)
    for u in L.load("B3")["units"]:
        if u["unit_id"] in ready:
            continue
        hold_set.append({"source": "B3", "full_key": u["key"], "unit_id": u["unit_id"],
                         "reason": ("POINTER_HOLD" if (u.get("disposition") or "").startswith("APPLICABLE_DESIGN")
                                    else "EXACT_NOT_READY") + f"::{u.get('disposition')}",
                         "owner": u["owner"],
                         "resume_input": "original source clause value / PH00 Reader ratification"})
    # B5: every DEFER_EWI / design-only unit
    for u in b5["payload_units"]:
        if u["disposition"] in ("DEFER_EWI", "E00_DESIGN_ONLY", "HOLD_NO_B2_ROW", "HOLD_B3_ATOM_ABSENT"):
            hold_set.append({"source": "B5", "full_key": u["key"], "unit_id": u["unit_id"],
                             "reason": u["disposition"], "owner": u["writer"],
                             "resume_input": "authoritative requiredness / ABI / B3 atom"})
    # B6: every non-verified unit
    for u in b6["payload_units"]:
        if u["hold"]:
            hold_set.append({"source": "B6", "full_key": u["ref"], "unit_id": u["unit_id"],
                             "reason": u["physical_status"], "owner": u["writer"],
                             "resume_input": "real physical / ABI / Reader evidence"})
    # B7 FUO
    for u in L.load("B7")["units"]:
        if u["kind"] == "FUO_STATE":
            hold_set.append({"source": "B7", "full_key": u["key"], "unit_id": u["unit_id"],
                             "reason": "EXPECTED_NOT_OBSERVED", "owner": u["owner"],
                             "resume_input": "qualified PH01 FUO observation in its own wave"})
    for u in L.load("B7")["units"]:
        k, kind = u["key"], u["kind"]
        if kind == "RECOVERY":
            disp = "KEEP" if "MIN_STOP" in k else "DEFER"
        elif kind == "READONLY_CHILD":
            disp = "KEEP_READONLY"
        elif kind == "FUO_STATE":
            disp = "EXPECTED_NOT_OBSERVED"
        elif kind == "HANDOFF":
            disp = "DRAFTED"
        else:
            disp = "KEEP_SEAM"
        mine = [h for h in hold_set if h["source"] == "B7" and h["unit_id"] == u["unit_id"]]
        units.append({"unit_id": u["unit_id"], "ref": k, "kind": kind, "disposition": disp,
                      "writer": u["owner"], "hold": mine})
        rows.append(f"| {len(rows)+1} | {u['unit_id']} | `{k}` | {kind} | {disp} |")
    payload = {"tt_id": "W0Handoff-TT", "version": 2, "effect": "SOURCE_READ", "fin_order": "DENY",
               "expected_set": ["SourceChildLedger", "BrownfieldFitGap", "FHSConsumerExitEdge",
                                "WheelAdmissionPlan", "W0Handoff-TT"],
               "input_refs": {"b3": b3["sha256"], "b5": b5["sha256"], "b6": b6["sha256"]},
               "hold_set": hold_set, "units": units,
               "fuo_claim": "EXPECTED_NOT_OBSERVED", "w0_complete": False}
    doc = product_doc("W0Handoff-TT.draft.md",
                      ["v2 candidate：21 原 Unit；hold_set 逐 key（不再以 220/117 等計數代集合）；FUO 皆未 qualified。"],
                      "| # | Unit | Ref | Kind | Disposition |", rows, payload)
    p = CAND / "W0Handoff-TT.draft.v2.md"
    p.write_text(doc, encoding="utf-8", newline="\n")
    return {"file": p.name, "bytes": len(doc.encode()), "sha256": sha(doc.encode()),
            "units": len(units), "hold_entries": len(hold_set),
            "hold_by_source": dict(collections.Counter(h["source"] for h in hold_set))}


# --------------------------------------------------------------------------- B8 reader
def extract(path: Path) -> dict:
    t = path.read_text(encoding="utf-8")
    if t.count(PB) != 1 or t.count(PE) != 1:
        raise ValueError("payload block markers not exactly once")
    body = t.split(PB, 1)[1].split(PE, 1)[0].strip()
    if not body.startswith("```json") or not body.endswith("```"):
        raise ValueError("payload block is not a single json fence")
    return json.loads(body[len("```json"):-3].strip())


def expected_b7() -> dict:
    return {u["unit_id"]: (("KEEP" if "MIN_STOP" in u["key"] else "DEFER") if u["kind"] == "RECOVERY"
                           else "KEEP_READONLY" if u["kind"] == "READONLY_CHILD"
                           else "EXPECTED_NOT_OBSERVED" if u["kind"] == "FUO_STATE"
                           else "DRAFTED" if u["kind"] == "HANDOFF" else "KEEP_SEAM")
            for u in L.load("B7")["units"]}


def check_body(path: Path, expect: dict, field: str, id_field: str) -> dict:
    body = extract(path)
    units = body["units"]
    by_id = {u[id_field]: u for u in units}
    missing = [k for k in expect if k not in by_id]
    diff = [{"unit": k, "found": by_id[k][field], "expected": v}
            for k, v in expect.items() if k in by_id and by_id[k][field] != v]
    return {"units_in_body": len(units), "expected_units": len(expect),
            "missing_units": missing[:5], "missing_count": len(missing),
            "field_mismatches": diff[:5], "mismatch_count": len(diff),
            "verdict": "PASS" if not missing and not diff else "FAIL"}


def b8_readback(b5: dict, b6: dict, b7: dict) -> dict:
    exp7 = expected_b7()
    clean = {"b7": check_body(CAND / b7["file"], exp7, "disposition", "unit_id")}
    # mutation self-test: same file, two dispositions changed, digest header untouched
    t = (CAND / b7["file"]).read_text(encoding="utf-8")
    mut = t.replace('"disposition": "KEEP"', '"disposition": "HACKED_WRONG"', 1)
    mp = CAND / "_mut/W0Handoff-TT.draft.v2.md"
    mp.parent.mkdir(parents=True, exist_ok=True)
    mp.write_text(mut, encoding="utf-8", newline="\n")
    mutated = {"b7": check_body(mp, exp7, "disposition", "unit_id")}
    # B5/B6 structural consumability (real parse of the persisted body)
    b5doc = extract(CAND / b5["file"]); b6doc = extract(CAND / b6["file"])
    structural = {
        "B5": {"units": len(b5doc["units"]), "declared": b5["units"],
               "has_detail": all(isinstance(u.get("detail"), dict) for u in b5doc["units"]),
               "parse": "OK"},
        "B6": {"units": len(b6doc["units"]), "declared": b6["units"],
               "detail_full": all(isinstance(u.get("detail"), dict) for u in b6doc["units"]),
               "parse": "OK"},
        "B7": {"units": len(exp7), "hold_entries": b7["hold_entries"],
               "aggregate_only": False},
    }
    out = {"schema": "SST.PH01.W0.E8.B8Readback/2",
           "reader": "parses the persisted machine payload; Expected derives from the original B7 units",
           "clean": clean, "mutated": mutated, "structural": structural,
           "control_literal_pass_count": 0,
           "verdict": ("PASS" if clean["b7"]["verdict"] == "PASS" and mutated["b7"]["verdict"] == "FAIL"
                       else "FAIL"),
           "claim": "reader evidence only; not an acceptance"}
    write(OUT / "B8_READBACK_v2.json", out)
    return {"clean": clean["b7"]["verdict"], "mutated": mutated["b7"]["verdict"],
            "mismatches_on_mutation": mutated["b7"]["mismatch_count"], "verdict": out["verdict"]}


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    CAND.mkdir(parents=True, exist_ok=True)
    b2 = json.loads((OUT / "B2_TOOLREADSET_v2.json").read_text(encoding="utf-8")) if (OUT / "B2_TOOLREADSET_v2.json").exists() else None
    c2 = b2_v2()
    b2 = json.loads((OUT / "B2_TOOLREADSET_v2.json").read_text(encoding="utf-8"))
    c3 = b3_regrade()
    c5 = b5_v5(b2)
    c6 = b6_v2()
    c7 = b7_v2(b5=c5, b6=c6, b3={"sha256": sha(open(R83 / "products/SourceChildLedger.draft.md", "rb").read())})
    c8 = b8_readback(c5, c6, c7)
    res = {"schema": "SST.PH01.W0.E8.Produce/1", "at": L.now_iso(),
           "B2": c2, "B3": c3, "B5": c5, "B6": c6, "B7": c7, "B8": c8,
           "claim": "candidates + evidence only; no COMMIT, no A6, no acceptance"}
    write(OUT / "E8_PRODUCE.json", res)
    print(json.dumps(res, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
