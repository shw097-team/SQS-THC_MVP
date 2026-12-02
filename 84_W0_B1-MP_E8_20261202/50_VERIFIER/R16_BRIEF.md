# R16 brief — independent verification of four W0 product candidates

You are the independent checker. You did not write these products and you must not trust the Maker's
scripts or numbers. Work only from: the four product files, the pinned SPEC files, and your own reading.

Root: C:\Projects\Agent_Workspace\SQS-THC_MVP_Workspace\SST_PLP_PH01_W0_B1-MP_E8_20261202\50_VERIFIER

## Inputs
- candidate\SourceChildLedger.draft.v2.md      (B3, expect 365 units)
- candidate\WheelAdmissionPlan.draft.v5.md     (B5, expect 85 units)
- candidate\FHSConsumerExitEdge.draft.v2.md    (B6, expect 119 units)
- candidate\W0Handoff-TT.draft.v2.md           (B7, expect 21 units)
- expected\pins.json   — declared sha256 per product and per SPEC file
- expected\specs.json  — absolute paths of the four SPEC bodies

Each product carries exactly one machine payload:
  <!-- MACHINE_PAYLOAD_BEGIN -->  ```json {…} ```  <!-- MACHINE_PAYLOAD_END -->

## What to do (in this order, and report each step)
1. sha256 each product file; compare with pins. State match/mismatch with both values.
2. sha256 each SPEC file named in specs.json; compare with pins.spec_pins. State match/mismatch.
3. Parse each payload. Report: unit count, distinct unit_id count, distinct (key or ref) count,
   and the per-kind histogram.
4. Independently derive the expected unit set from the SPEC body: every `<!-- UNIT_BEGIN X -->`
   is followed (within a few lines) by a ```json unit block; collect unit_id, key, kind.
   Compare with the payload as a two-way set difference on unit_id, and on (unit_id, key, kind).
   Report missing and extra explicitly. Do not reuse the Maker's code to do this.
5. For B7 only: confirm `hold_set` is a per-key array of objects each with full_key, reason, owner,
   resume_input; confirm every FUO_STATE unit's ref appears in it. Report counts.
6. For B5 only: confirm every unit's `detail` is a JSON object and that units of kind WHEEL_SLOT
   carry slot/pin/abi/parity_expectation.
7. Discriminating power: in a scratch copy (outside candidate\), make five single-field mutations of
   your own choosing (e.g. change one disposition, delete one unit, duplicate one unit_id, truncate
   one detail, replace hold_set with a list of strings) and show that a reasonable reader rejects
   each. State which mutation, if any, was NOT detectable — that is a finding, not a failure of yours.
8. Independence statement: say plainly whether your model/process is the same as the Maker's, and
   what that does and does not prove.

## Output
Write exactly one file:
  50_VERIFIER\verdict\R16_codex_verdict.json
Schema:
{
 "schema": "SST.PH01.W0.E8.R16Verdict/1",
 "checker": "codex exec",
 "checker_model": "<as reported by the runtime, or UNKNOWN>",
 "checked_at": "<iso8601>",
 "products": [{"name":..., "sha256":..., "sha_match":bool, "units":int, "set_diff":{"missing":int,"extra":int},
               "result":"PASS|FAIL", "findings":[...]}],
 "spec_identity": [{"bid":..., "sha_match":bool}],
 "mutations": [{"product":..., "mutation":..., "rejected":bool}],
 "independence": "...",
 "result": "PASS|REJECT",
 "first_fail": null
}
Exit 0 if you conclude PASS, 3 if REJECT. Do not modify anything under candidate\ or expected\.
