# PAY-107 · Clarifications

**Connect domestic transfers to a new clearing network**  
[Case index](README.md) · LAB 2.0.0 · 03 / 14

### Decision record I2 · simulated

The original request remains intact. The owning roles below have settled the listed interpretations for this exercise. Each decision supersedes any contrary informal suggestion in the sources.

| Finding | Decision owner | Agreed interpretation |
|---|---|---|
| I-1 | Domestic Payments owner | R2 keeps Processing and the hold until a matching final SETTLED or REJECTED result reaches the bridge. |
| I-2 | Clearing Operations lead | R3 allows at most one submission. Look up the same reference at 30, 120 and 600 seconds from the recorded attempt. Escalate unresolved work without resubmitting. |
| I-3 | Payment Bridge owner | R1 preserves the original tuple and sends changed instructions to operations. R2 and R3 require immediate review for conflicting successful replies. R4 allows only one logical terminal event. |

**Clarified outcome** · The bridge hands over a funded transfer already showing Processing. The adapter preserves the account digits and sends one credit. A final match lets the bridge complete the transfer or fail it and release the hold. A missing answer starts status inquiries. A mismatch goes directly to operations. If inquiries end without a decision, the customer stays in Processing and the desk receives one case for reconciliation.

**Handoff** · The BA may prepare F1. Carry forward the [source ledger](Knowledge-Base.md). Material changes to a decision reopen its rules and dependent checks.

---

Next · [Knowledge Base](Knowledge-Base.md)
