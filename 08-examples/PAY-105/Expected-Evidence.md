# PAY-105 · Expected Evidence

**Validate an SGD beneficiary before saving**  
[Case index](README.md) · LAB 2.0.0 · 13 / 14

### E1 · expected evidence register

**No test results are claimed.** One entry per expected observation. Use the full assertions in [B1](Business-Checks.md) and [T2](Technical-Checks.md) to compare raw output. Record actual results in [a separate evidence record](../../06-verification/Evidence.md). There are 5 business and 6 technical cases. Initial execution state for every row is NOT RUN.

| Check / rule | Unit focus | Required proof and observer |
|---|---|---|
| BV1 / R1 R2 R3 | WU-01, WU-03 | QA compares result fields and captured comparison equality in `match.json` |
| BV2 / R2 R3 | WU-01, WU-03 | Compare exact response key sets and values in `punctuation.json` |
| BV3 / R3 | WU-03, WU-04 | Compare raw body equality and public content headers in `privacy.json` |
| BV4 / R3 R4 | WU-03 | Compare ordered public outcomes and three client invocations in `freshness.json` |
| BV5 / R1 R5 | WU-04 | Compare before and after repository and publisher counts in `effects.json` |
| TV1 / R1 R4 | WU-02 | Assert filter outcome, counter delta and client count in `auth.xml` |
| TV2 / R2 | WU-01 | Verify client count 2 and ordered codes in `syntax.xml` |
| TV3 / R3 | WU-03 | Assert virtual deadlines and five total calls in `deadline.json` |
| TV4 / R4 | WU-02 | Compare store increments, headers and client dispatch count in `quota.json` |
| TV5 / R4 R5 | WU-02, WU-04 | Check scoped counters and dispatch totals in `isolation.json` |
| TV6 / R5 | WU-04 | Scan captured sinks and retain only counts in `redaction.json` |

**Provenance** · Bind each artifact to PAY-105 A1, F1, D1, exact candidate, run ID, fixture version, UTC window, producer and protected digest. Retain the failed control and the clean rerun separately. Preserve allowlisted fields only.

**Control** · In the isolated mapping send ABSENT as a 404 while leaving DIFFERENT, CLOSED and INELIGIBLE as 200. BV3 must detect the differing status and body across four cases even if ordinary positive and wrong-name tests pass.

**Independent check** · Compare the observed facts against each row and include a negative control. Keep assessment clues outside the implementing agent’s inputs.

---

Guided walkthrough only · [Sample PR](outputs/Sample-PR.md)
