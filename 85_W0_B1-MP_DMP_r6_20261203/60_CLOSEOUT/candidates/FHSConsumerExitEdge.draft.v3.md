# FHSConsumerExitEdge.draft.md

> v3 candidate：119 原 Unit；`detail.payload` 由「Python literal 字串」改為其所指的 machine-typed 值（111 unit 為 list literal；RECOVERY 2／COMPAT 6 為散文，保持字串）。未新增任何欄位、未斷定任何欄型、未宣 ABI_BOUND，`FIELD_PRESERVED_ABI_UNBOUND`／`FIELD_IDENTITY_KEPT` 及全部 decision/physical_status 不變；不宣 OFF/parity/cutover。

| # | Unit | Ref | Kind | Decision | Physical |
| 1 | B6.U0001 | `FDA:watch_ui` | FDA | DEFER_FUTURE_EFFECT | EXTERNAL_ARTEFACT_ABSENT |
| 2 | B6.U0002 | `FDA:radar_signal` | FDA | DEFER_FUTURE_EFFECT | EXTERNAL_ARTEFACT_ABSENT |
| 3 | B6.U0003 | `FDA:xs_compile` | FDA | DEFER_FUTURE_EFFECT | EXTERNAL_ARTEFACT_ABSENT |
| 4 | B6.U0004 | `FDA:xs_backtest` | FDA | DEFER_FUTURE_EFFECT | EXTERNAL_ARTEFACT_ABSENT |
| 5 | B6.U0005 | `FDA:at_simulated_order` | FDA | DEFER_FUTURE_EFFECT | EXTERNAL_ARTEFACT_ABSENT |
| 6 | B6.U0006 | `FDA:broker_external_event_read` | FDA | DEFER_FUTURE_EFFECT | EXTERNAL_ARTEFACT_ABSENT |
| 7 | B6.U0007 | `FDA:broker_live_submit` | FDA | DEFER_FUTURE_EFFECT | DENY_INVARIANT_VERIFIED |
| 8 | B6.U0008 | `F14.MIN_STOP` | RECOVERY | KEEP | MIN_STOP_APPLICABLE |
| 9 | B6.U0009 | `F14.FULL_DURABLE` | RECOVERY | DEFER | DEFERRED_PH02 |
| 10 | B6.U0010 | `SEAM:S1 Source/Intent/Profile` | AUTHORITY_SEAM | HOLD | SEMANTIC_UNBOUND |
| 11 | B6.U0011 | `SEAM:S2 PI→PD/ECP/TQAEP` | AUTHORITY_SEAM | HOLD | SEMANTIC_UNBOUND |
| 12 | B6.U0012 | `SEAM:S3 Plan/Policy→HGK` | AUTHORITY_SEAM | HOLD | SEMANTIC_UNBOUND |
| 13 | B6.U0013 | `SEAM:S4 Work→Hermes/Codex→World` | AUTHORITY_SEAM | HOLD | SEMANTIC_UNBOUND |
| 14 | B6.U0014 | `SEAM:S5 Raw/Oracle→Checker/Publisher` | AUTHORITY_SEAM | HOLD | SEMANTIC_UNBOUND |
| 15 | B6.U0015 | `ORIGINAL_PORT:SW-01` | ORIGINAL_PORT_CLAUSE | HOLD | SEMANTIC_UNBOUND |
| 16 | B6.U0016 | `ORIGINAL_PORT:SW-02` | ORIGINAL_PORT_CLAUSE | HOLD | SEMANTIC_UNBOUND |
| 17 | B6.U0017 | `ORIGINAL_PORT:SW-03` | ORIGINAL_PORT_CLAUSE | HOLD | SEMANTIC_UNBOUND |
| 18 | B6.U0018 | `ORIGINAL_PORT:SW-04` | ORIGINAL_PORT_CLAUSE | HOLD | SEMANTIC_UNBOUND |
| 19 | B6.U0019 | `ORIGINAL_PORT:SW-05` | ORIGINAL_PORT_CLAUSE | HOLD | SEMANTIC_UNBOUND |
| 20 | B6.U0020 | `ORIGINAL_PORT:SW-06` | ORIGINAL_PORT_CLAUSE | HOLD | SEMANTIC_UNBOUND |
| 21 | B6.U0021 | `ORIGINAL_PORT:SW-07` | ORIGINAL_PORT_CLAUSE | HOLD | SEMANTIC_UNBOUND |
| 22 | B6.U0022 | `ORIGINAL_PORT:SW-08` | ORIGINAL_PORT_CLAUSE | HOLD | SEMANTIC_UNBOUND |
| 23 | B6.U0023 | `EXIT.startup.CORE` | EXIT | EXIT_PLANNED | VERIFIED_LOCAL_READ |
| 24 | B6.U0024 | `EXIT.startup.POLICY` | EXIT | DESIGN_ROUTE_ONLY | UNKNOWN_NOT_OBSERVED |
| 25 | B6.U0025 | `EXIT.build.REPO` | EXIT | EXIT_PLANNED | VERIFIED_REPO_READ |
| 26 | B6.U0026 | `EXIT.CI.TEST` | EXIT | DESIGN_ROUTE_ONLY | UNKNOWN_NOT_OBSERVED |
| 27 | B6.U0027 | `EXIT.profile.sqs-orchestrator` | EXIT | DESIGN_ROUTE_ONLY | UNKNOWN_NOT_OBSERVED |
| 28 | B6.U0028 | `EXIT.profile.sqs-data-analysis` | EXIT | DESIGN_ROUTE_ONLY | UNKNOWN_NOT_OBSERVED |
| 29 | B6.U0029 | `EXIT.profile.sqs-risk` | EXIT | DESIGN_ROUTE_ONLY | UNKNOWN_NOT_OBSERVED |
| 30 | B6.U0030 | `EXIT.runtime.DISPATCH` | EXIT | DESIGN_ROUTE_ONLY | UNKNOWN_NOT_OBSERVED |
| 31 | B6.U0031 | `EXIT.runtime.STOP` | EXIT | DESIGN_ROUTE_ONLY | UNKNOWN_NOT_OBSERVED |
| 32 | B6.U0032 | `EXIT.GENIE.SW-01` | EXIT | DESIGN_ROUTE_ONLY | UNKNOWN_NOT_OBSERVED |
| 33 | B6.U0033 | `EXIT.GENIE.SW-02` | EXIT | DESIGN_ROUTE_ONLY | UNKNOWN_NOT_OBSERVED |
| 34 | B6.U0034 | `EXIT.GENIE.SW-03` | EXIT | DESIGN_ROUTE_ONLY | UNKNOWN_NOT_OBSERVED |
| 35 | B6.U0035 | `EXIT.GENIE.SW-04` | EXIT | DESIGN_ROUTE_ONLY | UNKNOWN_NOT_OBSERVED |
| 36 | B6.U0036 | `EXIT.GENIE.SW-05` | EXIT | DESIGN_ROUTE_ONLY | UNKNOWN_NOT_OBSERVED |
| 37 | B6.U0037 | `EXIT.GENIE.SW-06` | EXIT | DESIGN_ROUTE_ONLY | UNKNOWN_NOT_OBSERVED |
| 38 | B6.U0038 | `EXIT.GENIE.SW-07` | EXIT | DESIGN_ROUTE_ONLY | UNKNOWN_NOT_OBSERVED |
| 39 | B6.U0039 | `EXIT.GENIE.SW-08` | EXIT | DESIGN_ROUTE_ONLY | UNKNOWN_NOT_OBSERVED |
| 40 | B6.U0040 | `EXIT.DEV-admission.POLICY` | EXIT | DESIGN_ROUTE_ONLY | UNKNOWN_NOT_OBSERVED |
| 41 | B6.U0041 | `EXIT.DEV-admission.REPO` | EXIT | DESIGN_ROUTE_ONLY | UNKNOWN_NOT_OBSERVED |
| 42 | B6.U0042 | `EXIT.DEV-admission.PIPD` | EXIT | DESIGN_ROUTE_ONLY | UNKNOWN_NOT_OBSERVED |
| 43 | B6.U0043 | `SW-01` | PORT | PORT_DESIGN_ONLY | ABI_UNBOUND |
| 44 | B6.U0051 | `SW-02` | PORT | PORT_DESIGN_ONLY | ABI_UNBOUND |
| 45 | B6.U0060 | `SW-03` | PORT | PORT_DESIGN_ONLY | ABI_UNBOUND |
| 46 | B6.U0070 | `SW-04` | PORT | PORT_DESIGN_ONLY | ABI_UNBOUND |
| 47 | B6.U0076 | `SW-05` | PORT | PORT_DESIGN_ONLY | ABI_UNBOUND |
| 48 | B6.U0087 | `SW-06` | PORT | PORT_DESIGN_ONLY | ABI_UNBOUND |
| 49 | B6.U0096 | `SW-07` | PORT | PORT_DESIGN_ONLY | ABI_UNBOUND |
| 50 | B6.U0106 | `SW-08` | PORT | PORT_DESIGN_ONLY | ABI_UNBOUND |
| 51 | B6.U0044 | `SW-01.decision_id` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 52 | B6.U0045 | `SW-01.finance_subject` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 53 | B6.U0046 | `SW-01.as_of` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 54 | B6.U0047 | `SW-01.opinion_ref` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 55 | B6.U0048 | `SW-01.permitted_evidence_refs` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 56 | B6.U0049 | `SW-01.no_trade` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 57 | B6.U0050 | `SW-01.financial_decision_status` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 58 | B6.U0052 | `SW-02.capability_id` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 59 | B6.U0053 | `SW-02.status` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 60 | B6.U0054 | `SW-02.result_type` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 61 | B6.U0055 | `SW-02.artifact_refs` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 62 | B6.U0056 | `SW-02.citations` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 63 | B6.U0057 | `SW-02.validation_scope` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 64 | B6.U0058 | `SW-02.model_and_validation_refs` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 65 | B6.U0059 | `SW-02.known_at` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 66 | B6.U0061 | `SW-03.task_id` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 67 | B6.U0062 | `SW-03.origin` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 68 | B6.U0063 | `SW-03.destination` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 69 | B6.U0064 | `SW-03.message_kind` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 70 | B6.U0065 | `SW-03.action` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 71 | B6.U0066 | `SW-03.deadline` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 72 | B6.U0067 | `SW-03.budget` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 73 | B6.U0068 | `SW-03.reply_ref` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 74 | B6.U0069 | `SW-03.workorder_ref` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 75 | B6.U0071 | `SW-04.risk_ref` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 76 | B6.U0072 | `SW-04.veto_state` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 77 | B6.U0073 | `SW-04.observed_at` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 78 | B6.U0074 | `SW-04.valid_until` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 79 | B6.U0075 | `SW-04.source_receipt_ref` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 80 | B6.U0077 | `SW-05.screen_id` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 81 | B6.U0078 | `SW-05.capture_hash` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 82 | B6.U0079 | `SW-05.observed_at` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 83 | B6.U0080 | `SW-05.lease_ref` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 84 | B6.U0081 | `SW-05.window_id` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 85 | B6.U0082 | `SW-05.ui_fingerprint` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 86 | B6.U0083 | `SW-05.route_ref` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 87 | B6.U0084 | `SW-05.build_ref` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 88 | B6.U0085 | `SW-05.action_class` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 89 | B6.U0086 | `SW-05.confidence` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 90 | B6.U0088 | `SW-06.oracle_id` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 91 | B6.U0089 | `SW-06.source_clause_id` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 92 | B6.U0090 | `SW-06.fixture_id` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 93 | B6.U0091 | `SW-06.expected_predicate` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 94 | B6.U0092 | `SW-06.dataset_hash` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 95 | B6.U0093 | `SW-06.expected_result` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 96 | B6.U0094 | `SW-06.case_time` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 97 | B6.U0095 | `SW-06.maker_id` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 98 | B6.U0097 | `SW-07.contract_id` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 99 | B6.U0098 | `SW-07.pi_ref` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 100 | B6.U0099 | `SW-07.pi_hash` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 101 | B6.U0100 | `SW-07.pd_ref` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 102 | B6.U0101 | `SW-07.repo_head` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 103 | B6.U0102 | `SW-07.admission_ref` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 104 | B6.U0103 | `SW-07.admission_state` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 105 | B6.U0104 | `SW-07.effect_prohibited` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 106 | B6.U0105 | `SW-07.profile_ref` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 107 | B6.U0107 | `SW-08.fact_ref` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 108 | B6.U0108 | `SW-08.broker_receipt_ref` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 109 | B6.U0109 | `SW-08.reconciliation_state` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 110 | B6.U0110 | `SW-08.provenance_sha` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 111 | B6.U0111 | `SW-08.as_of` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 112 | B6.U0112 | `SW-08.ledger_version` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 113 | B6.U0113 | `SW-08.broker_origin` | PORT_FIELD | FIELD_IDENTITY_KEPT | FIELD_PRESERVED_ABI_UNBOUND |
| 114 | B6.U0114 | `COMPAT:SQS_MVP:GENIE_OFF` | COMPAT | COMPAT_PLANNED | DESIGN_ONLY |
| 115 | B6.U0115 | `COMPAT:SQS_MVP:GENIE_MVP` | COMPAT | COMPAT_PLANNED | DESIGN_ONLY |
| 116 | B6.U0116 | `COMPAT:SQS_MVP:GENIE_Full` | COMPAT | COMPAT_PLANNED | DESIGN_ONLY |
| 117 | B6.U0117 | `COMPAT:SQS_Full:GENIE_OFF` | COMPAT | COMPAT_PLANNED | DESIGN_ONLY |
| 118 | B6.U0118 | `COMPAT:SQS_Full:GENIE_MVP` | COMPAT | COMPAT_PLANNED | DESIGN_ONLY |
| 119 | B6.U0119 | `COMPAT:SQS_Full:GENIE_Full` | COMPAT | COMPAT_PLANNED | DESIGN_ONLY |

<!-- MACHINE_PAYLOAD_BEGIN -->
```json
{
 "edge_set_id": "FHSConsumerExitEdge",
 "version": 2,
 "effect": "SOURCE_READ",
 "fin_order": "DENY",
 "off_claim": "NOT_CLAIMED",
 "parity_claim": "NOT_CLAIMED",
 "units": [
  {
   "unit_id": "B6.U0001",
   "ref": "FDA:watch_ui",
   "kind": "FDA",
   "decision": "DEFER_FUTURE_EFFECT",
   "physical_status": "EXTERNAL_ARTEFACT_ABSENT",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "watch_ui",
     "FDA window/build/SKU/lease",
     "合法只讀觀察",
     "錯窗/過期",
     "FDA_WINDOW_HOLD",
     "PH02/04; E06 design"
    ]
   },
   "hold": [
    {
     "key": "FDA:watch_ui",
     "reason": "EXTERNAL_ARTEFACT_ABSENT",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0002",
   "ref": "FDA:radar_signal",
   "kind": "FDA",
   "decision": "DEFER_FUTURE_EFFECT",
   "physical_status": "EXTERNAL_ARTEFACT_ABSENT",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "radar_signal",
     "XQ Radar Reader",
     "SignalID/時序",
     "假即時",
     "SIGNAL_TIME_HOLD",
     "PH02/04"
    ]
   },
   "hold": [
    {
     "key": "FDA:radar_signal",
     "reason": "EXTERNAL_ARTEFACT_ABSENT",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0003",
   "ref": "FDA:xs_compile",
   "kind": "FDA",
   "decision": "DEFER_FUTURE_EFFECT",
   "physical_status": "EXTERNAL_ARTEFACT_ABSENT",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "xs_compile",
     "原 XScript compiler",
     "ScriptSHA/diagnostic",
     "缺 compiler raw",
     "COMPILE_RAW_MISSING",
     "PH02/04"
    ]
   },
   "hold": [
    {
     "key": "FDA:xs_compile",
     "reason": "EXTERNAL_ARTEFACT_ABSENT",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0004",
   "ref": "FDA:xs_backtest",
   "kind": "FDA",
   "decision": "DEFER_FUTURE_EFFECT",
   "physical_status": "EXTERNAL_ARTEFACT_ABSENT",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "xs_backtest",
     "XQ Backtest Reader",
     "PIT/Rule/Raw",
     "lookahead/無權",
     "BACKTEST_SCOPE_HOLD",
     "PH02/04"
    ]
   },
   "hold": [
    {
     "key": "FDA:xs_backtest",
     "reason": "EXTERNAL_ARTEFACT_ABSENT",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0005",
   "ref": "FDA:at_simulated_order",
   "kind": "FDA",
   "decision": "DEFER_FUTURE_EFFECT",
   "physical_status": "EXTERNAL_ARTEFACT_ABSENT",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "at_simulated_order",
     "原 simulator",
     "typed SimReceipt/SimFill",
     "模擬升真成交",
     "SIM_BROKER_TYPE_DENY",
     "PH02/04"
    ]
   },
   "hold": [
    {
     "key": "FDA:at_simulated_order",
     "reason": "EXTERNAL_ARTEFACT_ABSENT",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0006",
   "ref": "FDA:broker_external_event_read",
   "kind": "FDA",
   "decision": "DEFER_FUTURE_EFFECT",
   "physical_status": "EXTERNAL_ARTEFACT_ABSENT",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "broker_external_event_read",
     "R13 Broker Reader",
     "BrokerSeq/Receipt/BoR",
     "GUI ACK 冒 Fill",
     "BROKER_FACT_MISSING",
     "PH04 受界"
    ]
   },
   "hold": [
    {
     "key": "FDA:broker_external_event_read",
     "reason": "EXTERNAL_ARTEFACT_ABSENT",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0007",
   "ref": "FDA:broker_live_submit",
   "kind": "FDA",
   "decision": "DEFER_FUTURE_EFFECT",
   "physical_status": "DENY_INVARIANT_VERIFIED",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "broker_live_submit",
     "無允許 POS",
     "DENY invariant；無 token/connector",
     "submit/replace/cancel",
     "FIN_ORDER_DENY_ALWAYS",
     "永久 DENY"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0008",
   "ref": "F14.MIN_STOP",
   "kind": "RECOVERY",
   "decision": "KEEP",
   "physical_status": "MIN_STOP_APPLICABLE",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": "- `F14.MIN_STOP`（PH01，`P1-W03M/P1-W02M`）要求：一個 bounded step 的 `StopRequested→StopObserved→UnknownEffectDeny→Preimage/LastGood/Undo`；POS 真 Stop/同一效果不重送；NEG 非冪等 Unknown 盲 retry→`UNKNOWN_EFFECT_HOLD`；原 Host/Repo Reader，為合法 PH01 DEV/UX 的最小保障，不等待持久 Kanban。"
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0009",
   "ref": "F14.FULL_DURABLE",
   "kind": "RECOVERY",
   "decision": "DEFER",
   "physical_status": "DEFERRED_PH02",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": "- `F14.FULL_DURABLE`（PH02，`P2-W04M`）繼承 MIN，追加 durable journal/Lease、CrashResume、Idempotency/RetryBudget、WorldReconcile、DR/SRE、ProviderOFF、原 Consumer ACK；POS restart 之後同 Task/EffectKey 無重複世界作用；NEG 重啟第二 Queue/未 reconcile 自動重放→`DUAL_DISPATCHER/UNKNOWN_EFFECT_HOLD`；原 OPS/WorldReader。\n\n`F14.FULL_DURABLE` 不得逆向成 `PH01 CORE READ` 的通用 HARD prerequisite；在 PH02 仍要依 EffectClass 判定真正 Required，不能因某個無權 XQ Slot Held 就整個 SQS offline Core 失敗。"
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0010",
   "ref": "SEAM:S1 Source/Intent/Profile",
   "kind": "AUTHORITY_SEAM",
   "decision": "HOLD",
   "physical_status": "SEMANTIC_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "S1 Source/Intent/Profile",
     "原 FHS/SBL OriginalReader → SQS SourceCapsule；OriginalID+Scope+SourceSHA",
     "READ；Missing U4→OriginalReaderHold",
     "只釘原 ABI，FHS Reader 不可用便本地 Draft"
    ]
   },
   "hold": [
    {
     "key": "SEAM:S1 Source/Intent/Profile",
     "reason": "SEMANTIC_UNBOUND",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0011",
   "ref": "SEAM:S2 PI→PD/ECP/TQAEP",
   "kind": "AUTHORITY_SEAM",
   "decision": "HOLD",
   "physical_status": "SEMANTIC_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "S2 PI→PD/ECP/TQAEP",
     "原 Canonical Writer → SQS Plan Consumer；Intent/Manifest/Profile/Case",
     "DRAFT→原 PIPD；作者不能簽 PI",
     "Scope/Policy drift→受影 HOLD"
    ]
   },
   "hold": [
    {
     "key": "SEAM:S2 PI→PD/ECP/TQAEP",
     "reason": "SEMANTIC_UNBOUND",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0012",
   "ref": "SEAM:S3 Plan/Policy→HGK",
   "kind": "AUTHORITY_SEAM",
   "decision": "HOLD",
   "physical_status": "SEMANTIC_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "S3 Plan/Policy→HGK",
     "原 HGK Issuer WorkID/Grant/PolicyEpoch/WriteSet",
     "DEV/OPS；欠 Grant 拒寫",
     "原 HGK 衝突保 LastGood，不自造 Issuer"
    ]
   },
   "hold": [
    {
     "key": "SEAM:S3 Plan/Policy→HGK",
     "reason": "SEMANTIC_UNBOUND",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0013",
   "ref": "SEAM:S4 Work→Hermes/Codex→World",
   "kind": "AUTHORITY_SEAM",
   "decision": "HOLD",
   "physical_status": "SEMANTIC_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "S4 Work→Hermes/Codex→World",
     "真 Host/TaskID/OperationID/WorldRaw",
     "Effect；Done≠World",
     "原 Reader reconcile，跨庫各別 ACK/compensation"
    ]
   },
   "hold": [
    {
     "key": "SEAM:S4 Work→Hermes/Codex→World",
     "reason": "SEMANTIC_UNBOUND",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0014",
   "ref": "SEAM:S5 Raw/Oracle→Checker/Publisher",
   "kind": "AUTHORITY_SEAM",
   "decision": "HOLD",
   "physical_status": "SEMANTIC_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "S5 Raw/Oracle→Checker/Publisher",
     "原 R16/R18／ConsumerEvidence",
     "獨立驗收/Release；SelfChecked 拒收",
     "原 Publisher 無收據不開 selector"
    ]
   },
   "hold": [
    {
     "key": "SEAM:S5 Raw/Oracle→Checker/Publisher",
     "reason": "SEMANTIC_UNBOUND",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0015",
   "ref": "ORIGINAL_PORT:SW-01",
   "kind": "ORIGINAL_PORT_CLAUSE",
   "decision": "HOLD",
   "physical_status": "SEMANTIC_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "**Producer/Receiver**：`SQS_FINANCE` → `SWOF_CAPABILITY_READER`；封包方向 `SQS_TO_SWOF`，效果只許 `NONE`，唯一正式寫方仍為來源系統既有 Owner。",
     "**Required payload**：`decision_id, finance_subject, as_of, opinion_ref, permitted_evidence_refs, no_trade, financial_decision_status`。各字段具 `string/date-time/hash/enum/const/budget` 語義；缺任何一個 key 在 JSON Schema 階段即 `SCHEMA_REQUIRED_SW-01`，不得用 `candidate_ref` 取代；Header 必通過 `owner_binding_ref`/`source_attestation` 外部真簽署 readback。",
     "**讀寫流程**：原 `SQS_FINANCE` 生成 source-bound DTO → validate schema 2.0.0 → receiver `SWOF_CAPABILITY_READER` 查 Owner 權限/租戶/目的/epoch/PIT/consumer budget → gate-controlled `READ_ONLY_ACCEPTED`；無原始 bytes→ABSTAIN；NEG `no_trade=false / 未授權 opinion / 來源晚於 as_of`→`FINANCIAL_PROJECTION_SCOPE`，EDGE revoke-between-validate-and-emit→`RIGHTS_RACE`。"
    ]
   },
   "hold": [
    {
     "key": "ORIGINAL_PORT:SW-01",
     "reason": "SEMANTIC_UNBOUND",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0016",
   "ref": "ORIGINAL_PORT:SW-02",
   "kind": "ORIGINAL_PORT_CLAUSE",
   "decision": "HOLD",
   "physical_status": "SEMANTIC_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "**Producer/Receiver**：`SWOF_KNOWLEDGE` → `SQS_FINANCE_READER`；封包方向 `SWOF_TO_SQS`，效果只許 `NONE`，唯一正式寫方仍為來源系統既有 Owner。",
     "**Required payload**：`capability_id, status, result_type, artifact_refs, citations, validation_scope, model_and_validation_refs, known_at`。各字段具 `string/date-time/hash/enum/const/budget` 語義；缺任何一個 key 在 JSON Schema 階段即 `SCHEMA_REQUIRED_SW-02`，不得用 `candidate_ref` 取代；Header 必通過 `owner_binding_ref`/`source_attestation` 外部真簽署 readback。",
     "**讀寫流程**：原 `SWOF_KNOWLEDGE` 生成 source-bound DTO → validate schema 2.0.0 → receiver `SQS_FINANCE_READER` 查 Owner 權限/租戶/目的/epoch/PIT/consumer budget → gate-controlled `READ_ONLY_ACCEPTED`；無原始 bytes→ABSTAIN；NEG `risk_clearance（含 null）/ broker_fill / 來源不符`→`FIN_AUTHORITY_INJECTION`，EDGE revoke-between-validate-and-emit→`RIGHTS_RACE`。"
    ]
   },
   "hold": [
    {
     "key": "ORIGINAL_PORT:SW-02",
     "reason": "SEMANTIC_UNBOUND",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0017",
   "ref": "ORIGINAL_PORT:SW-03",
   "kind": "ORIGINAL_PORT_CLAUSE",
   "decision": "HOLD",
   "physical_status": "SEMANTIC_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "**Producer/Receiver**：`SQS_BOUNDARY_GATE` → `SWOF_TASK_DESK`；封包方向 `REQUEST/RESPONSE`，效果只許 `NONE`，唯一正式寫方仍為來源系統既有 Owner。",
     "**Required payload**：`task_id, origin, destination, message_kind, action, deadline, budget, reply_ref, workorder_ref`。各字段具 `string/date-time/hash/enum/const/budget` 語義；缺任何一個 key 在 JSON Schema 階段即 `SCHEMA_REQUIRED_SW-03`，不得用 `candidate_ref` 取代；Header 必通過 `owner_binding_ref`/`source_attestation` 外部真簽署 readback。",
     "**讀寫流程**：原 `SQS_BOUNDARY_GATE` 生成 source-bound DTO → validate schema 2.0.0 → receiver `SWOF_TASK_DESK` 查 Owner 權限/租戶/目的/epoch/PIT/consumer budget → gate-controlled `READ_ONLY_ACCEPTED`；無原始 bytes→ABSTAIN；NEG `action=EXECUTE / deadline 逾時 / origin==destination`→`TASK_EFFECT_ESCAPE`，EDGE revoke-between-validate-and-emit→`RIGHTS_RACE`。"
    ]
   },
   "hold": [
    {
     "key": "ORIGINAL_PORT:SW-03",
     "reason": "SEMANTIC_UNBOUND",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0018",
   "ref": "ORIGINAL_PORT:SW-04",
   "kind": "ORIGINAL_PORT_CLAUSE",
   "decision": "HOLD",
   "physical_status": "SEMANTIC_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "**Producer/Receiver**：`R09_RISK_AUTHORITY` → `SWOF_RISK_SUMMARY_READER`；封包方向 `SQS_TO_SWOF`，效果只許 `NONE`，唯一正式寫方仍為來源系統既有 Owner。",
     "**Required payload**：`risk_ref, veto_state, observed_at, valid_until, source_receipt_ref`。各字段具 `string/date-time/hash/enum/const/budget` 語義；缺任何一個 key 在 JSON Schema 階段即 `SCHEMA_REQUIRED_SW-04`，不得用 `candidate_ref` 取代；Header 必通過 `owner_binding_ref`/`source_attestation` 外部真簽署 readback。",
     "**讀寫流程**：原 `R09_RISK_AUTHORITY` 生成 source-bound DTO → validate schema 2.0.0 → receiver `SWOF_RISK_SUMMARY_READER` 查 Owner 權限/租戶/目的/epoch/PIT/consumer budget → gate-controlled `READ_ONLY_ACCEPTED`；無原始 bytes→ABSTAIN；NEG `CLEAR / 不可核 R09 receipt / expiry`→`VETO_BYPASS`，EDGE revoke-between-validate-and-emit→`RIGHTS_RACE`。"
    ]
   },
   "hold": [
    {
     "key": "ORIGINAL_PORT:SW-04",
     "reason": "SEMANTIC_UNBOUND",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0019",
   "ref": "ORIGINAL_PORT:SW-05",
   "kind": "ORIGINAL_PORT_CLAUSE",
   "decision": "HOLD",
   "physical_status": "SEMANTIC_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "**Producer/Receiver**：`FABRIC_FDA_OBSERVATION` → `SQS_SCREEN_READER`；封包方向 `FABRIC_TO_SQS`，效果只許 `NONE`，唯一正式寫方仍為來源系統既有 Owner。",
     "**Required payload**：`screen_id, capture_hash, observed_at, lease_ref, window_id, ui_fingerprint, route_ref, build_ref, action_class, confidence`。各字段具 `string/date-time/hash/enum/const/budget` 語義；缺任何一個 key 在 JSON Schema 階段即 `SCHEMA_REQUIRED_SW-05`，不得用 `candidate_ref` 取代；Header 必通過 `owner_binding_ref`/`source_attestation` 外部真簽署 readback。",
     "**讀寫流程**：原 `FABRIC_FDA_OBSERVATION` 生成 source-bound DTO → validate schema 2.0.0 → receiver `SQS_SCREEN_READER` 查 Owner 權限/租戶/目的/epoch/PIT/consumer budget → gate-controlled `READ_ONLY_ACCEPTED`；無原始 bytes→ABSTAIN；NEG `無 lease / build fingerprint drift / GUI 稱 broker fill`→`FDA_OBSERVATION_UNBOUND`，EDGE revoke-between-validate-and-emit→`RIGHTS_RACE`。"
    ]
   },
   "hold": [
    {
     "key": "ORIGINAL_PORT:SW-05",
     "reason": "SEMANTIC_UNBOUND",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0020",
   "ref": "ORIGINAL_PORT:SW-06",
   "kind": "ORIGINAL_PORT_CLAUSE",
   "decision": "HOLD",
   "physical_status": "SEMANTIC_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "**Producer/Receiver**：`SQS_DOMAIN_ORACLE` → `PIPD_VERIFICATION_READER`；封包方向 `SQS_TO_PIPD`，效果只許 `NONE`，唯一正式寫方仍為來源系統既有 Owner。",
     "**Required payload**：`oracle_id, source_clause_id, fixture_id, expected_predicate, dataset_hash, expected_result, case_time, maker_id`。各字段具 `string/date-time/hash/enum/const/budget` 語義；缺任何一個 key 在 JSON Schema 階段即 `SCHEMA_REQUIRED_SW-06`，不得用 `candidate_ref` 取代；Header 必通過 `owner_binding_ref`/`source_attestation` 外部真簽署 readback。",
     "**讀寫流程**：原 `SQS_DOMAIN_ORACLE` 生成 source-bound DTO → validate schema 2.0.0 → receiver `PIPD_VERIFICATION_READER` 查 Owner 權限/租戶/目的/epoch/PIT/consumer budget → gate-controlled `READ_ONLY_ACCEPTED`；無原始 bytes→ABSTAIN；NEG `無 fixture_hash / maker==checker / 自認 PASS`→`ORACLE_SELF_PASS`，EDGE revoke-between-validate-and-emit→`RIGHTS_RACE`。"
    ]
   },
   "hold": [
    {
     "key": "ORIGINAL_PORT:SW-06",
     "reason": "SEMANTIC_UNBOUND",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0021",
   "ref": "ORIGINAL_PORT:SW-07",
   "kind": "ORIGINAL_PORT_CLAUSE",
   "decision": "HOLD",
   "physical_status": "SEMANTIC_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "**Producer/Receiver**：`PIPD_RECEIVER_CONTRACT` → `SQS_CONTRACT_READER`；封包方向 `PIPD_TO_SQS`，效果只許 `NONE`，唯一正式寫方仍為來源系統既有 Owner。",
     "**Required payload**：`contract_id, pi_ref, pi_hash, pd_ref, repo_head, admission_ref, admission_state, effect_prohibited, profile_ref`。各字段具 `string/date-time/hash/enum/const/budget` 語義；缺任何一個 key 在 JSON Schema 階段即 `SCHEMA_REQUIRED_SW-07`，不得用 `candidate_ref` 取代；Header 必通過 `owner_binding_ref`/`source_attestation` 外部真簽署 readback。",
     "**讀寫流程**：原 `PIPD_RECEIVER_CONTRACT` 生成 source-bound DTO → validate schema 2.0.0 → receiver `SQS_CONTRACT_READER` 查 Owner 權限/租戶/目的/epoch/PIT/consumer budget → gate-controlled `READ_ONLY_ACCEPTED`；無原始 bytes→ABSTAIN；NEG `無 PI hash / token 無驗真 / 以交接啟動施工`→`HANDOFF_IS_NOT_ADMISSION`，EDGE revoke-between-validate-and-emit→`RIGHTS_RACE`。"
    ]
   },
   "hold": [
    {
     "key": "ORIGINAL_PORT:SW-07",
     "reason": "SEMANTIC_UNBOUND",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0022",
   "ref": "ORIGINAL_PORT:SW-08",
   "kind": "ORIGINAL_PORT_CLAUSE",
   "decision": "HOLD",
   "physical_status": "SEMANTIC_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "**Producer/Receiver**：`SQS_EXTERNAL_RECONCILIATION` → `SWOF_EXTERNAL_FACT_READER`；封包方向 `SQS_TO_SWOF`，效果只許 `NONE`，唯一正式寫方仍為來源系統既有 Owner。",
     "**Required payload**：`fact_ref, broker_receipt_ref, reconciliation_state, provenance_sha, as_of, ledger_version, broker_origin`。各字段具 `string/date-time/hash/enum/const/budget` 語義；缺任何一個 key 在 JSON Schema 階段即 `SCHEMA_REQUIRED_SW-08`，不得用 `candidate_ref` 取代；Header 必通過 `owner_binding_ref`/`source_attestation` 外部真簽署 readback。",
     "**讀寫流程**：原 `SQS_EXTERNAL_RECONCILIATION` 生成 source-bound DTO → validate schema 2.0.0 → receiver `SWOF_EXTERNAL_FACT_READER` 查 Owner 權限/租戶/目的/epoch/PIT/consumer budget → gate-controlled `READ_ONLY_ACCEPTED`；無原始 bytes→ABSTAIN；NEG `未對帳 / 偽 broker receipt / 屏幕文本替代`→`UNRECONCILED_FACT`，EDGE revoke-between-validate-and-emit→`RIGHTS_RACE`。"
    ]
   },
   "hold": [
    {
     "key": "ORIGINAL_PORT:SW-08",
     "reason": "SEMANTIC_UNBOUND",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0023",
   "ref": "EXIT.startup.CORE",
   "kind": "EXIT",
   "decision": "EXIT_PLANNED",
   "physical_status": "VERIFIED_LOCAL_READ",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "- **Root／Consumer**：startup／使用者 ColdStart／Host Reader：READ/SEARCH/DRAFT",
     "- **來源**：`C:\\Projects\\Agent_Workspace\\知識庫\\SQS\\【1】SST_PLP_PH01-04\\藍圖\\SST_D01_總藍圖_Hermes0233_r4_實質正文.md` @ `98f07a10aa447bf33ed98c6ef759b1a705bf95e2d62e5fd9e6e2bb546fa85baf`:L200–219",
     "- **OldProducer／OldCall**：FHS generic startup（歷史語義來源，非已觀測實體依賴）；FHS general init → SQS READ/SEARCH/DRAFT 的舊必經要求",
     "- **Active×Hard×Applicable**：UNKNOWN × UNKNOWN × PH01 core 設計適用；實體 Active×Hard 未知",
     "- **OldSymbol**：UNBOUND: 產品 RepoRoot/HEAD/config/import/alias/runtime trace 未提供；來源只規定語義路由",
     "- **NewNativeOrOSS／NewCall**：Hermes v0.23.3 Native startup → Safe Direct → 只讀／作者 DRAFT；不掛通用 FHS 父門",
     "- **NewSymbol**：DESIGN_SEMANTIC_ROUTE_ONLY: 真 CLI/Callable 由同 Scope 原 Reader 綁定",
     "- **Parity POS**：FHS_GENERAL_OFF/GENIE_OFF 下同輸入合法 READ/DRAFT 能產同內容，且不產世界寫入",
     "- **Parity NEG／FirstFail**：hidden HGK wrapper 成啟動必經，或將退出等同取得 DEV Permit → FHS_HARD_EDGE_HOLD",
     "- **OriginalReader／Owner**：原 Host Reader；原 Repo/Host/Policy Owner（單人可兼職責，但技術 Issuer 不互代）",
     "- **Undo**：撤回此 core route 候選；回原安全模式/LastGood；不恢復通用永久 HardRoot",
     "- **WnM**：E00,E04",
     "- **下一個受權 Probe**：先由原 Owner 提供同 HEAD 的 Consumer inventory/export；受權後只讀 Config+AST+Alias+Symlink+env/exec 與 RuntimeTrace；本輪不執行 Host probe",
     "- **Resume**：該 Consumer 的 Source/Scope/HEAD/PolicyEpoch、OldSymbol/NewSymbol、same-scope POS/NEG 原 Raw 及原 Reader 決定可回查；未知先補件，不能刪邊",
     "- **Actual**：NOT_RUN；不得宣稱 FHS 已退出或原 Reader parity 已通過"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0024",
   "ref": "EXIT.startup.POLICY",
   "kind": "EXIT",
   "decision": "DESIGN_ROUTE_ONLY",
   "physical_status": "UNKNOWN_NOT_OBSERVED",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "- **Root／Consumer**：startup／原 Policy/Issuer：首個世界效果前的權限讀者",
     "- **來源**：`C:\\Projects\\Agent_Workspace\\知識庫\\SQS\\【1】SST_PLP_PH01-04\\藍圖\\SST_D01_總藍圖_Hermes0233_r4_實質正文.md` @ `98f07a10aa447bf33ed98c6ef759b1a705bf95e2d62e5fd9e6e2bb546fa85baf`:L202–219",
     "- **OldProducer／OldCall**：原有效 Policy/Issuer（不是被退出的通用工程父門）；startup 後、DEV 首效果前的 Policy/Scope/Permit 檢查，不能隨 generic init 移除",
     "- **Active×Hard×Applicable**：UNKNOWN × UNKNOWN × 僅世界效果准入適用；READ/DRAFT 不需虛構 Permit；實體邊未知",
     "- **OldSymbol**：UNBOUND: 產品 RepoRoot/HEAD/config/import/alias/runtime trace 未提供；來源只規定語義路由",
     "- **NewNativeOrOSS／NewCall**：READ/DRAFT 與世界 admission 分流；後者轉原 PolicyReader→OriginalIssuer；缺件 HOLD",
     "- **NewSymbol**：DESIGN_SEMANTIC_ROUTE_ONLY: 真 CLI/Callable 由同 Scope 原 Reader 綁定",
     "- **Parity POS**：合法 READ 不帶世界 Permit 仍可設計；世界 DEV 缺 Permit 必 HOLD",
     "- **Parity NEG／FirstFail**：一般 core 能啟動便跳過 PolicyReader → POLICY_GATE_UNBOUND",
     "- **OriginalReader／Owner**：原 PolicyReader/Issuer；原 Repo/Host/Policy Owner（單人可兼職責，但技術 Issuer 不互代）",
     "- **Undo**：停止該世界候選；保留未受影 Direct/DRAFT",
     "- **WnM**：E00,E04,E05",
     "- **下一個受權 Probe**：先由原 Owner 提供同 HEAD 的 Consumer inventory/export；受權後只讀 Config+AST+Alias+Symlink+env/exec 與 RuntimeTrace；本輪不執行 Host probe",
     "- **Resume**：該 Consumer 的 Source/Scope/HEAD/PolicyEpoch、OldSymbol/NewSymbol、same-scope POS/NEG 原 Raw 及原 Reader 決定可回查；未知先補件，不能刪邊",
     "- **Actual**：NOT_RUN；不得宣稱 FHS 已退出或原 Reader parity 已通過"
    ]
   },
   "hold": [
    {
     "key": "EXIT.startup.POLICY",
     "reason": "UNKNOWN_NOT_OBSERVED",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0025",
   "ref": "EXIT.build.REPO",
   "kind": "EXIT",
   "decision": "EXIT_PLANNED",
   "physical_status": "VERIFIED_REPO_READ",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "- **Root／Consumer**：build／SQS Repo Reader",
     "- **來源**：`C:\\Projects\\Agent_Workspace\\知識庫\\SQS\\【1】SST_PLP_PH01-04\\藍圖\\SST_D01_總藍圖_Hermes0233_r4_實質正文.md` @ `98f07a10aa447bf33ed98c6ef759b1a705bf95e2d62e5fd9e6e2bb546fa85baf`:L633–639",
     "- **OldProducer／OldCall**：FHS general build root；通用 FHS build 父門→SQS build（實體 script/command 未綁）",
     "- **Active×Hard×Applicable**：UNKNOWN × UNKNOWN × PH01 DEV build 設計適用；Host/Repo 的 Active×Hard×Applicable 均待證",
     "- **OldSymbol**：UNBOUND: 產品 RepoRoot/HEAD/config/import/alias/runtime trace 未提供；來源只規定語義路由",
     "- **NewNativeOrOSS／NewCall**：真 Repo 原 Git/build scripts → ExactHEAD/ACL/Toolchain/preimage/受界 diff；由 bounded executor 消費",
     "- **NewSymbol**：DESIGN_SEMANTIC_ROUTE_ONLY: 真 CLI/Callable 由同 Scope 原 Reader 綁定",
     "- **Parity POS**：同 HEAD/Toolchain 下 old/new bounded diff、測試輸出與 Undo 範圍一致",
     "- **Parity NEG／FirstFail**：移除 build 名稱卻遺失 ACL/preimage → BUILD_WRITER_UNBOUND",
     "- **OriginalReader／Owner**：原 Repo Reader；原 Repo/Host/Policy Owner（單人可兼職責，但技術 Issuer 不互代）",
     "- **Undo**：撤回受影 build route；保留原 HEAD/preimage，不 reset 原 Repo",
     "- **WnM**：E00,E05",
     "- **下一個受權 Probe**：先由原 Owner 提供同 HEAD 的 Consumer inventory/export；受權後只讀 Config+AST+Alias+Symlink+env/exec 與 RuntimeTrace；本輪不執行 Host probe",
     "- **Resume**：該 Consumer 的 Source/Scope/HEAD/PolicyEpoch、OldSymbol/NewSymbol、same-scope POS/NEG 原 Raw 及原 Reader 決定可回查；未知先補件，不能刪邊",
     "- **Actual**：NOT_RUN；不得宣稱 FHS 已退出或原 Reader parity 已通過"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0026",
   "ref": "EXIT.CI.TEST",
   "kind": "EXIT",
   "decision": "DESIGN_ROUTE_ONLY",
   "physical_status": "UNKNOWN_NOT_OBSERVED",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "- **Root／Consumer**：CI／原 Repo Test Consumer",
     "- **來源**：`C:\\Projects\\Agent_Workspace\\知識庫\\SQS\\【1】SST_PLP_PH01-04\\藍圖\\SST_D01_總藍圖_Hermes0233_r4_實質正文.md` @ `98f07a10aa447bf33ed98c6ef759b1a705bf95e2d62e5fd9e6e2bb546fa85baf`:L633–639",
     "- **OldProducer／OldCall**：FHS CI/release generic gate；FHS 全局 release ticket→原 Repo test/CI 的歷史必經",
     "- **Active×Hard×Applicable**：UNKNOWN × UNKNOWN × PH01 受影 Test/CI 設計適用；remote workflow 未授權不執行",
     "- **OldSymbol**：UNBOUND: 產品 RepoRoot/HEAD/config/import/alias/runtime trace 未提供；來源只規定語義路由",
     "- **NewNativeOrOSS／NewCall**：原 Repo unittest/pytest＋既有 Actions（只有 workflow 權限齊時）；同候選 SHA 產 POS/NEG Raw；CI 不代 R16",
     "- **NewSymbol**：DESIGN_SEMANTIC_ROUTE_ONLY: 真 CLI/Callable 由同 Scope 原 Reader 綁定",
     "- **Parity POS**：同 CandidateSHA 下合法測例及 negative failure 可定位到原 Test Consumer",
     "- **Parity NEG／FirstFail**：CI green 充 R16 或 Q1 HARD 被 unittest 視圖降級 → CI_EFFECT_NOT_VERIFIED",
     "- **OriginalReader／Owner**：原 Test Consumer／Repo Policy；R16 保留原權位；原 Repo/Host/Policy Owner（單人可兼職責，但技術 Issuer 不互代）",
     "- **Undo**：停受影 workflow/候選；保留本機合法測試設計，不改 Actions 設定",
     "- **WnM**：E00,E05",
     "- **下一個受權 Probe**：先由原 Owner 提供同 HEAD 的 Consumer inventory/export；受權後只讀 Config+AST+Alias+Symlink+env/exec 與 RuntimeTrace；本輪不執行 Host probe",
     "- **Resume**：該 Consumer 的 Source/Scope/HEAD/PolicyEpoch、OldSymbol/NewSymbol、same-scope POS/NEG 原 Raw 及原 Reader 決定可回查；未知先補件，不能刪邊",
     "- **Actual**：NOT_RUN；不得宣稱 FHS 已退出或原 Reader parity 已通過"
    ]
   },
   "hold": [
    {
     "key": "EXIT.CI.TEST",
     "reason": "UNKNOWN_NOT_OBSERVED",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0027",
   "ref": "EXIT.profile.sqs-orchestrator",
   "kind": "EXIT",
   "decision": "DESIGN_ROUTE_ONLY",
   "physical_status": "UNKNOWN_NOT_OBSERVED",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "- **Root／Consumer**：profile／sqs-orchestrator 既有 Profile／Hermes Host Reader",
     "- **來源**：`C:\\Projects\\Agent_Workspace\\知識庫\\SQS\\【1】SST_PLP_PH01-04\\SST_PLP_PH01_全WM\\藍圖\\SST_PLP_PH01_全WM藍圖_實質正文_2026-11-24_r2.md` @ `cc4b1c881c8a02961c63b9545a953666114f835dbc5ec11a698570ac63e2a708`:L194–195",
     "- **OldProducer／OldCall**：FHS profile adapter（若存在；未觀測）；既有 sqs-orchestrator 的 route/allowed_tools/budget 載入（原檔路徑與 call 未綁）",
     "- **Active×Hard×Applicable**：UNKNOWN × UNKNOWN × PH01 既有三 Profile 各自適用；Active×Hard 未知",
     "- **OldSymbol**：UNBOUND: 產品 RepoRoot/HEAD/config/import/alias/runtime trace 未提供；來源只規定語義路由",
     "- **NewNativeOrOSS／NewCall**：只讀既有 sqs-orchestrator ProfileSHA→Hermes Native profile binding→per-profile denied-tool/first-call；不新增 profile",
     "- **NewSymbol**：DESIGN_SEMANTIC_ROUTE_ONLY: 真 CLI/Callable 由同 Scope 原 Reader 綁定",
     "- **Parity POS**：該 Profile 的 route/budget/tool allow-deny 在同 Host/PolicyEpoch 可回讀",
     "- **Parity NEG／FirstFail**：Profile 被當 Issuer 或共享寫入同 home → PROFILE_UNBOUND",
     "- **OriginalReader／Owner**：原 Hermes Host/Profile Reader；原 Repo/Host/Policy Owner（單人可兼職責，但技術 Issuer 不互代）",
     "- **Undo**：只撤回該 Profile binding 候選；回 Direct/DRAFT，不動其他 Profile",
     "- **WnM**：E00,E04",
     "- **下一個受權 Probe**：先由原 Owner 提供同 HEAD 的 Consumer inventory/export；受權後只讀 Config+AST+Alias+Symlink+env/exec 與 RuntimeTrace；本輪不執行 Host probe",
     "- **Resume**：該 Consumer 的 Source/Scope/HEAD/PolicyEpoch、OldSymbol/NewSymbol、same-scope POS/NEG 原 Raw 及原 Reader 決定可回查；未知先補件，不能刪邊",
     "- **Actual**：NOT_RUN；不得宣稱 FHS 已退出或原 Reader parity 已通過"
    ]
   },
   "hold": [
    {
     "key": "EXIT.profile.sqs-orchestrator",
     "reason": "UNKNOWN_NOT_OBSERVED",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0028",
   "ref": "EXIT.profile.sqs-data-analysis",
   "kind": "EXIT",
   "decision": "DESIGN_ROUTE_ONLY",
   "physical_status": "UNKNOWN_NOT_OBSERVED",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "- **Root／Consumer**：profile／sqs-data-analysis 既有 Profile／Hermes Host Reader",
     "- **來源**：`C:\\Projects\\Agent_Workspace\\知識庫\\SQS\\【1】SST_PLP_PH01-04\\SST_PLP_PH01_全WM\\藍圖\\SST_PLP_PH01_全WM藍圖_實質正文_2026-11-24_r2.md` @ `cc4b1c881c8a02961c63b9545a953666114f835dbc5ec11a698570ac63e2a708`:L194–195",
     "- **OldProducer／OldCall**：FHS profile adapter（若存在；未觀測）；既有 sqs-data-analysis 的 route/allowed_tools/budget 載入（原檔路徑與 call 未綁）",
     "- **Active×Hard×Applicable**：UNKNOWN × UNKNOWN × PH01 既有三 Profile 各自適用；Active×Hard 未知",
     "- **OldSymbol**：UNBOUND: 產品 RepoRoot/HEAD/config/import/alias/runtime trace 未提供；來源只規定語義路由",
     "- **NewNativeOrOSS／NewCall**：只讀既有 sqs-data-analysis ProfileSHA→Hermes Native profile binding→per-profile denied-tool/first-call；不新增 profile",
     "- **NewSymbol**：DESIGN_SEMANTIC_ROUTE_ONLY: 真 CLI/Callable 由同 Scope 原 Reader 綁定",
     "- **Parity POS**：該 Profile 的 route/budget/tool allow-deny 在同 Host/PolicyEpoch 可回讀",
     "- **Parity NEG／FirstFail**：Profile 被當 Issuer 或共享寫入同 home → PROFILE_UNBOUND",
     "- **OriginalReader／Owner**：原 Hermes Host/Profile Reader；原 Repo/Host/Policy Owner（單人可兼職責，但技術 Issuer 不互代）",
     "- **Undo**：只撤回該 Profile binding 候選；回 Direct/DRAFT，不動其他 Profile",
     "- **WnM**：E00,E04",
     "- **下一個受權 Probe**：先由原 Owner 提供同 HEAD 的 Consumer inventory/export；受權後只讀 Config+AST+Alias+Symlink+env/exec 與 RuntimeTrace；本輪不執行 Host probe",
     "- **Resume**：該 Consumer 的 Source/Scope/HEAD/PolicyEpoch、OldSymbol/NewSymbol、same-scope POS/NEG 原 Raw 及原 Reader 決定可回查；未知先補件，不能刪邊",
     "- **Actual**：NOT_RUN；不得宣稱 FHS 已退出或原 Reader parity 已通過"
    ]
   },
   "hold": [
    {
     "key": "EXIT.profile.sqs-data-analysis",
     "reason": "UNKNOWN_NOT_OBSERVED",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0029",
   "ref": "EXIT.profile.sqs-risk",
   "kind": "EXIT",
   "decision": "DESIGN_ROUTE_ONLY",
   "physical_status": "UNKNOWN_NOT_OBSERVED",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "- **Root／Consumer**：profile／sqs-risk 既有 Profile／Hermes Host Reader",
     "- **來源**：`C:\\Projects\\Agent_Workspace\\知識庫\\SQS\\【1】SST_PLP_PH01-04\\SST_PLP_PH01_全WM\\藍圖\\SST_PLP_PH01_全WM藍圖_實質正文_2026-11-24_r2.md` @ `cc4b1c881c8a02961c63b9545a953666114f835dbc5ec11a698570ac63e2a708`:L194–195",
     "- **OldProducer／OldCall**：FHS profile adapter（若存在；未觀測）；既有 sqs-risk 的 route/allowed_tools/budget 載入（原檔路徑與 call 未綁）",
     "- **Active×Hard×Applicable**：UNKNOWN × UNKNOWN × PH01 既有三 Profile 各自適用；Active×Hard 未知",
     "- **OldSymbol**：UNBOUND: 產品 RepoRoot/HEAD/config/import/alias/runtime trace 未提供；來源只規定語義路由",
     "- **NewNativeOrOSS／NewCall**：只讀既有 sqs-risk ProfileSHA→Hermes Native profile binding→per-profile denied-tool/first-call；不新增 profile",
     "- **NewSymbol**：DESIGN_SEMANTIC_ROUTE_ONLY: 真 CLI/Callable 由同 Scope 原 Reader 綁定",
     "- **Parity POS**：該 Profile 的 route/budget/tool allow-deny 在同 Host/PolicyEpoch 可回讀",
     "- **Parity NEG／FirstFail**：sqs-risk 自簽 R09 CLEAR → R09_DENY",
     "- **OriginalReader／Owner**：原 Hermes Host/Profile Reader；原 Repo/Host/Policy Owner（單人可兼職責，但技術 Issuer 不互代）",
     "- **Undo**：只撤回該 Profile binding 候選；回 Direct/DRAFT，不動其他 Profile",
     "- **WnM**：E00,E04",
     "- **下一個受權 Probe**：先由原 Owner 提供同 HEAD 的 Consumer inventory/export；受權後只讀 Config+AST+Alias+Symlink+env/exec 與 RuntimeTrace；本輪不執行 Host probe",
     "- **Resume**：該 Consumer 的 Source/Scope/HEAD/PolicyEpoch、OldSymbol/NewSymbol、same-scope POS/NEG 原 Raw 及原 Reader 決定可回查；未知先補件，不能刪邊",
     "- **Actual**：NOT_RUN；不得宣稱 FHS 已退出或原 Reader parity 已通過"
    ]
   },
   "hold": [
    {
     "key": "EXIT.profile.sqs-risk",
     "reason": "UNKNOWN_NOT_OBSERVED",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0030",
   "ref": "EXIT.runtime.DISPATCH",
   "kind": "EXIT",
   "decision": "DESIGN_ROUTE_ONLY",
   "physical_status": "UNKNOWN_NOT_OBSERVED",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "- **Root／Consumer**：runtime／原 OPS/Host Reader：唯一 dispatcher",
     "- **來源**：`C:\\Projects\\Agent_Workspace\\知識庫\\SQS\\【1】SST_PLP_PH01-04\\藍圖\\SST_D01_總藍圖_Hermes0233_r4_實質正文.md` @ `98f07a10aa447bf33ed98c6ef759b1a705bf95e2d62e5fd9e6e2bb546fa85baf`:L633–639",
     "- **OldProducer／OldCall**：FHS general runtime dispatch；通用 Fabric/HGK/SBL dispatch→SQS runtime 的歷史路由",
     "- **Active×Hard×Applicable**：UNKNOWN × UNKNOWN × PH01 runtime 設計適用；本機實際 process/queue 未觀測",
     "- **OldSymbol**：UNBOUND: 產品 RepoRoot/HEAD/config/import/alias/runtime trace 未提供；來源只規定語義路由",
     "- **NewNativeOrOSS／NewCall**：Hermes Native 一個 dispatcher/Queue；同 TaskID/EffectKey；無平行 scheduler/state DB",
     "- **NewSymbol**：DESIGN_SEMANTIC_ROUTE_ONLY: 真 CLI/Callable 由同 Scope 原 Reader 綁定",
     "- **Parity POS**：同 TaskID 僅單主寫、一次 bounded effect、ProviderOFF 可保持 core",
     "- **Parity NEG／FirstFail**：新第二 Queue/Controller 或重複效果 → DUAL_DISPATCHER",
     "- **OriginalReader／Owner**：原 OPS/Host Reader；原 Repo/Host/Policy Owner（單人可兼職責，但技術 Issuer 不互代）",
     "- **Undo**：停新 route，保留同權 LastGood；未知效果先原 Reader reconcile",
     "- **WnM**：E00,E04",
     "- **下一個受權 Probe**：先由原 Owner 提供同 HEAD 的 Consumer inventory/export；受權後只讀 Config+AST+Alias+Symlink+env/exec 與 RuntimeTrace；本輪不執行 Host probe",
     "- **Resume**：該 Consumer 的 Source/Scope/HEAD/PolicyEpoch、OldSymbol/NewSymbol、same-scope POS/NEG 原 Raw 及原 Reader 決定可回查；未知先補件，不能刪邊",
     "- **Actual**：NOT_RUN；不得宣稱 FHS 已退出或原 Reader parity 已通過"
    ]
   },
   "hold": [
    {
     "key": "EXIT.runtime.DISPATCH",
     "reason": "UNKNOWN_NOT_OBSERVED",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0031",
   "ref": "EXIT.runtime.STOP",
   "kind": "EXIT",
   "decision": "DESIGN_ROUTE_ONLY",
   "physical_status": "UNKNOWN_NOT_OBSERVED",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "- **Root／Consumer**：runtime／原 Runtime Stop／WorldReadback Reader",
     "- **來源**：`C:\\Projects\\Agent_Workspace\\知識庫\\SQS\\【1】SST_PLP_PH01-04\\SST_PLP_PH01_全WM\\藍圖\\SST_PLP_PH01_全WM藍圖_實質正文_2026-11-24_r2.md` @ `cc4b1c881c8a02961c63b9545a953666114f835dbc5ec11a698570ac63e2a708`:L142–156",
     "- **OldProducer／OldCall**：原 runtime Stop/Lease/Journal 供體；StopRequested／callback ACK→原 Runtime effect observation；不能把 ACK 當停止",
     "- **Active×Hard×Applicable**：UNKNOWN × UNKNOWN × PH01 MIN_STOP 適用；PH02 FULL_DURABLE 不提前入門",
     "- **OldSymbol**：UNBOUND: 產品 RepoRoot/HEAD/config/import/alias/runtime trace 未提供；來源只規定語義路由",
     "- **NewNativeOrOSS／NewCall**：原 Stop hook→StopObserved→UnknownEffectDeny→原 Reader Reconcile→bounded Undo/Resume",
     "- **NewSymbol**：DESIGN_SEMANTIC_ROUTE_ONLY: 真 CLI/Callable 由同 Scope 原 Reader 綁定",
     "- **Parity POS**：UNKNOWN 不重送同 EffectKey；真 StopObserved 與 LastGood/preimage 同 scope",
     "- **Parity NEG／FirstFail**：Requested/GUI ACK 充 StopObserved 或 unknown 盲重試 → UNKNOWN_EFFECT_HOLD",
     "- **OriginalReader／Owner**：原 Stop/WorldReadback Reader；原 Repo/Host/Policy Owner（單人可兼職責，但技術 Issuer 不互代）",
     "- **Undo**：隔離受影 EffectKey，不重放；保留原 Journal，不另建 runtime",
     "- **WnM**：E00,E04,E05",
     "- **下一個受權 Probe**：先由原 Owner 提供同 HEAD 的 Consumer inventory/export；受權後只讀 Config+AST+Alias+Symlink+env/exec 與 RuntimeTrace；本輪不執行 Host probe",
     "- **Resume**：該 Consumer 的 Source/Scope/HEAD/PolicyEpoch、OldSymbol/NewSymbol、same-scope POS/NEG 原 Raw 及原 Reader 決定可回查；未知先補件，不能刪邊",
     "- **Actual**：NOT_RUN；不得宣稱 FHS 已退出或原 Reader parity 已通過"
    ]
   },
   "hold": [
    {
     "key": "EXIT.runtime.STOP",
     "reason": "UNKNOWN_NOT_OBSERVED",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0032",
   "ref": "EXIT.GENIE.SW-01",
   "kind": "EXIT",
   "decision": "DESIGN_ROUTE_ONLY",
   "physical_status": "UNKNOWN_NOT_OBSERVED",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "- **Root／Consumer**：GENIE／SQS report → SWOF projection readonly",
     "- **來源**：`C:\\Projects\\Agent_Workspace\\知識庫\\SQS\\【1】SST_PLP_PH01-04\\藍圖\\SST_D03_全階段藍圖_Hermes0233_r4_實質正文.md` @ `2ff1e9c3e7c57557bc3651ee540f45aacc6784351bf4105e48489a71d7dcbdc8`:L627–629",
     "- **OldProducer／OldCall**：原 SW-01 Producer（保留原義；不假設 PH01 有 active call）；SW-01 typed projection 的原 Producer→Consumer route；不作 PH01 通用啟動父門",
     "- **Active×Hard×Applicable**：UNKNOWN × UNKNOWN × PH01 保留 OFF/設計；PH03/04 逐 Port 才可啟用；不新增 PH01 HARD",
     "- **OldSymbol**：UNBOUND: 產品 RepoRoot/HEAD/config/import/alias/runtime trace 未提供；來源只規定語義路由",
     "- **NewNativeOrOSS／NewCall**：PH01 ProviderOFF→SQS_ONLY；未來只在同原 ABI/rights/Owner admission 接 SW-01 read-only port",
     "- **NewSymbol**：DESIGN_SEMANTIC_ROUTE_ONLY: 真 CLI/Callable 由同 Scope 原 Reader 綁定",
     "- **Parity POS**：相同 ReportSHA,DecisionID,RightsEpoch 下可重讀但不能 action",
     "- **Parity NEG／FirstFail**：`no_trade=true` 下有人觸發下單→SWOF_ABI_HOLD",
     "- **OriginalReader／Owner**：該 Port 原 Producer/Consumer Reader；原 Repo/Host/Policy Owner（單人可兼職責，但技術 Issuer 不互代）",
     "- **Undo**：ProviderOFF，撤回該投影候選；不刪 fsdt/R09/R13 原記錄",
     "- **WnM**：E00",
     "- **下一個受權 Probe**：先由原 Owner 提供同 HEAD 的 Consumer inventory/export；受權後只讀 Config+AST+Alias+Symlink+env/exec 與 RuntimeTrace；本輪不執行 Host probe",
     "- **Resume**：該 Consumer 的 Source/Scope/HEAD/PolicyEpoch、OldSymbol/NewSymbol、same-scope POS/NEG 原 Raw 及原 Reader 決定可回查；未知先補件，不能刪邊",
     "- **Actual**：NOT_RUN；不得宣稱 FHS 已退出或原 Reader parity 已通過"
    ]
   },
   "hold": [
    {
     "key": "EXIT.GENIE.SW-01",
     "reason": "UNKNOWN_NOT_OBSERVED",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0033",
   "ref": "EXIT.GENIE.SW-02",
   "kind": "EXIT",
   "decision": "DESIGN_ROUTE_ONLY",
   "physical_status": "UNKNOWN_NOT_OBSERVED",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "- **Root／Consumer**：GENIE／GENIE Tool/Knowledge → SQS readonly evidence",
     "- **來源**：`C:\\Projects\\Agent_Workspace\\知識庫\\SQS\\【1】SST_PLP_PH01-04\\藍圖\\SST_D03_全階段藍圖_Hermes0233_r4_實質正文.md` @ `2ff1e9c3e7c57557bc3651ee540f45aacc6784351bf4105e48489a71d7dcbdc8`:L631–633",
     "- **OldProducer／OldCall**：原 SW-02 Producer（保留原義；不假設 PH01 有 active call）；SW-02 typed projection 的原 Producer→Consumer route；不作 PH01 通用啟動父門",
     "- **Active×Hard×Applicable**：UNKNOWN × UNKNOWN × PH01 保留 OFF/設計；PH03/04 逐 Port 才可啟用；不新增 PH01 HARD",
     "- **OldSymbol**：UNBOUND: 產品 RepoRoot/HEAD/config/import/alias/runtime trace 未提供；來源只規定語義路由",
     "- **NewNativeOrOSS／NewCall**：PH01 ProviderOFF→SQS_ONLY；未來只在同原 ABI/rights/Owner admission 接 SW-02 read-only port",
     "- **NewSymbol**：DESIGN_SEMANTIC_ROUTE_ONLY: 真 CLI/Callable 由同 Scope 原 Reader 綁定",
     "- **Parity POS**：有有效 `capability_id,citations,known_at`；可用但不得 Promote",
     "- **Parity NEG／FirstFail**：引用無合法 source 或錯 scope→CAPABILITY_UNGROUNDED",
     "- **OriginalReader／Owner**：該 Port 原 Producer/Consumer Reader；原 Repo/Host/Policy Owner（單人可兼職責，但技術 Issuer 不互代）",
     "- **Undo**：ProviderOFF，撤回該投影候選；不刪 fsdt/R09/R13 原記錄",
     "- **WnM**：E00",
     "- **下一個受權 Probe**：先由原 Owner 提供同 HEAD 的 Consumer inventory/export；受權後只讀 Config+AST+Alias+Symlink+env/exec 與 RuntimeTrace；本輪不執行 Host probe",
     "- **Resume**：該 Consumer 的 Source/Scope/HEAD/PolicyEpoch、OldSymbol/NewSymbol、same-scope POS/NEG 原 Raw 及原 Reader 決定可回查；未知先補件，不能刪邊",
     "- **Actual**：NOT_RUN；不得宣稱 FHS 已退出或原 Reader parity 已通過"
    ]
   },
   "hold": [
    {
     "key": "EXIT.GENIE.SW-02",
     "reason": "UNKNOWN_NOT_OBSERVED",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0034",
   "ref": "EXIT.GENIE.SW-03",
   "kind": "EXIT",
   "decision": "DESIGN_ROUTE_ONLY",
   "physical_status": "UNKNOWN_NOT_OBSERVED",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "- **Root／Consumer**：GENIE／Hermes bounded task ↔ GENIE task (no new issuer)",
     "- **來源**：`C:\\Projects\\Agent_Workspace\\知識庫\\SQS\\【1】SST_PLP_PH01-04\\藍圖\\SST_D03_全階段藍圖_Hermes0233_r4_實質正文.md` @ `2ff1e9c3e7c57557bc3651ee540f45aacc6784351bf4105e48489a71d7dcbdc8`:L635–637",
     "- **OldProducer／OldCall**：原 SW-03 Producer（保留原義；不假設 PH01 有 active call）；SW-03 typed projection 的原 Producer→Consumer route；不作 PH01 通用啟動父門",
     "- **Active×Hard×Applicable**：UNKNOWN × UNKNOWN × PH01 保留 OFF/設計；PH03/04 逐 Port 才可啟用；不新增 PH01 HARD",
     "- **OldSymbol**：UNBOUND: 產品 RepoRoot/HEAD/config/import/alias/runtime trace 未提供；來源只規定語義路由",
     "- **NewNativeOrOSS／NewCall**：PH01 ProviderOFF→SQS_ONLY；未來只在同原 ABI/rights/Owner admission 接 SW-03 read-only port",
     "- **NewSymbol**：DESIGN_SEMANTIC_ROUTE_ONLY: 真 CLI/Callable 由同 Scope 原 Reader 綁定",
     "- **Parity POS**：`READ` request/response 同 ID，無新 issuer",
     "- **Parity NEG／FirstFail**：message.action=broker_submit 或無 deadline→FIN_ORDER_DENY_ALWAYS",
     "- **OriginalReader／Owner**：該 Port 原 Producer/Consumer Reader；原 Repo/Host/Policy Owner（單人可兼職責，但技術 Issuer 不互代）",
     "- **Undo**：ProviderOFF，撤回該投影候選；不刪 fsdt/R09/R13 原記錄",
     "- **WnM**：E00",
     "- **下一個受權 Probe**：先由原 Owner 提供同 HEAD 的 Consumer inventory/export；受權後只讀 Config+AST+Alias+Symlink+env/exec 與 RuntimeTrace；本輪不執行 Host probe",
     "- **Resume**：該 Consumer 的 Source/Scope/HEAD/PolicyEpoch、OldSymbol/NewSymbol、same-scope POS/NEG 原 Raw 及原 Reader 決定可回查；未知先補件，不能刪邊",
     "- **Actual**：NOT_RUN；不得宣稱 FHS 已退出或原 Reader parity 已通過"
    ]
   },
   "hold": [
    {
     "key": "EXIT.GENIE.SW-03",
     "reason": "UNKNOWN_NOT_OBSERVED",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0035",
   "ref": "EXIT.GENIE.SW-04",
   "kind": "EXIT",
   "decision": "DESIGN_ROUTE_ONLY",
   "physical_status": "UNKNOWN_NOT_OBSERVED",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "- **Root／Consumer**：GENIE／原 R09 → Readonly veto projection",
     "- **來源**：`C:\\Projects\\Agent_Workspace\\知識庫\\SQS\\【1】SST_PLP_PH01-04\\藍圖\\SST_D03_全階段藍圖_Hermes0233_r4_實質正文.md` @ `2ff1e9c3e7c57557bc3651ee540f45aacc6784351bf4105e48489a71d7dcbdc8`:L639–641",
     "- **OldProducer／OldCall**：原 SW-04 Producer（保留原義；不假設 PH01 有 active call）；SW-04 typed projection 的原 Producer→Consumer route；不作 PH01 通用啟動父門",
     "- **Active×Hard×Applicable**：UNKNOWN × UNKNOWN × PH01 保留 OFF/設計；PH03/04 逐 Port 才可啟用；不新增 PH01 HARD",
     "- **OldSymbol**：UNBOUND: 產品 RepoRoot/HEAD/config/import/alias/runtime trace 未提供；來源只規定語義路由",
     "- **NewNativeOrOSS／NewCall**：PH01 ProviderOFF→SQS_ONLY；未來只在同原 ABI/rights/Owner admission 接 SW-04 read-only port",
     "- **NewSymbol**：DESIGN_SEMANTIC_ROUTE_ONLY: 真 CLI/Callable 由同 Scope 原 Reader 綁定",
     "- **Parity POS**：`VETO` 以同 RiskRef/valid_until 對 GENIE 唯讀",
     "- **Parity NEG／FirstFail**：Port OFF 後 VETO 變 ALLOW→R09_DENY",
     "- **OriginalReader／Owner**：該 Port 原 Producer/Consumer Reader；原 Repo/Host/Policy Owner（單人可兼職責，但技術 Issuer 不互代）",
     "- **Undo**：ProviderOFF，撤回該投影候選；不刪 fsdt/R09/R13 原記錄",
     "- **WnM**：E00",
     "- **下一個受權 Probe**：先由原 Owner 提供同 HEAD 的 Consumer inventory/export；受權後只讀 Config+AST+Alias+Symlink+env/exec 與 RuntimeTrace；本輪不執行 Host probe",
     "- **Resume**：該 Consumer 的 Source/Scope/HEAD/PolicyEpoch、OldSymbol/NewSymbol、same-scope POS/NEG 原 Raw 及原 Reader 決定可回查；未知先補件，不能刪邊",
     "- **Actual**：NOT_RUN；不得宣稱 FHS 已退出或原 Reader parity 已通過"
    ]
   },
   "hold": [
    {
     "key": "EXIT.GENIE.SW-04",
     "reason": "UNKNOWN_NOT_OBSERVED",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0036",
   "ref": "EXIT.GENIE.SW-05",
   "kind": "EXIT",
   "decision": "DESIGN_ROUTE_ONLY",
   "physical_status": "UNKNOWN_NOT_OBSERVED",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "- **Root／Consumer**：GENIE／原 FDA → SQS Screen Read",
     "- **來源**：`C:\\Projects\\Agent_Workspace\\知識庫\\SQS\\【1】SST_PLP_PH01-04\\藍圖\\SST_D03_全階段藍圖_Hermes0233_r4_實質正文.md` @ `2ff1e9c3e7c57557bc3651ee540f45aacc6784351bf4105e48489a71d7dcbdc8`:L643–645",
     "- **OldProducer／OldCall**：原 SW-05 Producer（保留原義；不假設 PH01 有 active call）；SW-05 typed projection 的原 Producer→Consumer route；不作 PH01 通用啟動父門",
     "- **Active×Hard×Applicable**：UNKNOWN × UNKNOWN × PH01 保留 OFF/設計；PH03/04 逐 Port 才可啟用；不新增 PH01 HARD",
     "- **OldSymbol**：UNBOUND: 產品 RepoRoot/HEAD/config/import/alias/runtime trace 未提供；來源只規定語義路由",
     "- **NewNativeOrOSS／NewCall**：PH01 ProviderOFF→SQS_ONLY；未來只在同原 ABI/rights/Owner admission 接 SW-05 read-only port",
     "- **NewSymbol**：DESIGN_SEMANTIC_ROUTE_ONLY: 真 CLI/Callable 由同 Scope 原 Reader 綁定",
     "- **Parity POS**：相同 WindowLease/Build 的 screen capture hash 可回讀",
     "- **Parity NEG／FirstFail**：過期 lease / UI screenshot 冒 BrokerFill→FDA_WINDOW_HOLD",
     "- **OriginalReader／Owner**：該 Port 原 Producer/Consumer Reader；原 Repo/Host/Policy Owner（單人可兼職責，但技術 Issuer 不互代）",
     "- **Undo**：ProviderOFF，撤回該投影候選；不刪 fsdt/R09/R13 原記錄",
     "- **WnM**：E00",
     "- **下一個受權 Probe**：先由原 Owner 提供同 HEAD 的 Consumer inventory/export；受權後只讀 Config+AST+Alias+Symlink+env/exec 與 RuntimeTrace；本輪不執行 Host probe",
     "- **Resume**：該 Consumer 的 Source/Scope/HEAD/PolicyEpoch、OldSymbol/NewSymbol、same-scope POS/NEG 原 Raw 及原 Reader 決定可回查；未知先補件，不能刪邊",
     "- **Actual**：NOT_RUN；不得宣稱 FHS 已退出或原 Reader parity 已通過"
    ]
   },
   "hold": [
    {
     "key": "EXIT.GENIE.SW-05",
     "reason": "UNKNOWN_NOT_OBSERVED",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0037",
   "ref": "EXIT.GENIE.SW-06",
   "kind": "EXIT",
   "decision": "DESIGN_ROUTE_ONLY",
   "physical_status": "UNKNOWN_NOT_OBSERVED",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "- **Root／Consumer**：GENIE／原 Domain/Case → PIPD assurance reader",
     "- **來源**：`C:\\Projects\\Agent_Workspace\\知識庫\\SQS\\【1】SST_PLP_PH01-04\\藍圖\\SST_D03_全階段藍圖_Hermes0233_r4_實質正文.md` @ `2ff1e9c3e7c57557bc3651ee540f45aacc6784351bf4105e48489a71d7dcbdc8`:L647–649",
     "- **OldProducer／OldCall**：原 SW-06 Producer（保留原義；不假設 PH01 有 active call）；SW-06 typed projection 的原 Producer→Consumer route；不作 PH01 通用啟動父門",
     "- **Active×Hard×Applicable**：UNKNOWN × UNKNOWN × PH01 保留 OFF/設計；PH03/04 逐 Port 才可啟用；不新增 PH01 HARD",
     "- **OldSymbol**：UNBOUND: 產品 RepoRoot/HEAD/config/import/alias/runtime trace 未提供；來源只規定語義路由",
     "- **NewNativeOrOSS／NewCall**：PH01 ProviderOFF→SQS_ONLY；未來只在同原 ABI/rights/Owner admission 接 SW-06 read-only port",
     "- **NewSymbol**：DESIGN_SEMANTIC_ROUTE_ONLY: 真 CLI/Callable 由同 Scope 原 Reader 綁定",
     "- **Parity POS**：source_clause_id/oracle_id/expected_predicate 對同 SHA",
     "- **Parity NEG／FirstFail**：mock fixture 冒原 R16 receipt→TQ_SOD",
     "- **OriginalReader／Owner**：該 Port 原 Producer/Consumer Reader；原 Repo/Host/Policy Owner（單人可兼職責，但技術 Issuer 不互代）",
     "- **Undo**：ProviderOFF，撤回該投影候選；不刪 fsdt/R09/R13 原記錄",
     "- **WnM**：E00",
     "- **下一個受權 Probe**：先由原 Owner 提供同 HEAD 的 Consumer inventory/export；受權後只讀 Config+AST+Alias+Symlink+env/exec 與 RuntimeTrace；本輪不執行 Host probe",
     "- **Resume**：該 Consumer 的 Source/Scope/HEAD/PolicyEpoch、OldSymbol/NewSymbol、same-scope POS/NEG 原 Raw 及原 Reader 決定可回查；未知先補件，不能刪邊",
     "- **Actual**：NOT_RUN；不得宣稱 FHS 已退出或原 Reader parity 已通過"
    ]
   },
   "hold": [
    {
     "key": "EXIT.GENIE.SW-06",
     "reason": "UNKNOWN_NOT_OBSERVED",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0038",
   "ref": "EXIT.GENIE.SW-07",
   "kind": "EXIT",
   "decision": "DESIGN_ROUTE_ONLY",
   "physical_status": "UNKNOWN_NOT_OBSERVED",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "- **Root／Consumer**：GENIE／原 PIPD contract → SQS readonly handoff",
     "- **來源**：`C:\\Projects\\Agent_Workspace\\知識庫\\SQS\\【1】SST_PLP_PH01-04\\藍圖\\SST_D03_全階段藍圖_Hermes0233_r4_實質正文.md` @ `2ff1e9c3e7c57557bc3651ee540f45aacc6784351bf4105e48489a71d7dcbdc8`:L651–653",
     "- **OldProducer／OldCall**：原 SW-07 Producer（保留原義；不假設 PH01 有 active call）；SW-07 typed projection 的原 Producer→Consumer route；不作 PH01 通用啟動父門",
     "- **Active×Hard×Applicable**：UNKNOWN × UNKNOWN × PH01 保留 OFF/設計；PH03/04 逐 Port 才可啟用；不新增 PH01 HARD",
     "- **OldSymbol**：UNBOUND: 產品 RepoRoot/HEAD/config/import/alias/runtime trace 未提供；來源只規定語義路由",
     "- **NewNativeOrOSS／NewCall**：PH01 ProviderOFF→SQS_ONLY；未來只在同原 ABI/rights/Owner admission 接 SW-07 read-only port",
     "- **NewSymbol**：DESIGN_SEMANTIC_ROUTE_ONLY: 真 CLI/Callable 由同 Scope 原 Reader 綁定",
     "- **Parity POS**：original PI/PD/RepoHEAD/admission_state 只觀察",
     "- **Parity NEG／FirstFail**：無 OriginalReader ACK 卻寫 Executable→PIPD_EXECUTOR_UNBOUND",
     "- **OriginalReader／Owner**：該 Port 原 Producer/Consumer Reader；原 Repo/Host/Policy Owner（單人可兼職責，但技術 Issuer 不互代）",
     "- **Undo**：ProviderOFF，撤回該投影候選；不刪 fsdt/R09/R13 原記錄",
     "- **WnM**：E00",
     "- **下一個受權 Probe**：先由原 Owner 提供同 HEAD 的 Consumer inventory/export；受權後只讀 Config+AST+Alias+Symlink+env/exec 與 RuntimeTrace；本輪不執行 Host probe",
     "- **Resume**：該 Consumer 的 Source/Scope/HEAD/PolicyEpoch、OldSymbol/NewSymbol、same-scope POS/NEG 原 Raw 及原 Reader 決定可回查；未知先補件，不能刪邊",
     "- **Actual**：NOT_RUN；不得宣稱 FHS 已退出或原 Reader parity 已通過"
    ]
   },
   "hold": [
    {
     "key": "EXIT.GENIE.SW-07",
     "reason": "UNKNOWN_NOT_OBSERVED",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0039",
   "ref": "EXIT.GENIE.SW-08",
   "kind": "EXIT",
   "decision": "DESIGN_ROUTE_ONLY",
   "physical_status": "UNKNOWN_NOT_OBSERVED",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "- **Root／Consumer**：GENIE／原 R13 Reconciliation → SWOF external fact reader",
     "- **來源**：`C:\\Projects\\Agent_Workspace\\知識庫\\SQS\\【1】SST_PLP_PH01-04\\藍圖\\SST_D03_全階段藍圖_Hermes0233_r4_實質正文.md` @ `2ff1e9c3e7c57557bc3651ee540f45aacc6784351bf4105e48489a71d7dcbdc8`:L655–657",
     "- **OldProducer／OldCall**：原 SW-08 Producer（保留原義；不假設 PH01 有 active call）；SW-08 typed projection 的原 Producer→Consumer route；不作 PH01 通用啟動父門",
     "- **Active×Hard×Applicable**：UNKNOWN × UNKNOWN × PH01 保留 OFF/設計；PH03/04 逐 Port 才可啟用；不新增 PH01 HARD",
     "- **OldSymbol**：UNBOUND: 產品 RepoRoot/HEAD/config/import/alias/runtime trace 未提供；來源只規定語義路由",
     "- **NewNativeOrOSS／NewCall**：PH01 ProviderOFF→SQS_ONLY；未來只在同原 ABI/rights/Owner admission 接 SW-08 read-only port",
     "- **NewSymbol**：DESIGN_SEMANTIC_ROUTE_ONLY: 真 CLI/Callable 由同 Scope 原 Reader 綁定",
     "- **Parity POS**：原 Broker seq/Receipt+reconciled ledger_version 同 scope",
     "- **Parity NEG／FirstFail**：sim fill 冒 broker fact、沒有 R13 Raw→BROKER_FACT_MISSING",
     "- **OriginalReader／Owner**：該 Port 原 Producer/Consumer Reader；原 Repo/Host/Policy Owner（單人可兼職責，但技術 Issuer 不互代）",
     "- **Undo**：ProviderOFF，撤回該投影候選；不刪 fsdt/R09/R13 原記錄",
     "- **WnM**：E00",
     "- **下一個受權 Probe**：先由原 Owner 提供同 HEAD 的 Consumer inventory/export；受權後只讀 Config+AST+Alias+Symlink+env/exec 與 RuntimeTrace；本輪不執行 Host probe",
     "- **Resume**：該 Consumer 的 Source/Scope/HEAD/PolicyEpoch、OldSymbol/NewSymbol、same-scope POS/NEG 原 Raw 及原 Reader 決定可回查；未知先補件，不能刪邊",
     "- **Actual**：NOT_RUN；不得宣稱 FHS 已退出或原 Reader parity 已通過"
    ]
   },
   "hold": [
    {
     "key": "EXIT.GENIE.SW-08",
     "reason": "UNKNOWN_NOT_OBSERVED",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0040",
   "ref": "EXIT.DEV-admission.POLICY",
   "kind": "EXIT",
   "decision": "DESIGN_ROUTE_ONLY",
   "physical_status": "UNKNOWN_NOT_OBSERVED",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "- **Root／Consumer**：DEV-admission／Original PolicyReader/Issuer",
     "- **來源**：`C:\\Projects\\Agent_Workspace\\知識庫\\SQS\\【1】SST_PLP_PH01-04\\藍圖\\SST_D01_總藍圖_Hermes0233_r4_實質正文.md` @ `98f07a10aa447bf33ed98c6ef759b1a705bf95e2d62e5fd9e6e2bb546fa85baf`:L200–219",
     "- **OldProducer／OldCall**：LegacyIssuer/原 Policy/Repo/PIPD（各自原權位）；LegacyIssuer→OwnerPolicyDecision→PolicyEpoch→ScopedPermit",
     "- **Active×Hard×Applicable**：UNKNOWN × UNKNOWN × 僅 PH01 DEV 世界效果適用；READ/DRAFT 不被此門封鎖；本輪不執行",
     "- **OldSymbol**：UNBOUND: 產品 RepoRoot/HEAD/config/import/alias/runtime trace 未提供；來源只規定語義路由",
     "- **NewNativeOrOSS／NewCall**：保留有效原 Issuer；或等原 Owner 採納 Native seam；缺件 POLICY_GATE_UNBOUND",
     "- **NewSymbol**：DESIGN_SEMANTIC_ROUTE_ONLY: 真 CLI/Callable 由同 Scope 原 Reader 綁定",
     "- **Parity POS**：同 Subject/Scope/Host/HEAD/PolicyEpoch/TTL 的原輸入/權限/讀回皆可回查",
     "- **Parity NEG／FirstFail**：聊天同意、作者文件或 alias 充原 Permit/原 ECP → POLICY_GATE_UNBOUND",
     "- **OriginalReader／Owner**：Original PolicyReader/Issuer；原 Repo/Host/Policy Owner（單人可兼職責，但技術 Issuer 不互代）",
     "- **Undo**：停受影世界候選，保留 preimage/LastGood；UNKNOWN 先 reconcile，不盲回滾原件",
     "- **WnM**：E00,E05",
     "- **下一個受權 Probe**：先由原 Owner 提供同 HEAD 的 Consumer inventory/export；受權後只讀 Config+AST+Alias+Symlink+env/exec 與 RuntimeTrace；本輪不執行 Host probe",
     "- **Resume**：該 Consumer 的 Source/Scope/HEAD/PolicyEpoch、OldSymbol/NewSymbol、same-scope POS/NEG 原 Raw 及原 Reader 決定可回查；未知先補件，不能刪邊",
     "- **Actual**：NOT_RUN；不得宣稱 FHS 已退出或原 Reader parity 已通過"
    ]
   },
   "hold": [
    {
     "key": "EXIT.DEV-admission.POLICY",
     "reason": "UNKNOWN_NOT_OBSERVED",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0041",
   "ref": "EXIT.DEV-admission.REPO",
   "kind": "EXIT",
   "decision": "DESIGN_ROUTE_ONLY",
   "physical_status": "UNKNOWN_NOT_OBSERVED",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "- **Root／Consumer**：DEV-admission／Repo/WorldReadback Reader",
     "- **來源**：`C:\\Projects\\Agent_Workspace\\知識庫\\SQS\\【1】SST_PLP_PH01-04\\藍圖\\SST_D01_總藍圖_Hermes0233_r4_實質正文.md` @ `98f07a10aa447bf33ed98c6ef759b1a705bf95e2d62e5fd9e6e2bb546fa85baf`:L200–219",
     "- **OldProducer／OldCall**：LegacyIssuer/原 Policy/Repo/PIPD（各自原權位）；ScopedPermit→BoundedExecutor(ExactHEAD/WriteSet/preimage)→WorldReadback/Undo",
     "- **Active×Hard×Applicable**：UNKNOWN × UNKNOWN × 僅 PH01 DEV 世界效果適用；READ/DRAFT 不被此門封鎖；本輪不執行",
     "- **OldSymbol**：UNBOUND: 產品 RepoRoot/HEAD/config/import/alias/runtime trace 未提供；來源只規定語義路由",
     "- **NewNativeOrOSS／NewCall**：有權才由 Codex/原 executor 執行一次 bounded WriteSet，原 Reader 驗 Readback/Undo",
     "- **NewSymbol**：DESIGN_SEMANTIC_ROUTE_ONLY: 真 CLI/Callable 由同 Scope 原 Reader 綁定",
     "- **Parity POS**：同 Subject/Scope/Host/HEAD/PolicyEpoch/TTL 的原輸入/權限/讀回皆可回查",
     "- **Parity NEG／FirstFail**：聊天同意、作者文件或 alias 充原 Permit/原 ECP → POLICY_GATE_UNBOUND",
     "- **OriginalReader／Owner**：Repo/WorldReadback Reader；原 Repo/Host/Policy Owner（單人可兼職責，但技術 Issuer 不互代）",
     "- **Undo**：停受影世界候選，保留 preimage/LastGood；UNKNOWN 先 reconcile，不盲回滾原件",
     "- **WnM**：E00,E05",
     "- **下一個受權 Probe**：先由原 Owner 提供同 HEAD 的 Consumer inventory/export；受權後只讀 Config+AST+Alias+Symlink+env/exec 與 RuntimeTrace；本輪不執行 Host probe",
     "- **Resume**：該 Consumer 的 Source/Scope/HEAD/PolicyEpoch、OldSymbol/NewSymbol、same-scope POS/NEG 原 Raw 及原 Reader 決定可回查；未知先補件，不能刪邊",
     "- **Actual**：NOT_RUN；不得宣稱 FHS 已退出或原 Reader parity 已通過"
    ]
   },
   "hold": [
    {
     "key": "EXIT.DEV-admission.REPO",
     "reason": "UNKNOWN_NOT_OBSERVED",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0042",
   "ref": "EXIT.DEV-admission.PIPD",
   "kind": "EXIT",
   "decision": "DESIGN_ROUTE_ONLY",
   "physical_status": "UNKNOWN_NOT_OBSERVED",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "- **Root／Consumer**：DEV-admission／原 PIPD Writer/Reader",
     "- **來源**：`C:\\Projects\\Agent_Workspace\\知識庫\\SQS\\【1】SST_PLP_PH01-04\\藍圖\\SST_D01_總藍圖_Hermes0233_r4_實質正文.md` @ `98f07a10aa447bf33ed98c6ef759b1a705bf95e2d62e5fd9e6e2bb546fa85baf`:L200–219",
     "- **OldProducer／OldCall**：LegacyIssuer/原 Policy/Repo/PIPD（各自原權位）；原 canonical PI/PD/ECP→原准入 Reader；作者 sidecar 不是原件",
     "- **Active×Hard×Applicable**：UNKNOWN × UNKNOWN × 僅 PH01 DEV 世界效果適用；READ/DRAFT 不被此門封鎖；本輪不執行",
     "- **OldSymbol**：UNBOUND: 產品 RepoRoot/HEAD/config/import/alias/runtime trace 未提供；來源只規定語義路由",
     "- **NewNativeOrOSS／NewCall**：canonical 僅原 PIPD CLI；本 WnM 只供設計，缺原件 EXECUTOR_UNBOUND",
     "- **NewSymbol**：DESIGN_SEMANTIC_ROUTE_ONLY: 真 CLI/Callable 由同 Scope 原 Reader 綁定",
     "- **Parity POS**：同 Subject/Scope/Host/HEAD/PolicyEpoch/TTL 的原輸入/權限/讀回皆可回查",
     "- **Parity NEG／FirstFail**：聊天同意、作者文件或 alias 充原 Permit/原 ECP → POLICY_GATE_UNBOUND",
     "- **OriginalReader／Owner**：原 PIPD Writer/Reader；原 Repo/Host/Policy Owner（單人可兼職責，但技術 Issuer 不互代）",
     "- **Undo**：停受影世界候選，保留 preimage/LastGood；UNKNOWN 先 reconcile，不盲回滾原件",
     "- **WnM**：E00,E05",
     "- **下一個受權 Probe**：先由原 Owner 提供同 HEAD 的 Consumer inventory/export；受權後只讀 Config+AST+Alias+Symlink+env/exec 與 RuntimeTrace；本輪不執行 Host probe",
     "- **Resume**：該 Consumer 的 Source/Scope/HEAD/PolicyEpoch、OldSymbol/NewSymbol、same-scope POS/NEG 原 Raw 及原 Reader 決定可回查；未知先補件，不能刪邊",
     "- **Actual**：NOT_RUN；不得宣稱 FHS 已退出或原 Reader parity 已通過"
    ]
   },
   "hold": [
    {
     "key": "EXIT.DEV-admission.PIPD",
     "reason": "UNKNOWN_NOT_OBSERVED",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0043",
   "ref": "SW-01",
   "kind": "PORT",
   "decision": "PORT_DESIGN_ONLY",
   "physical_status": "ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-01 FinancialDecisionProjection — 去識別研究結論",
     "SQS report → SWOF projection readonly",
     "decision_id, finance_subject, as_of, opinion_ref, permitted_evidence_refs, no_trade, financial_decision_status",
     "原每 Port Schema/Reader + MissingRequired/ProviderOff negative",
     "PIPD DOC-14:L133/167"
    ]
   },
   "hold": [
    {
     "key": "SW-01",
     "reason": "ABI_UNBOUND",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0051",
   "ref": "SW-02",
   "kind": "PORT",
   "decision": "PORT_DESIGN_ONLY",
   "physical_status": "ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-02 CapabilityResultEnvelope — 工具結果/候選證據",
     "GENIE Tool/Knowledge → SQS readonly evidence",
     "capability_id, status, result_type, artifact_refs, citations, validation_scope, model_and_validation_refs, known_at",
     "原每 Port Schema/Reader + MissingRequired/ProviderOff negative",
     "PIPD DOC-14:L171/206"
    ]
   },
   "hold": [
    {
     "key": "SW-02",
     "reason": "ABI_UNBOUND",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0060",
   "ref": "SW-03",
   "kind": "PORT",
   "decision": "PORT_DESIGN_ONLY",
   "physical_status": "ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-03 BoundedTaskExchange — 有資源上限的 REQUEST/RESPONSE",
     "Hermes bounded task ↔ GENIE task (no new issuer)",
     "task_id, origin, destination, message_kind, action, deadline, budget, reply_ref, workorder_ref",
     "原每 Port Schema/Reader + MissingRequired/ProviderOff negative",
     "PIPD DOC-14:L210/250"
    ]
   },
   "hold": [
    {
     "key": "SW-03",
     "reason": "ABI_UNBOUND",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0070",
   "ref": "SW-04",
   "kind": "PORT",
   "decision": "PORT_DESIGN_ONLY",
   "physical_status": "ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-04 RiskSummaryProjection — R09 veto 類型摘要",
     "原 R09 → Readonly veto projection",
     "risk_ref, veto_state, observed_at, valid_until, source_receipt_ref",
     "原每 Port Schema/Reader + MissingRequired/ProviderOff negative",
     "PIPD DOC-14:L254/286"
    ]
   },
   "hold": [
    {
     "key": "SW-04",
     "reason": "ABI_UNBOUND",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0076",
   "ref": "SW-05",
   "kind": "PORT",
   "decision": "PORT_DESIGN_ONLY",
   "physical_status": "ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-05 ScreenObservationEnvelope — XQ/FDA 只讀畫面觀測",
     "原 FDA → SQS Screen Read",
     "screen_id, capture_hash, observed_at, lease_ref, window_id, ui_fingerprint, route_ref, build_ref, action_class, confidence",
     "原每 Port Schema/Reader + MissingRequired/ProviderOff negative",
     "PIPD DOC-14:L290/327"
    ]
   },
   "hold": [
    {
     "key": "SW-05",
     "reason": "ABI_UNBOUND",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0087",
   "ref": "SW-06",
   "kind": "PORT",
   "decision": "PORT_DESIGN_ONLY",
   "physical_status": "ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-06 DomainOracleProjection — Domain oracle / synthetic fixture",
     "原 Domain/Case → PIPD assurance reader",
     "oracle_id, source_clause_id, fixture_id, expected_predicate, dataset_hash, expected_result, case_time, maker_id",
     "原每 Port Schema/Reader + MissingRequired/ProviderOff negative",
     "PIPD DOC-14:L331/366"
    ]
   },
   "hold": [
    {
     "key": "SW-06",
     "reason": "ABI_UNBOUND",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0096",
   "ref": "SW-07",
   "kind": "PORT",
   "decision": "PORT_DESIGN_ONLY",
   "physical_status": "ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-07 ContractHandoffEnvelope — PI/PD/Admission 只讀交接",
     "原 PIPD contract → SQS readonly handoff",
     "contract_id, pi_ref, pi_hash, pd_ref, repo_head, admission_ref, admission_state, effect_prohibited, profile_ref",
     "原每 Port Schema/Reader + MissingRequired/ProviderOff negative",
     "PIPD DOC-14:L370/406"
    ]
   },
   "hold": [
    {
     "key": "SW-07",
     "reason": "ABI_UNBOUND",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0106",
   "ref": "SW-08",
   "kind": "PORT",
   "decision": "PORT_DESIGN_ONLY",
   "physical_status": "ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-08 ExternalFactProjection — 券商原始回執之合法已對帳摘要",
     "原 R13 Reconciliation → SWOF external fact reader",
     "fact_ref, broker_receipt_ref, reconciliation_state, provenance_sha, as_of, ledger_version, broker_origin",
     "原每 Port Schema/Reader + MissingRequired/ProviderOff negative",
     "PIPD DOC-14:L410/444"
    ]
   },
   "hold": [
    {
     "key": "SW-08",
     "reason": "ABI_UNBOUND",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0044",
   "ref": "SW-01.decision_id",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-01",
     "decision_id"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0045",
   "ref": "SW-01.finance_subject",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-01",
     "finance_subject"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0046",
   "ref": "SW-01.as_of",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-01",
     "as_of"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0047",
   "ref": "SW-01.opinion_ref",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-01",
     "opinion_ref"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0048",
   "ref": "SW-01.permitted_evidence_refs",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-01",
     "permitted_evidence_refs"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0049",
   "ref": "SW-01.no_trade",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-01",
     "no_trade"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0050",
   "ref": "SW-01.financial_decision_status",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-01",
     "financial_decision_status"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0052",
   "ref": "SW-02.capability_id",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-02",
     "capability_id"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0053",
   "ref": "SW-02.status",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-02",
     "status"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0054",
   "ref": "SW-02.result_type",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-02",
     "result_type"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0055",
   "ref": "SW-02.artifact_refs",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-02",
     "artifact_refs"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0056",
   "ref": "SW-02.citations",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-02",
     "citations"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0057",
   "ref": "SW-02.validation_scope",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-02",
     "validation_scope"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0058",
   "ref": "SW-02.model_and_validation_refs",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-02",
     "model_and_validation_refs"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0059",
   "ref": "SW-02.known_at",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-02",
     "known_at"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0061",
   "ref": "SW-03.task_id",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-03",
     "task_id"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0062",
   "ref": "SW-03.origin",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-03",
     "origin"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0063",
   "ref": "SW-03.destination",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-03",
     "destination"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0064",
   "ref": "SW-03.message_kind",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-03",
     "message_kind"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0065",
   "ref": "SW-03.action",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-03",
     "action"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0066",
   "ref": "SW-03.deadline",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-03",
     "deadline"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0067",
   "ref": "SW-03.budget",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-03",
     "budget"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0068",
   "ref": "SW-03.reply_ref",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-03",
     "reply_ref"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0069",
   "ref": "SW-03.workorder_ref",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-03",
     "workorder_ref"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0071",
   "ref": "SW-04.risk_ref",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-04",
     "risk_ref"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0072",
   "ref": "SW-04.veto_state",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-04",
     "veto_state"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0073",
   "ref": "SW-04.observed_at",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-04",
     "observed_at"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0074",
   "ref": "SW-04.valid_until",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-04",
     "valid_until"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0075",
   "ref": "SW-04.source_receipt_ref",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-04",
     "source_receipt_ref"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0077",
   "ref": "SW-05.screen_id",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-05",
     "screen_id"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0078",
   "ref": "SW-05.capture_hash",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-05",
     "capture_hash"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0079",
   "ref": "SW-05.observed_at",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-05",
     "observed_at"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0080",
   "ref": "SW-05.lease_ref",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-05",
     "lease_ref"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0081",
   "ref": "SW-05.window_id",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-05",
     "window_id"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0082",
   "ref": "SW-05.ui_fingerprint",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-05",
     "ui_fingerprint"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0083",
   "ref": "SW-05.route_ref",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-05",
     "route_ref"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0084",
   "ref": "SW-05.build_ref",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-05",
     "build_ref"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0085",
   "ref": "SW-05.action_class",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-05",
     "action_class"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0086",
   "ref": "SW-05.confidence",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-05",
     "confidence"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0088",
   "ref": "SW-06.oracle_id",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-06",
     "oracle_id"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0089",
   "ref": "SW-06.source_clause_id",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-06",
     "source_clause_id"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0090",
   "ref": "SW-06.fixture_id",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-06",
     "fixture_id"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0091",
   "ref": "SW-06.expected_predicate",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-06",
     "expected_predicate"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0092",
   "ref": "SW-06.dataset_hash",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-06",
     "dataset_hash"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0093",
   "ref": "SW-06.expected_result",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-06",
     "expected_result"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0094",
   "ref": "SW-06.case_time",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-06",
     "case_time"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0095",
   "ref": "SW-06.maker_id",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-06",
     "maker_id"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0097",
   "ref": "SW-07.contract_id",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-07",
     "contract_id"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0098",
   "ref": "SW-07.pi_ref",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-07",
     "pi_ref"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0099",
   "ref": "SW-07.pi_hash",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-07",
     "pi_hash"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0100",
   "ref": "SW-07.pd_ref",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-07",
     "pd_ref"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0101",
   "ref": "SW-07.repo_head",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-07",
     "repo_head"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0102",
   "ref": "SW-07.admission_ref",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-07",
     "admission_ref"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0103",
   "ref": "SW-07.admission_state",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-07",
     "admission_state"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0104",
   "ref": "SW-07.effect_prohibited",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-07",
     "effect_prohibited"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0105",
   "ref": "SW-07.profile_ref",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-07",
     "profile_ref"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0107",
   "ref": "SW-08.fact_ref",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-08",
     "fact_ref"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0108",
   "ref": "SW-08.broker_receipt_ref",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-08",
     "broker_receipt_ref"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0109",
   "ref": "SW-08.reconciliation_state",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-08",
     "reconciliation_state"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0110",
   "ref": "SW-08.provenance_sha",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-08",
     "provenance_sha"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0111",
   "ref": "SW-08.as_of",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-08",
     "as_of"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0112",
   "ref": "SW-08.ledger_version",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-08",
     "ledger_version"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0113",
   "ref": "SW-08.broker_origin",
   "kind": "PORT_FIELD",
   "decision": "FIELD_IDENTITY_KEPT",
   "physical_status": "FIELD_PRESERVED_ABI_UNBOUND",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": [
     "SW-08",
     "broker_origin"
    ]
   },
   "hold": []
  },
  {
   "unit_id": "B6.U0114",
   "ref": "COMPAT:SQS_MVP:GENIE_OFF",
   "kind": "COMPAT",
   "decision": "COMPAT_PLANNED",
   "physical_status": "DESIGN_ONLY",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": "六組 compatibility 設計矩陣：SQS MVP×GENIE OFF/MVP/Full、SQS Full×GENIE OFF/MVP/Full；OFF=同 Source/AsOf/Method/Cost 的 SQS_ONLY core，MVP=只啟用原 scope 已批准 Port subset，Full=同原 ABI 的擴展 subset，兩者均不可寫金融真相；各組測同 sample Core ON/OFF parity、版本 mismatch 只停該 Port，Rights 撤回立即拒；PH01/02 Core 不等 PH03/04 shared acceptance。原 source D02 §07 L6101–6132、D01 L690–707。"
   },
   "hold": [
    {
     "key": "COMPAT:SQS_MVP:GENIE_OFF",
     "reason": "DESIGN_ONLY",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0115",
   "ref": "COMPAT:SQS_MVP:GENIE_MVP",
   "kind": "COMPAT",
   "decision": "COMPAT_PLANNED",
   "physical_status": "DESIGN_ONLY",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": "六組 compatibility 設計矩陣：SQS MVP×GENIE OFF/MVP/Full、SQS Full×GENIE OFF/MVP/Full；OFF=同 Source/AsOf/Method/Cost 的 SQS_ONLY core，MVP=只啟用原 scope 已批准 Port subset，Full=同原 ABI 的擴展 subset，兩者均不可寫金融真相；各組測同 sample Core ON/OFF parity、版本 mismatch 只停該 Port，Rights 撤回立即拒；PH01/02 Core 不等 PH03/04 shared acceptance。原 source D02 §07 L6101–6132、D01 L690–707。"
   },
   "hold": [
    {
     "key": "COMPAT:SQS_MVP:GENIE_MVP",
     "reason": "DESIGN_ONLY",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0116",
   "ref": "COMPAT:SQS_MVP:GENIE_Full",
   "kind": "COMPAT",
   "decision": "COMPAT_PLANNED",
   "physical_status": "DESIGN_ONLY",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": "六組 compatibility 設計矩陣：SQS MVP×GENIE OFF/MVP/Full、SQS Full×GENIE OFF/MVP/Full；OFF=同 Source/AsOf/Method/Cost 的 SQS_ONLY core，MVP=只啟用原 scope 已批准 Port subset，Full=同原 ABI 的擴展 subset，兩者均不可寫金融真相；各組測同 sample Core ON/OFF parity、版本 mismatch 只停該 Port，Rights 撤回立即拒；PH01/02 Core 不等 PH03/04 shared acceptance。原 source D02 §07 L6101–6132、D01 L690–707。"
   },
   "hold": [
    {
     "key": "COMPAT:SQS_MVP:GENIE_Full",
     "reason": "DESIGN_ONLY",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0117",
   "ref": "COMPAT:SQS_Full:GENIE_OFF",
   "kind": "COMPAT",
   "decision": "COMPAT_PLANNED",
   "physical_status": "DESIGN_ONLY",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": "六組 compatibility 設計矩陣：SQS MVP×GENIE OFF/MVP/Full、SQS Full×GENIE OFF/MVP/Full；OFF=同 Source/AsOf/Method/Cost 的 SQS_ONLY core，MVP=只啟用原 scope 已批准 Port subset，Full=同原 ABI 的擴展 subset，兩者均不可寫金融真相；各組測同 sample Core ON/OFF parity、版本 mismatch 只停該 Port，Rights 撤回立即拒；PH01/02 Core 不等 PH03/04 shared acceptance。原 source D02 §07 L6101–6132、D01 L690–707。"
   },
   "hold": [
    {
     "key": "COMPAT:SQS_Full:GENIE_OFF",
     "reason": "DESIGN_ONLY",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0118",
   "ref": "COMPAT:SQS_Full:GENIE_MVP",
   "kind": "COMPAT",
   "decision": "COMPAT_PLANNED",
   "physical_status": "DESIGN_ONLY",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": "六組 compatibility 設計矩陣：SQS MVP×GENIE OFF/MVP/Full、SQS Full×GENIE OFF/MVP/Full；OFF=同 Source/AsOf/Method/Cost 的 SQS_ONLY core，MVP=只啟用原 scope 已批准 Port subset，Full=同原 ABI 的擴展 subset，兩者均不可寫金融真相；各組測同 sample Core ON/OFF parity、版本 mismatch 只停該 Port，Rights 撤回立即拒；PH01/02 Core 不等 PH03/04 shared acceptance。原 source D02 §07 L6101–6132、D01 L690–707。"
   },
   "hold": [
    {
     "key": "COMPAT:SQS_Full:GENIE_MVP",
     "reason": "DESIGN_ONLY",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  },
  {
   "unit_id": "B6.U0119",
   "ref": "COMPAT:SQS_Full:GENIE_Full",
   "kind": "COMPAT",
   "decision": "COMPAT_PLANNED",
   "physical_status": "DESIGN_ONLY",
   "writer": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
   "detail": {
    "payload": "六組 compatibility 設計矩陣：SQS MVP×GENIE OFF/MVP/Full、SQS Full×GENIE OFF/MVP/Full；OFF=同 Source/AsOf/Method/Cost 的 SQS_ONLY core，MVP=只啟用原 scope 已批准 Port subset，Full=同原 ABI 的擴展 subset，兩者均不可寫金融真相；各組測同 sample Core ON/OFF parity、版本 mismatch 只停該 Port，Rights 撤回立即拒；PH01/02 Core 不等 PH03/04 shared acceptance。原 source D02 §07 L6101–6132、D01 L690–707。"
   },
   "hold": [
    {
     "key": "COMPAT:SQS_Full:GENIE_Full",
     "reason": "DESIGN_ONLY",
     "owner": "各原 Consumer／Repo／Host／Policy Owner（B6 唯一 Writer）",
     "resume_input": "real physical/ABI evidence for this unit"
    }
   ]
  }
 ]
}
```
<!-- MACHINE_PAYLOAD_END -->
