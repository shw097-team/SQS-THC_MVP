# BrownfieldFitGap.draft.v4.md

> v4：精確路徑解析（無 basename 首命中）、無預設 edge/seam、KEEP 需四項證據齊備。
> repo commit `d3d629e45c50f0c61823ef4dc0b48e756c54f748`；units=59；v1–v3 LastGood。
> git_resolved=9 decisions={"ADAPT": 9, "HOLD": 50}

| # | Unit | Key | Kind | Decision | Reason |
|---:|---|---|---|---|---|
| 1 | B4.U0001 | `REQ-06::AUTHOR-SPLIT-01` | CHILD | ADAPT | KEEP_FUNC_UNPROVEN (static presence only) |
| 2 | B4.U0002 | `REQ-06::AUTHOR-SPLIT-02` | CHILD | ADAPT | KEEP_FUNC_UNPROVEN (static presence only) |
| 3 | B4.U0003 | `REQ-06::AUTHOR-SPLIT-03` | CHILD | ADAPT | KEEP_FUNC_UNPROVEN (static presence only) |
| 4 | B4.U0004 | `REQ-06::AUTHOR-SPLIT-04` | CHILD | ADAPT | KEEP_FUNC_UNPROVEN (static presence only) |
| 5 | B4.U0005 | `REQ-06::AUTHOR-SPLIT-05` | CHILD | ADAPT | KEEP_FUNC_UNPROVEN (static presence only) |
| 6 | B4.U0006 | `REQ-06::AUTHOR-SPLIT-06` | CHILD | ADAPT | KEEP_FUNC_UNPROVEN (static presence only) |
| 7 | B4.U0007 | `REQ-18::AUTHOR-SPLIT-01` | CHILD | ADAPT | KEEP_FUNC_UNPROVEN (static presence only) |
| 8 | B4.U0008 | `REQ-18::AUTHOR-SPLIT-02` | CHILD | ADAPT | KEEP_FUNC_UNPROVEN (static presence only) |
| 9 | B4.U0009 | `REQ-18::AUTHOR-SPLIT-03` | CHILD | ADAPT | KEEP_FUNC_UNPROVEN (static presence only) |
| 10 | B4.U0010 | `BASE-001` | BASE | HOLD | BASENAME_ONLY_LEAD |
| 11 | B4.U0011 | `BASE-002` | BASE | HOLD | BASENAME_ONLY_LEAD |
| 12 | B4.U0012 | `BASE-003` | BASE | HOLD | BASENAME_ONLY_LEAD |
| 13 | B4.U0013 | `BASE-004` | BASE | HOLD | BASENAME_ONLY_LEAD |
| 14 | B4.U0014 | `BASE-005` | BASE | HOLD | BASENAME_ONLY_LEAD |
| 15 | B4.U0015 | `BASE-006` | BASE | HOLD | NO_RESOLVABLE_ASSET |
| 16 | B4.U0016 | `BASE-007` | BASE | HOLD | PATH_UNBOUND |
| 17 | B4.U0017 | `BASE-008` | BASE | HOLD | NO_RESOLVABLE_ASSET |
| 18 | B4.U0018 | `BASE-009` | BASE | HOLD | PATH_UNBOUND |
| 19 | B4.U0019 | `BASE-010` | BASE | HOLD | PATH_UNBOUND |
| 20 | B4.U0020 | `BASE-011` | BASE | HOLD | PATH_UNBOUND |
| 21 | B4.U0021 | `BASE-012` | BASE | HOLD | PATH_UNBOUND |
| 22 | B4.U0022 | `BASE-013` | BASE | HOLD | PATH_UNBOUND |
| 23 | B4.U0023 | `BASE-014` | BASE | HOLD | PATH_UNBOUND |
| 24 | B4.U0024 | `BASE-015` | BASE | HOLD | PATH_UNBOUND |
| 25 | B4.U0025 | `BASE-016` | BASE | HOLD | PATH_UNBOUND |
| 26 | B4.U0026 | `BASE-017` | BASE | HOLD | PATH_UNBOUND |
| 27 | B4.U0027 | `BASE-018` | BASE | HOLD | PATH_UNBOUND |
| 28 | B4.U0028 | `KERNEL:fsdt` | KERNEL | HOLD | NO_RESOLVABLE_ASSET |
| 29 | B4.U0029 | `KERNEL:temporal` | KERNEL | HOLD | NO_RESOLVABLE_ASSET |
| 30 | B4.U0030 | `KERNEL:knowledge` | KERNEL | HOLD | NO_RESOLVABLE_ASSET |
| 31 | B4.U0031 | `KERNEL:harness` | KERNEL | HOLD | NO_RESOLVABLE_ASSET |
| 32 | B4.U0032 | `KERNEL:capability` | KERNEL | HOLD | NO_RESOLVABLE_ASSET |
| 33 | B4.U0033 | `FDA:watch_ui` | FDA | HOLD | NO_RESOLVABLE_ASSET |
| 34 | B4.U0034 | `FDA:radar_signal` | FDA | HOLD | NO_RESOLVABLE_ASSET |
| 35 | B4.U0035 | `FDA:xs_compile` | FDA | HOLD | NO_RESOLVABLE_ASSET |
| 36 | B4.U0036 | `FDA:xs_backtest` | FDA | HOLD | NO_RESOLVABLE_ASSET |
| 37 | B4.U0037 | `FDA:at_simulated_order` | FDA | HOLD | NO_RESOLVABLE_ASSET |
| 38 | B4.U0038 | `FDA:broker_external_event_read` | FDA | HOLD | NO_RESOLVABLE_ASSET |
| 39 | B4.U0039 | `FDA:broker_live_submit` | FDA | HOLD | NO_RESOLVABLE_ASSET |
| 40 | B4.U0040 | `PROTECTED:CH-53` | PROTECTED | HOLD | NO_RESOLVABLE_ASSET |
| 41 | B4.U0041 | `PROTECTED:PLP-05` | PROTECTED | HOLD | NO_RESOLVABLE_ASSET |
| 42 | B4.U0042 | `PROTECTED:PLP-06` | PROTECTED | HOLD | NO_RESOLVABLE_ASSET |
| 43 | B4.U0043 | `PROTECTED:CH-05` | PROTECTED | HOLD | NO_RESOLVABLE_ASSET |
| 44 | B4.U0044 | `PROTECTED:CH-09` | PROTECTED | HOLD | NO_RESOLVABLE_ASSET |
| 45 | B4.U0045 | `PROTECTED:CH-11` | PROTECTED | HOLD | NO_RESOLVABLE_ASSET |
| 46 | B4.U0046 | `F14.MIN_STOP` | RECOVERY | HOLD | NO_RESOLVABLE_ASSET |
| 47 | B4.U0047 | `F14.FULL_DURABLE` | RECOVERY | HOLD | NO_RESOLVABLE_ASSET |
| 48 | B4.U0048 | `SEAM:S1 Source/Intent/Profile` | AUTHORITY_SEAM | HOLD | NO_RESOLVABLE_ASSET |
| 49 | B4.U0049 | `SEAM:S2 PI→PD/ECP/TQAEP` | AUTHORITY_SEAM | HOLD | NO_RESOLVABLE_ASSET |
| 50 | B4.U0050 | `SEAM:S3 Plan/Policy→HGK` | AUTHORITY_SEAM | HOLD | NO_RESOLVABLE_ASSET |
| 51 | B4.U0051 | `SEAM:S4 Work→Hermes/Codex→World` | AUTHORITY_SEAM | HOLD | NO_RESOLVABLE_ASSET |
| 52 | B4.U0052 | `SEAM:S5 Raw/Oracle→Checker/Publisher` | AUTHORITY_SEAM | HOLD | NO_RESOLVABLE_ASSET |
| 53 | B4.U0053 | `AUTHORITY:R00 Human OWNER` | AUTHORITY | HOLD | NO_RESOLVABLE_ASSET |
| 54 | B4.U0054 | `AUTHORITY:Original Policy/Issuer` | AUTHORITY | HOLD | NO_RESOLVABLE_ASSET |
| 55 | B4.U0055 | `AUTHORITY:Hermes/Codex runner` | AUTHORITY | HOLD | NO_RESOLVABLE_ASSET |
| 56 | B4.U0056 | `AUTHORITY:R09` | AUTHORITY | HOLD | NO_RESOLVABLE_ASSET |
| 57 | B4.U0057 | `AUTHORITY:R13` | AUTHORITY | HOLD | NO_RESOLVABLE_ASSET |
| 58 | B4.U0058 | `AUTHORITY:R16` | AUTHORITY | HOLD | NO_RESOLVABLE_ASSET |
| 59 | B4.U0059 | `AUTHORITY:R18` | AUTHORITY | HOLD | NO_RESOLVABLE_ASSET |

<!-- MACHINE_PAYLOAD_BEGIN -->
```json
{
 "gapset_id": "BrownfieldFitGap",
 "version": 4,
 "effect": "SOURCE_READ",
 "fin_order": "DENY",
 "repo_commit": "d3d629e45c50f0c61823ef4dc0b48e756c54f748",
 "units": [
  {
   "unit_id": "B4.U0001",
   "key": "REQ-06::AUTHOR-SPLIT-01",
   "kind": "CHILD",
   "decision": "ADAPT",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": true,
    "func": false,
    "auth": true,
    "phys": false
   },
   "resolved": [],
   "reason": "KEEP_FUNC_UNPROVEN (static presence only)",
   "hold": []
  },
  {
   "unit_id": "B4.U0002",
   "key": "REQ-06::AUTHOR-SPLIT-02",
   "kind": "CHILD",
   "decision": "ADAPT",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": true,
    "func": false,
    "auth": true,
    "phys": false
   },
   "resolved": [],
   "reason": "KEEP_FUNC_UNPROVEN (static presence only)",
   "hold": []
  },
  {
   "unit_id": "B4.U0003",
   "key": "REQ-06::AUTHOR-SPLIT-03",
   "kind": "CHILD",
   "decision": "ADAPT",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": true,
    "func": false,
    "auth": true,
    "phys": false
   },
   "resolved": [],
   "reason": "KEEP_FUNC_UNPROVEN (static presence only)",
   "hold": []
  },
  {
   "unit_id": "B4.U0004",
   "key": "REQ-06::AUTHOR-SPLIT-04",
   "kind": "CHILD",
   "decision": "ADAPT",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": true,
    "func": false,
    "auth": true,
    "phys": false
   },
   "resolved": [],
   "reason": "KEEP_FUNC_UNPROVEN (static presence only)",
   "hold": []
  },
  {
   "unit_id": "B4.U0005",
   "key": "REQ-06::AUTHOR-SPLIT-05",
   "kind": "CHILD",
   "decision": "ADAPT",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": true,
    "func": false,
    "auth": true,
    "phys": false
   },
   "resolved": [],
   "reason": "KEEP_FUNC_UNPROVEN (static presence only)",
   "hold": []
  },
  {
   "unit_id": "B4.U0006",
   "key": "REQ-06::AUTHOR-SPLIT-06",
   "kind": "CHILD",
   "decision": "ADAPT",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": true,
    "func": false,
    "auth": true,
    "phys": false
   },
   "resolved": [],
   "reason": "KEEP_FUNC_UNPROVEN (static presence only)",
   "hold": []
  },
  {
   "unit_id": "B4.U0007",
   "key": "REQ-18::AUTHOR-SPLIT-01",
   "kind": "CHILD",
   "decision": "ADAPT",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": true,
    "func": false,
    "auth": true,
    "phys": false
   },
   "resolved": [],
   "reason": "KEEP_FUNC_UNPROVEN (static presence only)",
   "hold": []
  },
  {
   "unit_id": "B4.U0008",
   "key": "REQ-18::AUTHOR-SPLIT-02",
   "kind": "CHILD",
   "decision": "ADAPT",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": true,
    "func": false,
    "auth": true,
    "phys": false
   },
   "resolved": [],
   "reason": "KEEP_FUNC_UNPROVEN (static presence only)",
   "hold": []
  },
  {
   "unit_id": "B4.U0009",
   "key": "REQ-18::AUTHOR-SPLIT-03",
   "kind": "CHILD",
   "decision": "ADAPT",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": true,
    "func": false,
    "auth": true,
    "phys": false
   },
   "resolved": [],
   "reason": "KEEP_FUNC_UNPROVEN (static presence only)",
   "hold": []
  },
  {
   "unit_id": "B4.U0010",
   "key": "BASE-001",
   "kind": "BASE",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [
    {
     "declared": "SQS-THC/src/kernel/fsdt/__init__.py",
     "resolved": null,
     "how": "BASENAME_ONLY_LEAD",
     "blob": null
    }
   ],
   "reason": "BASENAME_ONLY_LEAD",
   "hold": [
    {
     "full_key": "BASE-001",
     "reason": "BASENAME_ONLY_LEAD",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "exact repo path or an Owner-ratified replacement locator"
    },
    {
     "full_key": "BASE-001",
     "reason": "BASENAME_ONLY_LEAD",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0011",
   "key": "BASE-002",
   "kind": "BASE",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [
    {
     "declared": "src/kernel/temporal/__init__.py",
     "resolved": null,
     "how": "BASENAME_ONLY_LEAD",
     "blob": null
    }
   ],
   "reason": "BASENAME_ONLY_LEAD",
   "hold": [
    {
     "full_key": "BASE-002",
     "reason": "BASENAME_ONLY_LEAD",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "exact repo path or an Owner-ratified replacement locator"
    },
    {
     "full_key": "BASE-002",
     "reason": "BASENAME_ONLY_LEAD",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0012",
   "key": "BASE-003",
   "kind": "BASE",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [
    {
     "declared": "src/kernel/knowledge/__init__.py",
     "resolved": null,
     "how": "BASENAME_ONLY_LEAD",
     "blob": null
    }
   ],
   "reason": "BASENAME_ONLY_LEAD",
   "hold": [
    {
     "full_key": "BASE-003",
     "reason": "BASENAME_ONLY_LEAD",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "exact repo path or an Owner-ratified replacement locator"
    },
    {
     "full_key": "BASE-003",
     "reason": "BASENAME_ONLY_LEAD",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0013",
   "key": "BASE-004",
   "kind": "BASE",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [
    {
     "declared": "src/kernel/harness/__init__.py",
     "resolved": null,
     "how": "BASENAME_ONLY_LEAD",
     "blob": null
    }
   ],
   "reason": "BASENAME_ONLY_LEAD",
   "hold": [
    {
     "full_key": "BASE-004",
     "reason": "BASENAME_ONLY_LEAD",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "exact repo path or an Owner-ratified replacement locator"
    },
    {
     "full_key": "BASE-004",
     "reason": "BASENAME_ONLY_LEAD",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0014",
   "key": "BASE-005",
   "kind": "BASE",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [
    {
     "declared": "src/kernel/capability/__init__.py",
     "resolved": null,
     "how": "BASENAME_ONLY_LEAD",
     "blob": null
    }
   ],
   "reason": "BASENAME_ONLY_LEAD",
   "hold": [
    {
     "full_key": "BASE-005",
     "reason": "BASENAME_ONLY_LEAD",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "exact repo path or an Owner-ratified replacement locator"
    },
    {
     "full_key": "BASE-005",
     "reason": "BASENAME_ONLY_LEAD",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0015",
   "key": "BASE-006",
   "kind": "BASE",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [],
   "reason": "NO_RESOLVABLE_ASSET",
   "hold": [
    {
     "full_key": "BASE-006",
     "reason": "NO_RESOLVABLE_ASSET",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0016",
   "key": "BASE-007",
   "kind": "BASE",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [
    {
     "declared": "SQS/TWICT_RUNTIME_PACK_MANIFEST.yaml",
     "resolved": null,
     "how": "PATH_UNBOUND",
     "blob": null
    }
   ],
   "reason": "PATH_UNBOUND",
   "hold": [
    {
     "full_key": "BASE-007",
     "reason": "PATH_UNBOUND",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "exact repo path or an Owner-ratified replacement locator"
    },
    {
     "full_key": "BASE-007",
     "reason": "PATH_UNBOUND",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0017",
   "key": "BASE-008",
   "kind": "BASE",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [],
   "reason": "NO_RESOLVABLE_ASSET",
   "hold": [
    {
     "full_key": "BASE-008",
     "reason": "NO_RESOLVABLE_ASSET",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0018",
   "key": "BASE-009",
   "kind": "BASE",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [
    {
     "declared": "src/backfill_daily.py",
     "resolved": null,
     "how": "PATH_UNBOUND",
     "blob": null
    }
   ],
   "reason": "PATH_UNBOUND",
   "hold": [
    {
     "full_key": "BASE-009",
     "reason": "PATH_UNBOUND",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "exact repo path or an Owner-ratified replacement locator"
    },
    {
     "full_key": "BASE-009",
     "reason": "PATH_UNBOUND",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0019",
   "key": "BASE-010",
   "kind": "BASE",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [
    {
     "declared": "adapters/xq-read-watch.yaml",
     "resolved": null,
     "how": "PATH_UNBOUND",
     "blob": null
    }
   ],
   "reason": "PATH_UNBOUND",
   "hold": [
    {
     "full_key": "BASE-010",
     "reason": "PATH_UNBOUND",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "exact repo path or an Owner-ratified replacement locator"
    },
    {
     "full_key": "BASE-010",
     "reason": "PATH_UNBOUND",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0020",
   "key": "BASE-011",
   "kind": "BASE",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [
    {
     "declared": "adapters/fda-xq-globalwinner-route.yaml",
     "resolved": null,
     "how": "PATH_UNBOUND",
     "blob": null
    }
   ],
   "reason": "PATH_UNBOUND",
   "hold": [
    {
     "full_key": "BASE-011",
     "reason": "PATH_UNBOUND",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "exact repo path or an Owner-ratified replacement locator"
    },
    {
     "full_key": "BASE-011",
     "reason": "PATH_UNBOUND",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0021",
   "key": "BASE-012",
   "kind": "BASE",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [
    {
     "declared": "FABRIC/fabric-desktop-automation/TEAM.md",
     "resolved": null,
     "how": "PATH_UNBOUND",
     "blob": null
    }
   ],
   "reason": "PATH_UNBOUND",
   "hold": [
    {
     "full_key": "BASE-012",
     "reason": "PATH_UNBOUND",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "exact repo path or an Owner-ratified replacement locator"
    },
    {
     "full_key": "BASE-012",
     "reason": "PATH_UNBOUND",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0022",
   "key": "BASE-013",
   "kind": "BASE",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [
    {
     "declared": "FABRIC/fabric-desktop-automation/FDA_DESKTOP_CAPABILITY_MATRIX.yaml",
     "resolved": null,
     "how": "PATH_UNBOUND",
     "blob": null
    }
   ],
   "reason": "PATH_UNBOUND",
   "hold": [
    {
     "full_key": "BASE-013",
     "reason": "PATH_UNBOUND",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "exact repo path or an Owner-ratified replacement locator"
    },
    {
     "full_key": "BASE-013",
     "reason": "PATH_UNBOUND",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0023",
   "key": "BASE-014",
   "kind": "BASE",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [
    {
     "declared": "FABRIC/fabric-desktop-automation/fda_router.py",
     "resolved": null,
     "how": "PATH_UNBOUND",
     "blob": null
    }
   ],
   "reason": "PATH_UNBOUND",
   "hold": [
    {
     "full_key": "BASE-014",
     "reason": "PATH_UNBOUND",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "exact repo path or an Owner-ratified replacement locator"
    },
    {
     "full_key": "BASE-014",
     "reason": "PATH_UNBOUND",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0024",
   "key": "BASE-015",
   "kind": "BASE",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [
    {
     "declared": "FABRIC/fabric-desktop-automation/fda_lease.py",
     "resolved": null,
     "how": "PATH_UNBOUND",
     "blob": null
    }
   ],
   "reason": "PATH_UNBOUND",
   "hold": [
    {
     "full_key": "BASE-015",
     "reason": "PATH_UNBOUND",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "exact repo path or an Owner-ratified replacement locator"
    },
    {
     "full_key": "BASE-015",
     "reason": "PATH_UNBOUND",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0025",
   "key": "BASE-016",
   "kind": "BASE",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [
    {
     "declared": "FABRIC/fabric-desktop-automation/xq_native_adapter.py",
     "resolved": null,
     "how": "PATH_UNBOUND",
     "blob": null
    }
   ],
   "reason": "PATH_UNBOUND",
   "hold": [
    {
     "full_key": "BASE-016",
     "reason": "PATH_UNBOUND",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "exact repo path or an Owner-ratified replacement locator"
    },
    {
     "full_key": "BASE-016",
     "reason": "PATH_UNBOUND",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0026",
   "key": "BASE-017",
   "kind": "BASE",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [
    {
     "declared": "governance/FDA_DEFERRED_SEMIAUTO_CONTRACT.yaml",
     "resolved": null,
     "how": "PATH_UNBOUND",
     "blob": null
    }
   ],
   "reason": "PATH_UNBOUND",
   "hold": [
    {
     "full_key": "BASE-017",
     "reason": "PATH_UNBOUND",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "exact repo path or an Owner-ratified replacement locator"
    },
    {
     "full_key": "BASE-017",
     "reason": "PATH_UNBOUND",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0027",
   "key": "BASE-018",
   "kind": "BASE",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [
    {
     "declared": "docs/FDA_USER_GUIDE.md",
     "resolved": null,
     "how": "PATH_UNBOUND",
     "blob": null
    }
   ],
   "reason": "PATH_UNBOUND",
   "hold": [
    {
     "full_key": "BASE-018",
     "reason": "PATH_UNBOUND",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "exact repo path or an Owner-ratified replacement locator"
    },
    {
     "full_key": "BASE-018",
     "reason": "PATH_UNBOUND",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0028",
   "key": "KERNEL:fsdt",
   "kind": "KERNEL",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [],
   "reason": "NO_RESOLVABLE_ASSET",
   "hold": [
    {
     "full_key": "KERNEL:fsdt",
     "reason": "NO_RESOLVABLE_ASSET",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0029",
   "key": "KERNEL:temporal",
   "kind": "KERNEL",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [],
   "reason": "NO_RESOLVABLE_ASSET",
   "hold": [
    {
     "full_key": "KERNEL:temporal",
     "reason": "NO_RESOLVABLE_ASSET",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0030",
   "key": "KERNEL:knowledge",
   "kind": "KERNEL",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [],
   "reason": "NO_RESOLVABLE_ASSET",
   "hold": [
    {
     "full_key": "KERNEL:knowledge",
     "reason": "NO_RESOLVABLE_ASSET",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0031",
   "key": "KERNEL:harness",
   "kind": "KERNEL",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [],
   "reason": "NO_RESOLVABLE_ASSET",
   "hold": [
    {
     "full_key": "KERNEL:harness",
     "reason": "NO_RESOLVABLE_ASSET",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0032",
   "key": "KERNEL:capability",
   "kind": "KERNEL",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [],
   "reason": "NO_RESOLVABLE_ASSET",
   "hold": [
    {
     "full_key": "KERNEL:capability",
     "reason": "NO_RESOLVABLE_ASSET",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0033",
   "key": "FDA:watch_ui",
   "kind": "FDA",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [],
   "reason": "NO_RESOLVABLE_ASSET",
   "hold": [
    {
     "full_key": "FDA:watch_ui",
     "reason": "NO_RESOLVABLE_ASSET",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0034",
   "key": "FDA:radar_signal",
   "kind": "FDA",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [],
   "reason": "NO_RESOLVABLE_ASSET",
   "hold": [
    {
     "full_key": "FDA:radar_signal",
     "reason": "NO_RESOLVABLE_ASSET",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0035",
   "key": "FDA:xs_compile",
   "kind": "FDA",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [],
   "reason": "NO_RESOLVABLE_ASSET",
   "hold": [
    {
     "full_key": "FDA:xs_compile",
     "reason": "NO_RESOLVABLE_ASSET",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0036",
   "key": "FDA:xs_backtest",
   "kind": "FDA",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [],
   "reason": "NO_RESOLVABLE_ASSET",
   "hold": [
    {
     "full_key": "FDA:xs_backtest",
     "reason": "NO_RESOLVABLE_ASSET",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0037",
   "key": "FDA:at_simulated_order",
   "kind": "FDA",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [],
   "reason": "NO_RESOLVABLE_ASSET",
   "hold": [
    {
     "full_key": "FDA:at_simulated_order",
     "reason": "NO_RESOLVABLE_ASSET",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0038",
   "key": "FDA:broker_external_event_read",
   "kind": "FDA",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [],
   "reason": "NO_RESOLVABLE_ASSET",
   "hold": [
    {
     "full_key": "FDA:broker_external_event_read",
     "reason": "NO_RESOLVABLE_ASSET",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0039",
   "key": "FDA:broker_live_submit",
   "kind": "FDA",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [],
   "reason": "NO_RESOLVABLE_ASSET",
   "hold": [
    {
     "full_key": "FDA:broker_live_submit",
     "reason": "NO_RESOLVABLE_ASSET",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0040",
   "key": "PROTECTED:CH-53",
   "kind": "PROTECTED",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [],
   "reason": "NO_RESOLVABLE_ASSET",
   "hold": [
    {
     "full_key": "PROTECTED:CH-53",
     "reason": "NO_RESOLVABLE_ASSET",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0041",
   "key": "PROTECTED:PLP-05",
   "kind": "PROTECTED",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [],
   "reason": "NO_RESOLVABLE_ASSET",
   "hold": [
    {
     "full_key": "PROTECTED:PLP-05",
     "reason": "NO_RESOLVABLE_ASSET",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0042",
   "key": "PROTECTED:PLP-06",
   "kind": "PROTECTED",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [],
   "reason": "NO_RESOLVABLE_ASSET",
   "hold": [
    {
     "full_key": "PROTECTED:PLP-06",
     "reason": "NO_RESOLVABLE_ASSET",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0043",
   "key": "PROTECTED:CH-05",
   "kind": "PROTECTED",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [],
   "reason": "NO_RESOLVABLE_ASSET",
   "hold": [
    {
     "full_key": "PROTECTED:CH-05",
     "reason": "NO_RESOLVABLE_ASSET",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0044",
   "key": "PROTECTED:CH-09",
   "kind": "PROTECTED",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [],
   "reason": "NO_RESOLVABLE_ASSET",
   "hold": [
    {
     "full_key": "PROTECTED:CH-09",
     "reason": "NO_RESOLVABLE_ASSET",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0045",
   "key": "PROTECTED:CH-11",
   "kind": "PROTECTED",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [],
   "reason": "NO_RESOLVABLE_ASSET",
   "hold": [
    {
     "full_key": "PROTECTED:CH-11",
     "reason": "NO_RESOLVABLE_ASSET",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0046",
   "key": "F14.MIN_STOP",
   "kind": "RECOVERY",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [],
   "reason": "NO_RESOLVABLE_ASSET",
   "hold": [
    {
     "full_key": "F14.MIN_STOP",
     "reason": "NO_RESOLVABLE_ASSET",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0047",
   "key": "F14.FULL_DURABLE",
   "kind": "RECOVERY",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [],
   "reason": "NO_RESOLVABLE_ASSET",
   "hold": [
    {
     "full_key": "F14.FULL_DURABLE",
     "reason": "NO_RESOLVABLE_ASSET",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0048",
   "key": "SEAM:S1 Source/Intent/Profile",
   "kind": "AUTHORITY_SEAM",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [],
   "reason": "NO_RESOLVABLE_ASSET",
   "hold": [
    {
     "full_key": "SEAM:S1 Source/Intent/Profile",
     "reason": "NO_RESOLVABLE_ASSET",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0049",
   "key": "SEAM:S2 PI→PD/ECP/TQAEP",
   "kind": "AUTHORITY_SEAM",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [],
   "reason": "NO_RESOLVABLE_ASSET",
   "hold": [
    {
     "full_key": "SEAM:S2 PI→PD/ECP/TQAEP",
     "reason": "NO_RESOLVABLE_ASSET",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0050",
   "key": "SEAM:S3 Plan/Policy→HGK",
   "kind": "AUTHORITY_SEAM",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [],
   "reason": "NO_RESOLVABLE_ASSET",
   "hold": [
    {
     "full_key": "SEAM:S3 Plan/Policy→HGK",
     "reason": "NO_RESOLVABLE_ASSET",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0051",
   "key": "SEAM:S4 Work→Hermes/Codex→World",
   "kind": "AUTHORITY_SEAM",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [],
   "reason": "NO_RESOLVABLE_ASSET",
   "hold": [
    {
     "full_key": "SEAM:S4 Work→Hermes/Codex→World",
     "reason": "NO_RESOLVABLE_ASSET",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0052",
   "key": "SEAM:S5 Raw/Oracle→Checker/Publisher",
   "kind": "AUTHORITY_SEAM",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [],
   "reason": "NO_RESOLVABLE_ASSET",
   "hold": [
    {
     "full_key": "SEAM:S5 Raw/Oracle→Checker/Publisher",
     "reason": "NO_RESOLVABLE_ASSET",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0053",
   "key": "AUTHORITY:R00 Human OWNER",
   "kind": "AUTHORITY",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [],
   "reason": "NO_RESOLVABLE_ASSET",
   "hold": [
    {
     "full_key": "AUTHORITY:R00 Human OWNER",
     "reason": "NO_RESOLVABLE_ASSET",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0054",
   "key": "AUTHORITY:Original Policy/Issuer",
   "kind": "AUTHORITY",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [],
   "reason": "NO_RESOLVABLE_ASSET",
   "hold": [
    {
     "full_key": "AUTHORITY:Original Policy/Issuer",
     "reason": "NO_RESOLVABLE_ASSET",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0055",
   "key": "AUTHORITY:Hermes/Codex runner",
   "kind": "AUTHORITY",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [],
   "reason": "NO_RESOLVABLE_ASSET",
   "hold": [
    {
     "full_key": "AUTHORITY:Hermes/Codex runner",
     "reason": "NO_RESOLVABLE_ASSET",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0056",
   "key": "AUTHORITY:R09",
   "kind": "AUTHORITY",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [],
   "reason": "NO_RESOLVABLE_ASSET",
   "hold": [
    {
     "full_key": "AUTHORITY:R09",
     "reason": "NO_RESOLVABLE_ASSET",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0057",
   "key": "AUTHORITY:R13",
   "kind": "AUTHORITY",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [],
   "reason": "NO_RESOLVABLE_ASSET",
   "hold": [
    {
     "full_key": "AUTHORITY:R13",
     "reason": "NO_RESOLVABLE_ASSET",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0058",
   "key": "AUTHORITY:R16",
   "kind": "AUTHORITY",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [],
   "reason": "NO_RESOLVABLE_ASSET",
   "hold": [
    {
     "full_key": "AUTHORITY:R16",
     "reason": "NO_RESOLVABLE_ASSET",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  },
  {
   "unit_id": "B4.U0059",
   "key": "AUTHORITY:R18",
   "kind": "AUTHORITY",
   "decision": "HOLD",
   "writer": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
   "evidence": {
    "git": false,
    "func": false,
    "auth": false,
    "phys": false
   },
   "resolved": [],
   "reason": "NO_RESOLVABLE_ASSET",
   "hold": [
    {
     "full_key": "AUTHORITY:R18",
     "reason": "NO_RESOLVABLE_ASSET",
     "owner": "原 Kernel／R00／R09／Policy／Issuer Reader（B4 唯一 Writer）",
     "resume_input": "real functional probe + authority seam + physical evidence"
    }
   ]
  }
 ],
 "counts": {
  "units": 59,
  "decisions": {
   "ADAPT": 9,
   "HOLD": 50
  },
  "git_resolved": 9,
  "holds": 66
 }
}
```
<!-- MACHINE_PAYLOAD_END -->
