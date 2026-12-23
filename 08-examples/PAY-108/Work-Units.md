# PAY-108 · Work Units

**Partition transaction history without losing global uniqueness**  
[Case index](README.md) · LAB 2.0.0 · 09 / 14

### Decomposition D1 · L

This change involves separate failure modes and integration decisions. Dependencies govern sequencing. Concurrent analysis is possible only for independent inputs. Edits sharing files, a schema, test namespace or deployment state must be serialised. Work on isolated components can start against frozen contracts. A test involving a later component is staged as a fixture now and repeated after integration.

| ID | Lead or stream | Delivery target | Depends on |
|---|---|---|---|
| WU-01 | History Engineer | Characterise customer history | Entry |
| WU-02 | Database Engineer | Add identity registry and monthly storage | WU-01 |
| WU-03 | History Engineer | Protect concurrent online appends | WU-02 |
| WU-04 | History Engineer | Copy and restart through the watermark | WU-03 |
| WU-05 | History Engineer | Compare and stage the reader | WU-04 |
| WU-06 | History Engineer | Prove non-destructive reversal | WU-05 |

**Scope inherited by each unit** · [Technical context T1](Technical-Context.md), [Feature Spec F1](Feature-Spec.md) and [patterns](../../04-agent-spec/Patterns.md). transaction-history@lab-v1 is append-only. Extend the owned MariaDB persistence adapter, migrations and batch runner. Keep API, authorisation, broker and ledger intact.

**Exit rule** · Exercise only. During an authorised run, show the unit’s named observable change and record each listed assertion in the [business](Business-Checks.md) and [technical](Technical-Checks.md) checklists. Keep expected baseline failures separate. An isolated result never closes an outstanding integration check. Store run, base, head, dependency digests, selected checks and redacted proof at the checkpoint. Revalidate them on restart.


### WU-01 · Characterise customer history

**Owner and prerequisites** · History Engineer. Entry. Rules R1, R3.

**Input and boundary** · HistoryQueries@2 statement and lookup fixtures.

**Work and exit** · Freeze the midnight split and cursor sequence. Capture tenant and account denials.

**Proof** · BV1, BV2, BV4. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if ownership or local calendar is inconsistent. Save the old reader oracle.

### WU-02 · Add identity registry and monthly storage

**Owner and prerequisites** · Database Engineer. WU-01. Rules R1, R2, R3.

**Input and boundary** · SQL-CHANGE@1 reviewed migration.

**Work and exit** · Create additive structures after restore and capacity checks. Verify partition coverage and planned range access.

**Proof** · TV3, TV6. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Hold on lock delay or schema drift. Record DDL and capacity evidence.

### WU-03 · Protect concurrent online appends

**Owner and prerequisites** · History Engineer. WU-02. Rules R2, R4.

**Input and boundary** · History persistence writer.

**Work and exit** · Use a single transaction and exact key comparison. Rehearse conflicting inserts and write faults.

**Proof** · BV3, TV3, TV4. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop on a nonparticipating writer. Save drain barrier and triple counts.

### WU-04 · Copy and restart through the watermark

**Owner and prerequisites** · History Engineer. WU-03. Rules R1, R4.

**Input and boundary** · Approved batch runner and checkpoint table.

**Work and exit** · Capture H after writer drain. Copy batches with checkpoint, crash in batch 101 and inject a late low ID.

**Proof** · TV1, TV2. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop on mismatched data or unsafe lag. Save the last committed ID and H.

### WU-05 · Compare and stage the reader

**Owner and prerequisites** · History Engineer. WU-04. Rules R1, R3, R4.

**Input and boundary** · Replica-independent primary snapshot and query adapter.

**Work and exit** · Reconcile in both directions. Probe the damaged fixture before enabling month reads.

**Proof** · BV1, BV2, BV4, TV5, TV6. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Hold any mismatch. Retain the snapshot identity and affected keys.

### WU-06 · Prove non-destructive reversal

**Owner and prerequisites** · History Engineer. WU-05. Rules R1, R2, R3, R4.

**Input and boundary** · Operations rehearsal with dual writes still active.

**Work and exit** · Switch and revert with ID 44 present. Verify balances and counts against the original. Leave old data intact.

**Proof** · BV3, BV5, TV1, TV2, TV3, TV4, TV5, TV6. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop on a missing append. Save read switch times and the post-revert journal comparison.

### Combined exit

After the last dependency, run every B1 and T2 row on one candidate or named version tuple and record independent QA. The individual assertions above define the minimum local focus. The final run supersedes none of the preserved failures. Use the [checkpoint form](../../05-work-decomposition/Checkpoint.md).

---

Next · [Business Checks](Business-Checks.md)
