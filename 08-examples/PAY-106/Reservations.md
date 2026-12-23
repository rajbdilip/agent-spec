# PAY-106 · Reservations workstream

This is a scoped part of [A1](Agent-Spec.md). Inherit its feature, exact contracts, controls and recovery limits. [D1](Work-Units.md) owns dependencies across all workstreams. Use the same fixture set and keep consumer and provider versions paired. Parent checks remain outstanding until final integration.

| Work unit | Lead | Objective | Inputs from |
|---|---|---|---|
| WU-05 | Reservations | Reservations · protect pooled capacity | WU-02, WU-03 |
| WU-06 | Reservations | Reservations · settle uncertainty | WU-05 |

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

**Handoff** · Return the actual candidate ID and per-case evidence to the parent. The integration owner compares every consumer and provider with the frozen contract and repeats the complete acceptance set. PLAN ONLY.
