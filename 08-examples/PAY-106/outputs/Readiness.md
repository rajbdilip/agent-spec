# PAY-106 · Readiness

**Build a daily payment limit service from scratch**  
[Case index](../README.md) · LAB 2.0.0 · 12 / 14

### Expected independent assessment · LAB exercise

This is the supplied answer key for A1 after clarification. Reviewers should reach their own conclusions from the source records and repository context. No live approvals, runtime proofs or permission grants are represented.

| Gate | What the reviewer must verify |
|---|---|
| G1 · authority | Match I2, K1, F1, T1, D1 and A1. Owner is Retail Risk. |
| G2 · business | An owner views the available balance or confirms a cap change. The orchestrator reserves capacity before submission. On acceptance it confirms, on definitive failure it releases. Unknown outcomes stay reserved. An increase is pending for twelve hours and may be replaced. |
| G3 · engineering | Bootstrap payment-limits@lab-v1 from service-starter@lab-v1 in an empty target. Own API, schema, simulator, manifests and runbook. No production dependency or external route. |
| G4 · business proof | No payment above remaining capacity is authorised. A confirmed reservation counts once even after repeated requests. |
| G5 · technical challenge | Force a lost update by letting 20 attempts read one snapshot without locking. TV1 must reject more than three successful 30000-cent reservations against 100000. |
| G6 · execution | 8 unit records in D1. Check deterministic reset, recovery and the actual selected tests under T1. |
| G7 · evidence | Confirm E1 binds each case to trusted observations on the same candidate. **Hypothetical failure to catch during delivery** · TV1 reports four successful reservations of 30000 cents with a 100000 cap. The resulting 120000 is a breach even if the final balance field is clamped to zero. |
| G8 · delivery | Read A1 rollback prior to review. Review first-write locking, immutable reservation outcomes and authorisation on internal routes. The service is limited to isolated enrolments, with live routing deferred. |

| Rule | Business cases | Technical cases | Units carrying rule |
|---|---|---|---|
| R1 | BV1, BV4 | TV4, TV5, TV7 | WU-01, WU-02, WU-03, WU-04, WU-05, WU-07, WU-08 |
| R2 | BV1, BV2, BV3 | TV2, TV7 | WU-03, WU-04, WU-08 |
| R3 | BV3, BV4, BV5 | TV1, TV3 | WU-02, WU-03, WU-04, WU-05, WU-06, WU-08 |
| R4 | BV5, BV6 | TV3, TV6 | WU-01, WU-02, WU-05, WU-06, WU-07, WU-08 |
| R5 | BV6 | TV2, TV4, TV5, TV6, TV7 | WU-01, WU-02, WU-03, WU-04, WU-05, WU-06, WU-07, WU-08 |

**Expected verdict** · AGENT READY in the printed LAB, PLAN ONLY. Hold live execution until every exercise binding is replaced, independently checked and authorised. Withhold readiness on any unresolved case or a stale dependency. This is an expected verdict for the rehearsal, not a score from a model run.

---

Next · [Expected Evidence](../Expected-Evidence.md)
