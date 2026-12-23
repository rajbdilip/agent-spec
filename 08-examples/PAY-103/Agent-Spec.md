# PAY-103 · Agent Spec

**Filter payment history by debit or credit**  
[Case index](README.md) · LAB 2.0.0 · 08 / 14

### A1 · single assignment entry point · S

Revision `r1` · Small enhancement · Medium risk. An incorrect total can disclose activity from another account or cause a reconciliation analyst to miss entries.

**LAB exercise**. The cash management product owner owns the search rules, the payment history lead owns the API and query, and an independent reconciliation QA analyst owns acceptance. Sign-offs are simulated. No actual access is granted. Start from the independent `payment-history@lab-v1` fixture.

This document contains the complete relevant extract of `ACTIVITY-SEARCH@2`. Follow the [Lab rules](../../06-verification/Delivery.md) and [Patterns](../../04-agent-spec/Patterns.md). Extend the existing API and its contract. Exclude channel screens, exports, changes to the booking model, backfills, indexes and new permissions.

**Goal** · Across the seven-entry exercise, both credit pages must report three matches, the debit search must report two, and all five original A entries must survive an unfiltered read. Permit zero out-of-scope rows or counts.

**Authoritative behaviour** · [Feature Spec F1](Feature-Spec.md) and [business checks B1](Business-Checks.md) in this case, fixed to kit 2.0.0. Resolve the named rule, fixture and authority versions before editing. This file and its named annexes comprise A1. Underlying exercise references retain their original identifiers. An inaccessible required source is a hold.

**Scope** · The history team owns payment-history@lab-v1. The existing GET ignores direction and the MariaDB adapter counts and pages separately. Change api/history.yaml, the HTTP, search and MariaDB paths named in the plan, and the corresponding history tests. Keep the existing tenant and account index, access policy and booking writes untouched.

**Harm to prevent** · If the count includes E07 for another tenant, an analyst can infer another customer's activity even when the page itself contains only permitted lines.

### Technical plan

Use `JAVA-CLEAN@1` (java-spring-clean-architecture), `HTTP@1` and `SQL-CHANGE@1` for read queries only. The history team owns `api/history.yaml`, `src/main/java/bank/history/` under `adapter/in/http/`, `application/search/` and `adapter/out/mariadb/`, and `src/test/java/bank/history/`. The current endpoint ignores direction. Add an optional enum to the query contract and pass it through both the list and count operations.

`GET /v1/accounts/A/payments?direction=CREDIT&page=0&size=2` returns 200 with exactly `{"items":[{"id":"E04","direction":"CREDIT"},{"id":"E03","direction":"CREDIT"}],"total":3,"page":0,"size":2}`. Existing zero-based page and size defaults are 0 and 20. Page accepts 0–10000 and size 1–100 as unsigned decimal integers. Reject invalid or repeated paging fields with 400 `INVALID_PAGE`. Error JSON contains only `code`. Check identity (401 `UNAUTHENTICATED`), account access (404 `ACCOUNT_NOT_FOUND` for missing or inaccessible accounts), paging, then direction, in that order.

Bind the optional predicate on the persisted non-null `payment_entry.direction` column. Preserve the tenant and account restrictions and order by `booked_at` descending, then `entry_id` descending. Execute count and list in one read-only MariaDB repeatable-read snapshot. Return 503 `HISTORY_UNAVAILABLE` on either query failure. Keep existing access audits. No raw user input in query text or logs.

### Work assignments and acceptance trace

Read [the work units and dependencies](Work-Units.md). Keep these steps within the confirmed owner and path boundaries. The TFO coordinates the integrated result.

| Rule | Business cases | Technical cases | Units carrying rule |
|---|---|---|---|
| R1 | BV1, BV2 | TV6 | WU-01, WU-02, WU-03 |
| R2 | BV3, BV5 | TV1, TV4 | WU-01, WU-02, WU-03 |
| R3 | BV1, BV2, BV4, BV5 | TV2, TV3, TV4, TV6 | WU-01, WU-02, WU-03 |
| R4 | BV6 | TV3, TV5 | WU-02, WU-03 |

[Business verification B1](Business-Checks.md) · [technical verification T2](Technical-Checks.md) · [expected artifacts](Expected-Evidence.md). Check the exact expected outputs and forbidden effects in the linked rows.

### Execution limits and proof

Run the existing history contract and MariaDB suites. Add duplicate-parameter requests and a two-connection barrier test. Demonstrate the unfiltered baseline failure in BV1 before editing. Run all rows against fresh fixtures. QA computes expected lists by hand from the seven bookings. Removing the direction predicate from count alone must fail BV1. Stop on nullable or noncanonical stored directions, an unexpected pagination contract or a required schema change. Include sanitised binds, per-row evidence hashes, API diff and build digest in the PR. Exclude tokens and real account numbers.

**Independent challenge** · On an isolated candidate remove only the count query's direction predicate while retaining tenant and account predicates. BV1 must detect total 5 beside the correct E04 and E03 list. TV2 must find the missing CREDIT bind on the count statement.

**Action ceiling** · PLAN ONLY for this lab. Before live use the Engineer must bind the repository instructions, operation registry, exact plan and controlled action grant under [the delivery rules](../../06-verification/Delivery.md). A separately authorised fork, commit, push, draft PR or bounded CI repair never grants merge or deployment. Recheck base, assignment and candidate at each checkpoint.

### Rollout, rollback and handoff

Deploy the lab API before enabling callers. Require QA to compare both pages and the unfiltered route on the candidate. One leaked entry, wrong total or changed unfiltered result blocks expansion. Disable filtered calls at the gateway before reverting to the prior image because it silently ignores the parameter. Verify BV3 and unchanged balances. No data restore is needed. Explain to consumers that bookings arriving between page requests can shift offset boundaries. The product owner accepts this existing limitation.

**Definition of done** · Every affected unit has its exit evidence. The exact final candidate passes every B1 and T2 row, applicable build and scan checks, independent QA and protected integration. No unexplained skip, stale approval or unowned residual harm. Write a review summary with current evidence links and a disposition for each remaining risk. An authorised human decides whether to merge.

---

Next · [Work Units](Work-Units.md)
