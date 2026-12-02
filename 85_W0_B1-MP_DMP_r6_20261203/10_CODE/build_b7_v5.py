#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build B7 v5 (re-pin input_refs.b6 to the B6 v3 bytes) and check that nothing else moved.

B6 v3 changes the B6 body, so every consumer that pins B6 must re-point. This is the only
change B7 needs; it is issued once, batched with the B6 v3 commit, rather than per-repair.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

W = Path(r"C:\Projects\Agent_Workspace\SQS-THC_MVP_Workspace")
SRC = W / "SST_PLP_PH01_W0_B1-MP_E5_MIN_CLOSEOUT_20261202" / "products"
CAND = W / "SST_PLP_PH01_W0_B1-MP_DMP_r6" / "60_CLOSEOUT" / "candidates"
VER = W / "SST_PLP_PH01_W0_B1-MP_DMP_r6" / "30_VERIFY"
RE = re.compile(r"(<!-- MACHINE_PAYLOAD_BEGIN -->\s*```json\s*)(\{.*?\})(\s*```\s*<!-- MACHINE_PAYLOAD_END -->)", re.S)
OLD = "> v4 candidate：21 原 Unit；補入 B4 全部 66 筆 reason 記錄（50 distinct unit）並補 `input_refs.b4`，`input_refs.b5` 改釘 B5 v6；同 key 多原因全保留、不去重；v1–v3 LastGood；未簽。"
NEW = ("> v5 candidate：21 原 Unit；僅將 `input_refs.b6` 重釘至 B6 v3（`detail.payload` typed 化後的實物），"
       "其餘與 v4 逐項相同（hold_set 453 筆／437 distinct key 不動）；v1–v4 LastGood；未簽。")


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main():
    b7p = SRC / "W0Handoff-TT.draft.v4.md"
    b6v3 = CAND / "FHSConsumerExitEdge.draft.v3.md"
    text = b7p.read_text(encoding="utf-8")
    m = RE.search(text)
    old = json.loads(m.group(2))
    new = json.loads(json.dumps(old))
    new.setdefault("input_refs", {})["b6"] = sha(b6v3.read_bytes())
    out = text[:m.start(2)] + json.dumps(new, ensure_ascii=False, indent=1) + text[m.end(2):]
    if OLD not in out:
        raise SystemExit("HEADER_NOT_FOUND")
    out = out.replace(OLD, NEW, 1)
    raw = out.encode("utf-8")
    dst = CAND / "W0Handoff-TT.draft.v5.md"
    dst.write_bytes(raw)

    checks = []
    checks.append(("units_equal", old["units"] == new["units"]))
    for f in ("tt_id", "version", "effect", "fin_order", "expected_set", "fuo_claim", "w0_complete"):
        checks.append((f + "_equal", old.get(f) == new.get(f)))
    checks.append(("hold_set_equal", old["hold_set"] == new["hold_set"]))
    checks.append(("records_453", len(new["hold_set"]) == 453))
    checks.append(("distinct_437", len({(h["source"], h["full_key"]) for h in new["hold_set"]}) == 437))
    diff = {k: (old["input_refs"].get(k), new["input_refs"].get(k))
            for k in set(old["input_refs"]) | set(new["input_refs"])
            if old["input_refs"].get(k) != new["input_refs"].get(k)}
    checks.append(("only_b6_repinned", set(diff) == {"b6"}
                   and diff["b6"][1] == sha(b6v3.read_bytes())))
    res = {"schema": "SST.PH01.W0.A5_STRUCT_B7/1",
           "claim": "author-side structural check; NOT a separated A5, NOT acceptance",
           "old": sha(b7p.read_bytes()), "new": sha(raw), "bytes": len(raw),
           "input_refs_diff": diff,
           "checks": [{"id": i, "pass": bool(p)} for i, p in checks]}
    res["verdict"] = "STRUCT_OK" if all(p for _i, p in checks) else "STRUCT_FAIL"
    VER.mkdir(parents=True, exist_ok=True)
    t = json.dumps(res, ensure_ascii=False, indent=1)
    with open(VER / "A5_STRUCT_B7_V5.json", "x", encoding="utf-8", newline="\n") as fh:
        fh.write(t)
    for c in res["checks"]:
        print(("PASS " if c["pass"] else "FAIL ") + c["id"])
    print("B7 v5:", res["new"], res["bytes"], "bytes; diff", diff, "->", dst)
    return 0 if res["verdict"] == "STRUCT_OK" else 1


if __name__ == "__main__":
    sys.exit(main())
