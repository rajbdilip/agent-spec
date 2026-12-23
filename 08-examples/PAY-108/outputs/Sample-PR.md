# PAY-108 · Sample PR

**Partition transaction history without losing global uniqueness**  
[Case index](../README.md) · LAB 2.0.0 · 14 / 14

### Draft PR · Partition transaction history without losing global uniqueness

**Summary** · Review global uniqueness separately from partition pruning. Switch reads only after exact comparison and late-write recovery. Retiring the original table requires another decision.

**Change boundary** · transaction-history@lab-v1 is append-only. Extend the owned MariaDB persistence adapter, migrations and batch runner. Keep API, authorisation, broker and ledger intact.

**Business decision** · Zero missing, extra, changed or duplicate records at one snapshot, including signed totals per tenant, currency and month. Reads and new appends continue.

**Evidence requested** · Attach [E1](../Expected-Evidence.md) with current results for 5 business and 6 technical cases, before/after reproduction, independent control and protected integration. Include reviewed base, head and candidate tuple. A screenshot or passing summary alone cannot establish this.

**Review challenge** · TV5 shows equal totals but two mismatching amounts. A single summary value masks corruption, so cutover stays closed.

**Release and recovery** · After reconciliation shadow 1,000 deterministic reads split equally between detail and statements. Require zero differences. Route 5% of lab reads for 15 minutes then all reads. Any discrepancy, append failure caused by dual writes or read p95 above twice the matched baseline for five minutes reverts reads immediately. If writes are impaired, restore original-only writes after reverting reads and draining dual writers. Invalidate the checkpoint and reconcile from the beginning before retrying. Retain both copies. Storage overhead persists until a separately approved retirement. Database engineering, independent QA and Statements Product review the rollback rehearsal and sign the cutover decision.

**Status** · Illustrative draft only. HOLD pending actual evidence, reconciliation of any discrepancy and a human review decision. No branch, pull request or application run exists for this example.

---

[Return to the library](../../README.md)
