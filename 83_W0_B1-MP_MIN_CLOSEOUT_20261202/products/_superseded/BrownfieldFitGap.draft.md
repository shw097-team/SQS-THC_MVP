# BrownfieldFitGap.draft.md

> B4 產品 draft（單一 Writer）。輸入：B1 RepoReadSet（FABRIC 765df628…）＋B3 SourceChildLedger.draft（365）。
> 59 Unit：{"ACCEPTED_B3_READY": 9, "PRESENT": 6, "HOLD_SOURCE_ABSENT": 24, "HOLD_SEMANTIC": 20}。

| # | Unit | Key | Kind | Fit | Repo | Path | Blob | Reason |
|---:|---|---|---|---|---|---|---|---|
| 1 | B4.U0001 | `REQ-06::AUTHOR-SPLIT-01` | CHILD | ACCEPTED_B3_READY | — | — | — | — |
| 2 | B4.U0002 | `REQ-06::AUTHOR-SPLIT-02` | CHILD | ACCEPTED_B3_READY | — | — | — | — |
| 3 | B4.U0003 | `REQ-06::AUTHOR-SPLIT-03` | CHILD | ACCEPTED_B3_READY | — | — | — | — |
| 4 | B4.U0004 | `REQ-06::AUTHOR-SPLIT-04` | CHILD | ACCEPTED_B3_READY | — | — | — | — |
| 5 | B4.U0005 | `REQ-06::AUTHOR-SPLIT-05` | CHILD | ACCEPTED_B3_READY | — | — | — | — |
| 6 | B4.U0006 | `REQ-06::AUTHOR-SPLIT-06` | CHILD | ACCEPTED_B3_READY | — | — | — | — |
| 7 | B4.U0007 | `REQ-18::AUTHOR-SPLIT-01` | CHILD | ACCEPTED_B3_READY | — | — | — | — |
| 8 | B4.U0008 | `REQ-18::AUTHOR-SPLIT-02` | CHILD | ACCEPTED_B3_READY | — | — | — | — |
| 9 | B4.U0009 | `REQ-18::AUTHOR-SPLIT-03` | CHILD | ACCEPTED_B3_READY | — | — | — | — |
| 10 | B4.U0010 | `BASE-001` | BASE | PRESENT | SQS-THC | src/kernel/fsdt/__init__.py | c21ec7b7af3e | — |
| 11 | B4.U0011 | `BASE-002` | BASE | PRESENT | SQS-THC | src/kernel/temporal/__init__.py | de8eeba8443f | — |
| 12 | B4.U0012 | `BASE-003` | BASE | PRESENT | SQS-THC | src/kernel/knowledge/__init__.py | c9476a27102b | — |
| 13 | B4.U0013 | `BASE-004` | BASE | PRESENT | SQS-THC | src/kernel/harness/__init__.py | 1be286eb1352 | — |
| 14 | B4.U0014 | `BASE-005` | BASE | PRESENT | SQS-THC | src/kernel/capability/__init__.py | 43a3a23fc7c6 | — |
| 15 | B4.U0015 | `BASE-006` | BASE | HOLD_SOURCE_ABSENT | — | — | — | declared base path absent at the pinned commit |
| 16 | B4.U0016 | `BASE-007` | BASE | HOLD_SOURCE_ABSENT | — | — | — | declared base path absent at the pinned commit |
| 17 | B4.U0017 | `BASE-008` | BASE | HOLD_SOURCE_ABSENT | — | — | — | declared base path absent at the pinned commit |
| 18 | B4.U0018 | `BASE-009` | BASE | HOLD_SOURCE_ABSENT | — | — | — | declared base path absent at the pinned commit |
| 19 | B4.U0019 | `BASE-010` | BASE | PRESENT | SQS-THC | adapters/xq-read-watch.yaml | 6750125803dd | — |
| 20 | B4.U0020 | `BASE-011` | BASE | HOLD_SOURCE_ABSENT | — | — | — | declared base path absent at the pinned commit |
| 21 | B4.U0021 | `BASE-012` | BASE | HOLD_SOURCE_ABSENT | — | — | — | declared base path absent at the pinned commit |
| 22 | B4.U0022 | `BASE-013` | BASE | HOLD_SOURCE_ABSENT | — | — | — | declared base path absent at the pinned commit |
| 23 | B4.U0023 | `BASE-014` | BASE | HOLD_SOURCE_ABSENT | — | — | — | declared base path absent at the pinned commit |
| 24 | B4.U0024 | `BASE-015` | BASE | HOLD_SOURCE_ABSENT | — | — | — | declared base path absent at the pinned commit |
| 25 | B4.U0025 | `BASE-016` | BASE | HOLD_SOURCE_ABSENT | — | — | — | declared base path absent at the pinned commit |
| 26 | B4.U0026 | `BASE-017` | BASE | HOLD_SOURCE_ABSENT | — | — | — | declared base path absent at the pinned commit |
| 27 | B4.U0027 | `BASE-018` | BASE | HOLD_SOURCE_ABSENT | — | — | — | declared base path absent at the pinned commit |
| 28 | B4.U0028 | `KERNEL:fsdt` | KERNEL | HOLD_SOURCE_ABSENT | — | — | — | kernel source present; original ten-rule ABI oracle not supplied |
| 29 | B4.U0029 | `KERNEL:temporal` | KERNEL | HOLD_SOURCE_ABSENT | — | — | — | kernel source present; original ten-rule ABI oracle not supplied |
| 30 | B4.U0030 | `KERNEL:knowledge` | KERNEL | HOLD_SOURCE_ABSENT | — | — | — | kernel source present; original ten-rule ABI oracle not supplied |
| 31 | B4.U0031 | `KERNEL:harness` | KERNEL | HOLD_SOURCE_ABSENT | — | — | — | kernel source present; original ten-rule ABI oracle not supplied |
| 32 | B4.U0032 | `KERNEL:capability` | KERNEL | HOLD_SOURCE_ABSENT | — | — | — | kernel source present; original ten-rule ABI oracle not supplied |
| 33 | B4.U0033 | `FDA:watch_ui` | FDA | HOLD_SOURCE_ABSENT | — | — | — | slot identity kept; true external artefact/Reader absent |
| 34 | B4.U0034 | `FDA:radar_signal` | FDA | HOLD_SOURCE_ABSENT | — | — | — | slot identity kept; true external artefact/Reader absent |
| 35 | B4.U0035 | `FDA:xs_compile` | FDA | HOLD_SOURCE_ABSENT | — | — | — | slot identity kept; true external artefact/Reader absent |
| 36 | B4.U0036 | `FDA:xs_backtest` | FDA | HOLD_SOURCE_ABSENT | — | — | — | slot identity kept; true external artefact/Reader absent |
| 37 | B4.U0037 | `FDA:at_simulated_order` | FDA | HOLD_SOURCE_ABSENT | — | — | — | slot identity kept; true external artefact/Reader absent |
| 38 | B4.U0038 | `FDA:broker_external_event_read` | FDA | HOLD_SOURCE_ABSENT | — | — | — | slot identity kept; true external artefact/Reader absent |
| 39 | B4.U0039 | `FDA:broker_live_submit` | FDA | HOLD_SOURCE_ABSENT | — | — | — | slot identity kept; true external artefact/Reader absent |
| 40 | B4.U0040 | `PROTECTED:CH-53` | PROTECTED | HOLD_SEMANTIC | — | — | — | PROTECTED original writer/reader semantics not yet bound |
| 41 | B4.U0041 | `PROTECTED:PLP-05` | PROTECTED | HOLD_SEMANTIC | — | — | — | PROTECTED original writer/reader semantics not yet bound |
| 42 | B4.U0042 | `PROTECTED:PLP-06` | PROTECTED | HOLD_SEMANTIC | — | — | — | PROTECTED original writer/reader semantics not yet bound |
| 43 | B4.U0043 | `PROTECTED:CH-05` | PROTECTED | HOLD_SEMANTIC | — | — | — | PROTECTED original writer/reader semantics not yet bound |
| 44 | B4.U0044 | `PROTECTED:CH-09` | PROTECTED | HOLD_SEMANTIC | — | — | — | PROTECTED original writer/reader semantics not yet bound |
| 45 | B4.U0045 | `PROTECTED:CH-11` | PROTECTED | HOLD_SEMANTIC | — | — | — | PROTECTED original writer/reader semantics not yet bound |
| 46 | B4.U0046 | `F14.MIN_STOP` | RECOVERY | HOLD_SEMANTIC | — | — | — | RECOVERY original writer/reader semantics not yet bound |
| 47 | B4.U0047 | `F14.FULL_DURABLE` | RECOVERY | HOLD_SEMANTIC | — | — | — | RECOVERY original writer/reader semantics not yet bound |
| 48 | B4.U0048 | `SEAM:S1 Source/Intent/Profile` | AUTHORITY_SEAM | HOLD_SEMANTIC | — | — | — | AUTHORITY_SEAM original writer/reader semantics not yet bound |
| 49 | B4.U0049 | `SEAM:S2 PI→PD/ECP/TQAEP` | AUTHORITY_SEAM | HOLD_SEMANTIC | — | — | — | AUTHORITY_SEAM original writer/reader semantics not yet bound |
| 50 | B4.U0050 | `SEAM:S3 Plan/Policy→HGK` | AUTHORITY_SEAM | HOLD_SEMANTIC | — | — | — | AUTHORITY_SEAM original writer/reader semantics not yet bound |
| 51 | B4.U0051 | `SEAM:S4 Work→Hermes/Codex→World` | AUTHORITY_SEAM | HOLD_SEMANTIC | — | — | — | AUTHORITY_SEAM original writer/reader semantics not yet bound |
| 52 | B4.U0052 | `SEAM:S5 Raw/Oracle→Checker/Publisher` | AUTHORITY_SEAM | HOLD_SEMANTIC | — | — | — | AUTHORITY_SEAM original writer/reader semantics not yet bound |
| 53 | B4.U0053 | `AUTHORITY:R00 Human OWNER` | AUTHORITY | HOLD_SEMANTIC | — | — | — | AUTHORITY original writer/reader semantics not yet bound |
| 54 | B4.U0054 | `AUTHORITY:Original Policy/Issuer` | AUTHORITY | HOLD_SEMANTIC | — | — | — | AUTHORITY original writer/reader semantics not yet bound |
| 55 | B4.U0055 | `AUTHORITY:Hermes/Codex runner` | AUTHORITY | HOLD_SEMANTIC | — | — | — | AUTHORITY original writer/reader semantics not yet bound |
| 56 | B4.U0056 | `AUTHORITY:R09` | AUTHORITY | HOLD_SEMANTIC | — | — | — | AUTHORITY original writer/reader semantics not yet bound |
| 57 | B4.U0057 | `AUTHORITY:R13` | AUTHORITY | HOLD_SEMANTIC | — | — | — | AUTHORITY original writer/reader semantics not yet bound |
| 58 | B4.U0058 | `AUTHORITY:R16` | AUTHORITY | HOLD_SEMANTIC | — | — | — | AUTHORITY original writer/reader semantics not yet bound |
| 59 | B4.U0059 | `AUTHORITY:R18` | AUTHORITY | HOLD_SEMANTIC | — | — | — | AUTHORITY original writer/reader semantics not yet bound |

NEG: `B4.NEG.BASE-010.DELETE_TARGET` expected `BASE_ROW_MISSING` actual `BASE_ROW_MISSING` → PASS.

