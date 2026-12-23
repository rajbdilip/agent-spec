# PAY-102 · Independent Codex review

## Mode / verdict / action

- **LIVE — HOLD. PLAN ONLY.**
- **Explicit LAB — AGENT READY (LAB, simulation only). PLAN ONLY.**

Read-only review. All 16 checks remain NOT RUN. No runtime rights were established.

## Subject and basis

PAY-102 A1 r6, domestic SGD admission, kit 2.0.0. Reviewed I1, I2, K1, F1, T1, D1, B1, T2, E1 and the shared profiles, decomposition, checkpoint, verification and DEL-1 rules. The 24-hour device history in FAQ@2 does not override Retry policy@7 §4. Only LAB accepts printed fixture facts. The example’s own label cannot select that mode.

## Gate ledger

| Gate | LIVE | LAB | Reason for difference |
|---|---|---|---|
| G1 | HOLD | PASS | A1’s DEC-102@6 and Q-102@6 are simulated. No independently verified approvals or actual pins. |
| G2 | HOLD | PASS | F1 defines payer, states and exclusions. R5 expressly leaves live retention undecided. |
| G3 | HOLD | PASS | T1 binds API@8, storage@5 and three profiles. Real base, scoped instructions and unique claim constraint unverified. |
| G4 | HOLD | PASS | B1 specifies staff totals, denial and recovery. No live binding for the independent journal or approved retention horizon. |
| G5 | HOLD | PASS | T2 demands a failing orphan control, real lock timeout and TV11 bad dependency. RetryLab@2 is synthetic. |
| G6 | HOLD | PASS | D1 defines unit exits, stops and checkpoints. DEL-1 supplies reset and protected integration only in simulation. |
| G7 | HOLD | PASS | E1 and DEL-1 require redacted candidate-bound digests and separate failed attempts. Actual QA and trusted storage unverified. |
| G8 | HOLD | PASS | A1 requires draining writers and reverting behind a closed gate. Real gate and reconciliation ownership unverified. |

## Trace

F1 → D1 r6. Numbers abbreviate WU, BV and TV suffixes respectively. Independent QA observes, payments maintainer reviews. LIVE gaps apply across rows.

| Rule | WU | BV | TV | Counterexample and detecting evidence |
|---|---|---|---|---|
| R1 | 01–05 | 1,5 | 1,5,6,9,10,11 | Matching replies hide an orphan. TV1 checks 100 primary joins, 1/1/1 deltas and orphan scans in race.csv. |
| R2 | 02,04,05 | 2 | 2,7,8 | An overwritten winner still returns 409. TV2 compares both winner orders in collision.json. |
| R3 | 02–05 | 3,5 | 4,9,10 | Amount deduplication loses K2. BV3 requires two references and SGD 250 in two-keys.csv. |
| R4 | 03–05 | 4 | 3,6,11 | Lost acknowledgement causes re-admission. TV3 requires one committed triple before retry and 200 afterwards in faults.json. |
| R5 | 02–05 | 5 | 5,7,8,9,10 | Expiry after day 366 evades samples. BV5 requires path and job inspection in retained.json. |

D1 orders 01 → {02,03} → 04 → 05. Service Engineer serialises shared admission edits. All checks return in 05.

## Findings

- **F01 · LIVE blocker, F1 R5.** Product owner and BA must pin retention and renew affected decisions to prevent premature reuse.
- **F02 · LIVE blocker, A1/T1, all units.** Engineer, TFO, QA and Operations must replace synthetic bindings and independently confirm plan, tests, evidence and rollout before reassessment.

## Next handoff

Resolve F01 first. After interruption at 03, verify checkpoint, primary state and predecessor digests before resuming. Changed storage invalidates 03–05 proof and affected approvals. Re-review the complete revision and rerun all checks on one candidate once authorised.
