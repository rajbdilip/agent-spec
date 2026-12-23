# PAY-111 · Readiness

**Reduce transaction search latency on high-volume accounts**  
[Case index](../README.md) · LAB 2.0.0 · 12 / 14

### Expected independent assessment · LAB exercise

This is the supplied answer key for A1 after clarification. Reviewers should reach their own conclusions from the source records and repository context. No live approvals, runtime proofs or permission grants are represented.

| Gate | What the reviewer must verify |
|---|---|
| G1 · authority | Match I2, K1, F1, T1, D1 and A1. Owner is Reconciliation product owner. |
| G2 · business | An authorised reconciler chooses an account and UTC date range. The history service returns the latest committed entries and a cursor. Continuing the report includes remaining tied entries even when a newer booking arrives. Refreshing starts with that new booking. An empty authorised account returns an empty page, inaccessible and unknown accounts look alike and a timeout is explicit. New bookings must continue throughout the index change and search load. |
| G3 · engineering | At transaction-history@lab-v1 the time-first index examines other accounts. History owns src/main/java/bank/history/adapter/out/mariadb/search/ and src/test/java/bank/history/search/. Database review covers src/main/resources/db/migration/V042__transaction_search.sql. Keep the booking writer, current indexes, primary consistency, cursor codec, entitlement filters and OpenShift resource limits unchanged. |
| G4 · business proof | Each candidate trial must achieve p95 at most 150 ms and p99 at most 300 ms per search class, with C p95 at most 75% of its paired baseline. Require all 60,000 correct reads and 12,000 unique bookings per trial. |
| G5 · technical challenge | Temporarily remove the equal-time and smaller-ID continuation case in an isolated query. BV2 should miss the next three IDs after the first 37-row page, starting with 86363. The ordered digest and total count must both expose the loss. |
| G6 · execution | 5 unit records in D1. Check deterministic reset, recovery and the actual selected tests under T1. |
| G7 · evidence | Confirm E1 binds each case to trusted observations on the same candidate. **Hypothetical failure to catch during delivery** · TV2 might report a pooled p95 of 120 ms while C reaches 145 ms against its paired baseline of 180 ms. C must reach at most 135 ms to meet the 75% limit. Block the PR because the sparse class misses its relative target despite meeting the absolute target. |
| G8 · delivery | Read A1 rollback prior to review. Review the additive index and bounded continuation query together. Database review should examine actual range access and the online rehearsal. Performance QA should compare each sparse-account result with its paired baseline and inspect writer reconciliation before deciding whether a reader canary is justified. |

| Rule | Business cases | Technical cases | Units carrying rule |
|---|---|---|---|
| R1 | BV1, BV2, BV5 | TV1, TV4 | WU-01, WU-03, WU-04, WU-05 |
| R2 | BV2, BV3 | TV1 | WU-01, WU-03, WU-04, WU-05 |
| R3 | BV4 | TV5 | WU-01, WU-02, WU-03, WU-04, WU-05 |
| R4 | BV5 | TV2, TV3, TV4, TV5 | WU-01, WU-02, WU-03, WU-05 |

**Expected verdict** · AGENT READY in the printed LAB, PLAN ONLY. Hold live execution until every exercise binding is replaced, independently checked and authorised. Withhold readiness on any unresolved case or a stale dependency. This is an expected verdict for the rehearsal, not a score from a model run.

---

Next · [Expected Evidence](../Expected-Evidence.md)
