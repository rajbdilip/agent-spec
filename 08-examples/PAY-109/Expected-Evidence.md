# PAY-109 · Expected Evidence

**Extract transfer amount validation without changing decisions**  
[Case index](README.md) · LAB 2.0.0 · 13 / 14

### E1 · expected evidence register

**No test results are claimed.** One entry per expected observation. Use the full assertions in [B1](Business-Checks.md) and [T2](Technical-Checks.md) to compare raw output. Record actual results in [a separate evidence record](../../06-verification/Evidence.md). There are 5 business and 5 technical cases. Initial execution state for every row is NOT RUN.

| Check / rule | Unit focus | Required proof and observer |
|---|---|---|
| BV1 / R1 R3 | WU-01, WU-02, WU-03 | QA compares the six outputs to hand calculations in `minor-units.csv`. |
| BV2 / R2 | WU-01, WU-02, WU-03 | Compare status and payload fields in `ceilings.json`. |
| BV3 / R2 R3 | WU-01, WU-02, WU-03 | QA maps both envelopes back to the decision table in `precision.json`. |
| BV4 / R2 R3 | WU-01, WU-02, WU-03 | Compare the first error per response in `first-failure.csv`. |
| BV5 / R1 R4 | WU-01, WU-03 | Match the response count to audit and database deltas in `side-effects.json`. |
| TV1 / R1 R2 R3 R4 | WU-01, WU-02, WU-03 | Compare canonical JSON and HTTP status per case in `parity.json`. |
| TV2 / R2 R3 | WU-02, WU-03 | Assert domain results and boundary branch in `length.xml`. |
| TV3 / R4 | WU-01, WU-02, WU-03 | Verify call counts and exact error envelopes in `binding-auth.xml`. |
| TV4 / R1 R2 | WU-03 | Compare by synthetic request ordinal in `parallel.json`. |
| TV5 / R1 R4 | WU-03 | Review call sites and exception assertions in `rule-boundary.txt`. |

**Provenance** · Bind each artifact to PAY-109 A1, F1, D1, exact candidate, run ID, fixture version, UTC window, producer and protected digest. Retain the failed control and the clean rerun separately. Preserve allowlisted fields only.

**Control** · Move range validation ahead of precision in an isolated copy. BV3 must reject the new RANGE response for SGD 0.000 on each path. An HTTP-only comparison would miss the changed reason in both channels.

**Independent check** · Compare the observed facts against each row and include a negative control. Keep assessment clues outside the implementing agent’s inputs.

---

Guided walkthrough only · [Sample PR](outputs/Sample-PR.md)
