# PAY-113 · Expected Evidence

**Show the bank trace on a completed transfer receipt**  
[Case index](README.md) · LAB 2.0.0 · 13 / 14

### E1 · expected evidence register

**No test results are claimed.** One entry per expected observation. Use the full assertions in [B1](Business-Checks.md) and [T2](Technical-Checks.md) to compare raw output. Record actual results in [a separate evidence record](../../06-verification/Evidence.md). There are 5 business and 5 technical cases. Initial execution state for every row is NOT RUN.

| Check / rule | Unit focus | Required proof and observer |
|---|---|---|
| BV1 / R1 | WU-01, WU-05, WU-06 | Compare accessibility tree to Core seed per open, `journey-success.json` |
| BV2 / R2 | WU-02, WU-03, WU-06 | Assert visible fields and Core ingress count, `eligibility.json` |
| BV3 / R2 | WU-05, WU-06 | Compare ordered screen snapshots and request counts, `owners.json` |
| BV4 / R3 | WU-02, WU-03, WU-06 | Assert four screen trees after all callbacks, `fallback.json` |
| BV5 / R3, R4 | WU-04, WU-06, WU-07 | Assert ordered render history, `disable.json` |
| TV1 / R1, R4 | WU-01, WU-06 | Compare wire key sets, screen trees and spans by version, `matrix.json` |
| TV2 / R2 | WU-02, WU-04, WU-06 | Assert status, payload length and ingress counts, `access.json` |
| TV3 / R3 | WU-03, WU-06 | Compare monotonic spans and UI emissions, `boundary.json` |
| TV4 / R2, R4 | WU-05, WU-06 | Join by opaque test nonce, inspect DB snapshots and sink scans, `isolation.json` |
| TV5 / R3, R4 | WU-04, WU-06, WU-07 | Assert normalized JSON and no-store on every hop, `resilience.json` |

**Provenance** · Bind each artifact to PAY-113 A1, F1, D1, exact candidate, run ID, fixture version, UTC window, producer and protected digest. Retain the failed control and the clean rerun separately. Preserve allowlisted fields only.

**Control** · Replay a successful response belonging to the prior sender after changing sessions. BV3 and TV4 must detect disclosure or mispairing.

**Independent check** · Compare the observed facts against each row and include a negative control. Keep assessment clues outside the implementing agent’s inputs.

---

Guided walkthrough only · [Sample PR](outputs/Sample-PR.md)
