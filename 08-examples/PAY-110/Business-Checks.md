# PAY-110 · Business Checks

**Enforce account grants on saved payee lists**  
[Case index](README.md) · LAB 2.0.0 · 10 / 14

### B1 · feature acceptance

**Business objective** · Zero payees disclosed across all denied cases, exactly one masked result for S1 on X and zero for S1 on Z. The first protected read after committed revocation must deny access in the same session.

**Observer scope** · Staff member with current general and account grants. [F1](Feature-Spec.md) governs the business meaning. Use the named synthetic fixture in [T1](Technical-Context.md) if a precondition is defined there. Start each case from clean state unless its own sequence specifies otherwise.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| BV1 / R1 R3 | At T, S1 opens X and Z. | One masked payee PX for X and an empty list for Z, both 200. | PY, PB or false denial. | QA compares response projections to seeded lists in `authorised-lists.json`. |
| BV2 / R1 R3 | S1 opens Y and missing W. S2 opens X. | Three identical 404 ACCOUNT_NOT_FOUND bodies. | List, count or supervisor override. | Compare byte equality and allowlisted headers in `concealed.json`. |
| BV3 / R1 | S4 opens X, then S1 opens X. | Only PB, then only PX. | Result shared between tenants. | QA compares ordered synthetic payee IDs in `tenant-results.csv`. |
| BV4 / R2 | S1 opens X at T−1 ms, T, T+1h−1 ms and T+1h. | 404, 200, 200, 404. | Grace beyond expiry. | Match controlled database time to response status in `validity.csv`. |
| BV5 / R2 R3 | S1 opens X, the fixture revokes the X grant and commits, then S1 refreshes in the same session. | 200 followed by 404. | Reused result after revocation. | Inspect commit order and fresh response in `revocation.json`. |
| BV6 / R4 | S1 reads X and Y. An authorised auditor checks the two decisions. | One ALLOW then one DENY, attributable through opaque references. | Labels or session details in either record. | QA compares decisions and field names in `audit-review.json`. |

**Negative observation** · No data release on dependency failure, even after an earlier allowed read. Keep the observer working for the full relevant window before concluding a side effect was absent.

---

Next · [Technical Checks](Technical-Checks.md)
