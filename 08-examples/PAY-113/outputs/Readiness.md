# PAY-113 · Readiness

**Show the bank trace on a completed transfer receipt**  
[Case index](../README.md) · LAB 2.0.0 · 12 / 14

### Expected independent assessment · LAB exercise

This is the supplied answer key for A1 after clarification. Reviewers should reach their own conclusions from the source records and repository context. No live approvals, runtime proofs or permission grants are represented.

| Gate | What the reviewer must verify |
|---|---|
| G1 · authority | Match I2, K1, F1, T1, D1 and A1. Owner is Payments product owner. |
| G2 · business | Sender opens receipt. Establish entitlement before enrichment. If an eligible valid trace arrives in budget, show it once. Otherwise keep the base receipt. Clear the field on navigation or account change. The switch suppresses new retrieval. |
| G3 · engineering | Four release owners coordinate ios-pay, pay-gateway, pay-processor and bank-core at lab-v1. Only the receipt read path may change. The parent owns shared fixtures and the joined candidate matrix. |
| G4 · business proof | Exactly one correct reference for the eligible owner on supported versions. Zero wrong-owner disclosures and zero broken legacy receipts across 16 version combinations. |
| G5 · technical challenge | Replay a successful response belonging to the prior sender after changing sessions. BV3 and TV4 must detect disclosure or mispairing. |
| G6 · execution | 7 unit records in D1. Check deterministic reset, recovery and the actual selected tests under T1. |
| G7 · evidence | Confirm E1 binds each case to trusted observations on the same candidate. **Hypothetical failure to catch during delivery** · TV1 shows fifteen passing combinations. The missing old-Core combination can still break the base response, so joined proof is incomplete. |
| G8 · delivery | Read A1 rollback prior to review. One optional reference spans four PRs. Review the tuple, session isolation, strict timeout cut and switch-off path. A separately green child cannot establish journey compatibility. |

| Rule | Business cases | Technical cases | Units carrying rule |
|---|---|---|---|
| R1 | BV1 | TV1 | WU-01, WU-02, WU-03, WU-05, WU-06 |
| R2 | BV2, BV3 | TV2, TV4 | WU-01, WU-02, WU-03, WU-04, WU-05, WU-06 |
| R3 | BV4, BV5 | TV3, TV5 | WU-01, WU-02, WU-03, WU-04, WU-05, WU-06, WU-07 |
| R4 | BV5 | TV1, TV4, TV5 | WU-01, WU-04, WU-05, WU-06, WU-07 |

**Expected verdict** · AGENT READY in the printed LAB, PLAN ONLY. Hold live execution until every exercise binding is replaced, independently checked and authorised. Withhold readiness on any unresolved case or a stale dependency. This is an expected verdict for the rehearsal, not a score from a model run.

---

Next · [Expected Evidence](../Expected-Evidence.md)
