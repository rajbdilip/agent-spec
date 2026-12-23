# PAY-108 · Agent Spec

**Partition transaction history without losing global uniqueness**  
[Case index](README.md) · LAB 2.0.0 · 08 / 14

### A1 · single assignment entry point · L

Revision `r1` · Database migration · High risk. Missing or duplicated history can misstate a customer's activity and compromise reconciliation. **LAB exercise**. Statements Product owns visible behaviour, the History lead and database engineer own delivery, and independent Data QA owns acceptance. All approvals are simulated. No actual access or DDL authority is granted.

Use synthetic `transaction-history@lab-v1`. The relevant decisions from `HistoryStorage@4` and `HistoryQueries@2` appear below. Apply [Lab rules](../../06-verification/Delivery.md) and [Patterns](../../04-agent-spec/Patterns.md). Move reads to a monthly partitioned MariaDB history table while preserving online appends and a rollback path. Exclude ledger changes, retention changes, deletion, archival, API redesign and retirement of the old table.

**Goal** · Zero missing, extra, changed or duplicate records at one snapshot, including signed totals per tenant, currency and month. Reads and new appends continue.

**Authoritative behaviour** · [Feature Spec F1](Feature-Spec.md) and [business checks B1](Business-Checks.md) in this case, fixed to kit 2.0.0. Resolve the named rule, fixture and authority versions before editing. This file and its named annexes comprise A1. Underlying exercise references retain their original identifiers. An inaccessible required source is a hold.

**Scope** · transaction-history@lab-v1 is append-only. Extend the owned MariaDB persistence adapter, migrations and batch runner. Keep API, authorisation, broker and ledger intact.

**Harm to prevent** · A January statement loses one midnight transaction or includes it twice. A replay posts another event.

### Technical plan

Use `SQL-CHANGE@1` and `JAVA-CLEAN@1` (java-spring-clean-architecture). The History team owns `src/main/java/bank/history/adapter/persistence/`, `src/test/java/bank/history/` and `ops/history-backfill.md`. The database engineer reviews additive migrations under `src/main/resources/db/migration/`. Use existing migration and batch runners. Keep the API, authorisation and event publisher untouched.

### Data and access paths

The single writer appends immutable rows to `txn_history` on the fixture’s MariaDB InnoDB primary at READ COMMITTED. There are no inbound or outbound foreign keys, triggers, updates or deletes. IDs are upstream-issued positive BIGINTs and can arrive out of order. All columns are non-null.

| Columns | Existing shape to preserve |
| --- | --- |
| `txn_id`, `amount_minor` | Signed BIGINT, primary key on txn_id |
| `tenant_id`, `account_id`, `reference` | VARBINARY(16), VARBINARY(32), VARBINARY(48), unique pair tenant_id and reference |
| `posted_at`, `currency` | UTC DATETIME(6), BINARY(3) uppercase ISO code |

Create InnoDB `txn_identity` with primary key txn_id, unique (tenant_id, reference) and posted_at using the same types. This unpartitioned registry enforces global keys. Create `txn_history_monthly` with all source columns, primary key (txn_id, posted_at) and index (tenant_id, account_id, posted_at, txn_id). Use RANGE COLUMNS on posted_at, a partition before 2026-01-01 UTC, one per UTC month through 2027-04 with exclusive next-month boundaries and a MAXVALUE tail. No unique key on the partitioned table may omit posted_at. Restrict writes to the approved writer and copier.

For detail or reference lookup resolve the registry first and fetch by both ID and instant with tenant and authorised account predicates. For statements convert local boundaries to UTC once and use a half-open range on the bare timestamp column. Keep existing signed cursor encoding and strict tuple comparison. Never combine both tables' results. Alert on any tail row or fewer than two complete future monthly partitions. The DBA extends the tail under separate change approval.

### Migration order and recovery

1. Record source DDL, verify the single writer and immutable rows, rehearse restore, and require free space at least twice the measured combined size of the two new tables and indexes. Apply additive DDL separately. Abort a metadata lock wait over two seconds. On partial DDL compare actual definitions with reviewed definitions before resuming.
2. Deploy the compatible writer with old reads. Drain all old writer instances and in-flight transactions. For every new append insert the original, identity and monthly row in that order in one transaction. On collision roll back, compare both original keys and every field, then follow R2. Existing exact replays during backfill need no second write. Technical failure rolls back all writes and returns existing 503 `HISTORY_UNAVAILABLE`.
3. Capture source maximum ID H after the writer barrier. Copy original rows through H in ascending ID batches of 2,000. Insert registry and monthly rows in one transaction with the batch checkpoint, skipping only exact matches. Stop on any mismatch. Resume after the last committed ID. Concurrent arrivals below the checkpoint are covered by dual writes. Pause between batches while replica lag exceeds two seconds.
4. Before switching reads, use a single REPEATABLE READ consistent snapshot of all three tables on the primary. Compare both directions by keys and exact column values. Require zero missing, extra, duplicated or changed rows, matching registry pointers and signed totals per tenant, currency and UTC month. Keep dual writing through rollback. Never truncate either copy.

### Work assignments and acceptance trace

Read [the work units and dependencies](Work-Units.md). Keep these steps within the confirmed owner and path boundaries. The TFO coordinates the integrated result.

| Rule | Business cases | Technical cases | Units carrying rule |
|---|---|---|---|
| R1 | BV1, BV5 | TV1, TV2, TV5 | WU-01, WU-02, WU-04, WU-05, WU-06 |
| R2 | BV3 | TV3 | WU-02, WU-03, WU-06 |
| R3 | BV1, BV2, BV4 | TV6 | WU-01, WU-02, WU-05, WU-06 |
| R4 | BV5 | TV1, TV2, TV4, TV5 | WU-03, WU-04, WU-05, WU-06 |

[Business verification B1](Business-Checks.md) · [technical verification T2](Technical-Checks.md) · [expected artifacts](Expected-Evidence.md). Check the exact expected outputs and forbidden effects in the linked rows.

### Execution limits and proof

Freeze existing responses before DDL. Add interruption barriers and an independent full-row comparator to the real MariaDB integration harness. Run all rows, baseline API regressions and migration rehearsal twice from clean snapshots. QA owns the expected month boundaries and TV5 negative control. Attach sanitised counts, plan excerpts, schema and evidence digests to the PR. Stop for another writer, incompatible DDL, mutable source, unexplained drift or inadequate disk.

**Independent challenge** · Introduce +1 and −1 cent drift on distinct copied rows in the isolated snapshot. TV5 must find both mismatches and refuse the switch.

**Action ceiling** · PLAN ONLY for this lab. Before live use the Engineer must bind the repository instructions, operation registry, exact plan and controlled action grant under [the delivery rules](../../06-verification/Delivery.md). A separately authorised fork, commit, push, draft PR or bounded CI repair never grants merge or deployment. Recheck base, assignment and candidate at each checkpoint.

### Rollout, rollback and handoff

After reconciliation shadow 1,000 deterministic reads split equally between detail and statements. Require zero differences. Route 5% of lab reads for 15 minutes then all reads. Any discrepancy, append failure caused by dual writes or read p95 above twice the matched baseline for five minutes reverts reads immediately. If writes are impaired, restore original-only writes after reverting reads and draining dual writers. Invalidate the checkpoint and reconcile from the beginning before retrying. Retain both copies. Storage overhead persists until a separately approved retirement. Database engineering, independent QA and Statements Product review the rollback rehearsal and sign the cutover decision.

**Definition of done** · Every affected unit has its exit evidence. The exact final candidate passes every B1 and T2 row, applicable build and scan checks, independent QA and protected integration. No unexplained skip, stale approval or unowned residual harm. Write a review summary with current evidence links and a disposition for each remaining risk. An authorised human decides whether to merge.

---

Next · [Work Units](Work-Units.md)
