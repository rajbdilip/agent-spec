# PAY-111 · Technical Checks

**Reduce transaction search latency on high-volume accounts**  
[Case index](README.md) · LAB 2.0.0 · 11 / 14

### T2 · technical acceptance

Use [T1](Technical-Context.md) for all environment, interface and data definitions and [B1](Business-Checks.md) for shared fixture values. Keep credentials and customer data out of all artifacts.

Use two identical OpenShift pods each limited to 1 CPU and 1 GiB with 16 database connections, one MariaDB primary with 4 CPUs, 8 GiB RAM and 4 GiB buffer pool, and a separate unsaturated driver. Compare three matched baseline/candidate pairs in order AB, BA, AB, where A is baseline. Restore the seed, restart and refresh statistics before each trial.

Warm up with reads for 120 seconds. Measure 600 seconds at 100 scheduled reads per second, spaced 10 ms apart regardless of completion. Repeat a ten-request cycle of five H first pages, three H continuations after ID 1296001, one C first page and one E first page. Use November with limit 50 and a valid baseline-issued cursor. Concurrently commit 20 single H inserts per second, IDs 10000001–10012000 in order, 100 cents each with December 1 timestamps outside the search window. Measure from scheduled dispatch through full response or commit. Use nearest-rank percentiles per trial. Count misses and errors at the two-second deadline and also fail the candidate for any such event.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| TV1 / R1 R2 | Compare every measured candidate response to independently generated seed projections and decode cursor boundaries with the unchanged codec. | 60000 exact matches per trial including terminal cursors. | Shortcut, field drift or cross-account result. | Record mismatch counts per class in `correctness.json`. |
| TV2 / R4 | Measure each class separately for each pair. | Candidate p95 ≤150 ms and p99 ≤300 ms in every class. C p95 ≤75% of paired baseline. | Pooled average hiding a failed trial. | Inspect per-class sample counts and percentiles in `latency.csv`. |
| TV3 / R4 | Observe concurrent booking during each trial. | Exactly 12000 unique commits, 1200000 added cents. Candidate commit p95 ≤110% of paired baseline and ≤100 ms. | Failed or duplicate insert. | Reconcile committed IDs and latency in `booking.json`. |
| TV4 / R1 R4 | Inspect actual execution for all four requests against the candidate. | Each examines at most 100 index entries for the scoped range. | Full scan, filesort or unrelated account scan. | Compare analysed plans and isolated handler counters in `plans.txt`. |
| TV5 / R3 R4 | Rehearse online migration on a fresh baseline under the same insert rate for 600 seconds. Reuse H cursor on C. | Index usable within 600 seconds, 12000 commits, maximum commit delay ≤2 seconds and cursor rejected with 400. | Blocking fallback or cross-account token reuse. | Check migration clock, writer receipts and response in `migration.json`. |

**Control that must fail** · Temporarily remove the equal-time and smaller-ID continuation case in an isolated query. BV2 should miss the next three IDs after the first 37-row page, starting with 86363. The ordered digest and total count must both expose the loss.

**Final gate** · Rerun against the exact integrated candidate and preserve every attempt. A missing fixture is BLOCKED. No selected tests is NOT RUN.

---

Guided walkthrough only · [Readiness](outputs/Readiness.md)
