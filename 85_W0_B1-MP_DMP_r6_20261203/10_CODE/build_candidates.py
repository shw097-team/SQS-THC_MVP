#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the two candidate revisions implied by the B7 exact-set finding.

B5 v6 — producer-side repair of D-B: the two WHEEL_SLOT hold records carried the bare name
        (CONTRACT-ABI / FHS-EXIT) while the unit's own key is SLOT:CONTRACT-ABI / SLOT:FHS-EXIT.
        Only those two hold `key` fields change. Dispositions, table rows, units unchanged.

B7 v4 — consumer-side repair of D-A + D-C:
        * join B4 at last: append all 66 B4 reason records (50 distinct units, reasons kept)
        * input_refs gains b4 and re-pins b5 to the new B5 v6 bytes
        * every reason record preserved; nothing deduped away

Nothing else is touched. Both candidates are written to 60_CLOSEOUT/candidates/ only.
No product write, no signature, no index change — that is the committer's job.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

W = Path(r"C:\Projects\Agent_Workspace\SQS-THC_MVP_Workspace")
SRC = W / "SST_PLP_PH01_W0_B1-MP_E5_MIN_CLOSEOUT_20261202" / "products"
OUT = W / "SST_PLP_PH01_W0_B1-MP_DMP_r6" / "60_CLOSEOUT" / "candidates"

PAYLOAD_RE = re.compile(r"(<!-- MACHINE_PAYLOAD_BEGIN -->\s*```json\s*)(\{.*?\})(\s*```\s*<!-- MACHINE_PAYLOAD_END -->)", re.S)
SLOT_FIX = {"CONTRACT-ABI": "SLOT:CONTRACT-ABI", "FHS-EXIT": "SLOT:FHS-EXIT"}


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def split(text):
    m = PAYLOAD_RE.search(text)
    if not m:
        raise SystemExit("NO_PAYLOAD")
    return text[:m.start()], json.loads(m.group(2)), text[m.end():], m


def join(head, payload, tail, m, text):
    body = json.dumps(payload, ensure_ascii=False, indent=1)
    return text[:m.start(2)] + body + text[m.end(2):]


def build_b5():
    p = SRC / "WheelAdmissionPlan.draft.v5.md"
    text = p.read_text(encoding="utf-8")
    head, payload, tail, m = split(text)
    fixed = []
    for u in payload["units"]:
        for h in (u.get("hold") or []):
            k = h.get("key")
            if k in SLOT_FIX and SLOT_FIX[k] == u.get("key"):
                h["key"] = SLOT_FIX[k]
                fixed.append({"unit_id": u["unit_id"], "old": k, "new": h["key"]})
    if len(fixed) != 2:
        raise SystemExit("EXPECTED 2 SLOT HOLDS, got %r" % fixed)
    new_text = join(head, payload, tail, m, text)
    new_text = new_text.replace(
        "> v5 candidate：85 原 Unit；machine payload 完整可 parse；v1–v4 LastGood；未簽。",
        "> v6 candidate：85 原 Unit；v5 之兩筆 WHEEL_SLOT hold 記錄補回 `SLOT:` 原 key"
        "（B5.U0084 → `SLOT:CONTRACT-ABI`、B5.U0085 → `SLOT:FHS-EXIT`）；"
        "disposition／表列／Unit 皆未改；v1–v5 LastGood；未簽。", 1)
    if "v6 candidate" not in new_text:
        raise SystemExit("HEADER_NOT_REPLACED")
    return new_text, payload, fixed


def build_b7(b5_sha: str):
    p = SRC / "W0Handoff-TT.draft.v3.md"
    text = p.read_text(encoding="utf-8")
    head, payload, tail, m = split(text)
    # B4's own records, verbatim, with unit_id bound from the enclosing unit.
    b4raw = (SRC / "BrownfieldFitGap.draft.v4.md").read_bytes()
    m4 = PAYLOAD_RE.search(b4raw.decode("utf-8"))
    b4 = json.loads(m4.group(2))
    added = []
    for u in b4["units"]:
        for h in (u.get("hold") or []):
            added.append({"source": "B4",
                          "full_key": h.get("full_key") or h.get("key"),
                          "unit_id": u["unit_id"],
                          "reason": h.get("reason"),
                          "owner": h.get("owner"),
                          "resume_input": h.get("resume_input")})
    have = {(h["source"], h["full_key"], h.get("reason")) for h in payload["hold_set"]}
    new = [a for a in added if (a["source"], a["full_key"], a["reason"]) not in have]
    payload["hold_set"] = sorted(payload["hold_set"] + new,
                                 key=lambda h: (h["source"], h["full_key"], str(h.get("reason"))))
    payload.setdefault("input_refs", {})["b4"] = sha(b4raw)
    payload["input_refs"]["b5"] = b5_sha
    new_text = join(head, payload, tail, m, text)
    new_text = new_text.replace(
        "> v3 candidate：21 原 Unit；hold_set 逐 key 且含 WHEEL_SLOT hold；input_refs 改用已交付 B3 v2 身分。",
        "> v4 candidate：21 原 Unit；補入 B4 全部 66 筆 reason 記錄（50 distinct unit）並補 "
        "`input_refs.b4`，`input_refs.b5` 改釘 B5 v6；同 key 多原因全保留、不去重；"
        "v1–v3 LastGood；未簽。", 1)
    if "v4 candidate" not in new_text:
        raise SystemExit("HEADER_NOT_REPLACED_B7")
    return new_text, payload, len(new)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    b5_text, b5_payload, fixed = build_b5()
    b5b = b5_text.encode("utf-8")
    (OUT / "WheelAdmissionPlan.draft.v6.md").write_bytes(b5b)
    b7_text, b7_payload, added = build_b7(sha(b5b))
    b7b = b7_text.encode("utf-8")
    (OUT / "W0Handoff-TT.draft.v4.md").write_bytes(b7b)
    print(json.dumps({
        "B5": {"file": "WheelAdmissionPlan.draft.v6.md", "sha256": sha(b5b), "bytes": len(b5b),
               "slot_holds_fixed": fixed, "units": len(b5_payload["units"])},
        "B7": {"file": "W0Handoff-TT.draft.v4.md", "sha256": sha(b7b), "bytes": len(b7b),
               "hold_set_records": len(b7_payload["hold_set"]),
               "distinct_keys": len({(h["source"], h["full_key"]) for h in b7_payload["hold_set"]}),
               "b4_records_added": added,
               "input_refs": b7_payload["input_refs"]},
    }, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
