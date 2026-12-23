# PAY-112 · Sample PR

**Move the receipt service to the approved Spring Boot 3.x baseline**  
[Case index](../README.md) · LAB 2.0.0 · 14 / 14

### Draft PR · Move the receipt service to the approved Spring Boot 3.x baseline

**Summary** · Only the approved runtime set should change. Inspect image contents, mixed consumer recovery and latency under matching conditions. Retain a working prior image.

**Change boundary** · receipt-service@lab-v1 permits pom.xml, the build lock and compatibility tests only. Keep Java 21 and the platform-approved mirror. All lab version strings are synthetic.

**Business decision** · All expected receipts and authorisations match the baseline. One durable receipt per issuance. Both absolute and relative latency bounds hold.

**Evidence requested** · Attach [E1](../Expected-Evidence.md) with current results for 5 business and 6 technical cases, before/after reproduction, independent control and protected integration. Include reviewed base, head and candidate tuple. A screenshot or passing summary alone cannot establish this.

**Review challenge** · TV5 reports a candidate p95 of 240 ms on a 200 ms baseline. It meets 250 ms but exceeds the 220 ms relative bound.

**Release and recovery** · Rehearse one candidate beside one baseline replica before replacing the remainder. A single visibility breach, lost or duplicate receipt, valid event in quarantine or missed probe or latency target halts expansion. Close reads on disclosure. Drain candidate consumers, restore the retained image and reconcile inbox keys, receipts and pending deliveries before resuming. Keep committed rows intact. Quarantine replay requires an operator decision. The short load test leaves peak traffic unproven. Platform, operations and independent QA review that risk before promotion.

**Status** · Illustrative draft only. HOLD pending actual evidence, reconciliation of any discrepancy and a human review decision. No branch, pull request or application run exists for this example.

---

[Return to the library](../../README.md)
