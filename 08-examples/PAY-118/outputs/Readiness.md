# PAY-118 · Readiness

**Process IBM MQ return notices without duplicate investigations**  
[Case index](../README.md) · LAB 2.0.0 · 12 / 14

### Expected independent assessment · LAB exercise

This is the supplied answer key for A1 after clarification. Reviewers should reach their own conclusions from the source records and repository context. No live approvals, runtime proofs or permission grants are represented.

| Gate | What the reviewer must verify |
|---|---|
| G1 · authority | Match I2, K1, F1, T1, D1 and A1. Owner is Returns Operations lead. |
| G2 · business | The switch delivers a return. The desk sees a new open case, an unchanged existing case on retry, or a restricted review item for conflicting or unreadable facts. A storage interruption allows redelivery. After three backouts the supervisor checks review evidence against the case register, including closed cases. If review storage fails, intake pauses until the queue owner and desk reconcile the outstanding notice. |
| G3 · engineering | return-intake@lab-v1 commits the MQ get before saving a case and remembers only transport IDs in memory. Limit edits to bank/returns/intake production and test code, V19__return_inbox.sql and disabled deploy/openshift/returns/ settings. Preserve the queue definitions, service identity, case closure workflow and refund system. |
| G4 · business proof | One case per distinct valid return reference after normal processing. Every exhausted or rejected delivery remains traceable to one review message. No duplicate case, missing notice or automatic refund in the recovery trials. |
| G5 · technical challenge | In an isolated TV2 consumer commit the MQ get before the inbox insert and kill the worker just after that insert. Rollback leaves zero input messages and no case. TV2 must reject the missing input before restart. |
| G6 · execution | 6 unit records in D1. Check deterministic reset, recovery and the actual selected tests under T1. |
| G7 · evidence | Confirm E1 binds each case to trusted observations on the same candidate. **Hypothetical failure to catch during delivery** · TV2 reports an empty input queue after restart as a success. The register and inbox are both empty after the pre-commit crash. Expected final counts are 0,1,1,0 and observed counts are 0,0,0,0. The queue drained by losing the notice. |
| G8 · delivery | Read A1 rollback prior to review. Review the separate MQ and database commits, including both possible acknowledgement outcomes. The queue owner must confirm the same-manager review path and supervisor pause. Operations must accept that an EXHAUSTED item can already have a committed case. |

| Rule | Business cases | Technical cases | Units carrying rule |
|---|---|---|---|
| R1 | BV1, BV4 | TV1, TV2, TV6 | WU-01, WU-02, WU-03, WU-04, WU-05, WU-06 |
| R2 | BV2, BV3 | TV1, TV3, TV7 | WU-01, WU-02, WU-03, WU-04, WU-05, WU-06 |
| R3 | BV3, BV4 | TV4, TV5, TV6 | WU-02, WU-03, WU-04, WU-05, WU-06 |
| R4 | BV5 | TV2, TV3, TV4, TV5, TV7 | WU-01, WU-03, WU-04, WU-05, WU-06 |

**Expected verdict** · AGENT READY in the printed LAB, PLAN ONLY. Hold live execution until every exercise binding is replaced, independently checked and authorised. Withhold readiness on any unresolved case or a stale dependency. This is an expected verdict for the rehearsal, not a score from a model run.

---

Next · [Expected Evidence](../Expected-Evidence.md)
