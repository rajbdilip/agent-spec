# PAY-116 · Readiness

**Confirm an Android payment and recover a lost result**  
[Case index](../README.md) · LAB 2.0.0 · 12 / 14

### Expected independent assessment · LAB exercise

This is the supplied answer key for A1 after clarification. Reviewers should reach their own conclusions from the source records and repository context. No live approvals, runtime proofs or permission grants are represented.

| Gate | What the reviewer must verify |
|---|---|
| G1 · authority | Match I2, K1, F1, T1, D1 and A1. Owner is Retail transfers product owner. |
| G2 · business | The payer reviews the two masked accounts and total, then approves through the existing broker. The device records the review reference before sending one confirmation. The bank may decline, expire, accept or complete the payment. If the result is missing, reopening this account checks the attempted review before offering a new one. A READY response leaves the outcome unknown. A different payer starts in a separate account context. |
| G3 · engineering | Android Payments owns android-transfer@lab-v1. A screen-local flag disappears with the process. Limit edits to feature/confirm/src/main/, test/ and androidTest/ under the same source root. The protected account store supplies durable conditional writes and the approval broker already binds review details. Leave both shared implementations, transport policy and build configuration untouched. |
| G4 · business proof | For each admitted T1/U1/A/Q70 attempt require exactly one SGD 125.30 total debit instruction including fee and one confirmation POST, even after rotation or process death. For the pre-dispatch crash require zero admissions and no new confirmation until the bank reports expiry. |
| G5 · technical challenge | In an isolated build make a recovered READY response clear the protected reference and display Confirm. BV4 must detect the enabled action immediately after the first check. TV3 must detect loss of the reservation before bank expiry even when the customer never taps Confirm again. |
| G6 · execution | 5 unit records in D1. Check deterministic reset, recovery and the actual selected tests under T1. |
| G7 · evidence | Confirm E1 binds each case to trusted observations on the same candidate. **Hypothetical failure to catch during delivery** · TV2 reports one bank admission, yet the request journal contains two POSTs after rotation. The expected wire count is one. Block the PR because server deduplication concealed a client replay. |
| G8 · delivery | Read A1 rollback prior to review. Review the order of approval validation, reservation and dispatch, and the handling of READY on recovery. Ask the service owner to confirm immutable review identity and expiry semantics, and mobile QA to verify the process-death evidence and what a blocked payer sees after access loss. |

| Rule | Business cases | Technical cases | Units carrying rule |
|---|---|---|---|
| R1 | BV1, BV6 | TV1 | WU-01, WU-03, WU-05 |
| R2 | BV1, BV2 | TV2, TV3, TV6, TV8 | WU-01, WU-02, WU-03, WU-04, WU-05 |
| R3 | BV1, BV3, BV4, BV5, BV6 | TV2, TV4, TV8 | WU-01, WU-02, WU-03, WU-04, WU-05 |
| R4 | BV3, BV4, BV5 | TV3, TV4, TV5, TV7, TV8 | WU-02, WU-03, WU-04, WU-05 |
| R5 | BV5 | TV5, TV6, TV7 | WU-02, WU-03, WU-04, WU-05 |

**Expected verdict** · AGENT READY in the printed LAB, PLAN ONLY. Hold live execution until every exercise binding is replaced, independently checked and authorised. Withhold readiness on any unresolved case or a stale dependency. This is an expected verdict for the rehearsal, not a score from a model run.

---

Next · [Expected Evidence](../Expected-Evidence.md)
