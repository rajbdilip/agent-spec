# PAY-101 · Work Units

**Show a network-accepted payment as processing**  
[Case index](README.md) · LAB 2.0.0 · 09 / 14

### Decomposition D1 · XS

This change involves one local correction with a protected neighbour. Dependencies govern sequencing. Concurrent analysis is possible only for independent inputs. Edits sharing files, a schema, test namespace or deployment state must be serialised. Work on isolated components can start against frozen contracts. A test involving a later component is staged as a fixture now and repeated after integration.

| ID | Lead or stream | Delivery target | Depends on |
|---|---|---|---|
| WU-01 | Service Engineer | Correct the detail projection and protect adjacent reads | Entry |

**Scope inherited by each unit** · [Technical context T1](Technical-Context.md), [Feature Spec F1](Feature-Spec.md) and [patterns](../../04-agent-spec/Patterns.md). payments-api@lab-v1 translates states for detail and search. Scope the correction to the detail projection and tests. Preserve persistence, caching policy and search.

**Exit rule** · Exercise only. During an authorised run, show the unit’s named observable change and record each listed assertion in the [business](Business-Checks.md) and [technical](Technical-Checks.md) checklists. Keep expected baseline failures separate. An isolated result never closes an outstanding integration check. Store run, base, head, dependency digests, selected checks and redacted proof at the checkpoint. Revalidate them on restart.


### WU-01 · Correct the detail projection and protect adjacent reads

**Owner and prerequisites** · Service Engineer. Entry. Rules R1, R2, R3, R4.

**Input and boundary** · JAVA-CLEAN@1, HTTP@1. Detail adapter and its tests only.

**Work and exit** · Capture the false completion. Correct the projection, cover every status, a committed transition, denial, read failure and zero side effects.

**Proof** · BV1, BV2, BV3, BV4, BV5, TV1, TV2, TV3, TV4, TV5. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Hold if the mapping also alters search. Save the two projections, transition trace and candidate head before resuming.

### Combined exit

After the last dependency, run every B1 and T2 row on one candidate or named version tuple and record independent QA. The individual assertions above define the minimum local focus. The final run supersedes none of the preserved failures. Use the [checkpoint form](../../05-work-decomposition/Checkpoint.md).

---

Next · [Business Checks](Business-Checks.md)
