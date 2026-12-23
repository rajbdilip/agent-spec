# PAY-111 · Business Checks

**Reduce transaction search latency on high-volume accounts**  
[Case index](README.md) · LAB 2.0.0 · 10 / 14

### B1 · feature acceptance

**Business objective** · Each candidate trial must achieve p95 at most 150 ms and p99 at most 300 ms per search class, with C p95 at most 75% of its paired baseline. Require all 60,000 correct reads and 12,000 unique bookings per trial.

**Observer scope** · Reconciler authorised for the account and service operator monitoring writes. [F1](Feature-Spec.md) governs the business meaning. Use the named synthetic fixture in [T1](Technical-Context.md) if a precondition is defined there. Start each case from clean state unless its own sequence specifies otherwise.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| BV1 / R1 | U searches H for November with limit 3. | IDs 2592000, 2591999, 2591998 at 23:59:50 UTC on November 30. Cents 100, 199, 198. | Decoy or reordered tie. | QA compares fields to the seed in `newest.json`. |
| BV2 / R1 R2 | Walk November 1 on H with limit 37 until the cursor is null. | Exactly 86400 IDs from 86400 down to 1. | November 2 row, gap or repeat. | Compare ordered sequence digest and distinct count in `day-walk.json`. |
| BV3 / R2 | After BV1's first page commit H ID 10000000 at November 30 23:59:59 UTC for 250 cents. Continue, then refresh. | Continuation starts at 2591997. Fresh page starts at 10000000. | Repeated boundary row or stale first page. | Check the two page prefixes in `freshness.json`. |
| BV4 / R3 | U searches E, D and missing Z, then H during a database timeout. | Empty items with null cursor, 404, 404, 503 respectively. | Inaccessible data or false empty success. | Compare bodies to the contract in `availability.json`. |
| BV5 / R1 R4 | During each candidate trial, U requests the sparse account C. | Each of 6000 results starts with ID 9025920 and contains 50 rows. At least 5700 arrive within 150 ms. | Empty fallback or reduced page size. | QA compares customer-visible page sizes, first IDs and elapsed times in `sparse-pages.csv`. |

**Negative observation** · Compare correctness and latency per search class and measure booking delay concurrently. Keep the observer working for the full relevant window before concluding a side effect was absent.

---

Next · [Technical Checks](Technical-Checks.md)
