# PAY-117 · Clarifications

**Post and reverse a transfer in the core banking ledger**  
[Case index](README.md) · LAB 2.0.0 · 03 / 14

### Decision record I2 · simulated

The original request remains intact. The owning roles below have settled the listed interpretations for this exercise. Each decision supersedes any contrary informal suggestion in the sources.

| Finding | Decision owner | Agreed interpretation |
|---|---|---|
| I-1 | Deposit Operations lead | R1 and R2 require available funds on the account being debited, including B1 during reversal. Refuse the entire correction on a shortfall and return it to the desk. |
| I-2 | Book controller | R3 appends the exact opposite pair on the current open day, linked to the immutable original. Only one full correction is allowed. |
| I-3 | Correction desk owner | R4 recovers the original decision on identical retry. New attempts after a known refusal need a fresh approval and reference. R1 rechecks authority on every call. |

**Clarified outcome** · The transfer desk presents an approved instruction. Core checks both accounts and available funds, then returns either a refusal or the posted reference with both statements updated. A lost response sends the desk back to that same reference. For a confirmed error, the correction desk obtains dual approval. Core debits the recipient and credits the original sender on the open day or returns a shortfall to the desk without moving funds.

**Handoff** · The BA may prepare F1. Carry forward the [source ledger](Knowledge-Base.md). Material changes to a decision reopen its rules and dependent checks.

---

Next · [Knowledge Base](Knowledge-Base.md)
