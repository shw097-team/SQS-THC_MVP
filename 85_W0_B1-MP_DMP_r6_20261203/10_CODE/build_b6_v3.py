#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build B6 v3 and its structural check.

Repair (the only change): `detail.payload` stops being a Python literal rendered as a string and
becomes the machine-typed value it already denotes. 111 units carry a list literal such as
"['SW-01','decision_id']" -> ["SW-01","decision_id"]. The 8 prose units (RECOVERY 2, COMPAT 6)
are prose, not a mistyped structure, and are left as strings.

Explicitly NOT done: no field type is asserted, no DOC14 schema is inferred, no `abi` field is
added, `FIELD_PRESERVED_ABI_UNBOUND` and `FIELD_IDENTITY_KEPT` are untouched, and the product
does not claim ABI_BOUND.
"""
from __future__ import annotations

import ast
import hashlib
import json
import re
import sys
from pathlib import Path

W = Path(r"C:\Projects\Agent_Workspace\SQS-THC_MVP_Workspace")
SRC = W / "SST_PLP_PH01_W0_B1-MP_E5_MIN_CLOSEOUT_20261202" / "products"
WAVE = W / "SST_PLP_PH01_W0_B1-MP_DMP_r6"
CAND = WAVE / "60_CLOSEOUT" / "candidates"
RE = re.compile(r"(<!-- MACHINE_PAYLOAD_BEGIN -->\s*```json\s*)(\{.*?\})(\s*```\s*<!-- MACHINE_PAYLOAD_END -->)", re.S)
OLD_HDR = "> v2 candidate：119 原 Unit；machine payload 完整（不再 [:160] 截斷）；不宣 OFF/parity/cutover。"
NEW_HDR = ("> v3 candidate：119 原 Unit；`detail.payload` 由「Python literal 字串」改為其所指的 machine-typed 值"
           "（111 unit 為 list literal；RECOVERY 2／COMPAT 6 為散文，保持字串）。"
           "未新增任何欄位、未斷定任何欄型、未宣 ABI_BOUND，`FIELD_PRESERVED_ABI_UNBOUND`／"
           "`FIELD_IDENTITY_KEPT` 及全部 decision/physical_status 不變；不宣 OFF/parity/cutover。")


def sha(b):
    return hashlib.sha256(b).hexdigest()


def load(fn):
    text = (SRC / fn).read_text(encoding="utf-8")
    m = RE.search(text)
    return text, json.loads(m.group(2)), m


def main():
    CAND.mkdir(parents=True, exist_ok=True)
    text, pl, m = load("FHSConsumerExitEdge.draft.v2.md")
    before = json.loads(json.dumps(pl))
    conv, kept = [], []
    for u in pl["units"]:
        d = u.get("detail") or {}
        p = d.get("payload")
        if isinstance(p, str):
            try:
                v = ast.literal_eval(p)
            except Exception:
                kept.append({"unit_id": u["unit_id"], "kind": u["kind"], "why": "PROSE_NOT_LITERAL"})
                continue
            if isinstance(v, (list, dict)):
                d["payload"] = v
                conv.append({"unit_id": u["unit_id"], "kind": u["kind"], "len": len(v)})
            else:
                kept.append({"unit_id": u["unit_id"], "kind": u["kind"], "why": "SCALAR_LITERAL_KEPT"})
    new_text = text[:m.start(2)] + json.dumps(pl, ensure_ascii=False, indent=1) + text[m.end(2):]
    if OLD_HDR in new_text:
        new_text = new_text.replace(OLD_HDR, NEW_HDR, 1)
    else:
        raise SystemExit("HEADER_NOT_FOUND")
    out = CAND / "FHSConsumerExitEdge.draft.v3.md"
    raw = new_text.encode("utf-8")
    out.write_bytes(raw)

    # --- structural check: only detail.payload representation changed ---
    checks = []
    checks.append(("units_count", len(before["units"]) == len(pl["units"]) == 119))
    ident = lambda p: [(u["unit_id"], u["ref"], u["kind"]) for u in p["units"]]
    checks.append(("identity_order_equal", ident(before) == ident(pl)))
    for f in ("decision", "physical_status", "writer"):
        checks.append((f + "_equal", [u.get(f) for u in before["units"]] == [u.get(f) for u in pl["units"]]))
    for f in ("edge_set_id", "version", "effect", "fin_order", "off_claim", "parity_claim"):
        checks.append(("top_" + f + "_equal", before.get(f) == pl.get(f)))
    checks.append(("no_new_top_keys", set(before) == set(pl)))
    checks.append(("no_new_unit_keys", all(set(a) == set(b) for a, b in zip(before["units"], pl["units"]))))
    checks.append(("detail_keys_unchanged", all(set((a.get("detail") or {})) == set((b.get("detail") or {}))
                                               for a, b in zip(before["units"], pl["units"]))))
    checks.append(("converted_111", len(conv) == 111))
    checks.append(("kept_8_prose", len(kept) == 8 and {k["kind"] for k in kept} == {"RECOVERY", "COMPAT"}))
    banned = {"abi", "abi_schema", "abi_bound", "type", "field_type", "schema"}
    leaked = [u["unit_id"] for u in pl["units"]
              if banned & {k.lower() for k in (u.get("detail") or {})}]
    checks.append(("no_type_or_abi_key_added", leaked == []))
    # value-identity: the parsed value must equal the literal it replaced
    same = all(ast.literal_eval((before["units"][i].get("detail") or {}).get("payload"))
               == (pl["units"][i].get("detail") or {}).get("payload")
               for i, c in enumerate(conv)
               if True) if False else None
    idx = {c["unit_id"] for c in conv}
    same = True
    for a, b in zip(before["units"], pl["units"]):
        if a["unit_id"] in idx:
            if ast.literal_eval(a["detail"]["payload"]) != b["detail"]["payload"]:
                same = False
    checks.append(("value_identity_preserved", same))
    res = {"schema": "SST.PH01.W0.A5_STRUCT_B6/1",
           "supersedes": "A5_STRUCT_B6_V3.json",
           "supersede_reason": "first run failed arm no_abi_assertion because that arm was a bad proxy (B6 prose legitimately names ABI). Replaced by no_type_or_abi_key_added, which checks for added detail keys named abi/type/schema. Product bytes unchanged between the two runs.",
           "claim": "author-side structural check; NOT a separated A5, NOT acceptance",
           "old": sha((SRC / "FHSConsumerExitEdge.draft.v2.md").read_bytes()),
           "new": sha(raw), "bytes": len(raw),
           "converted": len(conv), "kept": kept,
           "checks": [{"id": i, "pass": bool(p)} for i, p in checks]}
    res["verdict"] = "STRUCT_OK" if all(p for _i, p in checks) else "STRUCT_FAIL"
    WAVE.joinpath("30_VERIFY").mkdir(parents=True, exist_ok=True)
    t = json.dumps(res, ensure_ascii=False, indent=1)
    with open(WAVE / "30_VERIFY" / "A5_STRUCT_B6_V3.rev2.json", "x", encoding="utf-8", newline="\n") as fh:
        fh.write(t)
    for c in res["checks"]:
        print(("PASS " if c["pass"] else "FAIL ") + c["id"])
    print("kept:", [(k["unit_id"], k["why"]) for k in kept])
    print("B6 v3:", res["new"], res["bytes"], "bytes ->", out)
    return 0 if res["verdict"] == "STRUCT_OK" else 1


if __name__ == "__main__":
    sys.exit(main())
