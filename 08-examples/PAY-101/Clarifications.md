# PAY-101 · Clarifications

**Show a network-accepted payment as processing**  
[Case index](README.md) · LAB 2.0.0 · 03 / 14

### Decision record I2 · simulated

The original request remains intact. The owning roles below have settled the listed interpretations for this exercise. Each decision supersedes any contrary informal suggestion in the sources.

| Finding | Decision owner | Agreed interpretation |
|---|---|---|
| I-1 | Product owner | R1 requires PROCESSING regardless of elapsed time. |
| I-2 | Operations | R2 maps null and unknown values to UNKNOWN. |
| I-3 | Access owner | R3 requires the same 404 body for both. R4 prohibits write effects. |

**Clarified outcome** · An entitled payer opens and refreshes the detail. Preserve the amount and ID. Show processing until the settlement record is committed. A read outage must remain distinguishable from an unknown status.

**Handoff** · The BA may prepare F1. Carry forward the [source ledger](Knowledge-Base.md). Material changes to a decision reopen its rules and dependent checks.

---

Next · [Knowledge Base](Knowledge-Base.md)
