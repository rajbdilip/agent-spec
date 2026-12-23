# PAY-108 · Expected Evidence

**Partition transaction history without losing global uniqueness**  
[Case index](README.md) · LAB 2.0.0 · 13 / 14

### E1 · expected evidence register

**No test results are claimed.** One entry per expected observation. Use the full assertions in [B1](Business-Checks.md) and [T2](Technical-Checks.md) to compare raw output. Record actual results in [a separate evidence record](../../06-verification/Evidence.md). There are 5 business and 6 technical cases. Initial execution state for every row is NOT RUN.

| Check / rule | Unit focus | Required proof and observer |
|---|---|---|
| BV1 / R1 R3 | WU-01, WU-05 | QA compares IDs and signed sums in `calendar.csv` |
| BV2 / R3 | WU-01, WU-05 | Compare ordered pages and next cursor presence in `cursor.json` |
| BV3 / R2 | WU-03, WU-06 | Compare public outcomes and tenant counts in `references.json` |
| BV4 / R3 | WU-01, WU-05 | Compare with missing-detail response in `isolation.json` |
| BV5 / R1 R4 | WU-06 | Reconcile statement sums, event delta 1 and ledger delta 0 in `revert.json` |
| TV1 / R1 R4 | WU-04, WU-06 | Inspect checkpoint, bidirectional differences and event spy in `resume.json` |
| TV2 / R1 R4 | WU-04, WU-06 | Compare consistent snapshots and both late keys in `overlap.csv` |
| TV3 / R2 | WU-02, WU-03, WU-06 | Count rows by ID across partitions in `uniqueness.xml` |
| TV4 / R4 | WU-03, WU-06 | Inspect committed counts and event IDs in `fault.json` |
| TV5 / R1 R4 | WU-05, WU-06 | Inspect field comparison and gate outcome in `drift.json` |
| TV6 / R3 | WU-02, WU-05, WU-06 | Compare plan partition sets in `pruning.json` |

**Provenance** · Bind each artifact to PAY-108 A1, F1, D1, exact candidate, run ID, fixture version, UTC window, producer and protected digest. Retain the failed control and the clean rerun separately. Preserve allowlisted fields only.

**Control** · Introduce +1 and −1 cent drift on distinct copied rows in the isolated snapshot. TV5 must find both mismatches and refuse the switch.

**Independent check** · Compare the observed facts against each row and include a negative control. Keep assessment clues outside the implementing agent’s inputs.

---

Guided walkthrough only · [Sample PR](outputs/Sample-PR.md)
