# PAY-106 · Expected Evidence

**Build a daily payment limit service from scratch**  
[Case index](README.md) · LAB 2.0.0 · 13 / 14

### E1 · expected evidence register

**No test results are claimed.** One entry per expected observation. Use the full assertions in [B1](Business-Checks.md) and [T2](Technical-Checks.md) to compare raw output. Record actual results in [a separate evidence record](../../06-verification/Evidence.md). There are 6 business and 7 technical cases. Initial execution state for every row is NOT RUN.

| Check / rule | Unit focus | Required proof and observer |
|---|---|---|
| BV1 / R1 R2 | WU-03, WU-04, WU-08 | QA compares both GET bodies in `snapshot.json` |
| BV2 / R2 | WU-03, WU-04, WU-08 | Compare timed GETs in `cooling.json` |
| BV3 / R2 R3 | WU-03, WU-04, WU-08 | Inspect policy snapshots and P1 state in `freeze.json` |
| BV4 / R1 R3 | WU-05, WU-08 | Reconcile responses with GET in `pool.json` |
| BV5 / R3 R4 | WU-06, WU-08 | Check dated decisions and daily sums in `midnight.json` |
| BV6 / R4 R5 | WU-06, WU-07, WU-08 | Compare simulator dispatch clock and state in `uncertainty.json` |
| TV1 / R3 | WU-05, WU-08 | Count rows, sum and audits in `race.json` |
| TV2 / R2 R5 | WU-04, WU-08 | Assert revision 1 and single receipt and audit in `revision.xml` |
| TV3 / R3 R4 | WU-05, WU-06, WU-08 | Assert three committed decision audits and state sequence in `finality.json` |
| TV4 / R1 R5 | WU-01, WU-04, WU-07, WU-08 | Assert HTTP vector and empty tables in `access.xml` |
| TV5 / R1 R5 | WU-02, WU-05, WU-07, WU-08 | Query committed owner totals in `rollback.json` |
| TV6 / R4 R5 | WU-01, WU-02, WU-06, WU-07, WU-08 | Check migration history, probes, metrics and log scan in `recovery.json` |
| TV7 / R1 R2 R5 | WU-03, WU-04, WU-08 | Compare responses, applied cap and proof ages in `bounds.json` |

**Provenance** · Bind each artifact to PAY-106 A1, F1, D1, exact candidate, run ID, fixture version, UTC window, producer and protected digest. Retain the failed control and the clean rerun separately. Preserve allowlisted fields only.

**Control** · Force a lost update by letting 20 attempts read one snapshot without locking. TV1 must reject more than three successful 30000-cent reservations against 100000.

**Independent check** · Compare the observed facts against each row and include a negative control. Keep assessment clues outside the implementing agent’s inputs.

---

Guided walkthrough only · [Sample PR](outputs/Sample-PR.md)
