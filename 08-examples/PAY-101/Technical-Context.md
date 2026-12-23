# PAY-101 · Technical Context

**Show a network-accepted payment as processing**  
[Case index](README.md) · LAB 2.0.0 · 07 / 14

### T1 · engineering facts and limits

Revision `r1` · Defect · Medium risk. A payer could treat an unsettled transfer as final. The fix changes one read response and has no money movement authority.

**LAB exercise**. The payments product owner owns the wording, the payments API lead owns delivery and an independent payments QA analyst owns acceptance. All approvals are simulated. No actual repository, customer or environment access is granted.

The independent fixture is `payments-api@lab-v1`. The complete decision from `PAYMENT-DISPLAY@4` is in [F1](Feature-Spec.md). Apply the [Lab rules](../../06-verification/Delivery.md) and [Patterns](../../04-agent-spec/Patterns.md). Limit this change to the payment detail endpoint. Exclude search, exports, channel copy, settlement, retries and historical data correction.

**Baseline and scope** · payments-api@lab-v1 translates states for detail and search. Scope the correction to the detail projection and tests. Preserve persistence, caching policy and search.

**Size** · XS because this is one local correction with a protected neighbour. Risk is assessed separately from size.

### Architecture, interfaces, data and failure handling

Use `JAVA-CLEAN@1` (java-spring-clean-architecture) and `HTTP@1`. The payments API team owns `src/main/java/bank/payments/adapter/in/http/detail/` and matching tests in `src/test/java/bank/payments/adapter/in/http/detail/`. The defect is in the detail projection. The persisted state and settlement workflow are correct. Change only the detail translation and relevant tests. If a shared mapper also serves search, keep this translation local and check the search response against baseline.

`GET /v1/payments/P12` with a valid tenant A principal and `payment.read` returns 200 and exactly `{"id":"P12","amount":"25.00","currency":"SGD","status":"PROCESSING"}`. The existing contract already permits all statuses in R2. The error body has only `code`, with 401 `UNAUTHENTICATED`, 403 `FORBIDDEN` or 404 `PAYMENT_NOT_FOUND`, checked in that order. A read failure remains 503 `PAYMENT_UNAVAILABLE`. Never manufacture an `UNKNOWN` payment from a failed query. Preserve `Cache-Control: no-store`.

Each test starts with tenant A's `P12` above and tenant B's `P13` with the same amount. Both are `NET_ACCEPTED` unless overridden. Actor `A1` has tenant A access and the stated permission. The detail read uses one tenant-scoped committed row. For an in-flight state transition either committed snapshot is acceptable, with all fields from that snapshot. A fresh request after commit must reflect settlement. No new cache, polling or schema migration.

### Harness and delivery boundary

Use the fixture's HTTP and database integration suites. Add the table-driven projection test and a commit barrier if absent. First reproduce the false completion in BV1 and TV1 on the pinned baseline. Run every row on the candidate and rerun existing detail and search contract tests. QA supplies expected statuses from R2 independently of the mapper. Reinstating the old mapping must fail BV1. Stop if the schema lacks PROCESSING, the stored state is wrong or any unrelated consumer changes. Record only synthetic identifiers and allowlisted response fields. Attach the per-row evidence index, candidate digest and baseline comparison to the PR under the lab rules.

**Test context** · [Business fixtures](Business-Checks.md) apply alongside [technical fixtures](Technical-Checks.md). [Shared operations](../../06-verification/Delivery.md) bind the named checks to the lab. Do not infer access to a real application.

---

Next · [Agent Spec](Agent-Spec.md)
