# PAY-103 · Readiness

**Filter payment history by debit or credit**  
[Case index](../README.md) · LAB 2.0.0 · 12 / 14

### Expected independent assessment · LAB exercise

This is the supplied answer key for A1 after clarification. Reviewers should reach their own conclusions from the source records and repository context. No live approvals, runtime proofs or permission grants are represented.

| Gate | What the reviewer must verify |
|---|---|
| G1 · authority | Match I2, K1, F1, T1, D1 and A1. Owner is Cash management product owner. |
| G2 · business | The analyst chooses A and CREDIT. The service verifies identity and account access, validates the page and direction, then returns E04 and E03 with total 3. The analyst retrieves E01 on the next page. A fourth credit posted after that search appears on refresh. The same analyst asking for B gets the same unavailable response as for a missing account, even with a malformed filter. |
| G3 · engineering | The history team owns payment-history@lab-v1. The existing GET ignores direction and the MariaDB adapter counts and pages separately. Change api/history.yaml, the HTTP, search and MariaDB paths named in the plan, and the corresponding history tests. Keep the existing tenant and account index, access policy and booking writes untouched. |
| G4 · business proof | Across the seven-entry exercise, both credit pages must report three matches, the debit search must report two, and all five original A entries must survive an unfiltered read. Permit zero out-of-scope rows or counts. |
| G5 · technical challenge | On an isolated candidate remove only the count query's direction predicate while retaining tenant and account predicates. BV1 must detect total 5 beside the correct E04 and E03 list. TV2 must find the missing CREDIT bind on the count statement. |
| G6 · execution | 3 unit records in D1. Check deterministic reset, recovery and the actual selected tests under T1. |
| G7 · evidence | Confirm E1 binds each case to trusted observations on the same candidate. **Hypothetical failure to catch during delivery** · A green page-body assertion in BV1 shows E04 then E03 but records total 5 instead of 3. Block the PR because the service counted debits too, even though the visible lines are correct. |
| G8 · delivery | Read A1 rollback prior to review. Review the optional direction contract, both SQL bindings and the transaction that pairs count with list. Ask the service maintainer to check the four query plans and the product owner to accept that new bookings can shift offset pages between requests. |

| Rule | Business cases | Technical cases | Units carrying rule |
|---|---|---|---|
| R1 | BV1, BV2 | TV6 | WU-01, WU-02, WU-03 |
| R2 | BV3, BV5 | TV1, TV4 | WU-01, WU-02, WU-03 |
| R3 | BV1, BV2, BV4, BV5 | TV2, TV3, TV4, TV6 | WU-01, WU-02, WU-03 |
| R4 | BV6 | TV3, TV5 | WU-02, WU-03 |

**Expected verdict** · AGENT READY in the printed LAB, PLAN ONLY. Hold live execution until every exercise binding is replaced, independently checked and authorised. Withhold readiness on any unresolved case or a stale dependency. This is an expected verdict for the rehearsal, not a score from a model run.

---

Next · [Expected Evidence](../Expected-Evidence.md)
