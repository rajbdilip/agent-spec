# PAY-109 · Clarifications

**Extract transfer amount validation without changing decisions**  
[Case index](README.md) · LAB 2.0.0 · 03 / 14

### Decision record I2 · simulated

The original request remains intact. The owning roles below have settled the listed interpretations for this exercise. Each decision supersedes any contrary informal suggestion in the sources.

| Finding | Decision owner | Agreed interpretation |
|---|---|---|
| I-1 | Channel contract owners | R1 and R4 require identical business decisions while preserving retail 422 with code and adviser 200 with valid false and reason. Each success retains its original field names. |
| I-2 | Domestic transfers product owner | R2 and R3 check the original string. Count all digits including trailing fractional zeroes. JPY 1.0 fails PRECISION. SGD 0001.2 converts to 120 minor units after validation. |
| I-3 | Domestic transfers product owner | R2 and R3 stop at the first failure in currency, format, precision and range order. Under R4 the channel still rejects malformed representations before invoking the amount rule. |

**Clarified outcome** · The customer enters an amount on preview or an adviser checks it for the customer. Each channel authenticates and binds its own request. The shared rule returns exact minor units or the first rejection reason. Each channel presents that decision in its existing format. Binding errors and service failures retain their own responses. No payment is submitted.

**Handoff** · The BA may prepare F1. Carry forward the [source ledger](Knowledge-Base.md). Material changes to a decision reopen its rules and dependent checks.

---

Next · [Knowledge Base](Knowledge-Base.md)
