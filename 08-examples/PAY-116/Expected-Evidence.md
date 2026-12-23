# PAY-116 · Expected Evidence

**Confirm an Android payment and recover a lost result**  
[Case index](README.md) · LAB 2.0.0 · 13 / 14

### E1 · expected evidence register

**No test results are claimed.** One entry per expected observation. Use the full assertions in [B1](Business-Checks.md) and [T2](Technical-Checks.md) to compare raw output. Record actual results in [a separate evidence record](../../06-verification/Evidence.md). There are 6 business and 8 technical cases. Initial execution state for every row is NOT RUN.

| Check / rule | Unit focus | Required proof and observer |
|---|---|---|
| BV1 / R1 R2 R3 | WU-01, WU-03, WU-05 | Compare the rendered values to the independent committed service record for T1/U1/A/Q70. Assert one instruction with amount 12505, fee 25 and total debit 12530 cents in `amounts.json` |
| BV2 / R2 | WU-02, WU-03 | Inspect action tree, store and request journal in `cancel.json` |
| BV3 / R3 R4 | WU-04, WU-05 | Compare timed screens and request counts in `lost.json` |
| BV4 / R3 R4 | WU-04, WU-05 | Compare service states, slot and button history in `expired.json` |
| BV5 / R3 R4 R5 | WU-04, WU-05 | Inspect navigation, slot and server journal in `restart.json` |
| BV6 / R1 R3 | WU-01, WU-03, WU-05 | Record scroll bounds, speech order and zero admissions in `talkback.txt` |
| TV1 / R1 | WU-01 | Compare decoded view states and broker counts in `decode.json` |
| TV2 / R2 R3 | WU-03, WU-05 | Order broker, storage and service events in `rotation.json` |
| TV3 / R2 R4 | WU-02, WU-04, WU-05 | Inspect process barriers, reopened store and journal in `durability.json` |
| TV4 / R3 R4 | WU-04 | Compare response times, slot and one POST per trial in `uncertain.json` |
| TV5 / R4 R5 | WU-02, WU-04, WU-05 | Join principal-scoped requests to state history in `ownership.json` |
| TV6 / R2 R5 | WU-03, WU-05 | Compare timed broker, transport and model traces in `stale.json` |
| TV7 / R4 R5 | WU-03, WU-04 | Inspect cleared trees, sink scans and scoped store in `denied.json` |
| TV8 / R2 R3 R4 | WU-02, WU-04 | Compare broker, reopened slot and transport journal in `local-failures.json` |

**Provenance** · Bind each artifact to PAY-116 A1, F1, D1, exact candidate, run ID, fixture version, UTC window, producer and protected digest. Retain the failed control and the clean rerun separately. Preserve allowlisted fields only.

**Control** · In an isolated build make a recovered READY response clear the protected reference and display Confirm. BV4 must detect the enabled action immediately after the first check. TV3 must detect loss of the reservation before bank expiry even when the customer never taps Confirm again.

**Independent check** · Compare the observed facts against each row and include a negative control. Keep assessment clues outside the implementing agent’s inputs.

---

Guided walkthrough only · [Sample PR](outputs/Sample-PR.md)
