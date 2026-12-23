# PAY-104 · Web workstream

This is a scoped part of [A1](Agent-Spec.md). Inherit its feature, exact contracts, controls and recovery limits. [D1](Work-Units.md) owns dependencies across all workstreams. Use the same fixture set and keep consumer and provider versions paired. The parent plan retains WU-09 and WU-10 under Joined QA. Neither component may close those checks on its own.

| Work unit | Lead | Objective | Inputs from |
|---|---|---|---|
| WU-08 | Web | Deliver the web journey | WU-04, WU-05 |

### WU-08 · Deliver the web journey

**Owner and prerequisites** · Web. WU-04, WU-05. Rules R1, R2, R3, R4, R5.

**Input and boundary** · ANGULAR@1 transfers page and reviewed API client.

**Work and exit** · Expose Later only with capability. Handle cutoff, ambiguous response and logout. Render the submitted tracker link, decline and missed messages using a stub first and both joined builds again.

**Proof** · BV2, BV3, TV7, BV4, BV5, TV6, BV6, BV7, BV9, BV10. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop on stale session data. Keep browser capture and API digest.

**Handoff** · Return the actual candidate ID and per-case evidence to the parent. The integration owner compares every consumer and provider with the frozen contract and repeats the complete acceptance set. PLAN ONLY.
