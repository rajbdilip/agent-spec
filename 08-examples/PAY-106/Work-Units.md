# PAY-106 · Work Units

**Build a daily payment limit service from scratch**  
[Case index](README.md) · LAB 2.0.0 · 09 / 14

### Decomposition D1 · XL

This change involves several independently reviewed delivery boundaries. Dependencies govern sequencing. Concurrent analysis is possible only for independent inputs. Edits sharing files, a schema, test namespace or deployment state must be serialised. Work on isolated components can start against frozen contracts. A test involving a later component is staged as a fixture now and repeated after integration.

| ID | Lead or stream | Delivery target | Depends on |
|---|---|---|---|
| WU-01 | Foundation | Foundation · isolate the starter | Entry |
| WU-02 | Foundation | Foundation · own the data model | WU-01 |
| WU-03 | Policy | Policy · define date, cap and cooling decisions | WU-01 |
| WU-04 | Policy | Policy · expose owner reads and changes | WU-02, WU-03 |
| WU-05 | Reservations | Reservations · protect pooled capacity | WU-02, WU-03 |
| WU-06 | Reservations | Reservations · settle uncertainty | WU-05 |
| WU-07 | Operations | Operations · rehearse failure and restart | WU-04, WU-06 |
| WU-08 | Operations | Operations · prove the service contract | WU-07 |

**Scope inherited by each unit** · [Technical context T1](Technical-Context.md), [Feature Spec F1](Feature-Spec.md) and [patterns](../../04-agent-spec/Patterns.md). Bootstrap payment-limits@lab-v1 from service-starter@lab-v1 in an empty target. Own API, schema, simulator, manifests and runbook. No production dependency or external route.

**Exit rule** · Exercise only. During an authorised run, show the unit’s named observable change and record each listed assertion in the [business](Business-Checks.md) and [technical](Technical-Checks.md) checklists. Keep expected baseline failures separate. An isolated result never closes an outstanding integration check. Store run, base, head, dependency digests, selected checks and redacted proof at the checkpoint. Revalidate them on restart.


### WU-01 · Foundation · isolate the starter

**Owner and prerequisites** · Foundation. Entry. Rules R1, R4, R5.

**Input and boundary** · JAVA-CLEAN@1, approved service starter and service-owned build.

**Work and exit** · Replace sample routes and define the payment-limits identity, scope and health dependencies. Add bootstrap checks.

**Proof** · TV4, TV6. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop on an unapproved dependency. Keep the starter revision and empty-environment record.

### WU-02 · Foundation · own the data model

**Owner and prerequisites** · Foundation. WU-01. Rules R1, R3, R4, R5.

**Input and boundary** · SQL-CHANGE@1 initial schema.

**Work and exit** · Install policy, receipt, reservation and audit tables with owner-scoped keys. Repeat the migration in an empty lab.

**Proof** · TV5, TV6. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Hold any cross-tenant collision. Save DDL and migration history.

### WU-03 · Policy · define date, cap and cooling decisions

**Owner and prerequisites** · Policy. WU-01. Rules R1, R2, R3, R5.

**Input and boundary** · Domain rules with bank-clock fixture.

**Work and exit** · Model effective and pending caps with an exact expiry instant. Distinguish cancellation, replacement and decrease.

**Proof** · BV1, BV2, BV3, TV7. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if proof age changes activation time. Save boundary decisions.

### WU-04 · Policy · expose owner reads and changes

**Owner and prerequisites** · Policy. WU-02, WU-03. Rules R1, R2, R3, R5.

**Input and boundary** · HTTP@1 customer contract and transaction port.

**Work and exit** · Bind owner, proof and revision. Return original receipt on authorised replay and reject conflicting changes.

**Proof** · BV1, BV2, BV3, TV2, TV4, TV7. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Hold if a different owner can read capacity. Save redacted access matrix.

### WU-05 · Reservations · protect pooled capacity

**Owner and prerequisites** · Reservations. WU-02, WU-03. Rules R1, R3, R4, R5.

**Input and boundary** · Reservation port and owner lock.

**Work and exit** · Serialise capacity and persist one decision per payment. Reject unavailable dependencies and preserve denials.

**Proof** · BV4, TV1, TV3, TV5. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if the race admits more than 90000 cents. Save the decision timeline.

### WU-06 · Reservations · settle uncertainty

**Owner and prerequisites** · Reservations. WU-05. Rules R3, R4, R5.

**Input and boundary** · OrchestratorPort@2 simulator and reservation transitions.

**Work and exit** · Implement confirm, release and recovery without an automatic expiry. Keep prior-day accounting stable.

**Proof** · BV5, BV6, TV3, TV6. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Hold if a release credits the current day incorrectly. Save reservation and audit joins.

### WU-07 · Operations · rehearse failure and restart

**Owner and prerequisites** · Operations. WU-04, WU-06. Rules R1, R4, R5.

**Input and boundary** · OpenShift manifests, readiness and runbook.

**Work and exit** · Exercise loss of storage, aged reservations, fail-closed decisions and operator reconciliation. No route activation.

**Proof** · BV6, TV4, TV5, TV6. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop on loss of durable evidence. Save readiness and alert timeline.

### WU-08 · Operations · prove the service contract

**Owner and prerequisites** · Operations. WU-07. Rules R1, R2, R3, R4, R5.

**Input and boundary** · Independent integration against simulator and MariaDB.

**Work and exit** · Rebuild from empty target and run every customer and workload case. Compare outcomes to an independent allowance calculation.

**Proof** · BV1, BV2, BV3, BV4, BV5, BV6, TV1, TV2, TV3, TV4, TV5, TV6, TV7. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop on approval without capacity. Save contract, image, schema and simulator versions.

### Combined exit

After the last dependency, run every B1 and T2 row on one candidate or named version tuple and record independent QA. The individual assertions above define the minimum local focus. The final run supersedes none of the preserved failures. Use the [checkpoint form](../../05-work-decomposition/Checkpoint.md).

---

Next · [Business Checks](Business-Checks.md)
