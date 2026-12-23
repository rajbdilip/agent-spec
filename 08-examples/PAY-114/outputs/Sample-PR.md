# PAY-114 · Sample PR

**Review and approve a corporate payment in Angular**  
[Case index](../README.md) · LAB 2.0.0 · 14 / 14

### Draft PR · Review and approve a corporate payment in Angular

**Summary** · Review the Angular detail change for a single conditional approval and a read-only recovery path. The mandate owner should confirm maker exclusion and the web reviewer should inspect the exact timeout boundary, keyboard sequence and cross-organisation evidence before accepting the pilot.

**Change boundary** · At corporate-web@lab-v1 the web team owns a read-only Angular feature in src/app/payments/detail/, colocated tests and e2e/payments/detail/. The existing authenticated transport supplies organisation context and request protection. Keep the server’s atomic version check, session infrastructure, mandate policy and execution service outside the edit.

**Business decision** · One approval for each confirmed eligible review in the success trials, zero approvals on refusal or cancellation, and zero repeat submissions after a lost reply.

**Evidence requested** · Attach [E1](../Expected-Evidence.md) with current results for 5 business and 6 technical cases, before/after reproduction, independent control and protected integration. Include reviewed base, head and candidate tuple. A screenshot or passing summary alone cannot establish this.

**Review challenge** · TV5 could finish on Birch Parts and pass a final screenshot check while an Acorn Tools announcement appears between the organisation switch and the new read. Expected zero old frames or live messages, observed one. Block the PR because the final screenshot hides disclosure.

**Release and recovery** · Pilot with one lab organisation. One stale render, duplicate submission or incorrect result suspends access to the new action. Restore the read-only bundle, invalidate open views and reconcile outstanding approvals against the service ledger. Never replay or reverse them. An unresolved response can still require operator investigation. Product and QA review conflict handling, accessibility and reconciliation before widening access.

**Status** · Illustrative draft only. HOLD pending actual evidence, reconciliation of any discrepancy and a human review decision. No branch, pull request or application run exists for this example.

---

[Return to the library](../../README.md)
