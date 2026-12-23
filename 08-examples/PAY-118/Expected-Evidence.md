# PAY-118 · Expected Evidence

**Process IBM MQ return notices without duplicate investigations**  
[Case index](README.md) · LAB 2.0.0 · 13 / 14

### E1 · expected evidence register

**No test results are claimed.** One entry per expected observation. Use the full assertions in [B1](Business-Checks.md) and [T2](Technical-Checks.md) to compare raw output. Record actual results in [a separate evidence record](../../06-verification/Evidence.md). There are 5 business and 7 technical cases. Initial execution state for every row is NOT RUN.

| Check / rule | Unit focus | Required proof and observer |
|---|---|---|
| BV1 / R1 | WU-02, WU-03, WU-06 | Sum desk export and inspect payment spy in `distinct.csv` |
| BV2 / R2 | WU-01, WU-03, WU-06 | Compare desk IDs and status history in `closed.json` |
| BV3 / R2 R3 | WU-03, WU-04, WU-06 | Verify case and inbox contain M1 at 1250 while independent CONFLICT decode preserves M2 at 1251, both RT7001 in `changed.json` |
| BV4 / R1 R3 | WU-02, WU-04, WU-06 | Inspect desk and restricted review timeline in `invalid.json` |
| BV5 / R4 | WU-05, WU-06 | Compare desk, broker and storage counters in `exhausted.json` |
| TV1 / R1 R2 | WU-03, WU-06 | Capture claim barriers, key plan and primary join in `race.csv` |
| TV2 / R1 R4 | WU-01, WU-03, WU-05, WU-06 | Compare resolved broker state and primary snapshots in `crash.json` |
| TV3 / R2 R4 | WU-05, WU-06 | Join decoded review to committed register and trace in `ambiguous.json` |
| TV4 / R3 R4 | WU-04, WU-06 | Assert gate, get count and exact restored bytes in `blocked.json` |
| TV5 / R3 R4 | WU-04, WU-05, WU-06 | Inspect both queues and transaction outcome in `move.json` |
| TV6 / R1 R3 | WU-02, WU-04, WU-06 | Verify decoded bytes, exact fields, register and log scan in `wire.json` |
| TV7 / R2 R4 | WU-05, WU-06 | Compare gate and broker outcome to case history in `ack.json` |

**Provenance** · Bind each artifact to PAY-118 A1, F1, D1, exact candidate, run ID, fixture version, UTC window, producer and protected digest. Retain the failed control and the clean rerun separately. Preserve allowlisted fields only.

**Control** · In an isolated TV2 consumer commit the MQ get before the inbox insert and kill the worker just after that insert. Rollback leaves zero input messages and no case. TV2 must reject the missing input before restart.

**Independent check** · Compare the observed facts against each row and include a negative control. Keep assessment clues outside the implementing agent’s inputs.

---

Guided walkthrough only · [Sample PR](outputs/Sample-PR.md)
