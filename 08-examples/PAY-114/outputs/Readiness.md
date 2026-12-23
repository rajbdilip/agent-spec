# PAY-114 · Readiness

**Review and approve a corporate payment in Angular**  
[Case index](../README.md) · LAB 2.0.0 · 12 / 14

### Expected independent assessment · LAB exercise

This is the supplied answer key for A1 after clarification. Reviewers should reach their own conclusions from the source records and repository context. No live approvals, runtime proofs or permission grants are represented.

| Gate | What the reviewer must verify |
|---|---|
| G1 · authority | Match I2, K1, F1, T1, D1 and A1. Owner is Corporate Payments Product owner. |
| G2 · business | C2 reads P40 and reviews the account, beneficiary, amount and reference in a keyboard-accessible dialog. Cancel returns to the detail. Confirm locks the controls while the existing service checks the mandate and version. A conflict sends C2 back through a fresh review. A lost reply allows a status read only. A confirmed approval still awaits execution. Changing organisation closes the dialog and clears prior messages. |
| G3 · engineering | At corporate-web@lab-v1 the web team owns a read-only Angular feature in src/app/payments/detail/, colocated tests and e2e/payments/detail/. The existing authenticated transport supplies organisation context and request protection. Keep the server’s atomic version check, session infrastructure, mandate policy and execution service outside the edit. |
| G4 · business proof | One approval for each confirmed eligible review in the success trials, zero approvals on refusal or cancellation, and zero repeat submissions after a lost reply. |
| G5 · technical challenge | In an isolated candidate accept callbacks by payment reference alone. TV5 forces organisation A’s late P40 read into B’s P40 screen after Birch Parts appears. A single Acorn Tools frame or stale error must fail the state and accessibility history comparison. |
| G6 · execution | 4 unit records in D1. Check deterministic reset, recovery and the actual selected tests under T1. |
| G7 · evidence | Confirm E1 binds each case to trusted observations on the same candidate. **Hypothetical failure to catch during delivery** · TV5 could finish on Birch Parts and pass a final screenshot check while an Acorn Tools announcement appears between the organisation switch and the new read. Expected zero old frames or live messages, observed one. Block the PR because the final screenshot hides disclosure. |
| G8 · delivery | Read A1 rollback prior to review. Review the Angular detail change for a single conditional approval and a read-only recovery path. The mandate owner should confirm maker exclusion and the web reviewer should inspect the exact timeout boundary, keyboard sequence and cross-organisation evidence before accepting the pilot. |

| Rule | Business cases | Technical cases | Units carrying rule |
|---|---|---|---|
| R1 | BV1, BV2 | TV1, TV3 | WU-01, WU-02, WU-03, WU-04 |
| R2 | BV1, BV3, BV4 | TV2 | WU-02, WU-04 |
| R3 | BV1, BV4, BV5 | TV2, TV4 | WU-02, WU-03, WU-04 |
| R4 | BV5 | TV3, TV4 | WU-02, WU-03, WU-04 |
| R5 | BV3 | TV5, TV6 | WU-02, WU-04 |

**Expected verdict** · AGENT READY in the printed LAB, PLAN ONLY. Hold live execution until every exercise binding is replaced, independently checked and authorised. Withhold readiness on any unresolved case or a stale dependency. This is an expected verdict for the rehearsal, not a score from a model run.

---

Next · [Expected Evidence](../Expected-Evidence.md)
