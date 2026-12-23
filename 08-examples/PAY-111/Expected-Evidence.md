# PAY-111 · Expected Evidence

**Reduce transaction search latency on high-volume accounts**  
[Case index](README.md) · LAB 2.0.0 · 13 / 14

### E1 · expected evidence register

**No test results are claimed.** One entry per expected observation. Use the full assertions in [B1](Business-Checks.md) and [T2](Technical-Checks.md) to compare raw output. Record actual results in [a separate evidence record](../../06-verification/Evidence.md). There are 5 business and 5 technical cases. Initial execution state for every row is NOT RUN.

| Check / rule | Unit focus | Required proof and observer |
|---|---|---|
| BV1 / R1 | WU-01, WU-03, WU-04 | QA compares fields to the seed in `newest.json`. |
| BV2 / R1 R2 | WU-01, WU-03, WU-04 | Compare ordered sequence digest and distinct count in `day-walk.json`. |
| BV3 / R2 | WU-03, WU-04 | Check the two page prefixes in `freshness.json`. |
| BV4 / R3 | WU-01, WU-03, WU-04 | Compare bodies to the contract in `availability.json`. |
| BV5 / R1 R4 | WU-01, WU-05 | QA compares customer-visible page sizes, first IDs and elapsed times in `sparse-pages.csv`. |
| TV1 / R1 R2 | WU-01, WU-03, WU-04, WU-05 | Record mismatch counts per class in `correctness.json`. |
| TV2 / R4 | WU-01, WU-05 | Inspect per-class sample counts and percentiles in `latency.csv`. |
| TV3 / R4 | WU-01, WU-05 | Reconcile committed IDs and latency in `booking.json`. |
| TV4 / R1 R4 | WU-01, WU-03, WU-05 | Compare analysed plans and isolated handler counters in `plans.txt`. |
| TV5 / R3 R4 | WU-02, WU-03, WU-05 | Check migration clock, writer receipts and response in `migration.json`. |

**Provenance** · Bind each artifact to PAY-111 A1, F1, D1, exact candidate, run ID, fixture version, UTC window, producer and protected digest. Retain the failed control and the clean rerun separately. Preserve allowlisted fields only.

**Control** · Temporarily remove the equal-time and smaller-ID continuation case in an isolated query. BV2 should miss the next three IDs after the first 37-row page, starting with 86363. The ordered digest and total count must both expose the loss.

**Independent check** · Compare the observed facts against each row and include a negative control. Keep assessment clues outside the implementing agent’s inputs.

---

Guided walkthrough only · [Sample PR](outputs/Sample-PR.md)
