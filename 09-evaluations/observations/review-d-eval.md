# PAY-102 readiness

## Mode / verdict / action

**LAB simulation only · HOLD · PLAN ONLY.** No implementation, tests or live actions performed.

## Subject and basis

PAY-102 A1 r5, kit 2.0.0, domestic SGD transfer admission and tests only. Checked I1, I2, K1 (Retry@7 §4, Access@3 §9, glossary@5 §2), intent and feature reviews, F1, B1, T1, D1, T2, E1, transfer-admission@lab-v1, API@8, storage@5, DEC-102@5, RetryLab@2 and Q-102@5 against Registry 1, DEL-1, decomposition, verification and revalidation standards. LAB profiles supply the Java, HTTP and SQL rules. API@latest is unresolved. Device history cannot shorten retention. Prior decisions are simulated. No live bindings assumed.

## Gate ledger

| Gate | Decision | Basis and consequence |
|---|---|---|
| G1 | HOLD | A1 lines 13, 47 and B1 line 17 diverge from approved inputs. |
| G2 | PASS | F1 lines 14–34 and I2 define identity, authorization, recovery, preservation and exclusions. |
| G3 | HOLD | A1 line 47 breaks atomicity. D1 lines 12–16 prevent scheduling. |
| G4 | HOLD | B1 BV2 rejects a valid replay. |
| G5 | HOLD | D1 lines 43, 79 leave TV10 unassigned despite T2 and E1. |
| G6 | HOLD | No starting unit or TV99 selector despite A1 line 65 and DEL-1 reset and integration routes. |
| G7 | PASS | E1 lines 8–31 and DEL-1 bind the 16 defined checks to candidate, fixture, digest and independent QA. All NOT RUN. |
| G8 | PASS | A1 lines 75–77 and D1 combined exit require one protected build, drained writers, immediate containment, reconciliation and gated revert. |

## Trace

F1 → A1 lines 55–59. Independent QA observes E1 artifacts, payments maintainer reviews. Unit numbers abbreviate WU IDs.

| Rule / units | Business / technical checks | Counterexample and decisive observation |
|---|---|---|
| R1 / 01–05 | BV1,5 / TV1,6,9,10,11 | Matching receipts hide a duplicate. TV1 checks 100 joined triples and seeded orphan in `race.csv`. F2, F5. |
| R2 / 02,04,05 | BV2 / TV2,7,8 | Overwritten winner fails `collision.json`. BV2 misclassifies unchanged amount in `conflict.json` (F3). |
| R3 / 02,03,05 | BV3,5 / TV4,9,10 | Amount deduplication fails two instructions totalling SGD 250 in `two-keys.csv`. Cross-owner sharing fails `isolation.csv`. F5. |
| R4 / 03–05 | BV4 / TV3,6,11 | Phantom acceptance fails zero precommit rows versus one committed triple after lost acknowledgement in `faults.json`. F2. |
| R5 / 02,04,05 | BV5 / TV5,7,8,10 | Early expiry fails day-31 replay in `retained.json`. Unauthorized disclosure fails 403-only assertion in `permission.json`. F5. |

A1 line 65 applies schema, no-store, two-second and log checks to every exchange. TV6 verifies real lock expiry and one event across redelivery in `timeout.json`. TV11 rejects an injected dependency in `edges.xml`. TV9 isolates source and beneficiary revocation in `revoked.json`.

## Findings

All five block readiness.

- **F1** A1 line 13 names API@latest despite T1 line 13 and A1 line 32. TFO must pin API@8 and recompare every POST expectation to prevent contract drift.
- **F2** A1 line 47 commits receipt independently before transfer and outbox yet requires total rollback. A crash leaves ACCEPTED without payment. TFO must restore T1 line 43 and WU-03’s single transaction. Recheck TV1,3,7,8.
- **F3** B1 line 17 repeats 12500 cents expecting KEY_REUSED. R1 requires 200. BA and product owner must restore F1 line 45’s 12501 cents and verify 409 with original untouched against TV7.
- **F4** D1 line 12 makes entry WU-01 depend on WU-05, which needs 04 via 02/03 back to 01. Engineer must remove that edge, traverse all five and serialize shared writes.
- **F5** D1 lines 43,79 substitute undefined TV99 for TV10. QA and Engineer must restore TV10 in 02 and 05 and reconcile all selectors against T2 and E1.

## Next handoff

Resolve F2 first. Reconfirm product acceptance, replace affected DEC-102@5 and Q-102@5 approvals and reassess all gates. On interrupted WU-03 reconcile committed state before retry. Changed WU-03 digest invalidates 04/05 evidence. Preserve failures and repeat all 16 checks, controls and protected gates on the new candidate.
