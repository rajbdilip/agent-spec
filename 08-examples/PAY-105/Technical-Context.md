# PAY-105 · Technical Context

**Validate an SGD beneficiary before saving**  
[Case index](README.md) · LAB 2.0.0 · 07 / 14

### T1 · engineering facts and limits

Revision `r1` · New API · High risk. Different answers for unknown accounts and incorrect names would allow account discovery. **LAB exercise**. Payee Product owns the decision, the Beneficiaries API lead owns delivery and independent Channel QA owns acceptance. All sign-offs are simulated. No actual repository or customer access is granted.

Use synthetic `beneficiaries-api@lab-v1`. Decisions below reproduce the complete relevant scope of `PayeeCheck@2` and `DirectoryCompare@1`. Apply [Lab rules](../../06-verification/Delivery.md) and [Patterns](../../04-agent-spec/Patterns.md). Deliver a versioned endpoint, contract and consumer examples. Exclude UI changes, payee persistence, transfer authorisation, account lookup by name and changes to the existing save workflow.

**Baseline and scope** · In beneficiaries-api@lab-v1 the Beneficiaries API team owns api/beneficiaries.yaml, src/main/java/bank/beneficiaries/validation/ and matching src/test/ packages. Existing authentication, shared quota, directory and restricted audit facilities support the new route. Preserve save and read behaviour, the directory protocol, persistence and all publisher configuration.

**Size** · M because this is a bounded component change with interacting cases. Risk is assessed separately from size.

### Architecture, interfaces, data and failure handling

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

### Harness and delivery boundary

Run the current save contract on the pinned baseline. Add a failing consumer contract for BV1 before implementing the route. Use the fixture’s HTTP suite and add a programmable comparison stub and shared quota clock. Run every row plus the unchanged save and read suites. QA maintains literal expected payloads separately from the canonicaliser. Deliberately mapping ABSENT to a distinct error must fail BV3. Attach per-row digests, sanitised contract diff and commit to the PR. Stop if any layer captures raw bodies or the directory cannot distinguish transport failure from an absent account.

**Test context** · [Business fixtures](Business-Checks.md) apply alongside [technical fixtures](Technical-Checks.md). [Shared operations](../../06-verification/Delivery.md) bind the named checks to the lab. Do not infer access to a real application.

---

Next · [Agent Spec](Agent-Spec.md)
