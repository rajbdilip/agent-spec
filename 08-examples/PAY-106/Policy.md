# PAY-106 · Policy workstream

This is a scoped part of [A1](Agent-Spec.md). Inherit its feature, exact contracts, controls and recovery limits. [D1](Work-Units.md) owns dependencies across all workstreams. Use the same fixture set and keep consumer and provider versions paired. Parent checks remain outstanding until final integration.

| Work unit | Lead | Objective | Inputs from |
|---|---|---|---|
| WU-03 | Policy | Policy · define date, cap and cooling decisions | WU-01 |
| WU-04 | Policy | Policy · expose owner reads and changes | WU-02, WU-03 |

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

**Handoff** · Return the actual candidate ID and per-case evidence to the parent. The integration owner compares every consumer and provider with the frozen contract and repeats the complete acceptance set. PLAN ONLY.
