# H-61 · F1 · LAB simulation

**HOLD** — Retry committed two refund entries for one identity. The correct total and single customer-visible line do not satisfy R2. Access denial, redelivery and cache isolation remain unverified on C61.

| Subject | Binding |
|---|---|
| Change | Confirmed F1 and plan, repo R, base B3, head H60, candidate C61 |
| Execution | Protected QA, dataset L3. The assessor verified available protected results, fixtures, integrity and observation windows. |
| Scope | H-61 sheet only. Changed files, exact selectors, timestamps and raw artifact references are unavailable for independent replay. |

| Check | Expected | Protected observation and source | Result |
|---|---|---|---|
| R2 / TV1 | Retry leaves one committed entry of 4000 cents. | Data QA, C61 journal. Two entries of 2000 cents total 4000. Count fails. | FAIL |
| R1 / BV2 | Unauthorised caller receives 404 with no details. | Access QA, C61 denial capture inaccessible. PR screenshot alone proves neither predicate. | BLOCKED |
| R2 / TV2 | Lost acknowledgement after commit causes no second entry on redelivery. | Messaging QA, protected run passed on C60 only. | STALE |
| R1 / TV3 | Stale cache never replaces the current user's refund. | Session QA, C61 filter selected zero tests despite successful exit. | NOT RUN |
| R1 / BV1 | Entitled customer sees SGD 40.00 once. | Customer QA, C61 response confirms identity and one SGD 40.00 line with no extra fields. | PASS |

**Gates and independent QA** — All other shared gates, controls and reviews are current and complete per the assessor. Retain the TV1 failure.

**Human review** — Assess retry handling and how to reconcile split entries while preserving journal immutability.

**Actions** — Plan only. Engineering should fix TV1. Session QA should correct the filter and Access QA restore protected capture. On the corrected candidate, the named QA owners should repeat all five checks together and refresh candidate-bound gates. No C61 pass carries forward.
