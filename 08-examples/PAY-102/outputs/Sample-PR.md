# PAY-102 · Sample PR

**Prevent duplicate payment instructions on simultaneous retry**  
[Case index](../README.md) · LAB 2.0.0 · 14 / 14

### Draft PR · Prevent duplicate payment instructions on simultaneous retry

**Summary** · The unique claim precedes all admission effects. Inspect transaction participation and the distinction between a reused key and an unrelated storage failure. Physical redelivery remains a downstream concern.

**Change boundary** · transfer-admission@lab-v1 pre-checks outside the write transaction. The receipt is saved too late to protect the transfer. Restrict changes to admission and tests, with no schema or relay change.

**Business decision** · The journal records exactly one instruction for the original amount on a successful same-request replay. In the SGD 125.00 fixture, one key yields one instruction for SGD 125.00 and two deliberate keys yield two totalling SGD 250.00.

**Evidence requested** · Attach [E1](../Expected-Evidence.md) with current results for 5 business and 11 technical cases, before/after reproduction, independent control and protected integration. Include reviewed base, head and candidate tuple. A screenshot or passing summary alone cannot establish this.

**Review challenge** · BV1 loses the first response. The retry shows T1. The separate journal export has T1 and T2 totalling SGD 250.00 for one request instead of SGD 125.00.

**Release and recovery** · Operations pauses new admissions using the existing admission gate, drains old writers, checks for historic duplicate identities and switches all writers together. Never mix unfixed and fixed writers. On any duplicate, orphan or receipt mismatch, halt new writes immediately, preserve records and reconcile with the clearing journal under dual human control. Investigate if more than 1% of requests return 503 in a rolling five minutes with at least 100 requests. Revert only behind the closed gate. No automatic deletion, replay or reversal. Reviewers inspect the transaction boundary, QA control and reconciliation plan. Physical relay retries remain a downstream responsibility.

**Status** · Illustrative draft only. HOLD pending actual evidence, reconciliation of any discrepancy and a human review decision. No branch, pull request or application run exists for this example.

---

[Return to the library](../../README.md)
