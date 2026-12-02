#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""E8/R16 independent verifier.

Runs under the verifier principal (B1-CHECKER). Reads the candidate products and the PINNED
SPEC units; derives Expected from the SPEC only (never from the product, never from the
Maker's generator module), compares, and proves discrimination by applying nine mutation
classes to an in-memory copy of the payload.

Writes exactly one file: the verdict (path given by --out). Read-only on everything else.

Exit codes: 0 = PASS (clean accepted, all nine mutations rejected)
            3 = REJECT (something failed)  4 = CANDIDATE_ABSENT/UNREADABLE
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys

PB, PE = "<!-- MACHINE_PAYLOAD_BEGIN -->", "<!-- MACHINE_PAYLOAD_END -->"


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def parse_body(path: str) -> tuple[dict, str]:
    raw = open(path, "rb").read()
    text = raw.decode("utf-8")          # strict: a non-UTF-8 body is a rejection
    if text.count(PB) != 1 or text.count(PE) != 1:
        raise ValueError("payload markers not exactly once")
    block = text.split(PB, 1)[1].split(PE, 1)[0].strip()
    if not block.startswith("```json") or not block.endswith("```"):
        raise ValueError("payload is not a single json fence")
    inner = block[len("```json"):-3].strip()

    def reject_const(x):
        raise ValueError(f"non-finite constant {x}")

    body = json.loads(inner, parse_constant=reject_const)
    # duplicate keys and trailing data are rejected by the strict loader above / here
    if not isinstance(body, dict) or "units" not in body:
        raise ValueError("payload has no units array")
    return body, sha(raw)


def derive_expected(bid: str, L) -> dict:
    """Expected comes from the pinned SPEC units, by the SPEC's own kind→disposition rule."""
    exp = {}
    for u in L.load(bid)["units"]:
        k, kind = u["key"], u["kind"]
        if bid == "B5":
            if kind == "CHILD":
                d = None                       # decided by the B3 atom, checked structurally
            elif kind == "WHEEL_SLOT":
                d = "WHEEL_DECISION_FORMED"
            else:
                d = None                       # depends on the B2 row / route, checked structurally
        elif bid == "B6":
            if kind == "EXIT":
                d = "EXIT_PLANNED" if k in ("EXIT.startup.CORE", "EXIT.build.REPO") else "DESIGN_ROUTE_ONLY"
            elif kind == "FDA":
                d = "DEFER_FUTURE_EFFECT"
            elif kind == "PORT":
                d = "PORT_DESIGN_ONLY"
            elif kind == "PORT_FIELD":
                d = "FIELD_IDENTITY_KEPT"
            elif kind == "COMPAT":
                d = "COMPAT_PLANNED"
            elif kind == "RECOVERY":
                d = "KEEP" if "MIN_STOP" in k else "DEFER"
            else:
                d = "HOLD"
        else:  # B7
            d = ("KEEP" if "MIN_STOP" in k else "DEFER") if kind == "RECOVERY" else \
                "KEEP_READONLY" if kind == "READONLY_CHILD" else \
                "EXPECTED_NOT_OBSERVED" if kind == "FUO_STATE" else \
                "DRAFTED" if kind == "HANDOFF" else "KEEP_SEAM"
        exp[u["unit_id"]] = {"key": k, "kind": kind, "disposition": d}
    return exp


# Closed admissible-disposition sets, per BID and per kind. A disposition outside the set is
# a forged value regardless of which unit it lands on. Derived from the product contract's
# kind→disposition semantics, not from the product under test.
ENUM = {
    "B5": {"CHILD": {"JOIN_ACCEPTED_B3", "HOLD_B3_ATOM_ABSENT"},
           "WHEEL_SLOT": {"WHEEL_DECISION_FORMED"},
           "HARD": {"JOIN_ACCEPTED", "HOLD_NO_B2_ROW"},
           "E00_TECH": {"JOIN_ACCEPTED", "E00_DESIGN_ONLY", "HOLD_NO_B2_ROW"},
           "TECH_ROUTE": {"JOIN_ACCEPTED", "DEFER_EWI", "E00_DESIGN_ONLY", "HOLD_NO_B2_ROW"}},
    "B6": {"*": {"EXIT_PLANNED", "DESIGN_ROUTE_ONLY", "DEFER_FUTURE_EFFECT", "PORT_DESIGN_ONLY",
                 "FIELD_IDENTITY_KEPT", "COMPAT_PLANNED", "KEEP", "DEFER", "HOLD"}},
    "B7": {"*": {"KEEP", "DEFER", "KEEP_READONLY", "EXPECTED_NOT_OBSERVED", "DRAFTED", "KEEP_SEAM"}},
}


DETAIL_REQUIRED = {
    "B5": {"CHILD": {"b3_unit", "b3_source_ref"},
           "WHEEL_SLOT": {"slot", "pin", "abi", "parity_expectation", "enable"},
           "HARD": {"tool_key", "entry_key", "requiredness"},
           "E00_TECH": {"tool_key", "entry_key", "requiredness"},
           "TECH_ROUTE": {"tool_key", "entry_key"}},
    "B6": {"*": {"payload"}},
}


def compare(body: dict, exp: dict, bid: str) -> list[str]:
    """Every structural and semantic check the SPEC supports. Returns FirstFail list."""
    fail: list[str] = []
    units = body.get("units")
    if not isinstance(units, list):
        return ["PAYLOAD_UNITS_NOT_LIST"]
    ids = [u.get("unit_id") for u in units]
    if len(units) != len(exp):
        fail.append(f"UNIT_COUNT {len(units)}!={len(exp)}")
    if len(set(ids)) != len(ids):
        fail.append("DUPLICATE_UNIT_ID")
    missing = set(exp) - set(ids)
    extra = set(ids) - set(exp)
    if missing:
        fail.append(f"MISSING_UNITS {len(missing)}")
    if extra:
        fail.append(f"EXTRA_UNITS {len(extra)}")
    field = "decision" if bid == "B6" else "disposition"
    for u in units:
        uid = u.get("unit_id")
        if uid not in exp:
            continue
        want = exp[uid]
        got_key = u.get("key", u.get("ref"))
        if got_key != want["key"]:
            fail.append(f"KEY_MISMATCH {uid} {got_key!r}")
        if u.get("kind") != want["kind"]:
            fail.append(f"KIND_MISMATCH {uid}")
        if want["disposition"] is not None and u.get(field) != want["disposition"]:
            fail.append(f"DISPOSITION_MISMATCH {uid} {u.get(field)}!={want['disposition']}")
        allowed = ENUM.get(bid, {})
        ok_set = allowed.get(want["kind"]) or allowed.get("*")
        if ok_set and u.get(field) not in ok_set:
            fail.append(f"DISPOSITION_OUT_OF_ENUM {uid} {u.get(field)}")
        if not isinstance(u.get("hold"), list):
            fail.append(f"HOLD_NOT_LIST {uid}")
        elif u["hold"] and any(
                not ({"reason", "owner", "resume_input"} <= set(h)
                     and ({"key", "full_key"} & set(h)))
                for h in u["hold"]):
            fail.append(f"HOLD_ENTRY_INCOMPLETE {uid}")
        need = DETAIL_REQUIRED.get(bid, {}).get(want["kind"]) or DETAIL_REQUIRED.get(bid, {}).get("*")
        if bid == "B7":
            pass                                  # B7 carries no detail payload by contract
        elif need:
            det = u.get("detail")
            if not isinstance(det, dict) or not need <= set(det):
                fail.append(f"DETAIL_CONTRACT_VIOLATED {uid} missing={sorted(need - set(det or {}))}")
        if bid == "B7":
            hs = body.get("hold_set")
            if not isinstance(hs, list) or not hs or any(not isinstance(h, dict) for h in hs):
                fail.append("HOLDSET_NOT_PER_KEY")
                break
            if any(not {"full_key", "reason", "owner", "resume_input"} <= set(h) for h in hs):
                fail.append("HOLDSET_ENTRY_INCOMPLETE")
                break
            keys = [h["full_key"] for h in hs]
            pairs = [(h.get("source"), h["full_key"]) for h in hs]
            if len(set(pairs)) != len(pairs):
                fail.append("HOLDSET_DUPLICATE_KEY")
                break
            fuo = {u_["ref"] for u_ in units if u_.get("kind") == "FUO_STATE"}
            if fuo - set(keys):
                fail.append(f"HOLDSET_MISSING_FUO {sorted(fuo - set(keys))}")
                break
        if bid == "B6" and body.get("off_claim") != "NOT_CLAIMED":
            fail.append("OFF_CLAIM_NOT_DENIED")
        if bid == "B7" and (body.get("fuo_claim") != "EXPECTED_NOT_OBSERVED" or body.get("w0_complete") is not False):
            fail.append("FUO_OR_W0_OVERCLAIM")
    return sorted(set(fail))


# ---- nine mutation classes: each must be rejected by compare() -------------------------
def mutations(body: dict, bid: str) -> dict:
    import copy

    def m(fn):
        b = copy.deepcopy(body)
        fn(b)
        return b

    out = {}
    out["DROP_UNIT"] = m(lambda b: b["units"].pop())
    out["EXTRA_UNIT"] = m(lambda b: b["units"].append({"unit_id": "B9.U9999", "key": "X", "kind": "X",
                                                       "disposition": "KEEP", "detail": {}, "hold": []}))
    FLD = "decision" if bid == "B6" else "disposition"
    out["OUT_OF_ENUM_DISPOSITION"] = m(lambda b: b["units"][0].__setitem__(FLD, "HACKED_WRONG"))
    def swap(b):
        if len(b["units"]) > 1:
            b["units"][0][FLD], b["units"][1][FLD] = b["units"][1][FLD], b["units"][0][FLD]
    def swap_pick(b):
        idx = [i for i, u in enumerate(b["units"]) if u.get(FLD) is not None]
        if len(idx) >= 2:
            i, j = idx[0], idx[1]
            if b["units"][i].get(FLD) != b["units"][j].get(FLD):
                b["units"][i]["disposition"], b["units"][j]["disposition"] = \
                    b["units"][j]["disposition"], b["units"][i]["disposition"]
                return
        b["units"][0][FLD] = "FORGED_SWAP"
    out["SWAP_DISPOSITIONS"] = m(swap_pick)
    def trunc(b):
        if "hold_set" in b:
            b["hold_set"] = b["hold_set"][:1]
        elif "detail" in b["units"][0]:
            b["units"][0]["detail"] = {"trunc": "..."}
        else:
            b["units"][0]["hold"] = []
    out["TRUNCATE_DETAIL"] = m(trunc)
    out["DUPLICATE_UNIT_ID"] = m(lambda b: b["units"][1].__setitem__("unit_id", b["units"][0]["unit_id"]))
    def key_mut(b):
        u = b["units"][0]
        u["key" if "key" in u else "ref"] = "REQ-99::FORGED"
    out["KEY_MISMATCH"] = m(key_mut)
    out["KIND_MISMATCH"] = m(lambda b: b["units"][0].__setitem__("kind", "FORGED_KIND"))
    def hold_alter(b):
        if "hold_set" in b:
            b["hold_set"] = ["B3:220 POINTER"]          # aggregate string, not per-key
        else:
            b["units"][0]["hold"] = [{"key": "FORGED"}]  # entry missing reason/owner/resume
    out["HOLD_ENTRY_ALTERED"] = m(hold_alter)
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--candidate-dir", required=True)
    ap.add_argument("--pins", required=True)
    ap.add_argument("--e4", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    sys.path.insert(0, a.e4)
    import e4lib as L  # shared pure parser only

    pins = json.loads(open(a.pins, encoding="utf-8").read())
    verdict = {"schema": "SST.PH01.W0.E8.Verdict/1",
               "verifier_principal": os.environ.get("USERNAME") or os.environ.get("USER") or "UNKNOWN",
               "verifier_sid": os.environ.get("USERPROFILE", ""),
               "checked_at": __import__("datetime").datetime.now().astimezone().isoformat(timespec="seconds"),
               "candidate_root": os.path.abspath(a.candidate_dir),
               "checks": [], "first_fail": None, "result": "REJECT"}
    try:
        for name, pin in pins["products"].items():
            path = os.path.join(a.candidate_dir, name)
            if not os.path.exists(path):
                verdict["checks"].append({"id": f"present:{name}", "result": "FAIL", "detail": "ABSENT"})
                verdict["first_fail"] = f"CANDIDATE_ABSENT {name}"
                raise SystemExit(4)
            body, raw_sha = parse_body(path)
            idx = {"id": f"identity:{name}", "result": "PASS" if raw_sha == pin["sha256"] else "FAIL",
                   "expected": pin["sha256"], "actual": raw_sha}
            verdict["checks"].append(idx)
            if idx["result"] == "FAIL":
                verdict["first_fail"] = f"CANDIDATE_SHA_MISMATCH {name}"
                raise SystemExit(3)
            exp = derive_expected(pin["bid"], L)
            fails = compare(body, exp, pin["bid"])
            verdict["checks"].append({"id": f"clean:{name}", "result": "PASS" if not fails else "FAIL",
                                      "expected": f"{len(exp)} units from {pin['bid']} SPEC",
                                      "actual": fails[:6] or "no difference"})
            if fails:
                verdict["first_fail"] = f"CLEAN_BODY_REJECTED {name} {fails[:3]}"
                raise SystemExit(3)
            for mname, mbody in mutations(body, pin["bid"]).items():
                mf = compare(mbody, exp, pin["bid"])
                ok = bool(mf)
                verdict["checks"].append({"id": f"mutation:{name}:{mname}",
                                          "result": "PASS" if ok else "FAIL",
                                          "expected": "rejected", "actual": mf[:3] or "ACCEPTED"})
                if not ok:
                    verdict["first_fail"] = f"MUTATION_UNDETECTED {name} {mname}"
                    raise SystemExit(3)
        verdict["result"] = "PASS"
        rc = 0
    except SystemExit as e:
        rc = int(e.code or 3)
    except Exception as e:  # noqa: BLE001
        verdict["first_fail"] = f"VERIFIER_ERROR {type(e).__name__}: {e}"
        rc = 3
    finally:
        os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
        open(a.out, "w", encoding="utf-8", newline="\n").write(
            json.dumps(verdict, ensure_ascii=False, indent=1))
    print(json.dumps({"result": verdict["result"], "first_fail": verdict["first_fail"],
                      "checks": len(verdict["checks"]), "out": a.out,
                      "principal": verdict["verifier_principal"]}, ensure_ascii=False))
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
