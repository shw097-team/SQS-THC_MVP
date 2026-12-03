# W0Handoff-TT.draft.md

> v7 candidate：21 原 Unit；只更正 `hold_reason_rule.measured`——v6 沿用的「382 筆文字差異」是**上一代產物集**的數字（當時未含 B6 的 51 筆），以現行五份產品重算為 **331**（B3 275＋B5 56；B4 66、B6 51、B7 5 逐字相同）。本次同時寫明比較規則，使數字可重跑。`hold_set`／`units`／`expected_set`／`input_refs` 與 v6 逐項相同；`version` 3→4；v1–v6 LastGood；未簽。

| # | Unit | Ref | Kind | Disposition |
| 1 | B7.U0001 | `F14.MIN_STOP` | RECOVERY | KEEP |
| 2 | B7.U0002 | `F14.FULL_DURABLE` | RECOVERY | DEFER |
| 3 | B7.U0003 | `SEAM:S1 Source/Intent/Profile` | AUTHORITY_SEAM | KEEP_SEAM |
| 4 | B7.U0004 | `SEAM:S2 PI→PD/ECP/TQAEP` | AUTHORITY_SEAM | KEEP_SEAM |
| 5 | B7.U0005 | `SEAM:S3 Plan/Policy→HGK` | AUTHORITY_SEAM | KEEP_SEAM |
| 6 | B7.U0006 | `SEAM:S4 Work→Hermes/Codex→World` | AUTHORITY_SEAM | KEEP_SEAM |
| 7 | B7.U0007 | `SEAM:S5 Raw/Oracle→Checker/Publisher` | AUTHORITY_SEAM | KEEP_SEAM |
| 8 | B7.U0008 | `REQ-10::AUTHOR-SPLIT-01` | READONLY_CHILD | KEEP_READONLY |
| 9 | B7.U0009 | `REQ-10::AUTHOR-SPLIT-02` | READONLY_CHILD | KEEP_READONLY |
| 10 | B7.U0010 | `REQ-10::AUTHOR-SPLIT-03` | READONLY_CHILD | KEEP_READONLY |
| 11 | B7.U0011 | `REQ-10::AUTHOR-SPLIT-04` | READONLY_CHILD | KEEP_READONLY |
| 12 | B7.U0012 | `REQ-10::AUTHOR-SPLIT-05` | READONLY_CHILD | KEEP_READONLY |
| 13 | B7.U0013 | `REQ-10::AUTHOR-SPLIT-06` | READONLY_CHILD | KEEP_READONLY |
| 14 | B7.U0014 | `PH01_CORE_USABLE` | FUO_STATE | EXPECTED_NOT_OBSERVED |
| 15 | B7.U0015 | `PH01_LIVE_READ_QUALIFIED` | FUO_STATE | EXPECTED_NOT_OBSERVED |
| 16 | B7.U0016 | `PH01_ENGINEERING_QUALIFIED` | FUO_STATE | EXPECTED_NOT_OBSERVED |
| 17 | B7.U0017 | `PH01_UX_QUALIFIED` | FUO_STATE | EXPECTED_NOT_OBSERVED |
| 18 | B7.U0018 | `PH01_OVERALL` | FUO_STATE | EXPECTED_NOT_OBSERVED |
| 19 | B7.U0019 | `Q01_Q02_Q03` | HANDOFF | DRAFTED |
| 20 | B7.U0020 | `B8_RETURN` | HANDOFF | DRAFTED |
| 21 | B7.U0021 | `WAVE_SLICE_MAP` | HANDOFF | DRAFTED |

<!-- MACHINE_PAYLOAD_BEGIN -->
```json
{
 "tt_id": "W0Handoff-TT",
 "version": 4,
 "effect": "SOURCE_READ",
 "fin_order": "DENY",
 "expected_set": [
  "SourceChildLedger",
  "BrownfieldFitGap",
  "FHSConsumerExitEdge",
  "WheelAdmissionPlan",
  "W0Handoff-TT"
 ],
 "input_refs": {
  "b3": "b9400813dfe8eae5ca9d6225c0f881bc78739211e08bb90e429a3bf0c8d348c1",
  "b5": "f52c7f9f4db162ca712f9f267cb47e0ad3a8be08fbabb46c197af72c4e19e857",
  "b6": "c936e936a0945ca83cf94d588361ad0cf9a5936737bc7f343db0f5ed149fa7a5",
  "b4": "914d29415e7dc4c81ac0fdf1d71dd00cd82a37cb27f55741623adf61b3facd80"
 },
 "hold_set": [
  {
   "source": "B3",
   "full_key": "CAP:CAP-CONTRACT",
   "unit_id": "B3.U0316",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CAP:CAP-DELIVERY",
   "unit_id": "B3.U0326",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CAP:CAP-DEV",
   "unit_id": "B3.U0315",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CAP:CAP-FACT",
   "unit_id": "B3.U0324",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CAP:CAP-FIN",
   "unit_id": "B3.U0309",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CAP:CAP-GUI",
   "unit_id": "B3.U0321",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CAP:CAP-METHOD",
   "unit_id": "B3.U0320",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CAP:CAP-OPS",
   "unit_id": "B3.U0319",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CAP:CAP-REPLAY",
   "unit_id": "B3.U0313",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CAP:CAP-RIGHTS",
   "unit_id": "B3.U0311",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CAP:CAP-RISK",
   "unit_id": "B3.U0323",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CAP:CAP-RUNTIME",
   "unit_id": "B3.U0314",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CAP:CAP-SEARCH",
   "unit_id": "B3.U0312",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CAP:CAP-SHARED",
   "unit_id": "B3.U0325",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CAP:CAP-TEST",
   "unit_id": "B3.U0317",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CAP:CAP-TIME",
   "unit_id": "B3.U0310",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CAP:CAP-UX",
   "unit_id": "B3.U0318",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CAP:CAP-XSCOMP",
   "unit_id": "B3.U0322",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-06",
   "unit_id": "B3.U0129",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-07",
   "unit_id": "B3.U0130",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-08",
   "unit_id": "B3.U0131",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-09",
   "unit_id": "B3.U0132",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-10",
   "unit_id": "B3.U0133",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-11",
   "unit_id": "B3.U0134",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-12",
   "unit_id": "B3.U0135",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-13",
   "unit_id": "B3.U0136",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-14",
   "unit_id": "B3.U0137",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-15",
   "unit_id": "B3.U0138",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-16",
   "unit_id": "B3.U0139",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-17",
   "unit_id": "B3.U0140",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-18",
   "unit_id": "B3.U0141",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-19",
   "unit_id": "B3.U0142",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-20",
   "unit_id": "B3.U0143",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-21",
   "unit_id": "B3.U0144",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-22",
   "unit_id": "B3.U0145",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-23",
   "unit_id": "B3.U0146",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-24",
   "unit_id": "B3.U0147",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-25",
   "unit_id": "B3.U0148",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-26",
   "unit_id": "B3.U0149",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-27",
   "unit_id": "B3.U0150",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-28",
   "unit_id": "B3.U0151",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-29",
   "unit_id": "B3.U0152",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-30",
   "unit_id": "B3.U0153",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-31",
   "unit_id": "B3.U0154",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-32",
   "unit_id": "B3.U0155",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-33",
   "unit_id": "B3.U0156",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-34",
   "unit_id": "B3.U0157",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-35",
   "unit_id": "B3.U0158",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-36",
   "unit_id": "B3.U0159",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-37",
   "unit_id": "B3.U0160",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-38",
   "unit_id": "B3.U0161",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-39",
   "unit_id": "B3.U0162",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-40",
   "unit_id": "B3.U0163",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-41",
   "unit_id": "B3.U0164",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-42",
   "unit_id": "B3.U0165",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-43",
   "unit_id": "B3.U0166",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-44",
   "unit_id": "B3.U0167",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-45",
   "unit_id": "B3.U0168",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-46",
   "unit_id": "B3.U0169",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-47",
   "unit_id": "B3.U0170",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-48",
   "unit_id": "B3.U0171",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-49",
   "unit_id": "B3.U0172",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-50",
   "unit_id": "B3.U0173",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-51",
   "unit_id": "B3.U0174",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-52",
   "unit_id": "B3.U0175",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-53",
   "unit_id": "B3.U0176",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-54",
   "unit_id": "B3.U0177",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-55",
   "unit_id": "B3.U0178",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-56",
   "unit_id": "B3.U0179",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-57",
   "unit_id": "B3.U0180",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-58",
   "unit_id": "B3.U0181",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-59",
   "unit_id": "B3.U0182",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-60",
   "unit_id": "B3.U0183",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "CH-61",
   "unit_id": "B3.U0184",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "F14.FULL_DURABLE",
   "unit_id": "B3.U0360",
   "reason": "EXACT_NOT_READY::PH02_ROUTE_OUT",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "F14.MIN_STOP",
   "unit_id": "B3.U0359",
   "reason": "POINTER_HOLD::APPLICABLE_DESIGN",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "F:F01",
   "unit_id": "B3.U0275",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "F:F02",
   "unit_id": "B3.U0276",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "F:F03",
   "unit_id": "B3.U0277",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "F:F04",
   "unit_id": "B3.U0278",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "F:F05",
   "unit_id": "B3.U0279",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "F:F06",
   "unit_id": "B3.U0280",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "F:F07",
   "unit_id": "B3.U0281",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "F:F08",
   "unit_id": "B3.U0282",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "F:F09",
   "unit_id": "B3.U0283",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "F:F10",
   "unit_id": "B3.U0284",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "F:F11",
   "unit_id": "B3.U0285",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "F:F12",
   "unit_id": "B3.U0286",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "F:F13",
   "unit_id": "B3.U0287",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "F:F14",
   "unit_id": "B3.U0288",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "F:F15",
   "unit_id": "B3.U0289",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "F:F16",
   "unit_id": "B3.U0290",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PIPD-LS-PKG:DOC-00",
   "unit_id": "B3.U0012",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PIPD-LS-PKG:DOC-01",
   "unit_id": "B3.U0013",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PIPD-LS-PKG:DOC-02",
   "unit_id": "B3.U0014",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PIPD-LS-PKG:DOC-03",
   "unit_id": "B3.U0015",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PIPD-LS-PKG:DOC-04",
   "unit_id": "B3.U0016",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PIPD-LS-PKG:DOC-05",
   "unit_id": "B3.U0017",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PIPD-LS-PKG:DOC-06",
   "unit_id": "B3.U0018",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PIPD-LS-PKG:DOC-07",
   "unit_id": "B3.U0019",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PIPD-LS-PKG:DOC-08",
   "unit_id": "B3.U0020",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PIPD-LS-PKG:DOC-09",
   "unit_id": "B3.U0021",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PIPD-LS-PKG:DOC-10",
   "unit_id": "B3.U0022",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PIPD-LS-PKG:DOC-11",
   "unit_id": "B3.U0023",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PIPD-LS-PKG:DOC-12",
   "unit_id": "B3.U0024",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PIPD-LS-PKG:DOC-13",
   "unit_id": "B3.U0025",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PIPD-LS-PKG:DOC-14",
   "unit_id": "B3.U0026",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PIPD-LS-PKG:DOC-15",
   "unit_id": "B3.U0027",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PIPD-LS-PKG:DOC-16",
   "unit_id": "B3.U0028",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PIPD-LS-PKG:DOC-17",
   "unit_id": "B3.U0029",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PIPD-LS-PKG:DOC-18",
   "unit_id": "B3.U0030",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PIPD-LS-PKG:DOC-19",
   "unit_id": "B3.U0031",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PIPD-LS-PKG:DOC-20",
   "unit_id": "B3.U0032",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PIPD-LS-PKG:DOC-21",
   "unit_id": "B3.U0033",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PIPD-LS-PKG:DOC-22",
   "unit_id": "B3.U0034",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PIPD-LS-PKG:DOC-23",
   "unit_id": "B3.U0035",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PIPD-LS-PKG:DOC-24",
   "unit_id": "B3.U0036",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PIPD-LS-PKG:DOC-25",
   "unit_id": "B3.U0037",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PIPD-LS-PKG:DOC-26",
   "unit_id": "B3.U0038",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PIPD-LS-PKG:DOC-27",
   "unit_id": "B3.U0039",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PIPD-LS-PKG:DOC-28",
   "unit_id": "B3.U0040",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PIPD-LS-PKG:DOC-29",
   "unit_id": "B3.U0041",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PLP-02",
   "unit_id": "B3.U0106",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PLP-03",
   "unit_id": "B3.U0107",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PLP-04",
   "unit_id": "B3.U0108",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PLP-08",
   "unit_id": "B3.U0112",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PLP-09",
   "unit_id": "B3.U0113",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PLP-10",
   "unit_id": "B3.U0114",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PLP-11",
   "unit_id": "B3.U0115",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PLP-12",
   "unit_id": "B3.U0116",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PLP-13",
   "unit_id": "B3.U0117",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PLP-14",
   "unit_id": "B3.U0118",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PLP-15",
   "unit_id": "B3.U0119",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PLP-16",
   "unit_id": "B3.U0120",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PLP-17",
   "unit_id": "B3.U0121",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PLP-18",
   "unit_id": "B3.U0122",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PROTECTED:CH-00",
   "unit_id": "B3.U0349",
   "reason": "POINTER_HOLD::APPLICABLE_DESIGN",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PROTECTED:CH-01",
   "unit_id": "B3.U0350",
   "reason": "POINTER_HOLD::APPLICABLE_DESIGN",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PROTECTED:CH-02",
   "unit_id": "B3.U0357",
   "reason": "POINTER_HOLD::APPLICABLE_DESIGN",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PROTECTED:CH-03",
   "unit_id": "B3.U0351",
   "reason": "POINTER_HOLD::APPLICABLE_DESIGN",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PROTECTED:CH-04",
   "unit_id": "B3.U0358",
   "reason": "POINTER_HOLD::APPLICABLE_DESIGN",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PROTECTED:CH-41",
   "unit_id": "B3.U0352",
   "reason": "POINTER_HOLD::APPLICABLE_DESIGN",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PROTECTED:CH-42",
   "unit_id": "B3.U0353",
   "reason": "POINTER_HOLD::APPLICABLE_DESIGN",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PROTECTED:CH-59",
   "unit_id": "B3.U0354",
   "reason": "POINTER_HOLD::APPLICABLE_DESIGN",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PROTECTED:PLP-00",
   "unit_id": "B3.U0355",
   "reason": "POINTER_HOLD::APPLICABLE_DESIGN",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PROTECTED:PLP-01",
   "unit_id": "B3.U0356",
   "reason": "POINTER_HOLD::APPLICABLE_DESIGN",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "PROTECTED:PLP-04",
   "unit_id": "B3.U0348",
   "reason": "POINTER_HOLD::APPLICABLE_DESIGN",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ-07::AUTHOR-SPLIT-01::GLOBAL_ROUTE",
   "unit_id": "B3.U0220",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ-07::AUTHOR-SPLIT-02::GLOBAL_ROUTE",
   "unit_id": "B3.U0221",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ-07::AUTHOR-SPLIT-03::GLOBAL_ROUTE",
   "unit_id": "B3.U0222",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ-07::AUTHOR-SPLIT-04::GLOBAL_ROUTE",
   "unit_id": "B3.U0223",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ-07::AUTHOR-SPLIT-05::GLOBAL_ROUTE",
   "unit_id": "B3.U0224",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ-08::AUTHOR-SPLIT-01::GLOBAL_ROUTE",
   "unit_id": "B3.U0225",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ-08::AUTHOR-SPLIT-02::GLOBAL_ROUTE",
   "unit_id": "B3.U0226",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ-08::AUTHOR-SPLIT-03::GLOBAL_ROUTE",
   "unit_id": "B3.U0227",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ-09::AUTHOR-SPLIT-01::GLOBAL_ROUTE",
   "unit_id": "B3.U0228",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ-09::AUTHOR-SPLIT-02::GLOBAL_ROUTE",
   "unit_id": "B3.U0229",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ-09::AUTHOR-SPLIT-03::GLOBAL_ROUTE",
   "unit_id": "B3.U0230",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ-09::AUTHOR-SPLIT-04::GLOBAL_ROUTE",
   "unit_id": "B3.U0231",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ-13::AUTHOR-SPLIT-01::GLOBAL_ROUTE",
   "unit_id": "B3.U0250",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ-13::AUTHOR-SPLIT-02::GLOBAL_ROUTE",
   "unit_id": "B3.U0251",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ-13::AUTHOR-SPLIT-03::GLOBAL_ROUTE",
   "unit_id": "B3.U0252",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ-13::AUTHOR-SPLIT-04::GLOBAL_ROUTE",
   "unit_id": "B3.U0253",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ-13::AUTHOR-SPLIT-05::GLOBAL_ROUTE",
   "unit_id": "B3.U0254",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ-13::AUTHOR-SPLIT-06::GLOBAL_ROUTE",
   "unit_id": "B3.U0255",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ-17::AUTHOR-SPLIT-01::GLOBAL_ROUTE",
   "unit_id": "B3.U0268",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ-17::AUTHOR-SPLIT-02::GLOBAL_ROUTE",
   "unit_id": "B3.U0269",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ-17::AUTHOR-SPLIT-03::GLOBAL_ROUTE",
   "unit_id": "B3.U0270",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ-17::AUTHOR-SPLIT-04::GLOBAL_ROUTE",
   "unit_id": "B3.U0271",
   "reason": "EXACT_NOT_READY::PRESERVE_ROUTE",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ:REQ-01",
   "unit_id": "B3.U0291",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ:REQ-02",
   "unit_id": "B3.U0292",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ:REQ-03",
   "unit_id": "B3.U0293",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ:REQ-04",
   "unit_id": "B3.U0294",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ:REQ-05",
   "unit_id": "B3.U0295",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ:REQ-06",
   "unit_id": "B3.U0296",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ:REQ-07",
   "unit_id": "B3.U0297",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ:REQ-08",
   "unit_id": "B3.U0298",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ:REQ-09",
   "unit_id": "B3.U0299",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ:REQ-10",
   "unit_id": "B3.U0300",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ:REQ-11",
   "unit_id": "B3.U0301",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ:REQ-12",
   "unit_id": "B3.U0302",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ:REQ-13",
   "unit_id": "B3.U0303",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ:REQ-14",
   "unit_id": "B3.U0304",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ:REQ-15",
   "unit_id": "B3.U0305",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ:REQ-16",
   "unit_id": "B3.U0306",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ:REQ-17",
   "unit_id": "B3.U0307",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "REQ:REQ-18",
   "unit_id": "B3.U0308",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SEAM:S1 Source/Intent/Profile",
   "unit_id": "B3.U0361",
   "reason": "POINTER_HOLD::APPLICABLE_DESIGN",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SEAM:S2 PI→PD/ECP/TQAEP",
   "unit_id": "B3.U0362",
   "reason": "POINTER_HOLD::APPLICABLE_DESIGN",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SEAM:S3 Plan/Policy→HGK",
   "unit_id": "B3.U0363",
   "reason": "POINTER_HOLD::APPLICABLE_DESIGN",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SEAM:S4 Work→Hermes/Codex→World",
   "unit_id": "B3.U0364",
   "reason": "POINTER_HOLD::APPLICABLE_DESIGN",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SEAM:S5 Raw/Oracle→Checker/Publisher",
   "unit_id": "B3.U0365",
   "reason": "POINTER_HOLD::APPLICABLE_DESIGN",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SKILL:EC-T01",
   "unit_id": "B3.U0342",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SKILL:EC-T02",
   "unit_id": "B3.U0343",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SKILL:EC-T03",
   "unit_id": "B3.U0344",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SKILL:EC-T04",
   "unit_id": "B3.U0345",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SKILL:EC-T05",
   "unit_id": "B3.U0346",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SKILL:EC-T06",
   "unit_id": "B3.U0347",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SKILL:SK-T01",
   "unit_id": "B3.U0327",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SKILL:SK-T02",
   "unit_id": "B3.U0328",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SKILL:SK-T03",
   "unit_id": "B3.U0329",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SKILL:SK-T04",
   "unit_id": "B3.U0330",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SKILL:SK-T05",
   "unit_id": "B3.U0331",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SKILL:SK-T06",
   "unit_id": "B3.U0332",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SKILL:SK-T07",
   "unit_id": "B3.U0333",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SKILL:SK-T08",
   "unit_id": "B3.U0334",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SKILL:SK-T09",
   "unit_id": "B3.U0335",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SKILL:SK-T10",
   "unit_id": "B3.U0336",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SKILL:SK-T11",
   "unit_id": "B3.U0337",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SKILL:SK-T12",
   "unit_id": "B3.U0338",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SKILL:SK-T13",
   "unit_id": "B3.U0339",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SKILL:SK-T14",
   "unit_id": "B3.U0340",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SKILL:SK-T15",
   "unit_id": "B3.U0341",
   "reason": "EXACT_NOT_READY::SOURCE_INTERFACE_ONLY",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SQS-ENG:DOC-00",
   "unit_id": "B3.U0042",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SQS-ENG:DOC-01",
   "unit_id": "B3.U0043",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SQS-ENG:DOC-02",
   "unit_id": "B3.U0044",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SQS-ENG:DOC-03",
   "unit_id": "B3.U0045",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SQS-ENG:DOC-04",
   "unit_id": "B3.U0046",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SQS-ENG:DOC-05",
   "unit_id": "B3.U0047",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SQS-ENG:DOC-06",
   "unit_id": "B3.U0048",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SQS-ENG:DOC-07",
   "unit_id": "B3.U0049",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SQS-ENG:DOC-08",
   "unit_id": "B3.U0050",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SQS-ENG:DOC-09",
   "unit_id": "B3.U0051",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SQS-ENG:DOC-10",
   "unit_id": "B3.U0052",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SQS-ENG:DOC-11",
   "unit_id": "B3.U0053",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "SQS-ENG:DOC-12",
   "unit_id": "B3.U0054",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-ECP:DOC-00",
   "unit_id": "B3.U0085",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-ECP:DOC-01",
   "unit_id": "B3.U0086",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-ECP:DOC-02",
   "unit_id": "B3.U0087",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-ECP:DOC-03",
   "unit_id": "B3.U0088",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-ECP:DOC-04",
   "unit_id": "B3.U0089",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-ECP:DOC-05",
   "unit_id": "B3.U0090",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-ECP:DOC-06",
   "unit_id": "B3.U0091",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-ECP:DOC-07",
   "unit_id": "B3.U0092",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-ECP:DOC-08",
   "unit_id": "B3.U0093",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-ECP:DOC-09",
   "unit_id": "B3.U0094",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-ECP:DOC-10",
   "unit_id": "B3.U0095",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-ECP:DOC-11",
   "unit_id": "B3.U0096",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-ECP:DOC-12",
   "unit_id": "B3.U0097",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-ECP:DOC-13",
   "unit_id": "B3.U0098",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-ECP:DOC-14",
   "unit_id": "B3.U0099",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-ECP:DOC-15",
   "unit_id": "B3.U0100",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-ECP:DOC-16",
   "unit_id": "B3.U0101",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-ECP:DOC-17",
   "unit_id": "B3.U0102",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-ECP:DOC-18",
   "unit_id": "B3.U0103",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-FSDT:DOC-00",
   "unit_id": "B3.U0055",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-FSDT:DOC-01",
   "unit_id": "B3.U0056",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-FSDT:DOC-02",
   "unit_id": "B3.U0057",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-FSDT:DOC-03",
   "unit_id": "B3.U0058",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-FSDT:DOC-04",
   "unit_id": "B3.U0059",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-FSDT:DOC-05",
   "unit_id": "B3.U0060",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-FSDT:DOC-06",
   "unit_id": "B3.U0061",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-FSDT:DOC-07",
   "unit_id": "B3.U0062",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-FSDT:DOC-08",
   "unit_id": "B3.U0063",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-FSDT:DOC-09",
   "unit_id": "B3.U0064",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-FSDT:DOC-10",
   "unit_id": "B3.U0065",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-FSDT:DOC-11",
   "unit_id": "B3.U0066",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-FSDT:DOC-12",
   "unit_id": "B3.U0067",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-FSDT:DOC-13",
   "unit_id": "B3.U0068",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-FSDT:DOC-14",
   "unit_id": "B3.U0069",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-FSDT:DOC-15",
   "unit_id": "B3.U0070",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-FSDT:DOC-16",
   "unit_id": "B3.U0071",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-FSDT:DOC-17",
   "unit_id": "B3.U0072",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-FSDT:DOC-18",
   "unit_id": "B3.U0073",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-FSDT:DOC-19",
   "unit_id": "B3.U0074",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-FSDT:DOC-20",
   "unit_id": "B3.U0075",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-FSDT:DOC-21",
   "unit_id": "B3.U0076",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-FSDT:DOC-22",
   "unit_id": "B3.U0077",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-FSDT:DOC-23",
   "unit_id": "B3.U0078",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-FSDT:DOC-24",
   "unit_id": "B3.U0079",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-FSDT:DOC-25",
   "unit_id": "B3.U0080",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-FSDT:DOC-26",
   "unit_id": "B3.U0081",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-FSDT:DOC-27",
   "unit_id": "B3.U0082",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-FSDT:DOC-28",
   "unit_id": "B3.U0083",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B3",
   "full_key": "TWICT-FSDT:DOC-29",
   "unit_id": "B3.U0084",
   "reason": "EXACT_NOT_READY::APPLICABLE_SOURCE_TRACE_ATOMIZATION_HOLD",
   "owner": "Original Source／PH00 Reader（B3 唯一 Writer）",
   "resume_input": "original source clause value / PH00 Reader ratification"
  },
  {
   "source": "B4",
   "full_key": "AUTHORITY:Hermes/Codex runner",
   "unit_id": "B4.U0055",
   "reason": "NO_RESOLVABLE_ASSET",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "AUTHORITY:Original Policy/Issuer",
   "unit_id": "B4.U0054",
   "reason": "NO_RESOLVABLE_ASSET",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "AUTHORITY:R00 Human OWNER",
   "unit_id": "B4.U0053",
   "reason": "NO_RESOLVABLE_ASSET",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "AUTHORITY:R09",
   "unit_id": "B4.U0056",
   "reason": "NO_RESOLVABLE_ASSET",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "AUTHORITY:R13",
   "unit_id": "B4.U0057",
   "reason": "NO_RESOLVABLE_ASSET",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "AUTHORITY:R16",
   "unit_id": "B4.U0058",
   "reason": "NO_RESOLVABLE_ASSET",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "AUTHORITY:R18",
   "unit_id": "B4.U0059",
   "reason": "NO_RESOLVABLE_ASSET",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "BASE-001",
   "unit_id": "B4.U0010",
   "reason": "BASENAME_ONLY_LEAD",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "exact repo path or an Owner-ratified replacement locator"
  },
  {
   "source": "B4",
   "full_key": "BASE-001",
   "unit_id": "B4.U0010",
   "reason": "BASENAME_ONLY_LEAD",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "BASE-002",
   "unit_id": "B4.U0011",
   "reason": "BASENAME_ONLY_LEAD",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "exact repo path or an Owner-ratified replacement locator"
  },
  {
   "source": "B4",
   "full_key": "BASE-002",
   "unit_id": "B4.U0011",
   "reason": "BASENAME_ONLY_LEAD",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "BASE-003",
   "unit_id": "B4.U0012",
   "reason": "BASENAME_ONLY_LEAD",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "exact repo path or an Owner-ratified replacement locator"
  },
  {
   "source": "B4",
   "full_key": "BASE-003",
   "unit_id": "B4.U0012",
   "reason": "BASENAME_ONLY_LEAD",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "BASE-004",
   "unit_id": "B4.U0013",
   "reason": "BASENAME_ONLY_LEAD",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "exact repo path or an Owner-ratified replacement locator"
  },
  {
   "source": "B4",
   "full_key": "BASE-004",
   "unit_id": "B4.U0013",
   "reason": "BASENAME_ONLY_LEAD",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "BASE-005",
   "unit_id": "B4.U0014",
   "reason": "BASENAME_ONLY_LEAD",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "exact repo path or an Owner-ratified replacement locator"
  },
  {
   "source": "B4",
   "full_key": "BASE-005",
   "unit_id": "B4.U0014",
   "reason": "BASENAME_ONLY_LEAD",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "BASE-006",
   "unit_id": "B4.U0015",
   "reason": "NO_RESOLVABLE_ASSET",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "BASE-007",
   "unit_id": "B4.U0016",
   "reason": "PATH_UNBOUND",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "exact repo path or an Owner-ratified replacement locator"
  },
  {
   "source": "B4",
   "full_key": "BASE-007",
   "unit_id": "B4.U0016",
   "reason": "PATH_UNBOUND",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "BASE-008",
   "unit_id": "B4.U0017",
   "reason": "NO_RESOLVABLE_ASSET",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "BASE-009",
   "unit_id": "B4.U0018",
   "reason": "PATH_UNBOUND",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "exact repo path or an Owner-ratified replacement locator"
  },
  {
   "source": "B4",
   "full_key": "BASE-009",
   "unit_id": "B4.U0018",
   "reason": "PATH_UNBOUND",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "BASE-010",
   "unit_id": "B4.U0019",
   "reason": "PATH_UNBOUND",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "exact repo path or an Owner-ratified replacement locator"
  },
  {
   "source": "B4",
   "full_key": "BASE-010",
   "unit_id": "B4.U0019",
   "reason": "PATH_UNBOUND",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "BASE-011",
   "unit_id": "B4.U0020",
   "reason": "PATH_UNBOUND",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "exact repo path or an Owner-ratified replacement locator"
  },
  {
   "source": "B4",
   "full_key": "BASE-011",
   "unit_id": "B4.U0020",
   "reason": "PATH_UNBOUND",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "BASE-012",
   "unit_id": "B4.U0021",
   "reason": "PATH_UNBOUND",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "exact repo path or an Owner-ratified replacement locator"
  },
  {
   "source": "B4",
   "full_key": "BASE-012",
   "unit_id": "B4.U0021",
   "reason": "PATH_UNBOUND",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "BASE-013",
   "unit_id": "B4.U0022",
   "reason": "PATH_UNBOUND",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "exact repo path or an Owner-ratified replacement locator"
  },
  {
   "source": "B4",
   "full_key": "BASE-013",
   "unit_id": "B4.U0022",
   "reason": "PATH_UNBOUND",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "BASE-014",
   "unit_id": "B4.U0023",
   "reason": "PATH_UNBOUND",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "exact repo path or an Owner-ratified replacement locator"
  },
  {
   "source": "B4",
   "full_key": "BASE-014",
   "unit_id": "B4.U0023",
   "reason": "PATH_UNBOUND",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "BASE-015",
   "unit_id": "B4.U0024",
   "reason": "PATH_UNBOUND",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "exact repo path or an Owner-ratified replacement locator"
  },
  {
   "source": "B4",
   "full_key": "BASE-015",
   "unit_id": "B4.U0024",
   "reason": "PATH_UNBOUND",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "BASE-016",
   "unit_id": "B4.U0025",
   "reason": "PATH_UNBOUND",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "exact repo path or an Owner-ratified replacement locator"
  },
  {
   "source": "B4",
   "full_key": "BASE-016",
   "unit_id": "B4.U0025",
   "reason": "PATH_UNBOUND",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "BASE-017",
   "unit_id": "B4.U0026",
   "reason": "PATH_UNBOUND",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "exact repo path or an Owner-ratified replacement locator"
  },
  {
   "source": "B4",
   "full_key": "BASE-017",
   "unit_id": "B4.U0026",
   "reason": "PATH_UNBOUND",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "BASE-018",
   "unit_id": "B4.U0027",
   "reason": "PATH_UNBOUND",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "exact repo path or an Owner-ratified replacement locator"
  },
  {
   "source": "B4",
   "full_key": "BASE-018",
   "unit_id": "B4.U0027",
   "reason": "PATH_UNBOUND",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "F14.FULL_DURABLE",
   "unit_id": "B4.U0047",
   "reason": "NO_RESOLVABLE_ASSET",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "F14.MIN_STOP",
   "unit_id": "B4.U0046",
   "reason": "NO_RESOLVABLE_ASSET",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "FDA:at_simulated_order",
   "unit_id": "B4.U0037",
   "reason": "NO_RESOLVABLE_ASSET",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "FDA:broker_external_event_read",
   "unit_id": "B4.U0038",
   "reason": "NO_RESOLVABLE_ASSET",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "FDA:broker_live_submit",
   "unit_id": "B4.U0039",
   "reason": "NO_RESOLVABLE_ASSET",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "FDA:radar_signal",
   "unit_id": "B4.U0034",
   "reason": "NO_RESOLVABLE_ASSET",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "FDA:watch_ui",
   "unit_id": "B4.U0033",
   "reason": "NO_RESOLVABLE_ASSET",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "FDA:xs_backtest",
   "unit_id": "B4.U0036",
   "reason": "NO_RESOLVABLE_ASSET",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "FDA:xs_compile",
   "unit_id": "B4.U0035",
   "reason": "NO_RESOLVABLE_ASSET",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "KERNEL:capability",
   "unit_id": "B4.U0032",
   "reason": "NO_RESOLVABLE_ASSET",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "KERNEL:fsdt",
   "unit_id": "B4.U0028",
   "reason": "NO_RESOLVABLE_ASSET",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "KERNEL:harness",
   "unit_id": "B4.U0031",
   "reason": "NO_RESOLVABLE_ASSET",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "KERNEL:knowledge",
   "unit_id": "B4.U0030",
   "reason": "NO_RESOLVABLE_ASSET",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "KERNEL:temporal",
   "unit_id": "B4.U0029",
   "reason": "NO_RESOLVABLE_ASSET",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "PROTECTED:CH-05",
   "unit_id": "B4.U0043",
   "reason": "NO_RESOLVABLE_ASSET",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "PROTECTED:CH-09",
   "unit_id": "B4.U0044",
   "reason": "NO_RESOLVABLE_ASSET",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "PROTECTED:CH-11",
   "unit_id": "B4.U0045",
   "reason": "NO_RESOLVABLE_ASSET",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "PROTECTED:CH-53",
   "unit_id": "B4.U0040",
   "reason": "NO_RESOLVABLE_ASSET",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "PROTECTED:PLP-05",
   "unit_id": "B4.U0041",
   "reason": "NO_RESOLVABLE_ASSET",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "PROTECTED:PLP-06",
   "unit_id": "B4.U0042",
   "reason": "NO_RESOLVABLE_ASSET",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "SEAM:S1 Source/Intent/Profile",
   "unit_id": "B4.U0048",
   "reason": "NO_RESOLVABLE_ASSET",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "SEAM:S2 PI→PD/ECP/TQAEP",
   "unit_id": "B4.U0049",
   "reason": "NO_RESOLVABLE_ASSET",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "SEAM:S3 Plan/Policy→HGK",
   "unit_id": "B4.U0050",
   "reason": "NO_RESOLVABLE_ASSET",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "SEAM:S4 Work→Hermes/Codex→World",
   "unit_id": "B4.U0051",
   "reason": "NO_RESOLVABLE_ASSET",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B4",
   "full_key": "SEAM:S5 Raw/Oracle→Checker/Publisher",
   "unit_id": "B4.U0052",
   "reason": "NO_RESOLVABLE_ASSET",
   "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "resume_input": "real functional probe + authority seam + physical evidence"
  },
  {
   "source": "B5",
   "full_key": "SLOT:CONTRACT-ABI",
   "unit_id": "B5.U0084",
   "reason": "WHEEL_DECISION_FORMED",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "SLOT:FHS-EXIT",
   "unit_id": "B5.U0085",
   "reason": "WHEEL_DECISION_FORMED",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-001::ROUTE",
   "unit_id": "B5.U0030",
   "reason": "E00_DESIGN_ONLY",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-002::ROUTE",
   "unit_id": "B5.U0031",
   "reason": "E00_DESIGN_ONLY",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-003::ROUTE",
   "unit_id": "B5.U0032",
   "reason": "E00_DESIGN_ONLY",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-004::ROUTE",
   "unit_id": "B5.U0033",
   "reason": "E00_DESIGN_ONLY",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-005::ROUTE",
   "unit_id": "B5.U0034",
   "reason": "E00_DESIGN_ONLY",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-006::ROUTE",
   "unit_id": "B5.U0035",
   "reason": "E00_DESIGN_ONLY",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-007::ROUTE",
   "unit_id": "B5.U0036",
   "reason": "E00_DESIGN_ONLY",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-008::ROUTE",
   "unit_id": "B5.U0037",
   "reason": "E00_DESIGN_ONLY",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-009::ROUTE",
   "unit_id": "B5.U0038",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-010::ROUTE",
   "unit_id": "B5.U0039",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-011::ROUTE",
   "unit_id": "B5.U0040",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-012::ROUTE",
   "unit_id": "B5.U0041",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-013::ROUTE",
   "unit_id": "B5.U0042",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-014::ROUTE",
   "unit_id": "B5.U0043",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-015::ROUTE",
   "unit_id": "B5.U0044",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-016::ROUTE",
   "unit_id": "B5.U0045",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-017::ROUTE",
   "unit_id": "B5.U0046",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-018::ROUTE",
   "unit_id": "B5.U0047",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-019::ROUTE",
   "unit_id": "B5.U0048",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-020::ROUTE",
   "unit_id": "B5.U0049",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-021::ROUTE",
   "unit_id": "B5.U0050",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-022::ROUTE",
   "unit_id": "B5.U0051",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-023::ROUTE",
   "unit_id": "B5.U0052",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-024::ROUTE",
   "unit_id": "B5.U0053",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-025::ROUTE",
   "unit_id": "B5.U0054",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-026::ROUTE",
   "unit_id": "B5.U0055",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-027::ROUTE",
   "unit_id": "B5.U0056",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-028::ROUTE",
   "unit_id": "B5.U0057",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-029::ROUTE",
   "unit_id": "B5.U0058",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-030::ROUTE",
   "unit_id": "B5.U0059",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-031::ROUTE",
   "unit_id": "B5.U0060",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-032::ROUTE",
   "unit_id": "B5.U0061",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-033::ROUTE",
   "unit_id": "B5.U0062",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-034::ROUTE",
   "unit_id": "B5.U0063",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-035::ROUTE",
   "unit_id": "B5.U0064",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-036::ROUTE",
   "unit_id": "B5.U0065",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-037::ROUTE",
   "unit_id": "B5.U0066",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-038::ROUTE",
   "unit_id": "B5.U0067",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-039::ROUTE",
   "unit_id": "B5.U0068",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-040::ROUTE",
   "unit_id": "B5.U0069",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-041::ROUTE",
   "unit_id": "B5.U0070",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-042::ROUTE",
   "unit_id": "B5.U0071",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-043::ROUTE",
   "unit_id": "B5.U0072",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-044::ROUTE",
   "unit_id": "B5.U0073",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-045::ROUTE",
   "unit_id": "B5.U0074",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-046::ROUTE",
   "unit_id": "B5.U0075",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-047::ROUTE",
   "unit_id": "B5.U0076",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-048::ROUTE",
   "unit_id": "B5.U0077",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-049::ROUTE",
   "unit_id": "B5.U0078",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-050::ROUTE",
   "unit_id": "B5.U0079",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-051::ROUTE",
   "unit_id": "B5.U0080",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-052::ROUTE",
   "unit_id": "B5.U0081",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-053::ROUTE",
   "unit_id": "B5.U0082",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B5",
   "full_key": "TOOL_R2_TECH54::TECH-054::ROUTE",
   "unit_id": "B5.U0083",
   "reason": "DEFER_EWI",
   "owner": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "resume_input": "authoritative requiredness / ABI / B3 atom"
  },
  {
   "source": "B6",
   "full_key": "COMPAT:SQS_Full:GENIE_Full",
   "unit_id": "B6.U0119",
   "reason": "DESIGN_ONLY",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "COMPAT:SQS_Full:GENIE_MVP",
   "unit_id": "B6.U0118",
   "reason": "DESIGN_ONLY",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "COMPAT:SQS_Full:GENIE_OFF",
   "unit_id": "B6.U0117",
   "reason": "DESIGN_ONLY",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "COMPAT:SQS_MVP:GENIE_Full",
   "unit_id": "B6.U0116",
   "reason": "DESIGN_ONLY",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "COMPAT:SQS_MVP:GENIE_MVP",
   "unit_id": "B6.U0115",
   "reason": "DESIGN_ONLY",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "COMPAT:SQS_MVP:GENIE_OFF",
   "unit_id": "B6.U0114",
   "reason": "DESIGN_ONLY",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "EXIT.CI.TEST",
   "unit_id": "B6.U0026",
   "reason": "UNKNOWN_NOT_OBSERVED",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "EXIT.DEV-admission.PIPD",
   "unit_id": "B6.U0042",
   "reason": "UNKNOWN_NOT_OBSERVED",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "EXIT.DEV-admission.POLICY",
   "unit_id": "B6.U0040",
   "reason": "UNKNOWN_NOT_OBSERVED",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "EXIT.DEV-admission.REPO",
   "unit_id": "B6.U0041",
   "reason": "UNKNOWN_NOT_OBSERVED",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "EXIT.GENIE.SW-01",
   "unit_id": "B6.U0032",
   "reason": "UNKNOWN_NOT_OBSERVED",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "EXIT.GENIE.SW-02",
   "unit_id": "B6.U0033",
   "reason": "UNKNOWN_NOT_OBSERVED",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "EXIT.GENIE.SW-03",
   "unit_id": "B6.U0034",
   "reason": "UNKNOWN_NOT_OBSERVED",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "EXIT.GENIE.SW-04",
   "unit_id": "B6.U0035",
   "reason": "UNKNOWN_NOT_OBSERVED",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "EXIT.GENIE.SW-05",
   "unit_id": "B6.U0036",
   "reason": "UNKNOWN_NOT_OBSERVED",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "EXIT.GENIE.SW-06",
   "unit_id": "B6.U0037",
   "reason": "UNKNOWN_NOT_OBSERVED",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "EXIT.GENIE.SW-07",
   "unit_id": "B6.U0038",
   "reason": "UNKNOWN_NOT_OBSERVED",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "EXIT.GENIE.SW-08",
   "unit_id": "B6.U0039",
   "reason": "UNKNOWN_NOT_OBSERVED",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "EXIT.profile.sqs-data-analysis",
   "unit_id": "B6.U0028",
   "reason": "UNKNOWN_NOT_OBSERVED",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "EXIT.profile.sqs-orchestrator",
   "unit_id": "B6.U0027",
   "reason": "UNKNOWN_NOT_OBSERVED",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "EXIT.profile.sqs-risk",
   "unit_id": "B6.U0029",
   "reason": "UNKNOWN_NOT_OBSERVED",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "EXIT.runtime.DISPATCH",
   "unit_id": "B6.U0030",
   "reason": "UNKNOWN_NOT_OBSERVED",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "EXIT.runtime.STOP",
   "unit_id": "B6.U0031",
   "reason": "UNKNOWN_NOT_OBSERVED",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "EXIT.startup.POLICY",
   "unit_id": "B6.U0024",
   "reason": "UNKNOWN_NOT_OBSERVED",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "FDA:at_simulated_order",
   "unit_id": "B6.U0005",
   "reason": "EXTERNAL_ARTEFACT_ABSENT",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "FDA:broker_external_event_read",
   "unit_id": "B6.U0006",
   "reason": "EXTERNAL_ARTEFACT_ABSENT",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "FDA:radar_signal",
   "unit_id": "B6.U0002",
   "reason": "EXTERNAL_ARTEFACT_ABSENT",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "FDA:watch_ui",
   "unit_id": "B6.U0001",
   "reason": "EXTERNAL_ARTEFACT_ABSENT",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "FDA:xs_backtest",
   "unit_id": "B6.U0004",
   "reason": "EXTERNAL_ARTEFACT_ABSENT",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "FDA:xs_compile",
   "unit_id": "B6.U0003",
   "reason": "EXTERNAL_ARTEFACT_ABSENT",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "ORIGINAL_PORT:SW-01",
   "unit_id": "B6.U0015",
   "reason": "SEMANTIC_UNBOUND",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "ORIGINAL_PORT:SW-02",
   "unit_id": "B6.U0016",
   "reason": "SEMANTIC_UNBOUND",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "ORIGINAL_PORT:SW-03",
   "unit_id": "B6.U0017",
   "reason": "SEMANTIC_UNBOUND",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "ORIGINAL_PORT:SW-04",
   "unit_id": "B6.U0018",
   "reason": "SEMANTIC_UNBOUND",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "ORIGINAL_PORT:SW-05",
   "unit_id": "B6.U0019",
   "reason": "SEMANTIC_UNBOUND",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "ORIGINAL_PORT:SW-06",
   "unit_id": "B6.U0020",
   "reason": "SEMANTIC_UNBOUND",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "ORIGINAL_PORT:SW-07",
   "unit_id": "B6.U0021",
   "reason": "SEMANTIC_UNBOUND",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "ORIGINAL_PORT:SW-08",
   "unit_id": "B6.U0022",
   "reason": "SEMANTIC_UNBOUND",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "SEAM:S1 Source/Intent/Profile",
   "unit_id": "B6.U0010",
   "reason": "SEMANTIC_UNBOUND",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "SEAM:S2 PI→PD/ECP/TQAEP",
   "unit_id": "B6.U0011",
   "reason": "SEMANTIC_UNBOUND",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "SEAM:S3 Plan/Policy→HGK",
   "unit_id": "B6.U0012",
   "reason": "SEMANTIC_UNBOUND",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "SEAM:S4 Work→Hermes/Codex→World",
   "unit_id": "B6.U0013",
   "reason": "SEMANTIC_UNBOUND",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "SEAM:S5 Raw/Oracle→Checker/Publisher",
   "unit_id": "B6.U0014",
   "reason": "SEMANTIC_UNBOUND",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "SW-01",
   "unit_id": "B6.U0043",
   "reason": "ABI_UNBOUND",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "SW-02",
   "unit_id": "B6.U0051",
   "reason": "ABI_UNBOUND",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "SW-03",
   "unit_id": "B6.U0060",
   "reason": "ABI_UNBOUND",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "SW-04",
   "unit_id": "B6.U0070",
   "reason": "ABI_UNBOUND",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "SW-05",
   "unit_id": "B6.U0076",
   "reason": "ABI_UNBOUND",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "SW-06",
   "unit_id": "B6.U0087",
   "reason": "ABI_UNBOUND",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "SW-07",
   "unit_id": "B6.U0096",
   "reason": "ABI_UNBOUND",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B6",
   "full_key": "SW-08",
   "unit_id": "B6.U0106",
   "reason": "ABI_UNBOUND",
   "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "resume_input": "real physical / ABI / Reader evidence"
  },
  {
   "source": "B7",
   "full_key": "PH01_CORE_USABLE",
   "unit_id": "B7.U0014",
   "reason": "EXPECTED_NOT_OBSERVED",
   "owner": "Original Source／PH00 Reader（B7 唯一 Writer）",
   "resume_input": "qualified PH01 FUO observation in its own wave"
  },
  {
   "source": "B7",
   "full_key": "PH01_ENGINEERING_QUALIFIED",
   "unit_id": "B7.U0016",
   "reason": "EXPECTED_NOT_OBSERVED",
   "owner": "Original Source／PH00 Reader（B7 唯一 Writer）",
   "resume_input": "qualified PH01 FUO observation in its own wave"
  },
  {
   "source": "B7",
   "full_key": "PH01_LIVE_READ_QUALIFIED",
   "unit_id": "B7.U0015",
   "reason": "EXPECTED_NOT_OBSERVED",
   "owner": "Original Source／PH00 Reader（B7 唯一 Writer）",
   "resume_input": "qualified PH01 FUO observation in its own wave"
  },
  {
   "source": "B7",
   "full_key": "PH01_OVERALL",
   "unit_id": "B7.U0018",
   "reason": "EXPECTED_NOT_OBSERVED",
   "owner": "Original Source／PH00 Reader（B7 唯一 Writer）",
   "resume_input": "qualified PH01 FUO observation in its own wave"
  },
  {
   "source": "B7",
   "full_key": "PH01_UX_QUALIFIED",
   "unit_id": "B7.U0017",
   "reason": "EXPECTED_NOT_OBSERVED",
   "owner": "Original Source／PH00 Reader（B7 唯一 Writer）",
   "resume_input": "qualified PH01 FUO observation in its own wave"
  }
 ],
 "units": [
  {
   "unit_id": "B7.U0001",
   "ref": "F14.MIN_STOP",
   "kind": "RECOVERY",
   "disposition": "KEEP",
   "writer": "Original Source／PH00 Reader（B7 唯一 Writer）",
   "hold": []
  },
  {
   "unit_id": "B7.U0002",
   "ref": "F14.FULL_DURABLE",
   "kind": "RECOVERY",
   "disposition": "DEFER",
   "writer": "Original Source／PH00 Reader（B7 唯一 Writer）",
   "hold": []
  },
  {
   "unit_id": "B7.U0003",
   "ref": "SEAM:S1 Source/Intent/Profile",
   "kind": "AUTHORITY_SEAM",
   "disposition": "KEEP_SEAM",
   "writer": "Original Source／PH00 Reader（B7 唯一 Writer）",
   "hold": []
  },
  {
   "unit_id": "B7.U0004",
   "ref": "SEAM:S2 PI→PD/ECP/TQAEP",
   "kind": "AUTHORITY_SEAM",
   "disposition": "KEEP_SEAM",
   "writer": "Original Source／PH00 Reader（B7 唯一 Writer）",
   "hold": []
  },
  {
   "unit_id": "B7.U0005",
   "ref": "SEAM:S3 Plan/Policy→HGK",
   "kind": "AUTHORITY_SEAM",
   "disposition": "KEEP_SEAM",
   "writer": "Original Source／PH00 Reader（B7 唯一 Writer）",
   "hold": []
  },
  {
   "unit_id": "B7.U0006",
   "ref": "SEAM:S4 Work→Hermes/Codex→World",
   "kind": "AUTHORITY_SEAM",
   "disposition": "KEEP_SEAM",
   "writer": "Original Source／PH00 Reader（B7 唯一 Writer）",
   "hold": []
  },
  {
   "unit_id": "B7.U0007",
   "ref": "SEAM:S5 Raw/Oracle→Checker/Publisher",
   "kind": "AUTHORITY_SEAM",
   "disposition": "KEEP_SEAM",
   "writer": "Original Source／PH00 Reader（B7 唯一 Writer）",
   "hold": []
  },
  {
   "unit_id": "B7.U0008",
   "ref": "REQ-10::AUTHOR-SPLIT-01",
   "kind": "READONLY_CHILD",
   "disposition": "KEEP_READONLY",
   "writer": "Original Source／PH00 Reader（B7 唯一 Writer）",
   "hold": []
  },
  {
   "unit_id": "B7.U0009",
   "ref": "REQ-10::AUTHOR-SPLIT-02",
   "kind": "READONLY_CHILD",
   "disposition": "KEEP_READONLY",
   "writer": "Original Source／PH00 Reader（B7 唯一 Writer）",
   "hold": []
  },
  {
   "unit_id": "B7.U0010",
   "ref": "REQ-10::AUTHOR-SPLIT-03",
   "kind": "READONLY_CHILD",
   "disposition": "KEEP_READONLY",
   "writer": "Original Source／PH00 Reader（B7 唯一 Writer）",
   "hold": []
  },
  {
   "unit_id": "B7.U0011",
   "ref": "REQ-10::AUTHOR-SPLIT-04",
   "kind": "READONLY_CHILD",
   "disposition": "KEEP_READONLY",
   "writer": "Original Source／PH00 Reader（B7 唯一 Writer）",
   "hold": []
  },
  {
   "unit_id": "B7.U0012",
   "ref": "REQ-10::AUTHOR-SPLIT-05",
   "kind": "READONLY_CHILD",
   "disposition": "KEEP_READONLY",
   "writer": "Original Source／PH00 Reader（B7 唯一 Writer）",
   "hold": []
  },
  {
   "unit_id": "B7.U0013",
   "ref": "REQ-10::AUTHOR-SPLIT-06",
   "kind": "READONLY_CHILD",
   "disposition": "KEEP_READONLY",
   "writer": "Original Source／PH00 Reader（B7 唯一 Writer）",
   "hold": []
  },
  {
   "unit_id": "B7.U0014",
   "ref": "PH01_CORE_USABLE",
   "kind": "FUO_STATE",
   "disposition": "EXPECTED_NOT_OBSERVED",
   "writer": "Original Source／PH00 Reader（B7 唯一 Writer）",
   "hold": [
    {
     "source": "B7",
     "full_key": "PH01_CORE_USABLE",
     "unit_id": "B7.U0014",
     "reason": "EXPECTED_NOT_OBSERVED",
     "owner": "Original Source／PH00 Reader（B7 唯一 Writer）",
     "resume_input": "qualified PH01 FUO observation in its own wave"
    }
   ]
  },
  {
   "unit_id": "B7.U0015",
   "ref": "PH01_LIVE_READ_QUALIFIED",
   "kind": "FUO_STATE",
   "disposition": "EXPECTED_NOT_OBSERVED",
   "writer": "Original Source／PH00 Reader（B7 唯一 Writer）",
   "hold": [
    {
     "source": "B7",
     "full_key": "PH01_LIVE_READ_QUALIFIED",
     "unit_id": "B7.U0015",
     "reason": "EXPECTED_NOT_OBSERVED",
     "owner": "Original Source／PH00 Reader（B7 唯一 Writer）",
     "resume_input": "qualified PH01 FUO observation in its own wave"
    }
   ]
  },
  {
   "unit_id": "B7.U0016",
   "ref": "PH01_ENGINEERING_QUALIFIED",
   "kind": "FUO_STATE",
   "disposition": "EXPECTED_NOT_OBSERVED",
   "writer": "Original Source／PH00 Reader（B7 唯一 Writer）",
   "hold": [
    {
     "source": "B7",
     "full_key": "PH01_ENGINEERING_QUALIFIED",
     "unit_id": "B7.U0016",
     "reason": "EXPECTED_NOT_OBSERVED",
     "owner": "Original Source／PH00 Reader（B7 唯一 Writer）",
     "resume_input": "qualified PH01 FUO observation in its own wave"
    }
   ]
  },
  {
   "unit_id": "B7.U0017",
   "ref": "PH01_UX_QUALIFIED",
   "kind": "FUO_STATE",
   "disposition": "EXPECTED_NOT_OBSERVED",
   "writer": "Original Source／PH00 Reader（B7 唯一 Writer）",
   "hold": [
    {
     "source": "B7",
     "full_key": "PH01_UX_QUALIFIED",
     "unit_id": "B7.U0017",
     "reason": "EXPECTED_NOT_OBSERVED",
     "owner": "Original Source／PH00 Reader（B7 唯一 Writer）",
     "resume_input": "qualified PH01 FUO observation in its own wave"
    }
   ]
  },
  {
   "unit_id": "B7.U0018",
   "ref": "PH01_OVERALL",
   "kind": "FUO_STATE",
   "disposition": "EXPECTED_NOT_OBSERVED",
   "writer": "Original Source／PH00 Reader（B7 唯一 Writer）",
   "hold": [
    {
     "source": "B7",
     "full_key": "PH01_OVERALL",
     "unit_id": "B7.U0018",
     "reason": "EXPECTED_NOT_OBSERVED",
     "owner": "Original Source／PH00 Reader（B7 唯一 Writer）",
     "resume_input": "qualified PH01 FUO observation in its own wave"
    }
   ]
  },
  {
   "unit_id": "B7.U0019",
   "ref": "Q01_Q02_Q03",
   "kind": "HANDOFF",
   "disposition": "DRAFTED",
   "writer": "Original Source／PH00 Reader（B7 唯一 Writer）",
   "hold": []
  },
  {
   "unit_id": "B7.U0020",
   "ref": "B8_RETURN",
   "kind": "HANDOFF",
   "disposition": "DRAFTED",
   "writer": "Original Source／PH00 Reader（B7 唯一 Writer）",
   "hold": []
  },
  {
   "unit_id": "B7.U0021",
   "ref": "WAVE_SLICE_MAP",
   "kind": "HANDOFF",
   "disposition": "DRAFTED",
   "writer": "Original Source／PH00 Reader（B7 唯一 Writer）",
   "hold": []
  }
 ],
 "fuo_claim": "EXPECTED_NOT_OBSERVED",
 "w0_complete": false,
 "hold_reason_rule": {
  "schema": "SST.PH01.W0.B7.HOLD_REASON_RULE/1",
  "purpose": "B7 re-derives its hold reason from the producer's disposition instead of copying the producer's prose, so 382 of 453 records differ textually while every one is correct. This is the rule that makes the difference decidable.",
  "identity": "(source, enclosing unit_id); the key is taken from the enclosing unit, never from the hold record itself (one producer drops the `SLOT:` prefix; joining on the record's own string turns 1 unit into 1 MISSING + 1 EXTRA and reports a false 52/2 residual)",
  "rule": {
   "B3": "EXACT_NOT_READY::<disposition>; POINTER_HOLD::<disposition> when disposition == APPLICABLE_DESIGN",
   "B4": "the producer's own hold reason, verbatim",
   "B5": "<disposition>",
   "B6": "<physical_status>",
   "B7": "<unit disposition>; a unit with EXPECTED_NOT_OBSERVED must carry a hold"
  },
  "totality": "the rule must cover every observed code: observed_codes - rule_vocabulary == []. A plausible-but-wrong code from another source (e.g. DEFER_EWI on a ledger key) fails.",
  "verified_by": {
   "checker": "10_CODE/b7_exact_set_v3.py (H4/H5 reason rule, A12 rule totality)",
   "selftest": "10_CODE/selftest_b7_v3.py (13 arms incl. A06 reason emptied, A07 plausible-but-wrong)",
   "note": "rule totality is re-proved on every checker run against the then-current product set; no receipt hash is embedded here because a receipt pinned to these bytes would go stale the moment this candidate is committed"
  },
  "measured": {
   "hold_records": 453,
   "distinct_keys": 437,
   "textual_divergences": 331,
   "comparison_rule": "for every hold record: B7's `reason` vs the enclosing producer unit's own hold reason(s) (membership); a B7-sourced record is compared to its unit's disposition. `textual_divergences` counts records where no producer reason matches verbatim.",
   "reproduced_by": "10_CODE/a5_struct_b7_v6.py (divergence_count) on the then-current product set",
   "superseded_figure": {
    "value": 382,
    "why_not_carried": "382 predates B6's producer reasons entering the comparison set: 382 = 331 + 51, and 51 is exactly B6's hold-record count. A metric whose value depends on which producers happened to be loaded is retired, not re-stated."
   }
  }
 }
}
```
<!-- MACHINE_PAYLOAD_END -->
