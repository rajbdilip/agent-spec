# PAY-110 · Agent Spec

**Enforce account grants on saved payee lists**  
[Case index](README.md) · LAB 2.0.0 · 08 / 14

### A1 · single assignment entry point · M

Revision `r1` · Entitlement remediation · High risk. A staff member with general payee access can currently view another account's saved payees inside the same tenant. This is a confidentiality incident in the exercise.

**LAB exercise**. The account servicing owner approves who can read, the directory service lead owns delivery, the access control lead reviews the decision boundary and independent security QA owns acceptance. All sign-offs are simulated. No actual access is granted.

Use independent `payee-directory@lab-v1` and the complete relevant decision from `PAYEE-ACCESS@5` below. Follow the [Lab rules](../../06-verification/Delivery.md) and [Patterns](../../04-agent-spec/Patterns.md). Cover the sole list operation, its query and decision audit. Exclude grant administration, identity issuance, payee mutation, historical incident investigation and changes to role definitions.

**Goal** · Zero payees disclosed across all denied cases, exactly one masked result for S1 on X and zero for S1 on Z. The first protected read after committed revocation must deny access in the same session.

**Authoritative behaviour** · [Feature Spec F1](Feature-Spec.md) and [business checks B1](Business-Checks.md) in this case, fixed to kit 2.0.0. Resolve the named rule, fixture and authority versions before editing. This file and its named annexes comprise A1. Underlying exercise references retain their original identifiers. An inaccessible required source is a hold.

**Scope** · In payee-directory@lab-v1 the directory team owns src/main/java/bank/directory/payees/ and src/test/java/bank/directory/payees/. The current tenant-and-account query omits the staff grant. Reuse the verified session, MariaDB primary, reference tokenisation and audit sink. Keep identities, role or grant administration, payee tables and audit policy outside the edit.

**Harm to prevent** · A supervisor without an account grant could export a supplier list or infer that a customer account exists. A response returned before the audit is acknowledged could also leave the disclosure untraceable.

### Technical plan

Apply `JAVA-CLEAN@1` (java-spring-clean-architecture), `HTTP@1` and `SQL-CHANGE@1` for read queries. The directory team owns `src/main/java/bank/directory/payees/` and `src/test/java/bank/directory/payees/`. The current query checks only tenant and account. Replace the list read with one bound MariaDB statement anchored on the tenant account. Require an existing matching grant with `revoked_at` null, start at or before statement time, and end null or later. Join payees by both tenant and account with an outer join to retain authorised empty accounts. Use an existence predicate so two matching grants cannot duplicate payees. Start a fresh committed snapshot per call on the primary. No earlier transaction snapshot, result cache, replica or separate permission precheck for grants.

`GET /v1/accounts/X/payees` by S1 returns 200 `{"items":[{"id":"PX","label":"Supplier •12"}]}` in ascending payee ID order. Return only `code` on errors, respectively `UNAUTHENTICATED`, `FORBIDDEN`, `ACCOUNT_NOT_FOUND` and `ACCESS_UNAVAILABLE` for R3. Set `Cache-Control: no-store` on every response. A database failure or 500 ms query timeout means unavailable.

Use the existing audit sink once per request with a service-generated request ID, UTC time, opaque principal reference or anonymous marker, opaque resource reference, operation and decision (ALLOW, DENY or ERROR). Use existing reference tokenisation. An unacknowledged audit after 200 ms or a sink error suppresses the response body prepared so far and returns 503 with the standard code. Increment the audit failure counter once. Do not retry or assume a missing acknowledgement means no record.

### Work assignments and acceptance trace

Read [the work units and dependencies](Work-Units.md). Keep these steps within the confirmed owner and path boundaries. The TFO coordinates the integrated result.

| Rule | Business cases | Technical cases | Units carrying rule |
|---|---|---|---|
| R1 | BV1, BV2, BV3 | TV1, TV2 | WU-01, WU-02, WU-03, WU-04 |
| R2 | BV4, BV5 | TV2 | WU-02, WU-04 |
| R3 | BV1, BV2, BV5 | TV1, TV3, TV4 | WU-01, WU-02, WU-03, WU-04 |
| R4 | BV6 | TV3, TV4, TV5 | WU-03, WU-04 |

[Business verification B1](Business-Checks.md) · [technical verification T2](Technical-Checks.md) · [expected artifacts](Expected-Evidence.md). Check the exact expected outputs and forbidden effects in the linked rows.

### Execution limits and proof

Reproduce BV2 on the pinned fixture. Extend the HTTP and MariaDB harness with a controlled statement clock, commit barrier and delayed audit double. Run every row. Independent QA derives the access matrix from the seed. Omitting the principal condition in an isolated control must fail the S2 case. Stop if the primary, verified identity, tokenisation or durable audit is unavailable. Submit sanitised observations and PR digests under the shared rules. Keep raw captures inside the isolated test process.

**Independent challenge** · In an isolated query omit only the staff-member condition from the grant predicate. S2 then inherits S1’s grant for A/X. BV2 must catch a list in place of ACCOUNT_NOT_FOUND. TV1 also detects the unexpected result for S2 with forged identity headers.

**Action ceiling** · PLAN ONLY for this lab. Before live use the Engineer must bind the repository instructions, operation registry, exact plan and controlled action grant under [the delivery rules](../../06-verification/Delivery.md). A separately authorised fork, commit, push, draft PR or bounded CI repair never grants merge or deployment. Recheck base, assignment and candidate at each checkpoint.

### Rollout, rollback and handoff

Keep the vulnerable route closed to ordinary lab users until all replicas run the candidate. Security QA repeats BV2 and BV5 per replica. One unauthorised result or unaudited release closes the route immediately. Revert only behind the closed route, reconcile uncertain audit receipts by request ID and retain incident evidence. No grant repair is authorised. The fix cannot recall earlier disclosures. The servicing and access control owners decide reopening and separately assess prior exposure.

**Definition of done** · Every affected unit has its exit evidence. The exact final candidate passes every B1 and T2 row, applicable build and scan checks, independent QA and protected integration. No unexplained skip, stale approval or unowned residual harm. Write a review summary with current evidence links and a disposition for each remaining risk. An authorised human decides whether to merge.

---

Next · [Work Units](Work-Units.md)
