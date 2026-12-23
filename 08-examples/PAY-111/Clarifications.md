# PAY-111 · Clarifications

**Reduce transaction search latency on high-volume accounts**  
[Case index](README.md) · LAB 2.0.0 · 03 / 14

### Decision record I2 · simulated

The original request remains intact. The owning roles below have settled the listed interpretations for this exercise. Each decision supersedes any contrary informal suggestion in the sources.

| Finding | Decision owner | Agreed interpretation |
|---|---|---|
| I-1 | Reconciliation product owner | R1 and R2 order by newest UTC booking time then descending numeric ID. Continue strictly below the last returned pair. A newer booking belongs on a fresh first page and does not move the old boundary. |
| I-2 | History service lead and performance QA | R4 measures scheduled dispatch through complete response for every class in each of three paired trials. Require p95 at most 150 ms and p99 at most 300 ms, C p95 no more than three quarters of its paired baseline and zero candidate deadline misses or errors. |
| I-3 | Database owner | R4 requires online creation within 600 seconds with 12,000 commits and maximum delay of two seconds. During search trials preserve all 12,000 commits and 1,200,000 added cents, with candidate commit p95 at most 100 ms and 110% of its paired baseline. |

**Clarified outcome** · An authorised reconciler chooses an account and UTC date range. The history service returns the latest committed entries and a cursor. Continuing the report includes remaining tied entries even when a newer booking arrives. Refreshing starts with that new booking. An empty authorised account returns an empty page, inaccessible and unknown accounts look alike and a timeout is explicit. New bookings must continue throughout the index change and search load.

**Handoff** · The BA may prepare F1. Carry forward the [source ledger](Knowledge-Base.md). Material changes to a decision reopen its rules and dependent checks.

---

Next · [Knowledge Base](Knowledge-Base.md)
