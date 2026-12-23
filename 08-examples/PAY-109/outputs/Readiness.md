# PAY-109 · Readiness

**Extract transfer amount validation without changing decisions**  
[Case index](../README.md) · LAB 2.0.0 · 12 / 14

### Expected independent assessment · LAB exercise

This is the supplied answer key for A1 after clarification. Reviewers should reach their own conclusions from the source records and repository context. No live approvals, runtime proofs or permission grants are represented.

| Gate | What the reviewer must verify |
|---|---|
| G1 · authority | Match I2, K1, F1, T1, D1 and A1. Owner is Domestic transfers product owner. |
| G2 · business | The customer enters an amount on preview or an adviser checks it for the customer. Each channel authenticates and binds its own request. The shared rule returns exact minor units or the first rejection reason. Each channel presents that decision in its existing format. Binding errors and service failures retain their own responses. No payment is submitted. |
| G3 · engineering | At transfer-checks@lab-v1 the transfers team owns application/preview/ and application/adviser/ below src/main/java/bank/transfers/. Both currently check amounts inline. Put the common decision in domain/amount/ under that root and tests in src/test/java/bank/transfers/. Keep binding, access checks, audits, public mappings and transfer submission outside the shared rule. |
| G4 · business proof | All 180 channel and input combinations must preserve their baseline status and payload and agree with the independent decision table. Six repeated successful checks must create zero payment, ledger or outbox rows. |
| G5 · technical challenge | Move range validation ahead of precision in an isolated copy. BV3 must reject the new RANGE response for SGD 0.000 on each path. An HTTP-only comparison would miss the changed reason in both channels. |
| G6 · execution | 3 unit records in D1. Check deterministic reset, recovery and the actual selected tests under T1. |
| G7 · evidence | Confirm E1 binds each case to trusted observations on the same candidate. **Hypothetical failure to catch during delivery** · TV1 might show 180 identical status codes while one adviser response for JPY 1.0 changes from valid false with PRECISION to valid true with minor 1. Both responses use 200. Block the PR because the body and business outcome changed. |
| G8 · delivery | Read A1 rollback prior to review. Review a behaviour-preserving extraction behind two callers. Check that the domain rule sees the original strings and that each route still owns its existing response mapping. QA should inspect cases outside the fixed corpus and decide whether any observed difference needs a separate defect. |

| Rule | Business cases | Technical cases | Units carrying rule |
|---|---|---|---|
| R1 | BV1, BV5 | TV1, TV4, TV5 | WU-01, WU-02, WU-03 |
| R2 | BV2, BV3, BV4 | TV1, TV2, TV4 | WU-01, WU-02, WU-03 |
| R3 | BV1, BV3, BV4 | TV1, TV2 | WU-01, WU-02, WU-03 |
| R4 | BV5 | TV1, TV3, TV5 | WU-01, WU-02, WU-03 |

**Expected verdict** · AGENT READY in the printed LAB, PLAN ONLY. Hold live execution until every exercise binding is replaced, independently checked and authorised. Withhold readiness on any unresolved case or a stale dependency. This is an expected verdict for the rehearsal, not a score from a model run.

---

Next · [Expected Evidence](../Expected-Evidence.md)
