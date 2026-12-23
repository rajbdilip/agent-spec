# PAY-110 · Technical Context

**Enforce account grants on saved payee lists**  
[Case index](README.md) · LAB 2.0.0 · 07 / 14

### T1 · engineering facts and limits

Revision `r1` · Entitlement remediation · High risk. A staff member with general payee access can currently view another account's saved payees inside the same tenant. This is a confidentiality incident in the exercise.

**LAB exercise**. The account servicing owner approves who can read, the directory service lead owns delivery, the access control lead reviews the decision boundary and independent security QA owns acceptance. All sign-offs are simulated. No actual access is granted.

Use independent `payee-directory@lab-v1` and the complete relevant decision from `PAYEE-ACCESS@5` below. Follow the [Lab rules](../../06-verification/Delivery.md) and [Patterns](../../04-agent-spec/Patterns.md). Cover the sole list operation, its query and decision audit. Exclude grant administration, identity issuance, payee mutation, historical incident investigation and changes to role definitions.

**Baseline and scope** · In payee-directory@lab-v1 the directory team owns src/main/java/bank/directory/payees/ and src/test/java/bank/directory/payees/. The current tenant-and-account query omits the staff grant. Reuse the verified session, MariaDB primary, reference tokenisation and audit sink. Keep identities, role or grant administration, payee tables and audit policy outside the edit.

**Size** · M because this is a bounded component change with interacting cases. Risk is assessed separately from size.

### Architecture, interfaces, data and failure handling

Apply `JAVA-CLEAN@1` (java-spring-clean-architecture), `HTTP@1` and `SQL-CHANGE@1` for read queries. The directory team owns `src/main/java/bank/directory/payees/` and `src/test/java/bank/directory/payees/`. The current query checks only tenant and account. Replace the list read with one bound MariaDB statement anchored on the tenant account. Require an existing matching grant with `revoked_at` null, start at or before statement time, and end null or later. Join payees by both tenant and account with an outer join to retain authorised empty accounts. Use an existence predicate so two matching grants cannot duplicate payees. Start a fresh committed snapshot per call on the primary. No earlier transaction snapshot, result cache, replica or separate permission precheck for grants.

`GET /v1/accounts/X/payees` by S1 returns 200 `{"items":[{"id":"PX","label":"Supplier •12"}]}` in ascending payee ID order. Return only `code` on errors, respectively `UNAUTHENTICATED`, `FORBIDDEN`, `ACCOUNT_NOT_FOUND` and `ACCESS_UNAVAILABLE` for R3. Set `Cache-Control: no-store` on every response. A database failure or 500 ms query timeout means unavailable.

Use the existing audit sink once per request with a service-generated request ID, UTC time, opaque principal reference or anonymous marker, opaque resource reference, operation and decision (ALLOW, DENY or ERROR). Use existing reference tokenisation. An unacknowledged audit after 200 ms or a sink error suppresses the response body prepared so far and returns 503 with the standard code. Increment the audit failure counter once. Do not retry or assume a missing acknowledgement means no record.

### Harness and delivery boundary

Reproduce BV2 on the pinned fixture. Extend the HTTP and MariaDB harness with a controlled statement clock, commit barrier and delayed audit double. Run every row. Independent QA derives the access matrix from the seed. Omitting the principal condition in an isolated control must fail the S2 case. Stop if the primary, verified identity, tokenisation or durable audit is unavailable. Submit sanitised observations and PR digests under the shared rules. Keep raw captures inside the isolated test process.

**Test context** · [Business fixtures](Business-Checks.md) apply alongside [technical fixtures](Technical-Checks.md). [Shared operations](../../06-verification/Delivery.md) bind the named checks to the lab. Do not infer access to a real application.

---

Next · [Agent Spec](Agent-Spec.md)
