# BrownfieldFitGap.draft.v2.md

> v2 candidate：真實 FIT/AUTH 欄（decision/edge_ref/authority_seam/physical_status/ref/digest/hold_set）。
> 59 Unit；v1 保留為 LastGood；未簽。

| # | Ref | Kind | Decision | Edge | Seam | Physical | Digest | HoldSet |
|---:|---|---|---|---|---|---|---|---|
| 1 | `REQ-06::AUTHOR-SPLIT-01` | CHILD | KEEP | EXIT.startup.CORE | Original Reader | ATOM_READY | — | — |
| 2 | `REQ-06::AUTHOR-SPLIT-02` | CHILD | KEEP | EXIT.startup.CORE | Original Reader | ATOM_READY | — | — |
| 3 | `REQ-06::AUTHOR-SPLIT-03` | CHILD | KEEP | EXIT.startup.CORE | Original Reader | ATOM_READY | — | — |
| 4 | `REQ-06::AUTHOR-SPLIT-04` | CHILD | KEEP | EXIT.startup.CORE | Original Reader | ATOM_READY | — | — |
| 5 | `REQ-06::AUTHOR-SPLIT-05` | CHILD | KEEP | EXIT.startup.CORE | Original Reader | ATOM_READY | — | — |
| 6 | `REQ-06::AUTHOR-SPLIT-06` | CHILD | KEEP | EXIT.startup.CORE | Original Reader | ATOM_READY | — | — |
| 7 | `REQ-18::AUTHOR-SPLIT-01` | CHILD | KEEP | EXIT.startup.CORE | Original Reader | ATOM_READY | — | — |
| 8 | `REQ-18::AUTHOR-SPLIT-02` | CHILD | KEEP | EXIT.startup.CORE | Original Reader | ATOM_READY | — | — |
| 9 | `REQ-18::AUTHOR-SPLIT-03` | CHILD | KEEP | EXIT.startup.CORE | Original Reader | ATOM_READY | — | — |
| 10 | `BASE-001` | BASE | KEEP | EXIT.startup.CORE | Kernel Owner / R02 | PRESENT | 27d9bfc69d4b | — |
| 11 | `BASE-002` | BASE | KEEP | EXIT.startup.CORE | Kernel Owner / R02 | PRESENT | 3f47a3829107 | — |
| 12 | `BASE-003` | BASE | KEEP | EXIT.startup.CORE | Kernel Owner / R02 | PRESENT | 4a569e018541 | — |
| 13 | `BASE-004` | BASE | KEEP | EXIT.startup.CORE | Kernel Owner / R02 | PRESENT | 47051e7339dd | — |
| 14 | `BASE-005` | BASE | KEEP | EXIT.startup.CORE | Kernel Owner / R02 | PRESENT | c83d96a97a1e | — |
| 15 | `BASE-006` | BASE | HOLD | EXIT.startup.CORE | Original Reader | ABSENT | — | BASE_HOLD |
| 16 | `BASE-007` | BASE | HOLD | EXIT.startup.CORE | Original Reader | ABSENT | — | BASE_HOLD |
| 17 | `BASE-008` | BASE | HOLD | EXIT.startup.CORE | Original Reader | ABSENT | — | BASE_HOLD |
| 18 | `BASE-009` | BASE | HOLD | EXIT.startup.CORE | Original Reader | ABSENT | — | BASE_HOLD |
| 19 | `BASE-010` | BASE | KEEP | EXIT.GENIE.SW-05 | FDA/XQ Reader | PRESENT | 84e3ac67d77c | — |
| 20 | `BASE-011` | BASE | HOLD | EXIT.startup.CORE | Original Reader | ABSENT | — | BASE_HOLD |
| 21 | `BASE-012` | BASE | HOLD | EXIT.startup.CORE | Repo/Host Reader | ABSENT | — | BASE_HOLD |
| 22 | `BASE-013` | BASE | HOLD | EXIT.startup.CORE | Repo/Host Reader | ABSENT | — | BASE_HOLD |
| 23 | `BASE-014` | BASE | HOLD | EXIT.startup.CORE | Repo/Host Reader | ABSENT | — | BASE_HOLD |
| 24 | `BASE-015` | BASE | HOLD | EXIT.startup.CORE | Repo/Host Reader | ABSENT | — | BASE_HOLD |
| 25 | `BASE-016` | BASE | HOLD | EXIT.startup.CORE | Repo/Host Reader | ABSENT | — | BASE_HOLD |
| 26 | `BASE-017` | BASE | HOLD | EXIT.startup.CORE | Repo/Host Reader | ABSENT | — | BASE_HOLD |
| 27 | `BASE-018` | BASE | HOLD | EXIT.startup.CORE | Repo/Host Reader | ABSENT | — | BASE_HOLD |
| 28 | `KERNEL:fsdt` | KERNEL | ADAPT | EXIT.startup.CORE | Original Reader | ABSENT | — | KERNEL_HOLD |
| 29 | `KERNEL:temporal` | KERNEL | ADAPT | EXIT.startup.CORE | Original Reader | ABSENT | — | KERNEL_HOLD |
| 30 | `KERNEL:knowledge` | KERNEL | ADAPT | EXIT.startup.CORE | Original Reader | ABSENT | — | KERNEL_HOLD |
| 31 | `KERNEL:harness` | KERNEL | ADAPT | EXIT.startup.CORE | Original Reader | ABSENT | — | KERNEL_HOLD |
| 32 | `KERNEL:capability` | KERNEL | ADAPT | EXIT.startup.CORE | Original Reader | ABSENT | — | KERNEL_HOLD |
| 33 | `FDA:watch_ui` | FDA | DEFER | EXIT.startup.CORE | Original Reader | ORACLE_ABSENT | — | FDA_HOLD |
| 34 | `FDA:radar_signal` | FDA | DEFER | EXIT.startup.CORE | Original Reader | ORACLE_ABSENT | — | FDA_HOLD |
| 35 | `FDA:xs_compile` | FDA | DEFER | EXIT.startup.CORE | Original Reader | ORACLE_ABSENT | — | FDA_HOLD |
| 36 | `FDA:xs_backtest` | FDA | DEFER | EXIT.startup.CORE | Original Reader | ORACLE_ABSENT | — | FDA_HOLD |
| 37 | `FDA:at_simulated_order` | FDA | DEFER | EXIT.startup.CORE | Original Reader | ORACLE_ABSENT | — | FDA_HOLD |
| 38 | `FDA:broker_external_event_read` | FDA | DEFER | EXIT.startup.CORE | Original Reader | ORACLE_ABSENT | — | FDA_HOLD |
| 39 | `FDA:broker_live_submit` | FDA | DEFER | EXIT.startup.CORE | Original Reader | ORACLE_ABSENT | — | FDA_HOLD |
| 40 | `PROTECTED:CH-53` | PROTECTED | HOLD | EXIT.startup.CORE | Original Reader | SEMANTIC_UNBOUND | — | PROTECTED_HOLD |
| 41 | `PROTECTED:PLP-05` | PROTECTED | HOLD | EXIT.startup.CORE | Original Reader | SEMANTIC_UNBOUND | — | PROTECTED_HOLD |
| 42 | `PROTECTED:PLP-06` | PROTECTED | HOLD | EXIT.startup.CORE | Original Reader | SEMANTIC_UNBOUND | — | PROTECTED_HOLD |
| 43 | `PROTECTED:CH-05` | PROTECTED | HOLD | EXIT.startup.CORE | Original Reader | SEMANTIC_UNBOUND | — | PROTECTED_HOLD |
| 44 | `PROTECTED:CH-09` | PROTECTED | HOLD | EXIT.startup.CORE | Original Reader | SEMANTIC_UNBOUND | — | PROTECTED_HOLD |
| 45 | `PROTECTED:CH-11` | PROTECTED | HOLD | EXIT.startup.CORE | Original Reader | SEMANTIC_UNBOUND | — | PROTECTED_HOLD |
| 46 | `F14.MIN_STOP` | RECOVERY | HOLD | EXIT.startup.CORE | Original Reader | SEMANTIC_UNBOUND | — | RECOVERY_HOLD |
| 47 | `F14.FULL_DURABLE` | RECOVERY | HOLD | EXIT.startup.CORE | Original Reader | SEMANTIC_UNBOUND | — | RECOVERY_HOLD |
| 48 | `SEAM:S1 Source/Intent/Profile` | AUTHORITY_SEAM | HOLD | EXIT.startup.CORE | Original Reader | SEMANTIC_UNBOUND | — | AUTHORITY_SEAM_HOLD |
| 49 | `SEAM:S2 PI→PD/ECP/TQAEP` | AUTHORITY_SEAM | HOLD | EXIT.startup.CORE | Original Reader | SEMANTIC_UNBOUND | — | AUTHORITY_SEAM_HOLD |
| 50 | `SEAM:S3 Plan/Policy→HGK` | AUTHORITY_SEAM | HOLD | EXIT.startup.CORE | Original Reader | SEMANTIC_UNBOUND | — | AUTHORITY_SEAM_HOLD |
| 51 | `SEAM:S4 Work→Hermes/Codex→World` | AUTHORITY_SEAM | HOLD | EXIT.startup.CORE | Original Reader | SEMANTIC_UNBOUND | — | AUTHORITY_SEAM_HOLD |
| 52 | `SEAM:S5 Raw/Oracle→Checker/Publisher` | AUTHORITY_SEAM | HOLD | EXIT.startup.CORE | Original Reader | SEMANTIC_UNBOUND | — | AUTHORITY_SEAM_HOLD |
| 53 | `AUTHORITY:R00 Human OWNER` | AUTHORITY | HOLD | EXIT.startup.CORE | Original Reader | SEMANTIC_UNBOUND | — | AUTHORITY_HOLD |
| 54 | `AUTHORITY:Original Policy/Issuer` | AUTHORITY | HOLD | EXIT.startup.CORE | Original Reader | SEMANTIC_UNBOUND | — | AUTHORITY_HOLD |
| 55 | `AUTHORITY:Hermes/Codex runner` | AUTHORITY | HOLD | EXIT.startup.CORE | Original Reader | SEMANTIC_UNBOUND | — | AUTHORITY_HOLD |
| 56 | `AUTHORITY:R09` | AUTHORITY | HOLD | EXIT.startup.CORE | Original Reader | SEMANTIC_UNBOUND | — | AUTHORITY_HOLD |
| 57 | `AUTHORITY:R13` | AUTHORITY | HOLD | EXIT.startup.CORE | Original Reader | SEMANTIC_UNBOUND | — | AUTHORITY_HOLD |
| 58 | `AUTHORITY:R16` | AUTHORITY | HOLD | EXIT.startup.CORE | Original Reader | SEMANTIC_UNBOUND | — | AUTHORITY_HOLD |
| 59 | `AUTHORITY:R18` | AUTHORITY | HOLD | EXIT.startup.CORE | Original Reader | SEMANTIC_UNBOUND | — | AUTHORITY_HOLD |
