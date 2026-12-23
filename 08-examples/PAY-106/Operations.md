# PAY-106 · Operations workstream

This is a scoped part of [A1](Agent-Spec.md). Inherit its feature, exact contracts, controls and recovery limits. [D1](Work-Units.md) owns dependencies across all workstreams. Use the same fixture set and keep consumer and provider versions paired. Parent checks remain outstanding until final integration.

| Work unit | Lead | Objective | Inputs from |
|---|---|---|---|
| WU-07 | Operations | Operations · rehearse failure and restart | WU-04, WU-06 |
| WU-08 | Operations | Operations · prove the service contract | WU-07 |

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

**Handoff** · Return the actual candidate ID and per-case evidence to the parent. The integration owner compares every consumer and provider with the frozen contract and repeats the complete acceptance set. PLAN ONLY.
