# PAY-101 · Sample PR

**Show a network-accepted payment as processing**  
[Case index](../README.md) · LAB 2.0.0 · 14 / 14

### Draft PR · Show a network-accepted payment as processing

**Summary** · Detail uses settlement state for finality. Review the detail-only diff, before and after outputs and the unchanged search projection. An old confirmation already seen by the customer cannot be recalled.

**Change boundary** · payments-api@lab-v1 translates states for detail and search. Scope the correction to the detail projection and tests. Preserve persistence, caching policy and search.

**Business decision** · Zero false completions across the full state table. A committed settlement is reflected on the next detail read.

**Evidence requested** · Attach [E1](../Expected-Evidence.md) with current results for 5 business and 5 technical cases, before/after reproduction, independent control and protected integration. Include reviewed base, head and candidate tuple. A screenshot or passing summary alone cannot establish this.

**Review challenge** · TV2 returns 200 and the correct status but the amount changes from the string 25.00 to the number 25. The diff is wider than the allowed status change.

**Release and recovery** · In the lab, put one candidate pod behind a test route. QA checks BV1 and BV2 before increasing traffic. One false completion, one cross-tenant disclosure or one unexpected posting blocks promotion. Isolate the route on a disclosure. If reverting restores the false completion, suppress the affected detail view until a corrected build passes BV1. Retain the prior image and reconcile ledger and outbox counts before reopening. There is no data backfill. Previously viewed confirmations may persist outside the service. The product owner decides whether that exposure warrants customer communication.

**Status** · Illustrative draft only. HOLD pending actual evidence, reconciliation of any discrepancy and a human review decision. No branch, pull request or application run exists for this example.

---

[Return to the library](../../README.md)
