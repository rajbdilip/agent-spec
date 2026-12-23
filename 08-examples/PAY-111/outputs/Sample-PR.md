# PAY-111 · Sample PR

**Reduce transaction search latency on high-volume accounts**  
[Case index](../README.md) · LAB 2.0.0 · 14 / 14

### Draft PR · Reduce transaction search latency on high-volume accounts

**Summary** · Review the additive index and bounded continuation query together. Database review should examine actual range access and the online rehearsal. Performance QA should compare each sparse-account result with its paired baseline and inspect writer reconciliation before deciding whether a reader canary is justified.

**Change boundary** · At transaction-history@lab-v1 the time-first index examines other accounts. History owns src/main/java/bank/history/adapter/out/mariadb/search/ and src/test/java/bank/history/search/. Database review covers src/main/resources/db/migration/V042__transaction_search.sql. Keep the booking writer, current indexes, primary consistency, cursor codec, entitlement filters and OpenShift resource limits unchanged.

**Business decision** · Each candidate trial must achieve p95 at most 150 ms and p99 at most 300 ms per search class, with C p95 at most 75% of its paired baseline. Require all 60,000 correct reads and 12,000 unique bookings per trial.

**Evidence requested** · Attach [E1](../Expected-Evidence.md) with current results for 5 business and 5 technical cases, before/after reproduction, independent control and protected integration. Include reviewed base, head and candidate tuple. A screenshot or passing summary alone cannot establish this.

**Review challenge** · TV2 might report a pooled p95 of 120 ms while C reaches 145 ms against its paired baseline of 180 ms. C must reach at most 135 ms to meet the 75% limit. Block the PR because the sparse class misses its relative target despite meeting the absolute target.

**Release and recovery** · Rehearse the index first, then canary the reader. One result mismatch or missed threshold stops expansion. Restore the reader first. Retain the compatible index unless it impairs booking. Only the database owner may remove it after a separate online rehearsal and verifying the old plan. Reconcile all concurrent inserts and retain committed rows. The fixture cannot predict production skew. Operations, database owner and QA decide readiness together.

**Status** · Illustrative draft only. HOLD pending actual evidence, reconciliation of any discrepancy and a human review decision. No branch, pull request or application run exists for this example.

---

[Return to the library](../../README.md)
