# PAY-103 · Technical Checks

**Filter payment history by debit or credit**  
[Case index](README.md) · LAB 2.0.0 · 11 / 14

### T2 · technical acceptance

Use [T1](Technical-Context.md) for all environment, interface and data definitions and [B1](Business-Checks.md) for shared fixture values. Keep credentials and customer data out of all artifacts.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| TV1 / R2 | Send blank, space-padded CREDIT, lower-case, BOTH, comma pair, repeated CREDIT and mixed repeats for A. | Seven 400 INVALID_DIRECTION results. | Any entry queries. | Assert decoded parameter cardinality and repository call count in `binding.xml`. |
| TV2 / R3 | Replay BV1 page 0 with both decoy accounts present. | Both SQL operations use T1, A and CREDIT. List offset 0, limit 2. | Interpolation, post-page filtering or unscoped count. | Check statement templates and synthetic bind values in `predicate-audit.json`. |
| TV3 / R3 R4 | Search A for CREDIT with size 20. After the count, independently commit E08 at 10:07 UTC for T1 A as CREDIT. Complete the search and repeat. | First snapshot yields 3 credits, next yields 4 led by E08. | Mixed snapshot or write by search. | Assert transaction barriers, IDs and counts in `snapshot.xml`. |
| TV4 / R2 R3 | Request A anonymously, then as U1 with size 0 and direction BOTH. | 401 UNAUTHENTICATED, then 400 INVALID_PAGE. | Payment query or direction error. | Assert rejection order in `precedence.xml`. |
| TV5 / R4 | Fail count and list separately on otherwise valid calls. | Two 503 HISTORY_UNAVAILABLE responses. | Partial result or new booking, balance change or outbox entry. | Compare both errors and before/after snapshots in `query-failures.json`. |
| TV6 / R1 R3 | Add 10000 unique CREDIT entries to T2/A, refresh statistics and inspect both T1/A queries with CREDIT and without a filter. | All four plans restrict by the existing tenant/account index. Totals remain 3 and 5. | Full-table read or schema change. | Compare MariaDB plans, counts and migration history in `read-plans.txt`. |

**Control that must fail** · On an isolated candidate remove only the count query's direction predicate while retaining tenant and account predicates. BV1 must detect total 5 beside the correct E04 and E03 list. TV2 must find the missing CREDIT bind on the count statement.

**Final gate** · Rerun against the exact integrated candidate and preserve every attempt. A missing fixture is BLOCKED. No selected tests is NOT RUN.

---

Guided walkthrough only · [Readiness](outputs/Readiness.md)
