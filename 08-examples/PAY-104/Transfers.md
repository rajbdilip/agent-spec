# PAY-104 · Transfers workstream

This is a scoped part of [A1](Agent-Spec.md). Inherit its feature, exact contracts, controls and recovery limits. [D1](Work-Units.md) owns dependencies across all workstreams. Use the same fixture set and keep consumer and provider versions paired. The parent plan retains WU-09 and WU-10 under Joined QA. Neither component may close those checks on its own.

| Work unit | Lead | Objective | Inputs from |
|---|---|---|---|
| WU-01 | Transfers | Freeze contract and characterise Now | Entry |
| WU-02 | Transfers | Define valid dates, amounts and payee snapshot | WU-01 |
| WU-03 | Transfers | Persist a schedule and its mandate | WU-01 |
| WU-04 | Transfers | Create and replay one instruction | WU-02, WU-03 |
| WU-05 | Transfers | Read and cancel under lock | WU-04 |
| WU-06 | Transfers | Claim due work and recheck eligibility | WU-02, WU-03 |
| WU-07 | Transfers | Prove crash-safe handoff | WU-06 |

### WU-01 · Freeze contract and characterise Now

**Owner and prerequisites** · Transfers. Entry. Rules R1, R2, R5.

**Input and boundary** · HTTP@1. Existing transfer API and browser compatibility tests.

**Work and exit** · Pin capabilities and shared API digest. Record the legacy Now path and old client responses.

**Proof** · TV8, BV9. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if old clients reject additive fields. Save the old-old matrix cell.

### WU-02 · Define valid dates, amounts and payee snapshot

**Owner and prerequisites** · Transfers. WU-01. Rules R1, R2.

**Input and boundary** · JAVA-CLEAN@1 schedule domain.

**Work and exit** · Cover Singapore midnight, inclusive day 30 and amount units. Preserve the approved payee version.

**Proof** · BV1, TV1, BV8. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Hold on an unpinned clock. Save the date boundary corpus.

### WU-03 · Persist a schedule and its mandate

**Owner and prerequisites** · Transfers. WU-01. Rules R2, R3.

**Input and boundary** · SQL-CHANGE@1 schedule migration and request registry.

**Work and exit** · Keep one schedule per owner and key with an index supporting due work. Test contention using a persistence fixture before HTTP integration.

**Proof** · TV2. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Block a schema allowing two identities. Save the schema snapshot and race records.

### WU-04 · Create and replay one instruction

**Owner and prerequisites** · Transfers. WU-02, WU-03. Rules R1, R2, R3.

**Input and boundary** · Transfers service creation endpoint and approval port.

**Work and exit** · Persist the accepted mandate and return the original schedule on matching retries. Do not reserve funds.

**Proof** · BV1, BV2, TV1, TV2, BV6, BV8, BV10. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop on a second mandate consumption. Save request and response snapshots.

### WU-05 · Read and cancel under lock

**Owner and prerequisites** · Transfers. WU-04. Rules R2, R3.

**Input and boundary** · Transfers schedule read and cancel endpoints.

**Work and exit** · Resolve rights, repeat cancellation and cutoff under the authoritative clock.

**Proof** · BV3, TV3, BV6, BV10. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Hold if cancellation succeeds at 09:00. Retain the lock timeline.

### WU-06 · Claim due work and recheck eligibility

**Owner and prerequisites** · Transfers. WU-02, WU-03. Rules R4, R5.

**Input and boundary** · Schedule worker and existing admission port.

**Work and exit** · Evaluate once per locked row with the pinned payee and current limits. Distinguish outages from denials and expiry.

**Proof** · BV4, TV5, TV6, BV7. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Hold on a late retry. Save the 09:59:45 and 10:00 observations.

### WU-07 · Prove crash-safe handoff

**Owner and prerequisites** · Transfers. WU-06. Rules R4, R5.

**Input and boundary** · Worker and transfer transaction boundary.

**Work and exit** · Use the schedule origin to protect acceptance. Join status, outbox and audit at commit.

**Proof** · BV5, TV4. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if any orphan remains. Save the writer timeline and event counts.

**Handoff** · Return the actual candidate ID and per-case evidence to the parent. The integration owner compares every consumer and provider with the frozen contract and repeats the complete acceptance set. PLAN ONLY.
