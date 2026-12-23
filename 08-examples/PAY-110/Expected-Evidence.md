# PAY-110 · Expected Evidence

**Enforce account grants on saved payee lists**  
[Case index](README.md) · LAB 2.0.0 · 13 / 14

### E1 · expected evidence register

**No test results are claimed.** One entry per expected observation. Use the full assertions in [B1](Business-Checks.md) and [T2](Technical-Checks.md) to compare raw output. Record actual results in [a separate evidence record](../../06-verification/Evidence.md). There are 6 business and 5 technical cases. Initial execution state for every row is NOT RUN.

| Check / rule | Unit focus | Required proof and observer |
|---|---|---|
| BV1 / R1 R3 | WU-02 | QA compares response projections to seeded lists in `authorised-lists.json`. |
| BV2 / R1 R3 | WU-01, WU-02, WU-03, WU-04 | Compare byte equality and allowlisted headers in `concealed.json`. |
| BV3 / R1 | WU-02, WU-04 | QA compares ordered synthetic payee IDs in `tenant-results.csv`. |
| BV4 / R2 | WU-02 | Match controlled database time to response status in `validity.csv`. |
| BV5 / R2 R3 | WU-02, WU-04 | Inspect commit order and fresh response in `revocation.json`. |
| BV6 / R4 | WU-03, WU-04 | QA compares decisions and field names in `audit-review.json`. |
| TV1 / R1 R3 | WU-01, WU-02, WU-04 | Assert trusted principal binding and query counts in `identity.xml`. |
| TV2 / R1 R2 | WU-02 | Inspect query shape, result counts and database target in `scope.json`. |
| TV3 / R3 R4 | WU-03 | Check fault clock, bodies and sink receipts in `read-outage.json`. |
| TV4 / R3 R4 | WU-03, WU-04 | Compare transport capture and sink spy in `audit-fault.json`. |
| TV5 / R4 | WU-03, WU-04 | Capture only scan counts and decision totals in `privacy-summary.json`. |

**Provenance** · Bind each artifact to PAY-110 A1, F1, D1, exact candidate, run ID, fixture version, UTC window, producer and protected digest. Retain the failed control and the clean rerun separately. Preserve allowlisted fields only.

**Control** · In an isolated query omit only the staff-member condition from the grant predicate. S2 then inherits S1’s grant for A/X. BV2 must catch a list in place of ACCOUNT_NOT_FOUND. TV1 also detects the unexpected result for S2 with forged identity headers.

**Independent check** · Compare the observed facts against each row and include a negative control. Keep assessment clues outside the implementing agent’s inputs.

---

Guided walkthrough only · [Sample PR](outputs/Sample-PR.md)
