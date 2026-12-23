# PAY-106 · Sample PR

**Build a daily payment limit service from scratch**  
[Case index](../README.md) · LAB 2.0.0 · 14 / 14

### Draft PR · Build a daily payment limit service from scratch

**Summary** · Review first-write locking, immutable reservation outcomes and authorisation on internal routes. The service is limited to isolated enrolments, with live routing deferred.

**Change boundary** · Bootstrap payment-limits@lab-v1 from service-starter@lab-v1 in an empty target. Own API, schema, simulator, manifests and runbook. No production dependency or external route.

**Business decision** · No payment above remaining capacity is authorised. A confirmed reservation counts once even after repeated requests.

**Evidence requested** · Attach [E1](../Expected-Evidence.md) with current results for 6 business and 7 technical cases, before/after reproduction, independent control and protected integration. Include reviewed base, head and candidate tuple. A screenshot or passing summary alone cannot establish this.

**Review challenge** · TV1 reports four successful reservations of 30000 cents with a 100000 cap. The resulting 120000 is a breach even if the final balance field is clamped to zero.

**Release and recovery** · Provision an isolated schema, migrate, deploy dark and run both consumer simulations before enabling a test cohort. Alert on reservations older than 15 minutes. Operations compares each with authoritative transfer state before orchestrator resolution. Any overspend, duplicate decision or 503 rate above 1% over five minutes with at least 100 calls blocks new submissions. Keep reconciliation available. Restore the last schema-compatible image or isolate the first release and fix forward. Preserve decisions and receipts. Uncertain payments can reduce available capacity until resolved. Retail Risk and independent QA approve reopening after reconciling every affected payment.

**Status** · Illustrative draft only. HOLD pending actual evidence, reconciliation of any discrepancy and a human review decision. No branch, pull request or application run exists for this example.

---

[Return to the library](../../README.md)
