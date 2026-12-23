# PAY-111 · Work Units

**Reduce transaction search latency on high-volume accounts**  
[Case index](README.md) · LAB 2.0.0 · 09 / 14

### Decomposition D1 · L

This change involves separate failure modes and integration decisions. Dependencies govern sequencing. Concurrent analysis is possible only for independent inputs. Edits sharing files, a schema, test namespace or deployment state must be serialised. Work on isolated components can start against frozen contracts. A test involving a later component is staged as a fixture now and repeated after integration.

| ID | Lead or stream | Delivery target | Depends on |
|---|---|---|---|
| WU-01 | History Engineer | Establish the result and load baselines | Entry |
| WU-02 | Database Engineer | Rehearse the additive index under writes | WU-01 |
| WU-03 | History Engineer | Implement the scoped continuation read | WU-01, WU-02 |
| WU-04 | History Engineer | Check complete pages against the independent seed | WU-03 |
| WU-05 | History Engineer | Measure paired trials and reconcile booking impact | WU-02, WU-03, WU-04 |

**Scope inherited by each unit** · [Technical context T1](Technical-Context.md), [Feature Spec F1](Feature-Spec.md) and [patterns](../../04-agent-spec/Patterns.md). At transaction-history@lab-v1 the time-first index examines other accounts. History owns src/main/java/bank/history/adapter/out/mariadb/search/ and src/test/java/bank/history/search/. Database review covers src/main/resources/db/migration/V042__transaction_search.sql. Keep the booking writer, current indexes, primary consistency, cursor codec, entitlement filters and OpenShift resource limits unchanged.

**Exit rule** · Exercise only. During an authorised run, show the unit’s named observable change and record each listed assertion in the [business](Business-Checks.md) and [technical](Technical-Checks.md) checklists. Keep expected baseline failures separate. An isolated result never closes an outstanding integration check. Store run, base, head, dependency digests, selected checks and redacted proof at the checkpoint. Revalidate them on restart.


### WU-01 · Establish the result and load baselines

**Owner and prerequisites** · History Engineer. Entry. Rules R1, R2, R3, R4.

**Input and boundary** · Use StatementSearch@6 §3, SearchCapacity@2 §5, HTTP@1 and SQL-CHANGE@1 in src/test/java/bank/history/search/ and the existing load harness.

**Work and exit** · Generate the 7,801,920-row seed and independent ordered projections, retain a baseline-issued cursor and reproduce the sparse scan. Prepare a paced driver that records every scheduled dispatch, deadline and booking receipt. Freeze resource settings and pair order.

**Proof** · BV1, BV2, BV4, BV5, TV1, TV2, TV3, TV4. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop on a seed mismatch, missing schedule observations or driver saturation. Resume with the verified seed digest, baseline plans, per-class counts and an unsaturated driver.

### WU-02 · Rehearse the additive index under writes

**Owner and prerequisites** · Database Engineer. WU-01. Rules R3, R4.

**Input and boundary** · Apply SQL-CHANGE@1 and SearchCapacity@2 §5 to src/main/resources/db/migration/V042__transaction_search.sql and its MariaDB rehearsal.

**Work and exit** · Add ix_tx_scope_time on tenant_id, account_id, booked_at and tx_id in order. Retain existing indexes and forbid a blocking copy fallback. Observe index usability, elapsed time and every commit during the independent 600-second rehearsal. After creation verify the existing H cursor is still refused on C.

**Proof** · TV5. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if online creation is unsupported or a commit exceeds two seconds during installation. Resume after database review of the supported plan and a complete fresh-seed rehearsal.

### WU-03 · Implement the scoped continuation read

**Owner and prerequisites** · History Engineer. WU-01, WU-02. Rules R1, R2, R3, R4.

**Input and boundary** · Use StatementSearch@6 §3, JAVA-CLEAN@1, HTTP@1 and SQL-CHANGE@1 in the history MariaDB search adapter and matching tests.

**Work and exit** · Bind authorised scope, half-open UTC dates and strict time and ID continuation in one committed primary read. Fetch at most one extra matching row and base the cursor on the last returned row. Preserve errors and reject a cursor from another account.

**Proof** · BV1, BV2, BV3, BV4, TV1, TV4, TV5. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if the existing cursor cannot provide the last returned pair or a plan scans other accounts. Resume with unchanged cursor compatibility and scoped plans for all four classes.

### WU-04 · Check complete pages against the independent seed

**Owner and prerequisites** · History Engineer. WU-03. Rules R1, R2, R3.

**Input and boundary** · Use StatementSearch@6 §3 and HTTP@1 in the history response comparison and day-walk tests under src/test/java/bank/history/search/.

**Work and exit** · Validate ordered IDs, times, amounts and terminal cursor positions. Insert the newer November booking only in the isolated continuation case. Exercise the missing tie-break control and verify access and timeout behaviour independently of latency.

**Proof** · BV1, BV2, BV3, BV4, TV1. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if the control can omit tied rows without failing. Resume when the daily walk detects the omission and the fresh and continued pages have distinct expected first IDs.

### WU-05 · Measure paired trials and reconcile booking impact

**Owner and prerequisites** · History Engineer. WU-02, WU-03, WU-04. Rules R1, R2, R3, R4.

**Input and boundary** · Apply SearchCapacity@2 §5, HTTP@1 and SQL-CHANGE@1 in the paced history suite and independent plan and booking checks. Keep pod and database limits fixed.

**Work and exit** · Restore the seed before each AB, BA and AB trial member. After warm-up collect 30,000 H first pages, 18,000 H continuations, 6,000 C and 6,000 E pages per trial. Check every candidate result, class percentiles and plan counters. Reconcile 12,000 committed IDs and 1,200,000 cents in each run.

**Proof** · BV5, TV1, TV2, TV3, TV4, TV5. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop on any missing sample, failed class, result mismatch or write discrepancy. Resume only with a fresh matched comparison for the actual candidate and database owner review of the installation evidence.

### Combined exit

After the last dependency, run every B1 and T2 row on one candidate or named version tuple and record independent QA. The individual assertions above define the minimum local focus. The final run supersedes none of the preserved failures. Use the [checkpoint form](../../05-work-decomposition/Checkpoint.md).

---

Next · [Business Checks](Business-Checks.md)
