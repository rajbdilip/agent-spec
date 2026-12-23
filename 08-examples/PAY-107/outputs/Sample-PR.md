# PAY-107 · Sample PR

**Connect domestic transfers to a new clearing network**  
[Case index](../README.md) · LAB 2.0.0 · 14 / 14

### Draft PR · Connect domestic transfers to a new clearing network

**Summary** · Inspect the durable claim immediately before submission and the bridge’s event deduplication. Domestic Payments must accept that a crash after that claim and before transmission can leave a funded instruction awaiting manual review, even when the network saw no credit.

**Change boundary** · clearing-adapters@lab-v1 already supplies an IBM MQ inbox, outbox, restricted cases and TLS support for another rail. Scope the new work to bank/clearing/river, test resources under river, the owned migration tree and disabled deploy/openshift/river bindings. Preserve bridge deduplication, other adapters and credential policy.

**Business decision** · For P7001, observe at most one submission and one applied terminal result. All unresolved examples retain the single hold and reach one review case by the end of their scheduled checks.

**Evidence requested** · Attach [E1](../Expected-Evidence.md) with current results for 5 business and 7 technical cases, before/after reproduction, independent control and protected integration. Include reviewed base, head and candidate tuple. A screenshot or passing summary alone cannot establish this.

**Review challenge** · BV3 shows one review case and the expected hold at 900 seconds, but the simulator counted two credit submissions instead of one. The second POST could settle independently and blocks acceptance.

**Release and recovery** · Install schema and queue bindings, verify simulator identity, then enable one lab routing cohort. Any duplicate POST, identity mismatch or three review cases in ten minutes stops new dispatch. Pause ingress, retain queued work and keep lookups and result delivery running. Roll back only to a compatible consumer after reconciling inbox, network journal and bridge postings. Never blindly replay uncertain work. A crash before submission can strand a payment for manual investigation. Operations and independent QA reconcile each case before Domestic Payments approves reopening.

**Status** · Illustrative draft only. HOLD pending actual evidence, reconciliation of any discrepancy and a human review decision. No branch, pull request or application run exists for this example.

---

[Return to the library](../../README.md)
