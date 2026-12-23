# PAY-101 · Agent Spec

**Show a network-accepted payment as processing**  
[Case index](README.md) · LAB 2.0.0 · 08 / 14

### A1 · single assignment entry point · XS

Revision `r1` · Defect · Medium risk. A payer could treat an unsettled transfer as final. The fix changes one read response and has no money movement authority.

**LAB exercise**. The payments product owner owns the wording, the payments API lead owns delivery and an independent payments QA analyst owns acceptance. All approvals are simulated. No actual repository, customer or environment access is granted.

The independent fixture is `payments-api@lab-v1`. The complete decision from `PAYMENT-DISPLAY@4` is in [F1](Feature-Spec.md). Apply the [Lab rules](../../06-verification/Delivery.md) and [Patterns](../../04-agent-spec/Patterns.md). Limit this change to the payment detail endpoint. Exclude search, exports, channel copy, settlement, retries and historical data correction.

**Goal** · Zero false completions across the full state table. A committed settlement is reflected on the next detail read.

**Authoritative behaviour** · [Feature Spec F1](Feature-Spec.md) and [business checks B1](Business-Checks.md) in this case, fixed to kit 2.0.0. Resolve the named rule, fixture and authority versions before editing. This file and its named annexes comprise A1. Underlying exercise references retain their original identifiers. An inaccessible required source is a hold.

**Scope** · payments-api@lab-v1 translates states for detail and search. Scope the correction to the detail projection and tests. Preserve persistence, caching policy and search.

**Harm to prevent** · A payer assumes the recipient has the funds and releases goods.

### Technical plan

Use `JAVA-CLEAN@1` (java-spring-clean-architecture) and `HTTP@1`. The payments API team owns `src/main/java/bank/payments/adapter/in/http/detail/` and matching tests in `src/test/java/bank/payments/adapter/in/http/detail/`. The defect is in the detail projection. The persisted state and settlement workflow are correct. Change only the detail translation and relevant tests. If a shared mapper also serves search, keep this translation local and check the search response against baseline.

`GET /v1/payments/P12` with a valid tenant A principal and `payment.read` returns 200 and exactly `{"id":"P12","amount":"25.00","currency":"SGD","status":"PROCESSING"}`. The existing contract already permits all statuses in R2. The error body has only `code`, with 401 `UNAUTHENTICATED`, 403 `FORBIDDEN` or 404 `PAYMENT_NOT_FOUND`, checked in that order. A read failure remains 503 `PAYMENT_UNAVAILABLE`. Never manufacture an `UNKNOWN` payment from a failed query. Preserve `Cache-Control: no-store`.

Each test starts with tenant A's `P12` above and tenant B's `P13` with the same amount. Both are `NET_ACCEPTED` unless overridden. Actor `A1` has tenant A access and the stated permission. The detail read uses one tenant-scoped committed row. For an in-flight state transition either committed snapshot is acceptable, with all fields from that snapshot. A fresh request after commit must reflect settlement. No new cache, polling or schema migration.

### Work assignments and acceptance trace

Read [the work units and dependencies](Work-Units.md). Keep these steps within the confirmed owner and path boundaries. The TFO coordinates the integrated result.

| Rule | Business cases | Technical cases | Units carrying rule |
|---|---|---|---|
| R1 | BV1 | TV1, TV2 | WU-01 |
| R2 | BV2, BV3 | TV1, TV4, TV5 | WU-01 |
| R3 | BV4 | TV3 | WU-01 |
| R4 | BV5 | TV2, TV4, TV5 | WU-01 |

[Business verification B1](Business-Checks.md) · [technical verification T2](Technical-Checks.md) · [expected artifacts](Expected-Evidence.md). Check the exact expected outputs and forbidden effects in the linked rows.

### Execution limits and proof

Use the fixture's HTTP and database integration suites. Add the table-driven projection test and a commit barrier if absent. First reproduce the false completion in BV1 and TV1 on the pinned baseline. Run every row on the candidate and rerun existing detail and search contract tests. QA supplies expected statuses from R2 independently of the mapper. Reinstating the old mapping must fail BV1. Stop if the schema lacks PROCESSING, the stored state is wrong or any unrelated consumer changes. Record only synthetic identifiers and allowlisted response fields. Attach the per-row evidence index, candidate digest and baseline comparison to the PR under the lab rules.

**Independent challenge** · Restore the old NET_ACCEPTED mapping on a disposable copy. BV1 and TV1 must both fail, even though the response remains HTTP 200.

**Action ceiling** · PLAN ONLY for this lab. Before live use the Engineer must bind the repository instructions, operation registry, exact plan and controlled action grant under [the delivery rules](../../06-verification/Delivery.md). A separately authorised fork, commit, push, draft PR or bounded CI repair never grants merge or deployment. Recheck base, assignment and candidate at each checkpoint.

### Rollout, rollback and handoff

In the lab, put one candidate pod behind a test route. QA checks BV1 and BV2 before increasing traffic. One false completion, one cross-tenant disclosure or one unexpected posting blocks promotion. Isolate the route on a disclosure. If reverting restores the false completion, suppress the affected detail view until a corrected build passes BV1. Retain the prior image and reconcile ledger and outbox counts before reopening. There is no data backfill. Previously viewed confirmations may persist outside the service. The product owner decides whether that exposure warrants customer communication.

**Definition of done** · Every affected unit has its exit evidence. The exact final candidate passes every B1 and T2 row, applicable build and scan checks, independent QA and protected integration. No unexplained skip, stale approval or unowned residual harm. Write a review summary with current evidence links and a disposition for each remaining risk. An authorised human decides whether to merge.

---

Next · [Work Units](Work-Units.md)
