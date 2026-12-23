# PAY-102 · Work Units

**Prevent duplicate payment instructions on simultaneous retry**  
[Case index](README.md) · LAB 2.0.0 · 09 / 14

### Decomposition D1 · L

This change involves separate failure modes and integration decisions. Dependencies govern sequencing. Concurrent analysis is possible only for independent inputs. Edits sharing files, a schema, test namespace or deployment state must be serialised. Work on isolated components can start against frozen contracts. A test involving a later component is staged as a fixture now and repeated after integration.

| ID | Lead or stream | Delivery target | Depends on |
|---|---|---|---|
| WU-01 | Service Engineer | Reproduce the two-replica failure | Entry |
| WU-02 | Service Engineer | Bind access and typed input | WU-01 |
| WU-03 | Service Engineer | Make the claim and writes atomic | WU-01 |
| WU-04 | Service Engineer | Resolve replay, changed requests and unknown outcomes | WU-02, WU-03 |
| WU-05 | Service Engineer | Challenge admission across restarts and identities | WU-04 |

**Scope inherited by each unit** · [Technical context T1](Technical-Context.md), [Feature Spec F1](Feature-Spec.md) and [patterns](../../04-agent-spec/Patterns.md). transfer-admission@lab-v1 pre-checks outside the write transaction. The receipt is saved too late to protect the transfer. Restrict changes to admission and tests, with no schema or relay change.

**Exit rule** · Exercise only. During an authorised run, show the unit’s named observable change and record each listed assertion in the [business](Business-Checks.md) and [technical](Technical-Checks.md) checklists. Keep expected baseline failures separate. An isolated result never closes an outstanding integration check. Store run, base, head, dependency digests, selected checks and redacted proof at the checkpoint. Revalidate them on restart.


### WU-01 · Reproduce the two-replica failure

**Owner and prerequisites** · Service Engineer. Entry. Rules R1.

**Input and boundary** · RetryLab@2 barrier and staff export in admission tests.

**Work and exit** · Stage simultaneous attempts and preserve the intended failing TV1 on the old path. Run sequential BV1 separately as a characterization that may already pass. Rerun both on the final candidate.

**Proof** · BV1, TV1. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · If both writers cannot be held at the barrier, stop. Preserve the initial trace and failing counts.

### WU-02 · Bind access and typed input

**Owner and prerequisites** · Service Engineer. WU-01. Rules R1, R2, R3, R5.

**Input and boundary** · HTTP@1, admission boundary.

**Work and exit** · Enforce error order, validate amount and key and recheck current ownership before lookup.

**Proof** · BV5, TV5, TV9, TV10. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop on ambiguous access precedence. Save the denial matrix and input corpus revision.

### WU-03 · Make the claim and writes atomic

**Owner and prerequisites** · Service Engineer. WU-01. Rules R1, R3, R4, R5.

**Input and boundary** · SQL-CHANGE@1, JAVA-CLEAN@1. Existing transaction port.

**Work and exit** · Claim the unique identity first. Commit the receipt, transfer and event together. Inject failure on each boundary.

**Proof** · BV4, TV1, TV3, TV4, TV11, TV5. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if any participant uses a separate transaction. Save the join and rollback reports.

### WU-04 · Resolve replay, changed requests and unknown outcomes

**Owner and prerequisites** · Service Engineer. WU-02, WU-03. Rules R1, R2, R3, R4, R5.

**Input and boundary** · API@8 and storage@5. Application admission use case.

**Work and exit** · Read the committed winner after claim conflict and classify denial, lock timeout and unrelated errors. Never auto-submit on uncertainty.

**Proof** · BV2, TV2, TV6, TV7, TV8, BV5. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Hold on an error indistinguishable from replay. Save the timeout trace and collision results.

### WU-05 · Challenge admission across restarts and identities

**Owner and prerequisites** · Service Engineer. WU-04. Rules R1, R2, R3, R4, R5.

**Input and boundary** · RetryLab@2 full integration and protected QA controls.

**Work and exit** · Run two legitimate instructions, test revoked and changed eligibility, inject the orphan and rerun every check on one candidate.

**Proof** · BV1, BV2, BV3, BV4, BV5, TV1, TV2, TV3, TV4, TV5, TV6, TV7, TV8, TV9, TV10, TV11. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if any result predates the verified candidate. Save the complete journal comparison and QA challenge.

### Combined exit

After the last dependency, run every B1 and T2 row on one candidate or named version tuple and record independent QA. The individual assertions above define the minimum local focus. The final run supersedes none of the preserved failures. Use the [checkpoint form](../../05-work-decomposition/Checkpoint.md).

---

Next · [Business Checks](Business-Checks.md)
