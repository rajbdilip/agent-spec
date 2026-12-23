# PAY-102 · Expected Evidence

**Prevent duplicate payment instructions on simultaneous retry**  
[Case index](README.md) · LAB 2.0.0 · 13 / 14

### E1 · expected evidence register

**No test results are claimed.** One entry per expected observation. Use the full assertions in [B1](Business-Checks.md) and [T2](Technical-Checks.md) to compare raw output. Record actual results in [a separate evidence record](../../06-verification/Evidence.md). There are 5 business and 11 technical cases. Initial execution state for every row is NOT RUN.

| Check / rule | Unit focus | Required proof and observer |
|---|---|---|
| BV1 / R1 | WU-01, WU-05 | Compare staff export to receipt in `lost-response.json`. |
| BV2 / R2 | WU-04, WU-05 | Compare before and after staff totals and error in `conflict.json`. |
| BV3 / R3 | WU-05 | Independent journal count and sum in `two-keys.csv`. |
| BV4 / R4 | WU-03, WU-05 | Timeline with staff counts in `outage.json`. |
| BV5 / R1 R3 R5 | WU-02, WU-04, WU-05 | Compare receipt, denied body and journal in `retained.json`. |
| TV1 / R1 | WU-01, WU-03, WU-05 | Barrier log plus primary join and orphan scan for each run in `race.csv`. |
| TV2 / R2 | WU-04, WU-05 | Correlate receipt and committed transfer with accepted request in `collision.json`. |
| TV3 / R4 | WU-03, WU-05 | Fault marker, committed snapshots and reply timeline in `faults.json`. |
| TV4 / R3 | WU-03, WU-05 | Tenant-scoped join in `isolation.csv`. |
| TV5 / R1 R5 | WU-02, WU-03, WU-05 | Response matrix, counts and canary scan in `bounds.json`. |
| TV6 / R1 R4 | WU-04, WU-05 | Lock budget and clock trace, primary read and broker spy in `timeout.json`. |
| TV7 / R2 R5 | WU-04, WU-05 | State snapshots and approved log probe in `eligibility.json`. |
| TV8 / R2 R5 | WU-04, WU-05 | Snapshot comparison and alert capture in `invalid-collision.json`. |
| TV9 / R1 R3 R5 | WU-02, WU-05 | Inspect denied bodies and primary counts in `revoked.json`. |
| TV10 / R1 R3 R5 | WU-02, WU-05 | Access, eligibility invocation counter and payload comparison in `permission.json`. |
| TV11 / R1 R4 | WU-03, WU-05 | Independent dependency report and control in `edges.xml`. |

**Provenance** · Bind each artifact to PAY-102 A1, F1, D1, exact candidate, run ID, fixture version, UTC window, producer and protected digest. Retain the failed control and the clean rerun separately. Preserve allowlisted fields only.

**Control** · Insert a second, orphaned transfer in an isolated post-state without changing the receipt. TV1 must reject the counts and orphan scan.

**Independent check** · Compare the observed facts against each row and include a negative control. Keep assessment clues outside the implementing agent’s inputs.

---

Guided walkthrough only · [Sample PR](outputs/Sample-PR.md)
