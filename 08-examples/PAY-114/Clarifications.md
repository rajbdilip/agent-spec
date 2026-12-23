# PAY-114 · Clarifications

**Review and approve a corporate payment in Angular**  
[Case index](README.md) · LAB 2.0.0 · 03 / 14

### Decision record I2 · simulated

The original request remains intact. The owning roles below have settled the listed interpretations for this exercise. Each decision supersedes any contrary informal suggestion in the sources.

| Finding | Decision owner | Agreed interpretation |
|---|---|---|
| I-1 | Corporate Payments Product owner | R2 and R3 bind confirmation to the reviewed version. A 409 clears the old details. Reload, review and confirm the new version explicitly. |
| I-2 | Approval service owner | R3 and R4 show unconfirmed at the five-second boundary. Only Check status is available on this open detail. A pending or failed read remains unresolved, and an approved read confirms approval without implying settlement. |
| I-3 | Corporate mandate owner | R1 requires a pending record, service approval permission and a viewer distinct from the maker. R5 clears the dialog when the active identity or organisation changes. |

**Clarified outcome** · C2 reads P40 and reviews the account, beneficiary, amount and reference in a keyboard-accessible dialog. Cancel returns to the detail. Confirm locks the controls while the existing service checks the mandate and version. A conflict sends C2 back through a fresh review. A lost reply allows a status read only. A confirmed approval still awaits execution. Changing organisation closes the dialog and clears prior messages.

**Handoff** · The BA may prepare F1. Carry forward the [source ledger](Knowledge-Base.md). Material changes to a decision reopen its rules and dependent checks.

---

Next · [Knowledge Base](Knowledge-Base.md)
