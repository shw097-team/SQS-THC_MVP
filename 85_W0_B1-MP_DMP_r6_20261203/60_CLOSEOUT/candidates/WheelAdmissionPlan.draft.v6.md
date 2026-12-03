# WheelAdmissionPlan.draft.v5.md

> v6 candidate：85 原 Unit；v5 之兩筆 WHEEL_SLOT hold 記錄補回 `SLOT:` 原 key（B5.U0084 → `SLOT:CONTRACT-ABI`、B5.U0085 → `SLOT:FHS-EXIT`）；disposition／表列／Unit 皆未改；v1–v5 LastGood；未簽。
> 本檔不宣安裝、不宣 parity、不宣 enable。

| # | Unit | Key | Kind | Disposition |
| 1 | B5.U0001 | `REQ-15::AUTHOR-SPLIT-01` | CHILD | JOIN_ACCEPTED_B3 |
| 2 | B5.U0002 | `REQ-15::AUTHOR-SPLIT-02` | CHILD | JOIN_ACCEPTED_B3 |
| 3 | B5.U0003 | `REQ-15::AUTHOR-SPLIT-03` | CHILD | JOIN_ACCEPTED_B3 |
| 4 | B5.U0004 | `R3-REGISTRY-Q1::ECP_TECH43::TECH-01` | HARD | JOIN_ACCEPTED |
| 5 | B5.U0005 | `R3-REGISTRY-Q1::ECP_TECH43::TECH-02` | HARD | JOIN_ACCEPTED |
| 6 | B5.U0006 | `R3-REGISTRY-Q1::ECP_TECH43::TECH-03` | HARD | JOIN_ACCEPTED |
| 7 | B5.U0007 | `R3-REGISTRY-Q1::ECP_TECH43::TECH-04` | HARD | JOIN_ACCEPTED |
| 8 | B5.U0008 | `R3-REGISTRY-Q1::ECP_TECH43::TECH-05` | HARD | JOIN_ACCEPTED |
| 9 | B5.U0009 | `R3-REGISTRY-Q1::ECP_TECH43::TECH-08` | HARD | JOIN_ACCEPTED |
| 10 | B5.U0010 | `R3-REGISTRY-Q1::ECP_TECH43::TECH-09` | HARD | JOIN_ACCEPTED |
| 11 | B5.U0011 | `R3-REGISTRY-Q1::ECP_TECH43::TECH-14` | HARD | JOIN_ACCEPTED |
| 12 | B5.U0012 | `R3-REGISTRY-Q1::ECP_TECH43::TECH-15` | HARD | JOIN_ACCEPTED |
| 13 | B5.U0013 | `R3-REGISTRY-Q1::ECP_TECH43::TECH-19` | HARD | JOIN_ACCEPTED |
| 14 | B5.U0014 | `R3-REGISTRY-Q1::ECP_TECH43::TECH-24` | HARD | JOIN_ACCEPTED |
| 15 | B5.U0015 | `R3-REGISTRY-Q1::ECP_TECH43::TECH-25` | HARD | JOIN_ACCEPTED |
| 16 | B5.U0016 | `R3-REGISTRY-Q1::ECP_TECH43::TECH-26` | HARD | JOIN_ACCEPTED |
| 17 | B5.U0017 | `R3-REGISTRY-Q1::ECP_TECH43::TECH-27` | HARD | JOIN_ACCEPTED |
| 18 | B5.U0018 | `R3-REGISTRY-Q1::ECP_TECH43::TECH-28` | HARD | JOIN_ACCEPTED |
| 19 | B5.U0019 | `R3-REGISTRY-Q1::ECP_TECH43::TECH-29` | HARD | JOIN_ACCEPTED |
| 20 | B5.U0020 | `R3-REGISTRY-Q1::ECP_TECH43::TECH-30` | HARD | JOIN_ACCEPTED |
| 21 | B5.U0021 | `R3-REGISTRY-Q1::ECP_TECH43::TECH-42` | HARD | JOIN_ACCEPTED |
| 22 | B5.U0022 | `TOOL_R2_TECH54::TECH-001` | E00_TECH | JOIN_ACCEPTED |
| 23 | B5.U0023 | `TOOL_R2_TECH54::TECH-002` | E00_TECH | JOIN_ACCEPTED |
| 24 | B5.U0024 | `TOOL_R2_TECH54::TECH-003` | E00_TECH | JOIN_ACCEPTED |
| 25 | B5.U0025 | `TOOL_R2_TECH54::TECH-004` | E00_TECH | JOIN_ACCEPTED |
| 26 | B5.U0026 | `TOOL_R2_TECH54::TECH-005` | E00_TECH | JOIN_ACCEPTED |
| 27 | B5.U0027 | `TOOL_R2_TECH54::TECH-006` | E00_TECH | JOIN_ACCEPTED |
| 28 | B5.U0028 | `TOOL_R2_TECH54::TECH-007` | E00_TECH | JOIN_ACCEPTED |
| 29 | B5.U0029 | `TOOL_R2_TECH54::TECH-008` | E00_TECH | JOIN_ACCEPTED |
| 30 | B5.U0030 | `TOOL_R2_TECH54::TECH-001::ROUTE` | TECH_ROUTE | E00_DESIGN_ONLY |
| 31 | B5.U0031 | `TOOL_R2_TECH54::TECH-002::ROUTE` | TECH_ROUTE | E00_DESIGN_ONLY |
| 32 | B5.U0032 | `TOOL_R2_TECH54::TECH-003::ROUTE` | TECH_ROUTE | E00_DESIGN_ONLY |
| 33 | B5.U0033 | `TOOL_R2_TECH54::TECH-004::ROUTE` | TECH_ROUTE | E00_DESIGN_ONLY |
| 34 | B5.U0034 | `TOOL_R2_TECH54::TECH-005::ROUTE` | TECH_ROUTE | E00_DESIGN_ONLY |
| 35 | B5.U0035 | `TOOL_R2_TECH54::TECH-006::ROUTE` | TECH_ROUTE | E00_DESIGN_ONLY |
| 36 | B5.U0036 | `TOOL_R2_TECH54::TECH-007::ROUTE` | TECH_ROUTE | E00_DESIGN_ONLY |
| 37 | B5.U0037 | `TOOL_R2_TECH54::TECH-008::ROUTE` | TECH_ROUTE | E00_DESIGN_ONLY |
| 38 | B5.U0038 | `TOOL_R2_TECH54::TECH-009::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 39 | B5.U0039 | `TOOL_R2_TECH54::TECH-010::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 40 | B5.U0040 | `TOOL_R2_TECH54::TECH-011::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 41 | B5.U0041 | `TOOL_R2_TECH54::TECH-012::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 42 | B5.U0042 | `TOOL_R2_TECH54::TECH-013::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 43 | B5.U0043 | `TOOL_R2_TECH54::TECH-014::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 44 | B5.U0044 | `TOOL_R2_TECH54::TECH-015::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 45 | B5.U0045 | `TOOL_R2_TECH54::TECH-016::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 46 | B5.U0046 | `TOOL_R2_TECH54::TECH-017::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 47 | B5.U0047 | `TOOL_R2_TECH54::TECH-018::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 48 | B5.U0048 | `TOOL_R2_TECH54::TECH-019::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 49 | B5.U0049 | `TOOL_R2_TECH54::TECH-020::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 50 | B5.U0050 | `TOOL_R2_TECH54::TECH-021::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 51 | B5.U0051 | `TOOL_R2_TECH54::TECH-022::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 52 | B5.U0052 | `TOOL_R2_TECH54::TECH-023::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 53 | B5.U0053 | `TOOL_R2_TECH54::TECH-024::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 54 | B5.U0054 | `TOOL_R2_TECH54::TECH-025::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 55 | B5.U0055 | `TOOL_R2_TECH54::TECH-026::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 56 | B5.U0056 | `TOOL_R2_TECH54::TECH-027::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 57 | B5.U0057 | `TOOL_R2_TECH54::TECH-028::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 58 | B5.U0058 | `TOOL_R2_TECH54::TECH-029::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 59 | B5.U0059 | `TOOL_R2_TECH54::TECH-030::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 60 | B5.U0060 | `TOOL_R2_TECH54::TECH-031::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 61 | B5.U0061 | `TOOL_R2_TECH54::TECH-032::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 62 | B5.U0062 | `TOOL_R2_TECH54::TECH-033::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 63 | B5.U0063 | `TOOL_R2_TECH54::TECH-034::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 64 | B5.U0064 | `TOOL_R2_TECH54::TECH-035::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 65 | B5.U0065 | `TOOL_R2_TECH54::TECH-036::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 66 | B5.U0066 | `TOOL_R2_TECH54::TECH-037::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 67 | B5.U0067 | `TOOL_R2_TECH54::TECH-038::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 68 | B5.U0068 | `TOOL_R2_TECH54::TECH-039::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 69 | B5.U0069 | `TOOL_R2_TECH54::TECH-040::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 70 | B5.U0070 | `TOOL_R2_TECH54::TECH-041::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 71 | B5.U0071 | `TOOL_R2_TECH54::TECH-042::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 72 | B5.U0072 | `TOOL_R2_TECH54::TECH-043::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 73 | B5.U0073 | `TOOL_R2_TECH54::TECH-044::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 74 | B5.U0074 | `TOOL_R2_TECH54::TECH-045::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 75 | B5.U0075 | `TOOL_R2_TECH54::TECH-046::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 76 | B5.U0076 | `TOOL_R2_TECH54::TECH-047::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 77 | B5.U0077 | `TOOL_R2_TECH54::TECH-048::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 78 | B5.U0078 | `TOOL_R2_TECH54::TECH-049::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 79 | B5.U0079 | `TOOL_R2_TECH54::TECH-050::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 80 | B5.U0080 | `TOOL_R2_TECH54::TECH-051::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 81 | B5.U0081 | `TOOL_R2_TECH54::TECH-052::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 82 | B5.U0082 | `TOOL_R2_TECH54::TECH-053::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 83 | B5.U0083 | `TOOL_R2_TECH54::TECH-054::ROUTE` | TECH_ROUTE | DEFER_EWI |
| 84 | B5.U0084 | `SLOT:CONTRACT-ABI` | WHEEL_SLOT | WHEEL_DECISION_FORMED |
| 85 | B5.U0085 | `SLOT:FHS-EXIT` | WHEEL_SLOT | WHEEL_DECISION_FORMED |

<!-- MACHINE_PAYLOAD_BEGIN -->
```json
{
 "plan_id": "WheelAdmissionPlan",
 "version": 5,
 "effect": "SOURCE_READ",
 "fin_order": "DENY",
 "units": [
  {
   "unit_id": "B5.U0001",
   "key": "REQ-15::AUTHOR-SPLIT-01",
   "kind": "CHILD",
   "disposition": "JOIN_ACCEPTED_B3",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "b3_unit": "B3.U0260",
    "b3_source_ref": "EVIDENCE@2cd8ab8b3a7355898bd924903b1ca92c70dcee4346d59b6d58336693a788f8d8:L738–738",
    "note": "child requiredness is carried by the B3 atom, not by a tool row"
   },
   "hold": []
  },
  {
   "unit_id": "B5.U0002",
   "key": "REQ-15::AUTHOR-SPLIT-02",
   "kind": "CHILD",
   "disposition": "JOIN_ACCEPTED_B3",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "b3_unit": "B3.U0261",
    "b3_source_ref": "EVIDENCE@2cd8ab8b3a7355898bd924903b1ca92c70dcee4346d59b6d58336693a788f8d8:L739–739",
    "note": "child requiredness is carried by the B3 atom, not by a tool row"
   },
   "hold": []
  },
  {
   "unit_id": "B5.U0003",
   "key": "REQ-15::AUTHOR-SPLIT-03",
   "kind": "CHILD",
   "disposition": "JOIN_ACCEPTED_B3",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "b3_unit": "B3.U0262",
    "b3_source_ref": "EVIDENCE@2cd8ab8b3a7355898bd924903b1ca92c70dcee4346d59b6d58336693a788f8d8:L740–740",
    "note": "child requiredness is carried by the B3 atom, not by a tool row"
   },
   "hold": []
  },
  {
   "unit_id": "B5.U0004",
   "key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-01",
   "kind": "HARD",
   "disposition": "JOIN_ACCEPTED",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-01",
    "entry_key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-01|HARD|span|B2.U0001",
    "requiredness": "HARD",
    "source_row": null,
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 1867,
     "end_line": 1867
    },
    "metadata": {
     "display": "R3-REGISTRY-Q1::ECP_TECH43::TECH-01"
    }
   },
   "hold": []
  },
  {
   "unit_id": "B5.U0005",
   "key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-02",
   "kind": "HARD",
   "disposition": "JOIN_ACCEPTED",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-02",
    "entry_key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-02|HARD|span|B2.U0002",
    "requiredness": "HARD",
    "source_row": null,
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 1868,
     "end_line": 1868
    },
    "metadata": {
     "display": "R3-REGISTRY-Q1::ECP_TECH43::TECH-02"
    }
   },
   "hold": []
  },
  {
   "unit_id": "B5.U0006",
   "key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-03",
   "kind": "HARD",
   "disposition": "JOIN_ACCEPTED",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-03",
    "entry_key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-03|HARD|span|B2.U0003",
    "requiredness": "HARD",
    "source_row": null,
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 1869,
     "end_line": 1869
    },
    "metadata": {
     "display": "R3-REGISTRY-Q1::ECP_TECH43::TECH-03"
    }
   },
   "hold": []
  },
  {
   "unit_id": "B5.U0007",
   "key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-04",
   "kind": "HARD",
   "disposition": "JOIN_ACCEPTED",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-04",
    "entry_key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-04|HARD|span|B2.U0004",
    "requiredness": "HARD",
    "source_row": null,
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 1870,
     "end_line": 1870
    },
    "metadata": {
     "display": "R3-REGISTRY-Q1::ECP_TECH43::TECH-04"
    }
   },
   "hold": []
  },
  {
   "unit_id": "B5.U0008",
   "key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-05",
   "kind": "HARD",
   "disposition": "JOIN_ACCEPTED",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-05",
    "entry_key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-05|HARD|span|B2.U0005",
    "requiredness": "HARD",
    "source_row": null,
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 1871,
     "end_line": 1871
    },
    "metadata": {
     "display": "R3-REGISTRY-Q1::ECP_TECH43::TECH-05"
    }
   },
   "hold": []
  },
  {
   "unit_id": "B5.U0009",
   "key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-08",
   "kind": "HARD",
   "disposition": "JOIN_ACCEPTED",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-08",
    "entry_key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-08|HARD|span|B2.U0006",
    "requiredness": "HARD",
    "source_row": null,
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 1872,
     "end_line": 1872
    },
    "metadata": {
     "display": "R3-REGISTRY-Q1::ECP_TECH43::TECH-08"
    }
   },
   "hold": []
  },
  {
   "unit_id": "B5.U0010",
   "key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-09",
   "kind": "HARD",
   "disposition": "JOIN_ACCEPTED",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-09",
    "entry_key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-09|HARD|span|B2.U0007",
    "requiredness": "HARD",
    "source_row": null,
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 1873,
     "end_line": 1873
    },
    "metadata": {
     "display": "R3-REGISTRY-Q1::ECP_TECH43::TECH-09"
    }
   },
   "hold": []
  },
  {
   "unit_id": "B5.U0011",
   "key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-14",
   "kind": "HARD",
   "disposition": "JOIN_ACCEPTED",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-14",
    "entry_key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-14|HARD|span|B2.U0008",
    "requiredness": "HARD",
    "source_row": null,
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 1874,
     "end_line": 1874
    },
    "metadata": {
     "display": "R3-REGISTRY-Q1::ECP_TECH43::TECH-14"
    }
   },
   "hold": []
  },
  {
   "unit_id": "B5.U0012",
   "key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-15",
   "kind": "HARD",
   "disposition": "JOIN_ACCEPTED",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-15",
    "entry_key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-15|HARD|span|B2.U0009",
    "requiredness": "HARD",
    "source_row": null,
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 1875,
     "end_line": 1875
    },
    "metadata": {
     "display": "R3-REGISTRY-Q1::ECP_TECH43::TECH-15"
    }
   },
   "hold": []
  },
  {
   "unit_id": "B5.U0013",
   "key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-19",
   "kind": "HARD",
   "disposition": "JOIN_ACCEPTED",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-19",
    "entry_key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-19|HARD|span|B2.U0010",
    "requiredness": "HARD",
    "source_row": null,
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 1876,
     "end_line": 1876
    },
    "metadata": {
     "display": "R3-REGISTRY-Q1::ECP_TECH43::TECH-19"
    }
   },
   "hold": []
  },
  {
   "unit_id": "B5.U0014",
   "key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-24",
   "kind": "HARD",
   "disposition": "JOIN_ACCEPTED",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-24",
    "entry_key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-24|HARD|span|B2.U0011",
    "requiredness": "HARD",
    "source_row": null,
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 1877,
     "end_line": 1877
    },
    "metadata": {
     "display": "R3-REGISTRY-Q1::ECP_TECH43::TECH-24"
    }
   },
   "hold": []
  },
  {
   "unit_id": "B5.U0015",
   "key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-25",
   "kind": "HARD",
   "disposition": "JOIN_ACCEPTED",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-25",
    "entry_key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-25|HARD|span|B2.U0012",
    "requiredness": "HARD",
    "source_row": null,
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 1878,
     "end_line": 1878
    },
    "metadata": {
     "display": "R3-REGISTRY-Q1::ECP_TECH43::TECH-25"
    }
   },
   "hold": []
  },
  {
   "unit_id": "B5.U0016",
   "key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-26",
   "kind": "HARD",
   "disposition": "JOIN_ACCEPTED",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-26",
    "entry_key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-26|HARD|span|B2.U0013",
    "requiredness": "HARD",
    "source_row": null,
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 1879,
     "end_line": 1879
    },
    "metadata": {
     "display": "R3-REGISTRY-Q1::ECP_TECH43::TECH-26"
    }
   },
   "hold": []
  },
  {
   "unit_id": "B5.U0017",
   "key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-27",
   "kind": "HARD",
   "disposition": "JOIN_ACCEPTED",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-27",
    "entry_key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-27|HARD|span|B2.U0014",
    "requiredness": "HARD",
    "source_row": null,
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 1880,
     "end_line": 1880
    },
    "metadata": {
     "display": "R3-REGISTRY-Q1::ECP_TECH43::TECH-27"
    }
   },
   "hold": []
  },
  {
   "unit_id": "B5.U0018",
   "key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-28",
   "kind": "HARD",
   "disposition": "JOIN_ACCEPTED",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-28",
    "entry_key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-28|HARD|span|B2.U0015",
    "requiredness": "HARD",
    "source_row": null,
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 1881,
     "end_line": 1881
    },
    "metadata": {
     "display": "R3-REGISTRY-Q1::ECP_TECH43::TECH-28"
    }
   },
   "hold": []
  },
  {
   "unit_id": "B5.U0019",
   "key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-29",
   "kind": "HARD",
   "disposition": "JOIN_ACCEPTED",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-29",
    "entry_key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-29|HARD|span|B2.U0016",
    "requiredness": "HARD",
    "source_row": null,
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 1882,
     "end_line": 1882
    },
    "metadata": {
     "display": "R3-REGISTRY-Q1::ECP_TECH43::TECH-29"
    }
   },
   "hold": []
  },
  {
   "unit_id": "B5.U0020",
   "key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-30",
   "kind": "HARD",
   "disposition": "JOIN_ACCEPTED",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-30",
    "entry_key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-30|HARD|span|B2.U0017",
    "requiredness": "HARD",
    "source_row": null,
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 1883,
     "end_line": 1883
    },
    "metadata": {
     "display": "R3-REGISTRY-Q1::ECP_TECH43::TECH-30"
    }
   },
   "hold": []
  },
  {
   "unit_id": "B5.U0021",
   "key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-42",
   "kind": "HARD",
   "disposition": "JOIN_ACCEPTED",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-42",
    "entry_key": "R3-REGISTRY-Q1::ECP_TECH43::TECH-42|HARD|span|B2.U0018",
    "requiredness": "HARD",
    "source_row": null,
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 1884,
     "end_line": 1884
    },
    "metadata": {
     "display": "R3-REGISTRY-Q1::ECP_TECH43::TECH-42"
    }
   },
   "hold": []
  },
  {
   "unit_id": "B5.U0022",
   "key": "TOOL_R2_TECH54::TECH-001",
   "kind": "E00_TECH",
   "disposition": "JOIN_ACCEPTED",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-001",
    "entry_key": "TOOL_R2_TECH54::TECH-001|E00_TECH|span|B2.U0019",
    "requiredness": "SELECTED_OPTIONAL_DISABLED",
    "source_row": null,
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 1893,
     "end_line": 1893
    },
    "metadata": {
     "display": "OpenSpec v2.1.1"
    }
   },
   "hold": []
  },
  {
   "unit_id": "B5.U0023",
   "key": "TOOL_R2_TECH54::TECH-002",
   "kind": "E00_TECH",
   "disposition": "JOIN_ACCEPTED",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-002",
    "entry_key": "TOOL_R2_TECH54::TECH-002|E00_TECH|span|B2.U0020",
    "requiredness": "SELECTED_OPTIONAL_DISABLED",
    "source_row": null,
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 1894,
     "end_line": 1894
    },
    "metadata": {
     "display": "GitHub Spec Kit v1.4.3"
    }
   },
   "hold": []
  },
  {
   "unit_id": "B5.U0024",
   "key": "TOOL_R2_TECH54::TECH-003",
   "kind": "E00_TECH",
   "disposition": "JOIN_ACCEPTED",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-003",
    "entry_key": "TOOL_R2_TECH54::TECH-003|E00_TECH|span|B2.U0021",
    "requiredness": "SELECTED_OPTIONAL_DISABLED",
    "source_row": null,
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 1895,
     "end_line": 1895
    },
    "metadata": {
     "display": "Superpowers v7.0.2"
    }
   },
   "hold": []
  },
  {
   "unit_id": "B5.U0025",
   "key": "TOOL_R2_TECH54::TECH-004",
   "kind": "E00_TECH",
   "disposition": "JOIN_ACCEPTED",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-004",
    "entry_key": "TOOL_R2_TECH54::TECH-004|E00_TECH|span|B2.U0022",
    "requiredness": "NOT_SELECTED",
    "source_row": null,
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 1896,
     "end_line": 1896
    },
    "metadata": {
     "display": "gstack"
    }
   },
   "hold": []
  },
  {
   "unit_id": "B5.U0026",
   "key": "TOOL_R2_TECH54::TECH-005",
   "kind": "E00_TECH",
   "disposition": "JOIN_ACCEPTED",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-005",
    "entry_key": "TOOL_R2_TECH54::TECH-005|E00_TECH|span|B2.U0023",
    "requiredness": "NOT_SELECTED",
    "source_row": null,
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 1897,
     "end_line": 1897
    },
    "metadata": {
     "display": "mattpocock-skills"
    }
   },
   "hold": []
  },
  {
   "unit_id": "B5.U0027",
   "key": "TOOL_R2_TECH54::TECH-006",
   "kind": "E00_TECH",
   "disposition": "JOIN_ACCEPTED",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-006",
    "entry_key": "TOOL_R2_TECH54::TECH-006|E00_TECH|span|B2.U0024",
    "requiredness": "SELECTED_DOCUMENT_ADAPTER",
    "source_row": null,
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 1898,
     "end_line": 1898
    },
    "metadata": {
     "display": "AGENTS.md"
    }
   },
   "hold": []
  },
  {
   "unit_id": "B5.U0028",
   "key": "TOOL_R2_TECH54::TECH-007",
   "kind": "E00_TECH",
   "disposition": "JOIN_ACCEPTED",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-007",
    "entry_key": "TOOL_R2_TECH54::TECH-007|E00_TECH|span|B2.U0025",
    "requiredness": "SELECTED_DOCUMENT_ADAPTER",
    "source_row": null,
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 1899,
     "end_line": 1899
    },
    "metadata": {
     "display": "SKILL.md/RoleCapsule"
    }
   },
   "hold": []
  },
  {
   "unit_id": "B5.U0029",
   "key": "TOOL_R2_TECH54::TECH-008",
   "kind": "E00_TECH",
   "disposition": "JOIN_ACCEPTED",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-008",
    "entry_key": "TOOL_R2_TECH54::TECH-008|E00_TECH|span|B2.U0026",
    "requiredness": "REUSE_INTERNAL_DESIGN",
    "source_row": null,
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 1900,
     "end_line": 1900
    },
    "metadata": {
     "display": "Spartoi/MARCA/WorkOrder"
    }
   },
   "hold": []
  },
  {
   "unit_id": "B5.U0030",
   "key": "TOOL_R2_TECH54::TECH-001::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "E00_DESIGN_ONLY",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-001::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-001::ROUTE|TECH_ROUTE|span|B2.U0027",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0027:TOOL_R2_TECH54::TECH-001::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2319,
     "end_line": 2319
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-001::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0031",
   "key": "TOOL_R2_TECH54::TECH-002::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "E00_DESIGN_ONLY",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-002::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-002::ROUTE|TECH_ROUTE|span|B2.U0028",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0028:TOOL_R2_TECH54::TECH-002::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2320,
     "end_line": 2320
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-002::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0032",
   "key": "TOOL_R2_TECH54::TECH-003::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "E00_DESIGN_ONLY",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-003::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-003::ROUTE|TECH_ROUTE|span|B2.U0029",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0029:TOOL_R2_TECH54::TECH-003::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2321,
     "end_line": 2321
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-003::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0033",
   "key": "TOOL_R2_TECH54::TECH-004::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "E00_DESIGN_ONLY",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-004::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-004::ROUTE|TECH_ROUTE|span|B2.U0030",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0030:TOOL_R2_TECH54::TECH-004::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2322,
     "end_line": 2322
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-004::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0034",
   "key": "TOOL_R2_TECH54::TECH-005::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "E00_DESIGN_ONLY",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-005::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-005::ROUTE|TECH_ROUTE|span|B2.U0031",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0031:TOOL_R2_TECH54::TECH-005::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2323,
     "end_line": 2323
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-005::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0035",
   "key": "TOOL_R2_TECH54::TECH-006::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "E00_DESIGN_ONLY",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-006::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-006::ROUTE|TECH_ROUTE|span|B2.U0032",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0032:TOOL_R2_TECH54::TECH-006::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2324,
     "end_line": 2324
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-006::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0036",
   "key": "TOOL_R2_TECH54::TECH-007::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "E00_DESIGN_ONLY",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-007::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-007::ROUTE|TECH_ROUTE|span|B2.U0033",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0033:TOOL_R2_TECH54::TECH-007::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2325,
     "end_line": 2325
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-007::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0037",
   "key": "TOOL_R2_TECH54::TECH-008::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "E00_DESIGN_ONLY",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-008::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-008::ROUTE|TECH_ROUTE|span|B2.U0034",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0034:TOOL_R2_TECH54::TECH-008::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2326,
     "end_line": 2326
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-008::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0038",
   "key": "TOOL_R2_TECH54::TECH-009::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-009::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-009::ROUTE|TECH_ROUTE|span|B2.U0035",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0035:TOOL_R2_TECH54::TECH-009::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2327,
     "end_line": 2327
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-009::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0039",
   "key": "TOOL_R2_TECH54::TECH-010::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-010::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-010::ROUTE|TECH_ROUTE|span|B2.U0036",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0036:TOOL_R2_TECH54::TECH-010::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2328,
     "end_line": 2328
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-010::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0040",
   "key": "TOOL_R2_TECH54::TECH-011::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-011::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-011::ROUTE|TECH_ROUTE|span|B2.U0037",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0037:TOOL_R2_TECH54::TECH-011::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2329,
     "end_line": 2329
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-011::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0041",
   "key": "TOOL_R2_TECH54::TECH-012::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-012::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-012::ROUTE|TECH_ROUTE|span|B2.U0038",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0038:TOOL_R2_TECH54::TECH-012::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2330,
     "end_line": 2330
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-012::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0042",
   "key": "TOOL_R2_TECH54::TECH-013::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-013::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-013::ROUTE|TECH_ROUTE|span|B2.U0039",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0039:TOOL_R2_TECH54::TECH-013::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2331,
     "end_line": 2331
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-013::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0043",
   "key": "TOOL_R2_TECH54::TECH-014::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-014::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-014::ROUTE|TECH_ROUTE|span|B2.U0040",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0040:TOOL_R2_TECH54::TECH-014::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2332,
     "end_line": 2332
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-014::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0044",
   "key": "TOOL_R2_TECH54::TECH-015::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-015::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-015::ROUTE|TECH_ROUTE|span|B2.U0041",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0041:TOOL_R2_TECH54::TECH-015::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2333,
     "end_line": 2333
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-015::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0045",
   "key": "TOOL_R2_TECH54::TECH-016::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-016::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-016::ROUTE|TECH_ROUTE|span|B2.U0042",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0042:TOOL_R2_TECH54::TECH-016::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2334,
     "end_line": 2334
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-016::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0046",
   "key": "TOOL_R2_TECH54::TECH-017::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-017::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-017::ROUTE|TECH_ROUTE|span|B2.U0043",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0043:TOOL_R2_TECH54::TECH-017::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2335,
     "end_line": 2335
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-017::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0047",
   "key": "TOOL_R2_TECH54::TECH-018::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-018::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-018::ROUTE|TECH_ROUTE|span|B2.U0044",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0044:TOOL_R2_TECH54::TECH-018::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2336,
     "end_line": 2336
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-018::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0048",
   "key": "TOOL_R2_TECH54::TECH-019::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-019::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-019::ROUTE|TECH_ROUTE|span|B2.U0045",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0045:TOOL_R2_TECH54::TECH-019::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2337,
     "end_line": 2337
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-019::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0049",
   "key": "TOOL_R2_TECH54::TECH-020::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-020::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-020::ROUTE|TECH_ROUTE|span|B2.U0046",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0046:TOOL_R2_TECH54::TECH-020::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2338,
     "end_line": 2338
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-020::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0050",
   "key": "TOOL_R2_TECH54::TECH-021::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-021::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-021::ROUTE|TECH_ROUTE|span|B2.U0047",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0047:TOOL_R2_TECH54::TECH-021::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2339,
     "end_line": 2339
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-021::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0051",
   "key": "TOOL_R2_TECH54::TECH-022::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-022::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-022::ROUTE|TECH_ROUTE|span|B2.U0048",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0048:TOOL_R2_TECH54::TECH-022::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2340,
     "end_line": 2340
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-022::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0052",
   "key": "TOOL_R2_TECH54::TECH-023::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-023::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-023::ROUTE|TECH_ROUTE|span|B2.U0049",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0049:TOOL_R2_TECH54::TECH-023::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2341,
     "end_line": 2341
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-023::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0053",
   "key": "TOOL_R2_TECH54::TECH-024::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-024::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-024::ROUTE|TECH_ROUTE|span|B2.U0050",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0050:TOOL_R2_TECH54::TECH-024::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2342,
     "end_line": 2342
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-024::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0054",
   "key": "TOOL_R2_TECH54::TECH-025::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-025::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-025::ROUTE|TECH_ROUTE|span|B2.U0051",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0051:TOOL_R2_TECH54::TECH-025::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2343,
     "end_line": 2343
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-025::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0055",
   "key": "TOOL_R2_TECH54::TECH-026::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-026::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-026::ROUTE|TECH_ROUTE|span|B2.U0052",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0052:TOOL_R2_TECH54::TECH-026::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2344,
     "end_line": 2344
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-026::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0056",
   "key": "TOOL_R2_TECH54::TECH-027::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-027::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-027::ROUTE|TECH_ROUTE|span|B2.U0053",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0053:TOOL_R2_TECH54::TECH-027::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2345,
     "end_line": 2345
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-027::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0057",
   "key": "TOOL_R2_TECH54::TECH-028::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-028::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-028::ROUTE|TECH_ROUTE|span|B2.U0054",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0054:TOOL_R2_TECH54::TECH-028::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2346,
     "end_line": 2346
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-028::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0058",
   "key": "TOOL_R2_TECH54::TECH-029::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-029::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-029::ROUTE|TECH_ROUTE|span|B2.U0055",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0055:TOOL_R2_TECH54::TECH-029::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2347,
     "end_line": 2347
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-029::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0059",
   "key": "TOOL_R2_TECH54::TECH-030::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-030::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-030::ROUTE|TECH_ROUTE|span|B2.U0056",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0056:TOOL_R2_TECH54::TECH-030::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2348,
     "end_line": 2348
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-030::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0060",
   "key": "TOOL_R2_TECH54::TECH-031::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-031::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-031::ROUTE|TECH_ROUTE|span|B2.U0057",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0057:TOOL_R2_TECH54::TECH-031::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2349,
     "end_line": 2349
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-031::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0061",
   "key": "TOOL_R2_TECH54::TECH-032::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-032::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-032::ROUTE|TECH_ROUTE|span|B2.U0058",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0058:TOOL_R2_TECH54::TECH-032::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2350,
     "end_line": 2350
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-032::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0062",
   "key": "TOOL_R2_TECH54::TECH-033::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-033::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-033::ROUTE|TECH_ROUTE|span|B2.U0059",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0059:TOOL_R2_TECH54::TECH-033::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2351,
     "end_line": 2351
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-033::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0063",
   "key": "TOOL_R2_TECH54::TECH-034::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-034::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-034::ROUTE|TECH_ROUTE|span|B2.U0060",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0060:TOOL_R2_TECH54::TECH-034::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2352,
     "end_line": 2352
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-034::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0064",
   "key": "TOOL_R2_TECH54::TECH-035::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-035::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-035::ROUTE|TECH_ROUTE|span|B2.U0061",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0061:TOOL_R2_TECH54::TECH-035::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2353,
     "end_line": 2353
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-035::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0065",
   "key": "TOOL_R2_TECH54::TECH-036::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-036::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-036::ROUTE|TECH_ROUTE|span|B2.U0062",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0062:TOOL_R2_TECH54::TECH-036::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2354,
     "end_line": 2354
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-036::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0066",
   "key": "TOOL_R2_TECH54::TECH-037::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-037::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-037::ROUTE|TECH_ROUTE|span|B2.U0063",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0063:TOOL_R2_TECH54::TECH-037::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2355,
     "end_line": 2355
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-037::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0067",
   "key": "TOOL_R2_TECH54::TECH-038::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-038::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-038::ROUTE|TECH_ROUTE|span|B2.U0064",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0064:TOOL_R2_TECH54::TECH-038::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2356,
     "end_line": 2356
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-038::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0068",
   "key": "TOOL_R2_TECH54::TECH-039::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-039::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-039::ROUTE|TECH_ROUTE|span|B2.U0065",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0065:TOOL_R2_TECH54::TECH-039::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2357,
     "end_line": 2357
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-039::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0069",
   "key": "TOOL_R2_TECH54::TECH-040::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-040::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-040::ROUTE|TECH_ROUTE|span|B2.U0066",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0066:TOOL_R2_TECH54::TECH-040::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2358,
     "end_line": 2358
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-040::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0070",
   "key": "TOOL_R2_TECH54::TECH-041::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-041::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-041::ROUTE|TECH_ROUTE|span|B2.U0067",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0067:TOOL_R2_TECH54::TECH-041::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2359,
     "end_line": 2359
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-041::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0071",
   "key": "TOOL_R2_TECH54::TECH-042::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-042::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-042::ROUTE|TECH_ROUTE|span|B2.U0068",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0068:TOOL_R2_TECH54::TECH-042::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2360,
     "end_line": 2360
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-042::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0072",
   "key": "TOOL_R2_TECH54::TECH-043::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-043::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-043::ROUTE|TECH_ROUTE|span|B2.U0069",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0069:TOOL_R2_TECH54::TECH-043::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2361,
     "end_line": 2361
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-043::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0073",
   "key": "TOOL_R2_TECH54::TECH-044::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-044::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-044::ROUTE|TECH_ROUTE|span|B2.U0070",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0070:TOOL_R2_TECH54::TECH-044::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2362,
     "end_line": 2362
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-044::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0074",
   "key": "TOOL_R2_TECH54::TECH-045::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-045::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-045::ROUTE|TECH_ROUTE|span|B2.U0071",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0071:TOOL_R2_TECH54::TECH-045::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2363,
     "end_line": 2363
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-045::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0075",
   "key": "TOOL_R2_TECH54::TECH-046::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-046::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-046::ROUTE|TECH_ROUTE|span|B2.U0072",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0072:TOOL_R2_TECH54::TECH-046::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2364,
     "end_line": 2364
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-046::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0076",
   "key": "TOOL_R2_TECH54::TECH-047::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-047::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-047::ROUTE|TECH_ROUTE|span|B2.U0073",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0073:TOOL_R2_TECH54::TECH-047::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2365,
     "end_line": 2365
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-047::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0077",
   "key": "TOOL_R2_TECH54::TECH-048::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-048::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-048::ROUTE|TECH_ROUTE|span|B2.U0074",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0074:TOOL_R2_TECH54::TECH-048::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2366,
     "end_line": 2366
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-048::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0078",
   "key": "TOOL_R2_TECH54::TECH-049::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-049::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-049::ROUTE|TECH_ROUTE|span|B2.U0075",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0075:TOOL_R2_TECH54::TECH-049::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2367,
     "end_line": 2367
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-049::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0079",
   "key": "TOOL_R2_TECH54::TECH-050::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-050::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-050::ROUTE|TECH_ROUTE|span|B2.U0076",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0076:TOOL_R2_TECH54::TECH-050::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2368,
     "end_line": 2368
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-050::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0080",
   "key": "TOOL_R2_TECH54::TECH-051::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-051::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-051::ROUTE|TECH_ROUTE|span|B2.U0077",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0077:TOOL_R2_TECH54::TECH-051::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2369,
     "end_line": 2369
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-051::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0081",
   "key": "TOOL_R2_TECH54::TECH-052::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-052::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-052::ROUTE|TECH_ROUTE|span|B2.U0078",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0078:TOOL_R2_TECH54::TECH-052::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2370,
     "end_line": 2370
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-052::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0082",
   "key": "TOOL_R2_TECH54::TECH-053::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-053::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-053::ROUTE|TECH_ROUTE|span|B2.U0079",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0079:TOOL_R2_TECH54::TECH-053::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2371,
     "end_line": 2371
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-053::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0083",
   "key": "TOOL_R2_TECH54::TECH-054::ROUTE",
   "kind": "TECH_ROUTE",
   "disposition": "DEFER_EWI",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "tool_key": "TOOL_R2_TECH54::TECH-054::ROUTE",
    "entry_key": "TOOL_R2_TECH54::TECH-054::ROUTE|TECH_ROUTE|span|B2.U0080",
    "requiredness_status": "TYPED_MISSING",
    "missing": [
     {
      "field": "requiredness",
      "reason": "NOT_CARRIED_NON_Q_ROUTE",
      "source_ref": "B2.U0080:TOOL_R2_TECH54::TECH-054::ROUTE",
      "resume": "S2 route authority supplies the token; a DesignSelection token is not Requiredness"
     }
    ],
    "source_locator": {
     "kind": "DOCUMENT_SPAN",
     "source_sha256": "dd37a40b112bf5aac379adb44285ec01409519f7af64418298375833859d01a1",
     "start_line": 2372,
     "end_line": 2372
    }
   },
   "hold": [
    {
     "key": "TOOL_R2_TECH54::TECH-054::ROUTE",
     "reason": "requiredness not carried by the source route",
     "owner": "原 S2 route 權威",
     "resume_input": "authoritative requiredness token"
    }
   ]
  },
  {
   "unit_id": "B5.U0084",
   "key": "SLOT:CONTRACT-ABI",
   "kind": "WHEEL_SLOT",
   "disposition": "WHEEL_DECISION_FORMED",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "slot": "CONTRACT-ABI",
    "pin": "jsonschema 4.26.0 / Draft 2020-12",
    "license": "MIT",
    "lock": "ABSENT",
    "abi": "UNBOUND",
    "parity_expectation": "shadow dual readback",
    "enable": false,
    "undo": "none",
    "b6_mandatory": {
     "slot": "CONTRACT-ABI",
     "pin": "as declared",
     "abi": "UNBOUND",
     "parity_expectation": "shadow dual readback"
    },
    "b7_mandatory": {
     "ref": "WheelAdmissionPlan::CONTRACT-ABI",
     "digest": null,
     "hold_set": [
      {
       "key": "CONTRACT-ABI",
       "reason": "ABI_UNBOUND",
       "owner": "原 Port 雙端／Host/Policy Reader",
       "resume_input": "DOC14 canonical ABI"
      }
     ]
    }
   },
   "hold": [
    {
     "key": "SLOT:CONTRACT-ABI",
     "reason": "ABI_UNBOUND",
     "owner": "原 Port 雙端／Host/Policy Reader",
     "resume_input": "DOC14 canonical ABI or a dual-end adopted minimal contract"
    }
   ]
  },
  {
   "unit_id": "B5.U0085",
   "key": "SLOT:FHS-EXIT",
   "kind": "WHEEL_SLOT",
   "disposition": "WHEEL_DECISION_FORMED",
   "writer": "R17／原 PIPD Reader／Repo Reader（B5 唯一 Writer）",
   "detail": {
    "slot": "FHS-EXIT",
    "pin": "Hermes v0.23.3 + Git",
    "license": "UNBOUND",
    "lock": "ABSENT",
    "abi": "UNBOUND",
    "parity_expectation": "shadow dual readback",
    "enable": false,
    "undo": "none",
    "b6_mandatory": {
     "slot": "FHS-EXIT",
     "pin": "as declared",
     "abi": "UNBOUND",
     "parity_expectation": "shadow dual readback"
    },
    "b7_mandatory": {
     "ref": "WheelAdmissionPlan::FHS-EXIT",
     "digest": null,
     "hold_set": [
      {
       "key": "FHS-EXIT",
       "reason": "ABI_UNBOUND",
       "owner": "原 Port 雙端／Host/Policy Reader",
       "resume_input": "DOC14 canonical ABI"
      }
     ]
    }
   },
   "hold": [
    {
     "key": "SLOT:FHS-EXIT",
     "reason": "ABI_UNBOUND",
     "owner": "原 Port 雙端／Host/Policy Reader",
     "resume_input": "DOC14 canonical ABI or a dual-end adopted minimal contract"
    }
   ]
  }
 ]
}
```
<!-- MACHINE_PAYLOAD_END -->
