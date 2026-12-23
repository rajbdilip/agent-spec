# PAY-117 · Work Units

**Post and reverse a transfer in the core banking ledger**  
[Case index](README.md) · LAB 2.0.0 · 09 / 14

### Decomposition D1 · L

This change involves separate failure modes and integration decisions. Dependencies govern sequencing. Concurrent analysis is possible only for independent inputs. Edits sharing files, a schema, test namespace or deployment state must be serialised. Work on isolated components can start against frozen contracts. A test involving a later component is staged as a fixture now and repeated after integration.

| ID | Lead or stream | Delivery target | Depends on |
|---|---|---|---|
| WU-01 | Ledger Engineer | Pin the book and desk examples | Entry |
| WU-02 | Ledger Engineer | Bind commands to live approvals | WU-01 |
| WU-03 | Ledger Engineer | Install immutable decision and journal storage | WU-01 |
| WU-04 | Ledger Engineer | Post the funded pair atomically | WU-02, WU-03 |
| WU-05 | Ledger Engineer | Append a single linked correction | WU-04 |
| WU-06 | Ledger Engineer | Reconcile the complete book | WU-05 |

**Scope inherited by each unit** · [Technical context T1](Technical-Context.md), [Feature Spec F1](Feature-Spec.md) and [patterns](../../04-agent-spec/Patterns.md). deposit-core@lab-v1 has a single-account adjustment port and a shared book-day gate. Two calls could land on different dates. Limit work to src/main/java/bank/core/book/, its tests and V41__transfer_book.sql. Keep grants, the hold writer, day close and the legacy adjustment port intact.

**Exit rule** · Exercise only. During an authorised run, show the unit’s named observable change and record each listed assertion in the [business](Business-Checks.md) and [technical](Technical-Checks.md) checklists. Keep expected baseline failures separate. An isolated result never closes an outstanding integration check. Store run, base, head, dependency digests, selected checks and redacted proof at the checkpoint. Revalidate them on restart.


### WU-01 · Pin the book and desk examples

**Owner and prerequisites** · Ledger Engineer. Entry. Rules R1, R2, R3, R4.

**Input and boundary** · DepositBook@4 and JAVA-CLEAN@1 in core book tests.

**Work and exit** · Capture the unsupported command on the base. Build independent opening balances, hold and day fixtures with signed statement expectations for both accounts.

**Proof** · BV1, BV2, BV3. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if both statement sides cannot be observed. Keep the base failure and opening book digest.

### WU-02 · Bind commands to live approvals

**Owner and prerequisites** · Ledger Engineer. WU-01. Rules R1, R2, R3, R4.

**Input and boundary** · DepositBook@4 and JAVA-CLEAN@1 at the book command adapter.

**Work and exit** · Validate exact post and reversal shapes and current desk grants before decision lookup. Deny a replay after grant loss.

**Proof** · TV4, TV5. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if the verifier cannot bind the exact instruction or dual approval. Retain the input and denial matrix.

### WU-03 · Install immutable decision and journal storage

**Owner and prerequisites** · Ledger Engineer. WU-01. Rules R1, R3, R4.

**Input and boundary** · Corrections@2 and SQL-CHANGE@1 in V41__transfer_book.sql and the book persistence adapter.

**Work and exit** · Add the reference claim, unique original link, two journal sides and indexed statement projection. Implement committed winner lookup and typed conflict checks.

**Proof** · TV1, BV5. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Hold on migration drift, missing constraints or a replica read. Preserve the migration digest and primary plans.

### WU-04 · Post the funded pair atomically

**Owner and prerequisites** · Ledger Engineer. WU-02, WU-03. Rules R1, R2, R3, R4.

**Input and boundary** · DepositBook@4, JAVA-CLEAN@1 and SQL-CHANGE@1 in the posting use case.

**Work and exit** · Lock the open day and accounts in order. Apply holds and update the two liability balances and journal in one transaction. Persist business refusals and classify uncertain commits.

**Proof** · BV1, BV3, TV1, TV3, TV5. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if a hold can move outside the account lock. Save the post fault matrix and account reconciliation.

### WU-05 · Append a single linked correction

**Owner and prerequisites** · Ledger Engineer. WU-04. Rules R1, R2, R3, R4.

**Input and boundary** · Corrections@2 and SQL-CHANGE@1 in the correction use case and statement projection.

**Work and exit** · Serialize corrections on the original. Derive reversed legs, check availability and book on the current day. Exercise a competing debit, close and a lost commit reply.

**Proof** · BV2, BV4, BV5, TV2, TV3, TV6. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Hold if D1 can change after close or two corrections can claim one original. Retain the close trace and linked journal snapshots.

### WU-06 · Reconcile the complete book

**Owner and prerequisites** · Ledger Engineer. WU-05. Rules R1, R2, R3, R4.

**Input and boundary** · DepositBook@4 and SQL-CHANGE@1 in the integration suite with independent Ledger QA.

**Work and exit** · Rebuild per-account balances, validate direction against approvals and exercise the swapped-leg control. Combine the grant, collision, fault and day-close evidence on one candidate.

**Proof** · BV1, BV2, BV3, BV4, BV5, TV1, TV2, TV3, TV4, TV5, TV6. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop on any unexplained cent or undetected swap. Preserve QA differences and the candidate evidence digest.

### Combined exit

After the last dependency, run every B1 and T2 row on one candidate or named version tuple and record independent QA. The individual assertions above define the minimum local focus. The final run supersedes none of the preserved failures. Use the [checkpoint form](../../05-work-decomposition/Checkpoint.md).

---

Next · [Business Checks](Business-Checks.md)
