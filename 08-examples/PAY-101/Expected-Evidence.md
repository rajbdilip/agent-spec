# PAY-101 · Expected Evidence

**Show a network-accepted payment as processing**  
[Case index](README.md) · LAB 2.0.0 · 13 / 14

### E1 · expected evidence register

**No test results are claimed.** One entry per expected observation. Use the full assertions in [B1](Business-Checks.md) and [T2](Technical-Checks.md) to compare raw output. Record actual results in [a separate evidence record](../../06-verification/Evidence.md). There are 5 business and 5 technical cases. Initial execution state for every row is NOT RUN.

| Check / rule | Unit focus | Required proof and observer |
|---|---|---|
| BV1 / R1 | WU-01 | QA compares both detail bodies with R1 in `pending-detail.json`. |
| BV2 / R2 | WU-01 | Compare the committed fixture state and fresh status in `settled-detail.json`. |
| BV3 / R2 | WU-01 | QA checks the three observed labels against R2 in `other-states.csv`. |
| BV4 / R3 | WU-01 | Compare error fields and equality in `hidden-payments.json`. |
| BV5 / R4 | WU-01 | Reconcile the fixture snapshot and refresh results in `refresh-summary.json`. |
| TV1 / R1 R2 | WU-01 | Parameterised equality assertion in `mapping.xml`. |
| TV2 / R1 R4 | WU-01 | Compare parsed payloads, headers and contract diff in `response-diff.json`. |
| TV3 / R3 | WU-01 | Assert response shape and query count in `access.xml`. |
| TV4 / R2 R4 | WU-01 | Inspect transaction barriers and statement counts in `commit-order.json`. |
| TV5 / R2 R4 | WU-01 | Assert the error and adapter invocation counts in `read-failure.xml`. |

**Provenance** · Bind each artifact to PAY-101 A1, F1, D1, exact candidate, run ID, fixture version, UTC window, producer and protected digest. Retain the failed control and the clean rerun separately. Preserve allowlisted fields only.

**Control** · Restore the old NET_ACCEPTED mapping on a disposable copy. BV1 and TV1 must both fail, even though the response remains HTTP 200.

**Independent check** · Compare the observed facts against each row and include a negative control. Keep assessment clues outside the implementing agent’s inputs.

---

Guided walkthrough only · [Sample PR](outputs/Sample-PR.md)
