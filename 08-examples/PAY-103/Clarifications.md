# PAY-103 · Clarifications

**Filter payment history by debit or credit**  
[Case index](README.md) · LAB 2.0.0 · 03 / 14

### Decision record I2 · simulated

The original request remains intact. The owning roles below have settled the listed interpretations for this exercise. Each decision supersedes any contrary informal suggestion in the sources.

| Finding | Decision owner | Agreed interpretation |
|---|---|---|
| I-1 | Cash management product owner | R1 keeps E02 in DEBIT and puts E04 in CREDIT. Both store positive SGD 10.00 magnitudes. |
| I-2 | Payment history API owner | R2 accepts one decoded uppercase DEBIT or CREDIT only. Reject every repeat with 400 INVALID_DIRECTION after the R3 access check and existing paging validation. Only omission means all directions. |
| I-3 | Reconciliation operations lead | R3 counts the authorised matches before paging, so A credit page 2 of size 2 returns no rows and total 3. R4 keeps count and list on one snapshot. A later request can return 4 after E08. |

**Clarified outcome** · The analyst chooses A and CREDIT. The service verifies identity and account access, validates the page and direction, then returns E04 and E03 with total 3. The analyst retrieves E01 on the next page. A fourth credit posted after that search appears on refresh. The same analyst asking for B gets the same unavailable response as for a missing account, even with a malformed filter.

**Handoff** · The BA may prepare F1. Carry forward the [source ledger](Knowledge-Base.md). Material changes to a decision reopen its rules and dependent checks.

---

Next · [Knowledge Base](Knowledge-Base.md)
