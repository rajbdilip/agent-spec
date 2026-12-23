# PAY-103 · Sample PR

**Filter payment history by debit or credit**  
[Case index](../README.md) · LAB 2.0.0 · 14 / 14

### Draft PR · Filter payment history by debit or credit

**Summary** · Review the optional direction contract, both SQL bindings and the transaction that pairs count with list. Ask the service maintainer to check the four query plans and the product owner to accept that new bookings can shift offset pages between requests.

**Change boundary** · The history team owns payment-history@lab-v1. The existing GET ignores direction and the MariaDB adapter counts and pages separately. Change api/history.yaml, the HTTP, search and MariaDB paths named in the plan, and the corresponding history tests. Keep the existing tenant and account index, access policy and booking writes untouched.

**Business decision** · Across the seven-entry exercise, both credit pages must report three matches, the debit search must report two, and all five original A entries must survive an unfiltered read. Permit zero out-of-scope rows or counts.

**Evidence requested** · Attach [E1](../Expected-Evidence.md) with current results for 6 business and 6 technical cases, before/after reproduction, independent control and protected integration. Include reviewed base, head and candidate tuple. A screenshot or passing summary alone cannot establish this.

**Review challenge** · A green page-body assertion in BV1 shows E04 then E03 but records total 5 instead of 3. Block the PR because the service counted debits too, even though the visible lines are correct.

**Release and recovery** · Deploy the lab API before enabling callers. Require QA to compare both pages and the unfiltered route on the candidate. One leaked entry, wrong total or changed unfiltered result blocks expansion. Disable filtered calls at the gateway before reverting to the prior image because it silently ignores the parameter. Verify BV3 and unchanged balances. No data restore is needed. Explain to consumers that bookings arriving between page requests can shift offset boundaries. The product owner accepts this existing limitation.

**Status** · Illustrative draft only. HOLD pending actual evidence, reconciliation of any discrepancy and a human review decision. No branch, pull request or application run exists for this example.

---

[Return to the library](../../README.md)
