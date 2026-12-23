# PAY-112 · Work Units

**Move the receipt service to the approved Spring Boot 3.x baseline**  
[Case index](README.md) · LAB 2.0.0 · 09 / 14

### Decomposition D1 · M

This change involves a bounded component change with interacting cases. Dependencies govern sequencing. Concurrent analysis is possible only for independent inputs. Edits sharing files, a schema, test namespace or deployment state must be serialised. Work on isolated components can start against frozen contracts. A test involving a later component is staged as a fixture now and repeated after integration.

| ID | Lead or stream | Delivery target | Depends on |
|---|---|---|---|
| WU-01 | Service Engineer | Select and pin the runtime graph | Entry |
| WU-02 | Service Engineer | Preserve receipt visibility | WU-01 |
| WU-03 | Service Engineer | Challenge mixed consumer semantics | WU-01 |
| WU-04 | Service Engineer | Qualify recovery and runtime behaviour | WU-02, WU-03 |

**Scope inherited by each unit** · [Technical context T1](Technical-Context.md), [Feature Spec F1](Feature-Spec.md) and [patterns](../../04-agent-spec/Patterns.md). receipt-service@lab-v1 permits pom.xml, the build lock and compatibility tests only. Keep Java 21 and the platform-approved mirror. All lab version strings are synthetic.

**Exit rule** · Exercise only. During an authorised run, show the unit’s named observable change and record each listed assertion in the [business](Business-Checks.md) and [technical](Technical-Checks.md) checklists. Keep expected baseline failures separate. An isolated result never closes an outstanding integration check. Store run, base, head, dependency digests, selected checks and redacted proof at the checkpoint. Revalidate them on restart.


### WU-01 · Select and pin the runtime graph

**Owner and prerequisites** · Service Engineer. Entry. Rules R1.

**Input and boundary** · PlatformMatrix@12 and BootMirror@12.

**Work and exit** · Build the baseline and approved candidate. Compare effective model, lock, binary libraries and plugin versions.

**Proof** · TV1, BV5. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Hold unexplained artifacts. Save mirror revision and image IDs.

### WU-02 · Preserve receipt visibility

**Owner and prerequisites** · Service Engineer. WU-01. Rules R2, R4.

**Input and boundary** · Read API compatibility tests.

**Work and exit** · Compare entitled, denied, missing and unavailable responses across both images.

**Proof** · BV1, BV2, BV4. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop on a body or error change. Save the redacted response diff.

### WU-03 · Challenge mixed consumer semantics

**Owner and prerequisites** · Service Engineer. WU-01. Rules R3.

**Input and boundary** · MQ-BOUNDARY@1 and inbox fixture.

**Work and exit** · Deliver duplicate and invalid events and interrupt commit and acknowledgement. Recover with the alternate image.

**Proof** · BV3, TV2, TV3, TV6. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Hold on an extra receipt or lost event. Save committed IDs and broker counts.

### WU-04 · Qualify recovery and runtime behaviour

**Owner and prerequisites** · Service Engineer. WU-02, WU-03. Rules R1, R2, R4.

**Input and boundary** · Controlled pod profile, probe sequence and load fixture.

**Work and exit** · Measure readiness, both p95 limits and runtime inventory. Reconcile original and candidate service contracts.

**Proof** · BV4, BV5, TV4, TV5. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop on a changed workload or failed probe bound. Keep both latency distributions and inventory.

### Combined exit

After the last dependency, run every B1 and T2 row on one candidate or named version tuple and record independent QA. The individual assertions above define the minimum local focus. The final run supersedes none of the preserved failures. Use the [checkpoint form](../../05-work-decomposition/Checkpoint.md).

---

Next · [Business Checks](Business-Checks.md)
