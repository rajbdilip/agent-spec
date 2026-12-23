# PAY-106 · Clarifications

**Build a daily payment limit service from scratch**  
[Case index](README.md) · LAB 2.0.0 · 03 / 14

### Decision record I2 · simulated

The original request remains intact. The owning roles below have settled the listed interpretations for this exercise. Each decision supersedes any contrary informal suggestion in the sources.

| Finding | Decision owner | Agreed interpretation |
|---|---|---|
| I-1 | Risk | R2 starts 12 hours at server approval. A decrease is immediate. A direct decrease clears a pending increase even below current usage. |
| I-2 | Product | R3 and R4 reserve against the original Singapore date. Never credit today's allowance with yesterday's release. |
| I-3 | Operations | R4 R5 retain it for reconciliation. Retry only with the same identity. |

**Clarified outcome** · An owner views the available balance or confirms a cap change. The orchestrator reserves capacity before submission. On acceptance it confirms, on definitive failure it releases. Unknown outcomes stay reserved. An increase is pending for twelve hours and may be replaced.

**Handoff** · The BA may prepare F1. Carry forward the [source ledger](Knowledge-Base.md). Material changes to a decision reopen its rules and dependent checks.

---

Next · [Knowledge Base](Knowledge-Base.md)
