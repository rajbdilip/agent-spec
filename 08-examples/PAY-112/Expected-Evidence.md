# PAY-112 · Expected Evidence

**Move the receipt service to the approved Spring Boot 3.x baseline**  
[Case index](README.md) · LAB 2.0.0 · 13 / 14

### E1 · expected evidence register

**No test results are claimed.** One entry per expected observation. Use the full assertions in [B1](Business-Checks.md) and [T2](Technical-Checks.md) to compare raw output. Record actual results in [a separate evidence record](../../06-verification/Evidence.md). There are 5 business and 6 technical cases. Initial execution state for every row is NOT RUN.

| Check / rule | Unit focus | Required proof and observer |
|---|---|---|
| BV1 / R2 | WU-02 | QA compares responses and headers in `receipt-parity.json`. |
| BV2 / R2 | WU-02 | Compare error projections and 404 equality in `visibility.json`. |
| BV3 / R3 | WU-03 | QA matches API results to committed counts in `duplicate-receipt.json`. |
| BV4 / R2 R4 | WU-02, WU-04 | Compare fault timeline, bodies and committed row in `continuity.json`. |
| BV5 / R1 | WU-01, WU-04 | Compare replica inventory to the reviewed image record in `rollout-inventory.json`. |
| TV1 / R1 | WU-01 | Check coordinate sets, versions and catalogue digests in `platform-diff.json`. |
| TV2 / R3 | WU-03 | Join transaction and broker observations in `commit-failure.json`. |
| TV3 / R3 | WU-03 | Compare both broker drains and database keys in `mixed-version.json`. |
| TV4 / R4 | WU-04 | Record probe sequence and restart count in `probe-window.csv`. |
| TV5 / R2 R4 | WU-04 | Compare client elapsed times using sorted sample 5700, one-based, in `latency.json`. |
| TV6 / R3 | WU-03 | Compare broker counters and committed row counts in `invalid-event.json`. |

**Provenance** · Bind each artifact to PAY-112 A1, F1, D1, exact candidate, run ID, fixture version, UTC window, producer and protected digest. Retain the failed control and the clean rerun separately. Preserve allowlisted fields only.

**Control** · Substitute a stale Boot library in a disposable inventory after dependency resolution. TV1 must reject a graph that disagrees with the packaged runtime.

**Independent check** · Compare the observed facts against each row and include a negative control. Keep assessment clues outside the implementing agent’s inputs.

---

Guided walkthrough only · [Sample PR](outputs/Sample-PR.md)
