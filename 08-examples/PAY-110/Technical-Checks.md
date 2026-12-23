# PAY-110 · Technical Checks

**Enforce account grants on saved payee lists**  
[Case index](README.md) · LAB 2.0.0 · 11 / 14

### T2 · technical acceptance

Use [T1](Technical-Context.md) for all environment, interface and data definitions and [B1](Business-Checks.md) for shared fixture values. Keep credentials and customer data out of all artifacts.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| TV1 / R1 R3 | Call X anonymously, as S3, then as S2 with caller-supplied identity headers naming S1. | 401, 403, 404 with exact codes. Only S2 reaches the query. | Trust in supplied identity or role. | Assert trusted principal binding and query counts in `identity.xml`. |
| TV2 / R1 R2 | Add one duplicate active grant on A/X for S1 and a PAYEE_WRITE-only grant on A/Y. Read both. | PX once and 404 for Y. One scoped statement per call. | Second lookup, duplicate or wrong entitlement. | Inspect query shape, result counts and database target in `scope.json`. |
| TV3 / R3 R4 | After one success, independently inject a query exception and a 501 ms delay. | Two 503 responses and two new ERROR audits. | Fallback to prior success or late data. | Check fault clock, bodies and sink receipts in `read-outage.json`. |
| TV4 / R3 R4 | Drop the audit acknowledgement on an allowed read. Advance 201 ms. | 503 ACCESS_UNAVAILABLE, one attempt and one counter increment. | Data release or retry. | Compare transport capture and sink spy in `audit-fault.json`. |
| TV5 / R4 | Run one allow, one denial and one failed read with unique synthetic marker values. | Three distinct audit receipts, all responses no-store, unchanged grant and payee snapshots. | Any sensitive marker hits across telemetry. | Capture only scan counts and decision totals in `privacy-summary.json`. |

**Control that must fail** · In an isolated query omit only the staff-member condition from the grant predicate. S2 then inherits S1’s grant for A/X. BV2 must catch a list in place of ACCOUNT_NOT_FOUND. TV1 also detects the unexpected result for S2 with forged identity headers.

**Final gate** · Rerun against the exact integrated candidate and preserve every attempt. A missing fixture is BLOCKED. No selected tests is NOT RUN.

---

Guided walkthrough only · [Readiness](outputs/Readiness.md)
