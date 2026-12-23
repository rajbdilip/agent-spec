# PAY-102 · Readiness

**Prevent duplicate payment instructions on simultaneous retry**  
[Case index](../README.md) · LAB 2.0.0 · 12 / 14

### Expected independent assessment · LAB exercise

This is the supplied answer key for A1 after clarification. Reviewers should reach their own conclusions from the source records and repository context. No live approvals, runtime proofs or permission grants are represented.

| Gate | What the reviewer must verify |
|---|---|
| G1 · authority | Match I2, K1, F1, T1, D1 and A1. Owner is Remittance product owner. |
| G2 · business | After authorisation a submission can be refused, accepted or remain uncertain to the caller. Retry the same identity to recover a committed receipt. A failed transaction can be retried. A new key represents a new instruction. A revoked payer sees no prior details. |
| G3 · engineering | transfer-admission@lab-v1 pre-checks outside the write transaction. The receipt is saved too late to protect the transfer. Restrict changes to admission and tests, with no schema or relay change. |
| G4 · business proof | The journal records exactly one instruction for the original amount on a successful same-request replay. In the SGD 125.00 fixture, one key yields one instruction for SGD 125.00 and two deliberate keys yield two totalling SGD 250.00. |
| G5 · technical challenge | Insert a second, orphaned transfer in an isolated post-state without changing the receipt. TV1 must reject the counts and orphan scan. |
| G6 · execution | 5 unit records in D1. Check deterministic reset, recovery and the actual selected tests under T1. |
| G7 · evidence | Confirm E1 binds each case to trusted observations on the same candidate. **Hypothetical failure to catch during delivery** · BV1 loses the first response. The retry shows T1. The separate journal export has T1 and T2 totalling SGD 250.00 for one request instead of SGD 125.00. |
| G8 · delivery | Read A1 rollback prior to review. The unique claim precedes all admission effects. Inspect transaction participation and the distinction between a reused key and an unrelated storage failure. Physical redelivery remains a downstream concern. |

| Rule | Business cases | Technical cases | Units carrying rule |
|---|---|---|---|
| R1 | BV1, BV5 | TV1, TV5, TV6, TV9, TV10, TV11 | WU-01, WU-02, WU-03, WU-04, WU-05 |
| R2 | BV2 | TV2, TV7, TV8 | WU-02, WU-04, WU-05 |
| R3 | BV3, BV5 | TV4, TV9, TV10 | WU-02, WU-03, WU-04, WU-05 |
| R4 | BV4 | TV3, TV6, TV11 | WU-03, WU-04, WU-05 |
| R5 | BV5 | TV5, TV7, TV8, TV9, TV10 | WU-02, WU-03, WU-04, WU-05 |

**Expected verdict** · AGENT READY in the printed LAB, PLAN ONLY. Hold live execution until every exercise binding is replaced, independently checked and authorised. Withhold readiness on any unresolved case or a stale dependency. This is an expected verdict for the rehearsal, not a score from a model run.

---

Next · [Expected Evidence](../Expected-Evidence.md)
