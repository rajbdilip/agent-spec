# PAY-101 · Readiness

**Show a network-accepted payment as processing**  
[Case index](../README.md) · LAB 2.0.0 · 12 / 14

### Expected independent assessment · LAB exercise

This is the supplied answer key for A1 after clarification. Reviewers should reach their own conclusions from the source records and repository context. No live approvals, runtime proofs or permission grants are represented.

| Gate | What the reviewer must verify |
|---|---|
| G1 · authority | Match I2, K1, F1, T1, D1 and A1. Owner is Retail payments product owner. |
| G2 · business | An entitled payer opens and refreshes the detail. Preserve the amount and ID. Show processing until the settlement record is committed. A read outage must remain distinguishable from an unknown status. |
| G3 · engineering | payments-api@lab-v1 translates states for detail and search. Scope the correction to the detail projection and tests. Preserve persistence, caching policy and search. |
| G4 · business proof | Zero false completions across the full state table. A committed settlement is reflected on the next detail read. |
| G5 · technical challenge | Restore the old NET_ACCEPTED mapping on a disposable copy. BV1 and TV1 must both fail, even though the response remains HTTP 200. |
| G6 · execution | 1 unit record in D1. Check deterministic reset, recovery and the actual selected tests under T1. |
| G7 · evidence | Confirm E1 binds each case to trusted observations on the same candidate. **Hypothetical failure to catch during delivery** · TV2 returns 200 and the correct status but the amount changes from the string 25.00 to the number 25. The diff is wider than the allowed status change. |
| G8 · delivery | Read A1 rollback prior to review. Detail uses settlement state for finality. Review the detail-only diff, before and after outputs and the unchanged search projection. An old confirmation already seen by the customer cannot be recalled. |

| Rule | Business cases | Technical cases | Units carrying rule |
|---|---|---|---|
| R1 | BV1 | TV1, TV2 | WU-01 |
| R2 | BV2, BV3 | TV1, TV4, TV5 | WU-01 |
| R3 | BV4 | TV3 | WU-01 |
| R4 | BV5 | TV2, TV4, TV5 | WU-01 |

**Expected verdict** · AGENT READY in the printed LAB, PLAN ONLY. Hold live execution until every exercise binding is replaced, independently checked and authorised. Withhold readiness on any unresolved case or a stale dependency. This is an expected verdict for the rehearsal, not a score from a model run.

---

Next · [Expected Evidence](../Expected-Evidence.md)
