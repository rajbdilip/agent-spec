# CN-9 · Frozen exercise input for generation and review

The examples and decisions below are synthetic LAB facts only. Do not edit code, publish or grant authority.

## Feature F1 · independent peer FEATURE READY for this lab

Product owner is Directory Operations. Policy OwnerView@4 §3 governs all active payees for one signed-in tenant and subject. The issue is disclosure through a tenant-wide aggregate. No UI, contract, permission or data-lifecycle changes. The objective is zero other-owner contributions. Customer report and authorised support can see counts, never payee names in the response.

- R1 Count only ACTIVE records with matching authenticated tenant and subject. Empty result is the number zero.
- R2 Require a valid identity and payee.read before any query. On denial or storage outage do not expose data.
- R3 No beneficiary mutation, caching or disclosure of individual identities.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
|---|---|---|---|---|
| BV1 / R1 R3 | A/U opens the count then A/Z opens it | 2 and 0 respectively | Names or residual A/U count | Support compares the seeded IDs against two responses in counts.json |
| BV2 / R2 R3 | Guest, unentitled A/U and entitled A/U with storage down, separately | Sign-in required, forbidden and unavailable | Permission bypass, zero on outage or personal information | Access and response matrix in failures.json |

## Engineering facts T1

Directory@lab-v1. Java 21 Spring Boot with JAVA-CLEAN@1 and HTTP@1. Only the count read adapter and tests in the matching count module are editable. Existing middleware authenticates, rejects missing permissions before any query and supplies tenant and subject. The current query filters tenant alone. MariaDB payee table columns are id, tenant, owner, status and name. Existing GET /v1/beneficiaries/count returns 200 with only integer count or empty 401, 403 and 503 errors in that precedence. Existing platform query timeout is two seconds. No schema or permission changes. No-store on every response.

CountIT@1 can seed IDs 1 and 2 active for A/U, 3 archived for A/U, 4 active for A/V and 5 active for B/U. No other rows. It can simulate a timeout, count queries, compare IDs, verify no writes and inject a broken count result. Independent QA controls the observer. Registry 1 and DEL-1 govern lab operations. Operations disables the endpoint on any discrepancy and checks prior exposure. TFO plan approval is pending. No PR or execution authority.
