# PAY-103 · Expected Evidence

**Filter payment history by debit or credit**  
[Case index](README.md) · LAB 2.0.0 · 13 / 14

### E1 · expected evidence register

**No test results are claimed.** One entry per expected observation. Use the full assertions in [B1](Business-Checks.md) and [T2](Technical-Checks.md) to compare raw output. Record actual results in [a separate evidence record](../../06-verification/Evidence.md). There are 6 business and 6 technical cases. Initial execution state for every row is NOT RUN.

| Check / rule | Unit focus | Required proof and observer |
|---|---|---|
| BV1 / R1 R3 | WU-02, WU-03 | QA compares ordered IDs and totals to the booking table in `credit-pages.json`. |
| BV2 / R1 R3 | WU-02 | Compare response to the debit rows in `debit-list.json`. |
| BV3 / R2 | WU-02, WU-03 | Compare complete baseline and candidate bodies in `legacy-search.json`. |
| BV4 / R3 | WU-02 | QA checks both envelopes in `empty-pages.json`. |
| BV5 / R2 R3 | WU-01 | Compare error fields in `denied-search.json`. |
| BV6 / R4 | WU-03 | QA compares search results, balance delta and outbox origins in `new-booking.json`. |
| TV1 / R2 | WU-01 | Assert decoded parameter cardinality and repository call count in `binding.xml`. |
| TV2 / R3 | WU-02 | Check statement templates and synthetic bind values in `predicate-audit.json`. |
| TV3 / R3 R4 | WU-02 | Assert transaction barriers, IDs and counts in `snapshot.xml`. |
| TV4 / R2 R3 | WU-01 | Assert rejection order in `precedence.xml`. |
| TV5 / R4 | WU-02 | Compare both errors and before/after snapshots in `query-failures.json`. |
| TV6 / R1 R3 | WU-03 | Compare MariaDB plans, counts and migration history in `read-plans.txt`. |

**Provenance** · Bind each artifact to PAY-103 A1, F1, D1, exact candidate, run ID, fixture version, UTC window, producer and protected digest. Retain the failed control and the clean rerun separately. Preserve allowlisted fields only.

**Control** · On an isolated candidate remove only the count query's direction predicate while retaining tenant and account predicates. BV1 must detect total 5 beside the correct E04 and E03 list. TV2 must find the missing CREDIT bind on the count statement.

**Independent check** · Compare the observed facts against each row and include a negative control. Keep assessment clues outside the implementing agent’s inputs.

---

Guided walkthrough only · [Sample PR](outputs/Sample-PR.md)
