# PAY-107 · Readiness

**Connect domestic transfers to a new clearing network**  
[Case index](../README.md) · LAB 2.0.0 · 12 / 14

### Expected independent assessment · LAB exercise

This is the supplied answer key for A1 after clarification. Reviewers should reach their own conclusions from the source records and repository context. No live approvals, runtime proofs or permission grants are represented.

| Gate | What the reviewer must verify |
|---|---|
| G1 · authority | Match I2, K1, F1, T1, D1 and A1. Owner is Domestic Payments product owner. |
| G2 · business | The bridge hands over a funded transfer already showing Processing. The adapter preserves the account digits and sends one credit. A final match lets the bridge complete the transfer or fail it and release the hold. A missing answer starts status inquiries. A mismatch goes directly to operations. If inquiries end without a decision, the customer stays in Processing and the desk receives one case for reconciliation. |
| G3 · engineering | clearing-adapters@lab-v1 already supplies an IBM MQ inbox, outbox, restricted cases and TLS support for another rail. Scope the new work to bank/clearing/river, test resources under river, the owned migration tree and disabled deploy/openshift/river bindings. Preserve bridge deduplication, other adapters and credential policy. |
| G4 · business proof | For P7001, observe at most one submission and one applied terminal result. All unresolved examples retain the single hold and reach one review case by the end of their scheduled checks. |
| G5 · technical challenge | Enable one automatic POST retry in the isolated timeout client for BV3. The simulator must observe two submissions and fail the check even if the bridge still shows one Processing payment and one hold. |
| G6 · execution | 6 unit records in D1. Check deterministic reset, recovery and the actual selected tests under T1. |
| G7 · evidence | Confirm E1 binds each case to trusted observations on the same candidate. **Hypothetical failure to catch during delivery** · BV3 shows one review case and the expected hold at 900 seconds, but the simulator counted two credit submissions instead of one. The second POST could settle independently and blocks acceptance. |
| G8 · delivery | Read A1 rollback prior to review. Inspect the durable claim immediately before submission and the bridge’s event deduplication. Domestic Payments must accept that a crash after that claim and before transmission can leave a funded instruction awaiting manual review, even when the network saw no credit. |

| Rule | Business cases | Technical cases | Units carrying rule |
|---|---|---|---|
| R1 | BV1, BV4 | TV1, TV2, TV6, TV7 | WU-01, WU-02, WU-03, WU-04, WU-05, WU-06 |
| R2 | BV1, BV2, BV3, BV5 | TV4 | WU-01, WU-03, WU-04, WU-05, WU-06 |
| R3 | BV3, BV5 | TV2, TV3, TV4, TV7 | WU-01, WU-02, WU-03, WU-04, WU-05, WU-06 |
| R4 | BV2, BV4 | TV5, TV6 | WU-01, WU-02, WU-03, WU-05, WU-06 |

**Expected verdict** · AGENT READY in the printed LAB, PLAN ONLY. Hold live execution until every exercise binding is replaced, independently checked and authorised. Withhold readiness on any unresolved case or a stale dependency. This is an expected verdict for the rehearsal, not a score from a model run.

---

Next · [Expected Evidence](../Expected-Evidence.md)
