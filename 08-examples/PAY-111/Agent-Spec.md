# PAY-111 · Agent Spec

**Reduce transaction search latency on high-volume accounts**  
[Case index](README.md) · LAB 2.0.0 · 08 / 14

### A1 · single assignment entry point · L

Revision `r1` · Performance improvement · High risk. Slow searches interrupt reconciliation. A faster query that drops transactions, exposes another account or stalls booking would be a worse outcome.

**LAB exercise**. The reconciliation product owner owns result semantics, the history service lead owns delivery, the database owner reviews the index and independent performance QA owns measurement. Sign-offs are simulated. No actual access is granted.

Use independent `transaction-history@lab-v1`. This is the complete relevant decision from `StatementSearch@6` and `SearchCapacity@2`. Apply [Lab rules](../../06-verification/Delivery.md) and [Patterns](../../04-agent-spec/Patterns.md). Limit changes to one additive MariaDB index, the search query and tests. Exclude archives, caching, partitioning, infrastructure resizing, page limits, entitlement changes and booking code.

**Goal** · Each candidate trial must achieve p95 at most 150 ms and p99 at most 300 ms per search class, with C p95 at most 75% of its paired baseline. Require all 60,000 correct reads and 12,000 unique bookings per trial.

**Authoritative behaviour** · [Feature Spec F1](Feature-Spec.md) and [business checks B1](Business-Checks.md) in this case, fixed to kit 2.0.0. Resolve the named rule, fixture and authority versions before editing. This file and its named annexes comprise A1. Underlying exercise references retain their original identifiers. An inaccessible required source is a hold.

**Scope** · At transaction-history@lab-v1 the time-first index examines other accounts. History owns src/main/java/bank/history/adapter/out/mariadb/search/ and src/test/java/bank/history/search/. Database review covers src/main/resources/db/migration/V042__transaction_search.sql. Keep the booking writer, current indexes, primary consistency, cursor codec, entitlement filters and OpenShift resource limits unchanged.

**Harm to prevent** · A fast first page could hide skipped entries with the same timestamp, an unrelated tenant’s bookings or a deployment that stalls new payments.

### Technical plan

Use `JAVA-CLEAN@1` (java-spring-clean-architecture), `HTTP@1` and `SQL-CHANGE@1`. The history team owns `src/main/java/bank/history/adapter/out/mariadb/search/` and `src/test/java/bank/history/search/`. The database team reviews `src/main/resources/db/migration/V042__transaction_search.sql`. The current time-first index scans unrelated accounts. Add `ix_tx_scope_time` on `booked_tx(tenant_id,account_id,booked_at,tx_id)`. Retain existing indexes. Request online creation with concurrent writes and no fallback to a blocking table copy. Stop if unsupported.

Bind tenant from the verified principal and account from the authorised path. Keep a single committed read from the primary. Apply time bounds directly to the indexed timestamp. For continuation use earlier time or equal time with smaller ID. Read at most limit plus one matching rows to decide whether another page exists. Reuse the existing opaque cursor bound to tenant, account, dates and last returned key. No offset scans, count query or changed token format.

`GET /v1/accounts/H/transactions?from=2026-11-01&to=2026-12-01&limit=50` returns 200 with `items` and nullable `nextCursor`. Every item has numeric `id`, UTC `bookedAt` and integer `amountMinor`. Dates are required ISO calendar dates separated by 1–31 days. Limit accepts integers 1–100, default 50. Authenticate first (401 `UNAUTHENTICATED`), then check account access (404 `NOT_FOUND`), then reject malformed dates, limits or mismatched cursors (400 `INVALID_REQUEST`). Query failure gives 503 `UNAVAILABLE`. Errors contain only `code`.

**Seed.** Actor U in T1 can read H, C and empty E. For each row group below generate ordinals i from 1 through N. ID equals offset plus i. Amount is 100 + (i mod 100) cents. Time equals 2026-11-01T00:00:00Z plus the indicated seconds. Total 7,801,920 rows.

| Tenant/account | N | Offset | Seconds |
| --- | --- | --- | --- |
| T1/H | 2,592,000 | 0 | 10 × floor((i−1)/10) |
| T2/H | 2,592,000 | 3,000,000 | 10 × floor((i−1)/10) |
| T1/D | 2,592,000 | 6,000,000 | 10 × floor((i−1)/10) |
| T1/C | 25,920 | 9,000,000 | 100 × (i−1) |

### Work assignments and acceptance trace

Read [the work units and dependencies](Work-Units.md). Keep these steps within the confirmed owner and path boundaries. The TFO coordinates the integrated result.

| Rule | Business cases | Technical cases | Units carrying rule |
|---|---|---|---|
| R1 | BV1, BV2, BV5 | TV1, TV4 | WU-01, WU-03, WU-04, WU-05 |
| R2 | BV2, BV3 | TV1 | WU-01, WU-03, WU-04, WU-05 |
| R3 | BV4 | TV5 | WU-01, WU-02, WU-03, WU-04, WU-05 |
| R4 | BV5 | TV2, TV3, TV4, TV5 | WU-01, WU-02, WU-03, WU-05 |

[Business verification B1](Business-Checks.md) · [technical verification T2](Technical-Checks.md) · [expected artifacts](Expected-Evidence.md). Check the exact expected outputs and forbidden effects in the linked rows.

### Execution limits and proof

Capture baseline plans and reproduce the sparse-account scan before editing. Extend existing load and MariaDB suites with the paced driver and an independent ordinal-based oracle. Run all rows. Dropping the ID tie-break from continuation in an isolated control must fail BV2. Stop on driver saturation, inconsistent seeds, plan drift or missing observations. Attach sanitised histograms, row evidence hashes, plan diff and candidate digest to the PR. Omit raw cursors and identifiers outside the synthetic seed.

**Independent challenge** · Temporarily remove the equal-time and smaller-ID continuation case in an isolated query. BV2 should miss the next three IDs after the first 37-row page, starting with 86363. The ordered digest and total count must both expose the loss.

**Action ceiling** · PLAN ONLY for this lab. Before live use the Engineer must bind the repository instructions, operation registry, exact plan and controlled action grant under [the delivery rules](../../06-verification/Delivery.md). A separately authorised fork, commit, push, draft PR or bounded CI repair never grants merge or deployment. Recheck base, assignment and candidate at each checkpoint.

### Rollout, rollback and handoff

Rehearse the index first, then canary the reader. One result mismatch or missed threshold stops expansion. Restore the reader first. Retain the compatible index unless it impairs booking. Only the database owner may remove it after a separate online rehearsal and verifying the old plan. Reconcile all concurrent inserts and retain committed rows. The fixture cannot predict production skew. Operations, database owner and QA decide readiness together.

**Definition of done** · Every affected unit has its exit evidence. The exact final candidate passes every B1 and T2 row, applicable build and scan checks, independent QA and protected integration. No unexplained skip, stale approval or unowned residual harm. Write a review summary with current evidence links and a disposition for each remaining risk. An authorised human decides whether to merge.

---

Next · [Work Units](Work-Units.md)
