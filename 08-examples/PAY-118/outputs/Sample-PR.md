# PAY-118 · Sample PR

**Process IBM MQ return notices without duplicate investigations**  
[Case index](../README.md) · LAB 2.0.0 · 14 / 14

### Draft PR · Process IBM MQ return notices without duplicate investigations

**Summary** · Review the separate MQ and database commits, including both possible acknowledgement outcomes. The queue owner must confirm the same-manager review path and supervisor pause. Operations must accept that an EXHAUSTED item can already have a committed case.

**Change boundary** · return-intake@lab-v1 commits the MQ get before saving a case and remembers only transport IDs in memory. Limit edits to bank/returns/intake production and test code, V19__return_inbox.sql and disabled deploy/openshift/returns/ settings. Preserve the queue definitions, service identity, case closure workflow and refund system.

**Business decision** · One case per distinct valid return reference after normal processing. Every exhausted or rejected delivery remains traceable to one review message. No duplicate case, missing notice or automatic refund in the recovery trials.

**Evidence requested** · Attach [E1](../Expected-Evidence.md) with current results for 5 business and 7 technical cases, before/after reproduction, independent control and protected integration. Include reviewed base, head and candidate tuple. A screenshot or passing summary alone cannot establish this.

**Review challenge** · TV2 reports an empty input queue after restart as a success. The register and inbox are both empty after the pre-commit crash. Expected final counts are 0,1,1,0 and observed counts are 0,0,0,0. The queue drained by losing the notice.

**Release and recovery** · Pause the old workers and drain their in-flight work. Use a fresh feed boundary verified by the switch and desk with no overlap with historical returns. Install V19 and enable the new workers together. One duplicate, missing notice or unexplained mismatch stops intake. Keep the inbox, queues and cases intact. Resolve in-flight work, reconcile references and review every EXHAUSTED before deciding recovery. Revert only behind the closed gate. The legacy worker cannot safely consume replays. Operations and independent QA approve resumption. An outage can delay investigations while notices await review.

**Status** · Illustrative draft only. HOLD pending actual evidence, reconciliation of any discrepancy and a human review decision. No branch, pull request or application run exists for this example.

---

[Return to the library](../../README.md)
