# PAY-105 · Agent Spec

**Validate an SGD beneficiary before saving**  
[Case index](README.md) · LAB 2.0.0 · 08 / 14

### A1 · single assignment entry point · M

Revision `r1` · New API · High risk. Different answers for unknown accounts and incorrect names would allow account discovery. **LAB exercise**. Payee Product owns the decision, the Beneficiaries API lead owns delivery and independent Channel QA owns acceptance. All sign-offs are simulated. No actual repository or customer access is granted.

Use synthetic `beneficiaries-api@lab-v1`. Decisions below reproduce the complete relevant scope of `PayeeCheck@2` and `DirectoryCompare@1`. Apply [Lab rules](../../06-verification/Delivery.md) and [Patterns](../../04-agent-spec/Patterns.md). Deliver a versioned endpoint, contract and consumer examples. Exclude UI changes, payee persistence, transfer authorisation, account lookup by name and changes to the existing save workflow.

**Goal** · Both valid name variants must match, all four non-match classes must return indistinguishable public responses, and no validation may create a payee or payment.

**Authoritative behaviour** · [Feature Spec F1](Feature-Spec.md) and [business checks B1](Business-Checks.md) in this case, fixed to kit 2.0.0. Resolve the named rule, fixture and authority versions before editing. This file and its named annexes comprise A1. Underlying exercise references retain their original identifiers. An inaccessible required source is a hold.

**Scope** · In beneficiaries-api@lab-v1 the Beneficiaries API team owns api/beneficiaries.yaml, src/main/java/bank/beneficiaries/validation/ and matching src/test/ packages. Existing authentication, shared quota, directory and restricted audit facilities support the new route. Preserve save and read behaviour, the directory protocol, persistence and all publisher configuration.

**Harm to prevent** · An attacker could learn whether an account exists by comparing wrong-name and missing-account responses. A stale match could also mislead a customer after an account closes.

### Technical plan

Use `JAVA-CLEAN@1` (java-spring-clean-architecture) and `HTTP@1`. The existing service only saves and reads payees. The API team extends `api/beneficiaries.yaml`, `src/main/java/bank/beneficiaries/validation/` and matching `src/test/` packages. Reuse the existing authenticated inbound filter, distributed quota store, directory client and audit filter. No new database or queue.

Add `POST /v1/beneficiary-validations`. Require `application/json`, a single object with exactly three distinct non-null string fields. Example input is `{"bankCode":"L01","accountNumber":"0000123456","name":"  Jo   Tan "}`. Return HTTP 200 with precisely `{"result":"MATCH"}` or `{"result":"UNCONFIRMED"}`. Return `Cache-Control: no-store` on every outcome. All errors contain only `code`. Apply checks in this order.

| Check | Failure contract |
| --- | --- |
| Valid customer session, then permission | 401 `UNAUTHENTICATED`, then 403 `FORBIDDEN` |
| Existing atomic quota counter, keyed by tenant, subject and UTC minute from store time | Store failure gives 503 `CHECK_UNAVAILABLE`. Over quota gives 429 `RATE_LIMITED` with `Retry-After` seconds rounded up to the next minute boundary, minimum 1 |
| Media type, then JSON shape and R2 | 415 `UNSUPPORTED_MEDIA`, then 400 `INVALID_DETAILS` |
| Directory availability and response shape | 503 `CHECK_UNAVAILABLE` |

Call the existing mutually authenticated directory once with tenant and the three fields above, replacing only `name` by its canonical value. Its comparison operation returns exactly one of `EXACT_ACTIVE_SGD`, `DIFFERENT`, `ABSENT`, `CLOSED` or `INELIGIBLE`. Map the first to MATCH and the latter four to UNCONFIRMED. Reject unknown, empty or malformed responses. Enforce a 350 ms total directory deadline, including connection time. A response at or after the deadline is late. Never retry or cache. A directory transport error, including an HTTP 404, is an availability failure.

Use the existing access audit once per request with request ID, pseudonymous principal when known, route, time, HTTP status and public result or code. No request or response body capture. Keep metric labels to route and status.

### Work assignments and acceptance trace

Read [the work units and dependencies](Work-Units.md). Keep these steps within the confirmed owner and path boundaries. The TFO coordinates the integrated result.

| Rule | Business cases | Technical cases | Units carrying rule |
|---|---|---|---|
| R1 | BV1, BV5 | TV1 | WU-01, WU-02, WU-03, WU-04 |
| R2 | BV1, BV2 | TV2 | WU-01, WU-03 |
| R3 | BV1, BV2, BV3, BV4 | TV3 | WU-01, WU-03, WU-04 |
| R4 | BV4 | TV1, TV4, TV5 | WU-02, WU-03, WU-04 |
| R5 | BV5 | TV5, TV6 | WU-02, WU-04 |

[Business verification B1](Business-Checks.md) · [technical verification T2](Technical-Checks.md) · [expected artifacts](Expected-Evidence.md). Check the exact expected outputs and forbidden effects in the linked rows.

### Execution limits and proof

Run the current save contract on the pinned baseline. Add a failing consumer contract for BV1 before implementing the route. Use the fixture’s HTTP suite and add a programmable comparison stub and shared quota clock. Run every row plus the unchanged save and read suites. QA maintains literal expected payloads separately from the canonicaliser. Deliberately mapping ABSENT to a distinct error must fail BV3. Attach per-row digests, sanitised contract diff and commit to the PR. Stop if any layer captures raw bodies or the directory cannot distinguish transport failure from an absent account.

**Independent challenge** · In the isolated mapping send ABSENT as a 404 while leaving DIFFERENT, CLOSED and INELIGIBLE as 200. BV3 must detect the differing status and body across four cases even if ordinary positive and wrong-name tests pass.

**Action ceiling** · PLAN ONLY for this lab. Before live use the Engineer must bind the repository instructions, operation registry, exact plan and controlled action grant under [the delivery rules](../../06-verification/Delivery.md). A separately authorised fork, commit, push, draft PR or bounded CI repair never grants merge or deployment. Recheck base, assignment and candidate at each checkpoint.

### Rollout, rollback and handoff

Publish the lab contract, enable only the test client and compare aggregate outcomes. Disable the route immediately on one disclosure or incorrect MATCH, or when 503s exceed 2% over five minutes with at least 100 calls. Revert the image and let minute buckets expire. Existing saves remain unchanged. Directory latency can still reveal timing differences. Privacy review and independent QA must assess that residual risk before Payee Product authorises wider use.

**Definition of done** · Every affected unit has its exit evidence. The exact final candidate passes every B1 and T2 row, applicable build and scan checks, independent QA and protected integration. No unexplained skip, stale approval or unowned residual harm. Write a review summary with current evidence links and a disposition for each remaining risk. An authorised human decides whether to merge.

---

Next · [Work Units](Work-Units.md)
