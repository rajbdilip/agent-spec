# PAY-118 · Work Units

**Process IBM MQ return notices without duplicate investigations**  
[Case index](README.md) · LAB 2.0.0 · 09 / 14

### Decomposition D1 · L

This change involves separate failure modes and integration decisions. Dependencies govern sequencing. Concurrent analysis is possible only for independent inputs. Edits sharing files, a schema, test namespace or deployment state must be serialised. Work on isolated components can start against frozen contracts. A test involving a later component is staged as a fixture now and repeated after integration.

| ID | Lead or stream | Delivery target | Depends on |
|---|---|---|---|
| WU-01 | Messaging Engineer | Expose restart and loss windows | Entry |
| WU-02 | Messaging Engineer | Classify notices without side effects | WU-01 |
| WU-03 | Messaging Engineer | Commit one inbox and case pair | WU-02 |
| WU-04 | Messaging Engineer | Make review moves atomic within MQ | WU-02 |
| WU-05 | Messaging Engineer | Coordinate recovery across both commits | WU-03, WU-04 |
| WU-06 | Messaging Engineer | Prove conservation across restart | WU-05 |

**Scope inherited by each unit** · [Technical context T1](Technical-Context.md), [Feature Spec F1](Feature-Spec.md) and [patterns](../../04-agent-spec/Patterns.md). return-intake@lab-v1 commits the MQ get before saving a case and remembers only transport IDs in memory. Limit edits to bank/returns/intake production and test code, V19__return_inbox.sql and disabled deploy/openshift/returns/ settings. Preserve the queue definitions, service identity, case closure workflow and refund system.

**Exit rule** · Exercise only. During an authorised run, show the unit’s named observable change and record each listed assertion in the [business](Business-Checks.md) and [technical](Technical-Checks.md) checklists. Keep expected baseline failures separate. An isolated result never closes an outstanding integration check. Store run, base, head, dependency digests, selected checks and redacted proof at the checkpoint. Revalidate them on restart.


### WU-01 · Expose restart and loss windows

**Owner and prerequisites** · Messaging Engineer. Entry. Rules R1, R2, R4.

**Input and boundary** · ReturnAdvice@3 and MQ-BOUNDARY@1 in the intake integration tests.

**Work and exit** · Capture the base behavior for a closed case with a fresh message ID. Add independent queue and register observations at the get and commit barriers.

**Proof** · BV2, TV2. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Hold if uncommitted gets cannot be distinguished from committed removals. Save the baseline broker and desk timeline.

### WU-02 · Classify notices without side effects

**Owner and prerequisites** · Messaging Engineer. WU-01. Rules R1, R2, R3.

**Input and boundary** · ReturnAdvice@3 and JAVA-CLEAN@1 in the intake adapter and domain.

**Work and exit** · Decode strict UTF-8, enforce the exact schema, compare typed facts and preserve original bytes for review. Separate payment and return identity.

**Proof** · BV1, BV4, TV6. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if the client converts bytes before capture or accepts duplicate fields. Preserve the exact fixture verdicts.

### WU-03 · Commit one inbox and case pair

**Owner and prerequisites** · Messaging Engineer. WU-02. Rules R1, R2, R3, R4.

**Input and boundary** · QueueHandling@5 and SQL-CHANGE@1 in V19 and the intake database adapter.

**Work and exit** · Claim the return ID, create the case in the same transaction and compare the committed winner on collision. Leave closure and changed facts untouched.

**Proof** · BV1, BV2, BV3, TV1, TV2. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Hold if case creation uses a different connection or independent transaction. Save the constraint plan and paired snapshots.

### WU-04 · Make review moves atomic within MQ

**Owner and prerequisites** · Messaging Engineer. WU-02. Rules R1, R2, R3, R4.

**Input and boundary** · QueueHandling@5 and MQ-BOUNDARY@1 in the worker and disabled intake settings.

**Work and exit** · Use the same connection and syncpoint for get and review put. Preserve all five evidence fields and pause every worker after a failed put or uncertain move.

**Proof** · BV3, BV4, TV4, TV5, TV6. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop on different managers, truncated evidence or an ineffective gate. Save the restricted decoder verdict and pause trace.

### WU-05 · Coordinate recovery across both commits

**Owner and prerequisites** · Messaging Engineer. WU-03, WU-04. Rules R1, R2, R3, R4.

**Input and boundary** · QueueHandling@5, JAVA-CLEAN@1 and MQ-BOUNDARY@1 in the intake use case.

**Work and exit** · Commit the get only after a durable case or confirmed duplicate. Back out unresolved database work at MQ. Divert at count three before storage. Require operator resolution after ambiguous MQ completion.

**Proof** · BV5, TV2, TV3, TV5, TV7. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Hold if any connection outcome is unknowable after reconciliation. Save both forced outcomes and the exhausted-case comparison.

### WU-06 · Prove conservation across restart

**Owner and prerequisites** · Messaging Engineer. WU-05. Rules R1, R2, R3, R4.

**Input and boundary** · ReturnAdvice@3 and MQ-BOUNDARY@1 in protected integration and desk regressions.

**Work and exit** · Run both replica orders, inject early get commit as a control, and reconcile input, cases and review evidence for each independent run. Check the historical cutover boundary.

**Proof** · BV1, BV2, BV3, BV4, BV5, TV1, TV2, TV3, TV4, TV5, TV6, TV7. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop on one missing delivery or overlapping old feed. Retain sanitized counts, control verdict and independent QA digest.

### Combined exit

After the last dependency, run every B1 and T2 row on one candidate or named version tuple and record independent QA. The individual assertions above define the minimum local focus. The final run supersedes none of the preserved failures. Use the [checkpoint form](../../05-work-decomposition/Checkpoint.md).

---

Next · [Business Checks](Business-Checks.md)
