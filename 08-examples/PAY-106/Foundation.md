# PAY-106 · Foundation workstream

This is a scoped part of [A1](Agent-Spec.md). Inherit its feature, exact contracts, controls and recovery limits. [D1](Work-Units.md) owns dependencies across all workstreams. Use the same fixture set and keep consumer and provider versions paired. Parent checks remain outstanding until final integration.

| Work unit | Lead | Objective | Inputs from |
|---|---|---|---|
| WU-01 | Foundation | Foundation · isolate the starter | Entry |
| WU-02 | Foundation | Foundation · own the data model | WU-01 |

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

**Handoff** · Return the actual candidate ID and per-case evidence to the parent. The integration owner compares every consumer and provider with the frozen contract and repeats the complete acceptance set. PLAN ONLY.
