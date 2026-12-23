# PAY-110 · Readiness

**Enforce account grants on saved payee lists**  
[Case index](../README.md) · LAB 2.0.0 · 12 / 14

### Expected independent assessment · LAB exercise

This is the supplied answer key for A1 after clarification. Reviewers should reach their own conclusions from the source records and repository context. No live approvals, runtime proofs or permission grants are represented.

| Gate | What the reviewer must verify |
|---|---|
| G1 · authority | Match I2, K1, F1, T1, D1 and A1. Owner is Account servicing owner. |
| G2 · business | A staff member signs in and opens an account’s saved payees. The directory checks general permission and reads the current account grant and list together. Authorised staff receive the masked list or an empty list. An unavailable account and an ungranted one look the same. A revoked grant takes effect on the next protected read. No data leaves the service before the decision audit is acknowledged. |
| G3 · engineering | In payee-directory@lab-v1 the directory team owns src/main/java/bank/directory/payees/ and src/test/java/bank/directory/payees/. The current tenant-and-account query omits the staff grant. Reuse the verified session, MariaDB primary, reference tokenisation and audit sink. Keep identities, role or grant administration, payee tables and audit policy outside the edit. |
| G4 · business proof | Zero payees disclosed across all denied cases, exactly one masked result for S1 on X and zero for S1 on Z. The first protected read after committed revocation must deny access in the same session. |
| G5 · technical challenge | In an isolated query omit only the staff-member condition from the grant predicate. S2 then inherits S1’s grant for A/X. BV2 must catch a list in place of ACCOUNT_NOT_FOUND. TV1 also detects the unexpected result for S2 with forged identity headers. |
| G6 · execution | 4 unit records in D1. Check deterministic reset, recovery and the actual selected tests under T1. |
| G7 · evidence | Confirm E1 binds each case to trusted observations on the same candidate. **Hypothetical failure to catch during delivery** · TV4 may show a 503 and one failure increment even though the audit client sent a second request after losing the first acknowledgement. Expected one sink attempt, observed two. Block the PR because the first decision may already be recorded and the hidden retry can create duplicate audit records. |
| G8 · delivery | Read A1 rollback prior to review. Review the account-scoped primary read and the point where an audited response is released. The access control lead should inspect supervisor and same-session revocation cases. Security QA should decide whether each replica has sufficient denial and audit evidence before the servicing owner reopens the route. |

| Rule | Business cases | Technical cases | Units carrying rule |
|---|---|---|---|
| R1 | BV1, BV2, BV3 | TV1, TV2 | WU-01, WU-02, WU-03, WU-04 |
| R2 | BV4, BV5 | TV2 | WU-02, WU-04 |
| R3 | BV1, BV2, BV5 | TV1, TV3, TV4 | WU-01, WU-02, WU-03, WU-04 |
| R4 | BV6 | TV3, TV4, TV5 | WU-03, WU-04 |

**Expected verdict** · AGENT READY in the printed LAB, PLAN ONLY. Hold live execution until every exercise binding is replaced, independently checked and authorised. Withhold readiness on any unresolved case or a stale dependency. This is an expected verdict for the rehearsal, not a score from a model run.

---

Next · [Expected Evidence](../Expected-Evidence.md)
