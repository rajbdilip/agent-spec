## Mode / verdict / action

**LAB · HOLD · PLAN ONLY**. Simulation only. No implementation, tests or live actions performed.

## Subject and basis

PAY-102 A1 r5, kit 2.0.0. Domestic SGD admission and tests at transfer-admission@lab-v1. Checked I1, I2, K1 (Retry@7 §4, Access@3 §9, glossary@5 §2), F1, their reviews, T1, API@8, storage@5, DEC-102@5, RetryLab@2, Q-102@5, D1, B1, T2, E1, DEL-1, Registry 1 and the decomposition, checkpoint, verification and evidence rules. Accepted synthetic approvals and inline lab profiles. I2 rejects the FAQ’s implied server expiry. No live checkout, runner or authority assumed.

## Gate ledger

| Gate | Result | Basis and consequence |
|---|---|---|
| G1 | PASS | A1 lines 10–20 and T1 match F1 and the r5 exercise decisions. |
| G2 | PASS | F1 R1–R5 distinguish intent, current rights, lifetime binding and uncertainty. |
| G3 | PASS | A1 lines 28–47 fix claim order, primary reread, rollback and error precedence. D1 serialises shared edits under one Engineer. |
| G4 | PASS | B1 BV1–5 independently distinguish SGD 125.00 from 250.00, refusal, recovery and revocation. |
| G5 | HOLD | T2 TV5, TV9 and TV10 miss fresh access violations and incorrect stored amounts. BV5 samples retention once. |
| G6 | PASS | A1 line 65, DEL-1 and D1 define reset, selection, real lock waits, staged checks, stops and protected rerun. |
| G7 | PASS | E1 and DEL-1 bind redacted observations, failed controls and all attempts to the candidate. |
| G8 | PASS | A1 lines 75–77 gate every writer, halt on mismatch and require reconciliation before recovery. One build, unchanged relay. |

## Trace

Independent payments QA observes each row for maintainer review. E1 maps all 16 checks back to D1. WU-01 reproduces the defect, 02 and 03 feed 04, then 05 repeats all checks.

| F1 rule and source | B1 / T2 | Bad implementation and decisive evidence |
|---|---|---|
| R1 Retry@7, storage@5 | BV1,5 / TV1,6,9,10,11 | Matching receipts hide two transfers. TV1 joins and scans orphans across 100 races in race.csv. QA seeds one orphan. |
| R2 I2 I-2 | BV2 / TV2,7,8 | Loser overwrites payee. TV2 compares both winner orders in collision.json. |
| R3 Access@3 | BV3,5 / TV4,9,10 | Global key suppresses U/A. TV4 expects three distinct IDs in isolation.csv. Fresh denial missing. |
| R4 glossary@5, storage@5 | BV4 / TV3,6,11 | Lost acknowledgement creates another event. faults.json distinguishes rollback then 201 from commit then 200. timeout.json checks redelivery identity. TV11 catches forbidden imports in edges.xml. |
| R5 Retry@7, API@8 | BV5 / TV5,7,8,10 | USD reaches comparison. TV8 requires 400 in invalid-collision.json. Amount fidelity and expiry gaps below. |

## Findings

- **F01 · Blocker.** T2 TV9–10 revoke rights only after acceptance. Checking ownership only on replay allows unauthorised fresh transfers. QA and Engineer should add fresh K with source, beneficiary and transfer rights separately denied. Require 403 FORBIDDEN, zero committed deltas and no event after drain. Recheck R3/R5 in WU-02/05.
- **F02 · Blocker.** TV5 checks successful boundary counts only. Persisting 12500 cents for every valid amount can pass. QA should compare receipt and transfer fields to each input and reconcile staff totals of SGD 0.01 and 10000.00 separately in bounds.json. Recheck R1/R5 in WU-02/03/05.
- **F03 · Blocker.** BV5 day 31 permits expiry on day 32. TFO and QA should inspect all receipt lookup and cleanup paths for age limits, retain the review with retained.json and challenge a late replay. Recheck R1/R5 in WU-04/05.

## Next handoff

Close F01 first. Renew affected plan and QA decisions, then reassess the full revision. After interrupted WU-03 verify head and committed state before resuming. Changed storage invalidates affected WU-03–05 proof. Preserve failures and rerun protected checks on the exact candidate.
