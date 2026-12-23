# PAY-109 · Sample PR

**Extract transfer amount validation without changing decisions**  
[Case index](../README.md) · LAB 2.0.0 · 14 / 14

### Draft PR · Extract transfer amount validation without changing decisions

**Summary** · Review a behaviour-preserving extraction behind two callers. Check that the domain rule sees the original strings and that each route still owns its existing response mapping. QA should inspect cases outside the fixed corpus and decide whether any observed difference needs a separate defect.

**Change boundary** · At transfer-checks@lab-v1 the transfers team owns application/preview/ and application/adviser/ below src/main/java/bank/transfers/. Both currently check amounts inline. Put the common decision in domain/amount/ under that root and tests in src/test/java/bank/transfers/. Keep binding, access checks, audits, public mappings and transfer submission outside the shared rule.

**Business decision** · All 180 channel and input combinations must preserve their baseline status and payload and agree with the independent decision table. Six repeated successful checks must create zero payment, ledger or outbox rows.

**Evidence requested** · Attach [E1](../Expected-Evidence.md) with current results for 5 business and 5 technical cases, before/after reproduction, independent control and protected integration. Include reviewed base, head and candidate tuple. A screenshot or passing summary alone cannot establish this.

**Review challenge** · TV1 might show 180 identical status codes while one adviser response for JPY 1.0 changes from valid false with PRECISION to valid true with minor 1. Both responses use 200. Block the PR because the body and business outcome changed.

**Release and recovery** · Compare the two lab routes on one candidate pod against the pinned image before expanding. One unexplained response or side-effect difference requires reverting the image and replaying the failed case. No schema or data restoration is involved. The corpus cannot prove equivalence for every string. QA reviews the extraction diff and edge cases before the product owner accepts parity.

**Status** · Illustrative draft only. HOLD pending actual evidence, reconciliation of any discrepancy and a human review decision. No branch, pull request or application run exists for this example.

---

[Return to the library](../../README.md)
