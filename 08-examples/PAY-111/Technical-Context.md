# PAY-111 · Technical Context

**Reduce transaction search latency on high-volume accounts**  
[Case index](README.md) · LAB 2.0.0 · 07 / 14

### T1 · engineering facts and limits

Revision `r1` · Performance improvement · High risk. Slow searches interrupt reconciliation. A faster query that drops transactions, exposes another account or stalls booking would be a worse outcome.

**LAB exercise**. The reconciliation product owner owns result semantics, the history service lead owns delivery, the database owner reviews the index and independent performance QA owns measurement. Sign-offs are simulated. No actual access is granted.

Use independent `transaction-history@lab-v1`. This is the complete relevant decision from `StatementSearch@6` and `SearchCapacity@2`. Apply [Lab rules](../../06-verification/Delivery.md) and [Patterns](../../04-agent-spec/Patterns.md). Limit changes to one additive MariaDB index, the search query and tests. Exclude archives, caching, partitioning, infrastructure resizing, page limits, entitlement changes and booking code.

**Baseline and scope** · At transaction-history@lab-v1 the time-first index examines other accounts. History owns src/main/java/bank/history/adapter/out/mariadb/search/ and src/test/java/bank/history/search/. Database review covers src/main/resources/db/migration/V042__transaction_search.sql. Keep the booking writer, current indexes, primary consistency, cursor codec, entitlement filters and OpenShift resource limits unchanged.

**Size** · L because this is separate failure modes and integration decisions. Risk is assessed separately from size.

### Architecture, interfaces, data and failure handling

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

### Harness and delivery boundary

Capture baseline plans and reproduce the sparse-account scan before editing. Extend existing load and MariaDB suites with the paced driver and an independent ordinal-based oracle. Run all rows. Dropping the ID tie-break from continuation in an isolated control must fail BV2. Stop on driver saturation, inconsistent seeds, plan drift or missing observations. Attach sanitised histograms, row evidence hashes, plan diff and candidate digest to the PR. Omit raw cursors and identifiers outside the synthetic seed.

**Test context** · [Business fixtures](Business-Checks.md) apply alongside [technical fixtures](Technical-Checks.md). [Shared operations](../../06-verification/Delivery.md) bind the named checks to the lab. Do not infer access to a real application.

---

Next · [Agent Spec](Agent-Spec.md)
