# PAY-116 · Clarifications

**Confirm an Android payment and recover a lost result**  
[Case index](README.md) · LAB 2.0.0 · 03 / 14

### Decision record I2 · simulated

The original request remains intact. The owning roles below have settled the listed interpretations for this exercise. Each decision supersedes any contrary informal suggestion in the sources.

| Finding | Decision owner | Agreed interpretation |
|---|---|---|
| I-1 | Retail transfers product owner | R1 displays the exact total debit for review. R3 shows Payment processing after admission and reserves Payment completed for an explicit COMPLETED decision. |
| I-2 | Transfer service owner | R2 requires a durable reference before dispatch. R4 allows only status reads while the reference is unresolved, including after READY. Only an R3 decision releases the block, including bank-confirmed expiry. |
| I-3 | Mobile identity owner | R5 scopes the protected reference by tenant, payer and debit account and clears the visible state on sign-out. R4 resumes U1's Q70 ahead of Q71 on return. U2's own Q70 remains independent. |

**Clarified outcome** · The payer reviews the two masked accounts and total, then approves through the existing broker. The device records the review reference before sending one confirmation. The bank may decline, expire, accept or complete the payment. If the result is missing, reopening this account checks the attempted review before offering a new one. A READY response leaves the outcome unknown. A different payer starts in a separate account context.

**Handoff** · The BA may prepare F1. Carry forward the [source ledger](Knowledge-Base.md). Material changes to a decision reopen its rules and dependent checks.

---

Next · [Knowledge Base](Knowledge-Base.md)
