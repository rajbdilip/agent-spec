# PAY-114 · Expected Evidence

**Review and approve a corporate payment in Angular**  
[Case index](README.md) · LAB 2.0.0 · 13 / 14

### E1 · expected evidence register

**No test results are claimed.** One entry per expected observation. Use the full assertions in [B1](Business-Checks.md) and [T2](Technical-Checks.md) to compare raw output. Record actual results in [a separate evidence record](../../06-verification/Evidence.md). There are 5 business and 6 technical cases. Initial execution state for every row is NOT RUN.

| Check / rule | Unit focus | Required proof and observer |
|---|---|---|
| BV1 / R1 R2 R3 | WU-02, WU-04 | Compare both projections, final copy and one ledger approval in `review.json` |
| BV2 / R1 | WU-01, WU-04 | Compare accessible actions, denial tree and journal in `viewers.json` |
| BV3 / R2 R5 | WU-02, WU-04 | Compare focus, live text and cumulative POST counts 0, 0, 1 in `keyboard.json` |
| BV4 / R2 R3 | WU-02, WU-04 | Compare ordered screens, posted versions 7 then 8 and ledger in `amendment.json` |
| BV5 / R3 R4 | WU-03, WU-04 | Compare timed text, calls and single commit in `lost-reply.json` |
| TV1 / R1 | WU-01 | Compare four component states and journal in `decode.xml` |
| TV2 / R2 R3 | WU-02 | Compare route, JSON key set, state and commit count in `single-submit.json` |
| TV3 / R1 R4 | WU-02, WU-03, WU-04 | Compare rendered text, actions and ledger in `revoked.json` |
| TV4 / R3 R4 | WU-03 | Assert state timeline and one POST per trial in `uncertain.json` |
| TV5 / R5 | WU-04 | Compare all state emissions, trees and live events in `isolation.json` |
| TV6 / R5 | WU-04 | Scan marked sinks and compare signed-out tree in `privacy.json` |

**Provenance** · Bind each artifact to PAY-114 A1, F1, D1, exact candidate, run ID, fixture version, UTC window, producer and protected digest. Retain the failed control and the clean rerun separately. Preserve allowlisted fields only.

**Control** · In an isolated candidate accept callbacks by payment reference alone. TV5 forces organisation A’s late P40 read into B’s P40 screen after Birch Parts appears. A single Acorn Tools frame or stale error must fail the state and accessibility history comparison.

**Independent check** · Compare the observed facts against each row and include a negative control. Keep assessment clues outside the implementing agent’s inputs.

---

Guided walkthrough only · [Sample PR](outputs/Sample-PR.md)
