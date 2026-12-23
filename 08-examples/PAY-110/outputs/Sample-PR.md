# PAY-110 · Sample PR

**Enforce account grants on saved payee lists**  
[Case index](../README.md) · LAB 2.0.0 · 14 / 14

### Draft PR · Enforce account grants on saved payee lists

**Summary** · Review the account-scoped primary read and the point where an audited response is released. The access control lead should inspect supervisor and same-session revocation cases. Security QA should decide whether each replica has sufficient denial and audit evidence before the servicing owner reopens the route.

**Change boundary** · In payee-directory@lab-v1 the directory team owns src/main/java/bank/directory/payees/ and src/test/java/bank/directory/payees/. The current tenant-and-account query omits the staff grant. Reuse the verified session, MariaDB primary, reference tokenisation and audit sink. Keep identities, role or grant administration, payee tables and audit policy outside the edit.

**Business decision** · Zero payees disclosed across all denied cases, exactly one masked result for S1 on X and zero for S1 on Z. The first protected read after committed revocation must deny access in the same session.

**Evidence requested** · Attach [E1](../Expected-Evidence.md) with current results for 6 business and 5 technical cases, before/after reproduction, independent control and protected integration. Include reviewed base, head and candidate tuple. A screenshot or passing summary alone cannot establish this.

**Review challenge** · TV4 may show a 503 and one failure increment even though the audit client sent a second request after losing the first acknowledgement. Expected one sink attempt, observed two. Block the PR because the first decision may already be recorded and the hidden retry can create duplicate audit records.

**Release and recovery** · Keep the vulnerable route closed to ordinary lab users until all replicas run the candidate. Security QA repeats BV2 and BV5 per replica. One unauthorised result or unaudited release closes the route immediately. Revert only behind the closed route, reconcile uncertain audit receipts by request ID and retain incident evidence. No grant repair is authorised. The fix cannot recall earlier disclosures. The servicing and access control owners decide reopening and separately assess prior exposure.

**Status** · Illustrative draft only. HOLD pending actual evidence, reconciliation of any discrepancy and a human review decision. No branch, pull request or application run exists for this example.

---

[Return to the library](../../README.md)
