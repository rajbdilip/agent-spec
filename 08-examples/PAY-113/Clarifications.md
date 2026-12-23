# PAY-113 · Clarifications

**Show the bank trace on a completed transfer receipt**  
[Case index](README.md) · LAB 2.0.0 · 03 / 14

### Decision record I2 · simulated

The original request remains intact. The owning roles below have settled the listed interpretations for this exercise. Each decision supersedes any contrary informal suggestion in the sources.

| Finding | Decision owner | Agreed interpretation |
|---|---|---|
| I-1 | Payments product | R1 and R2 require a completed SGD FAST transfer and a verified settled record owned by the sender. |
| I-2 | Service owner | R3 keeps the original receipt. Underlying receipt failures retain existing errors. |
| I-3 | Channel owner | R4 requires explicit opt-in and a server switch. Existing clients retain their base shape. |

**Clarified outcome** · Sender opens receipt. Establish entitlement before enrichment. If an eligible valid trace arrives in budget, show it once. Otherwise keep the base receipt. Clear the field on navigation or account change. The switch suppresses new retrieval.

**Handoff** · The BA may prepare F1. Carry forward the [source ledger](Knowledge-Base.md). Material changes to a decision reopen its rules and dependent checks.

---

Next · [Knowledge Base](Knowledge-Base.md)
