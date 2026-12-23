# PAY-108 · Clarifications

**Partition transaction history without losing global uniqueness**  
[Case index](README.md) · LAB 2.0.0 · 03 / 14

### Decision record I2 · simulated

The original request remains intact. The owning roles below have settled the listed interpretations for this exercise. Each decision supersedes any contrary informal suggestion in the sources.

| Finding | Decision owner | Agreed interpretation |
|---|---|---|
| I-1 | Statements Product | R3 uses Singapore boundaries with the original cursor order. |
| I-2 | Data owner | R2 requires global IDs and tenant-wide references. |
| I-3 | Service owner | R4 keeps reads and appends live, retaining both copies during rollback. |

**Clarified outcome** · Customers page through statements, then open an authorised detail. New history keeps arriving during migration. Old and new readers must agree. The operator can switch back without losing a committed append.

**Handoff** · The BA may prepare F1. Carry forward the [source ledger](Knowledge-Base.md). Material changes to a decision reopen its rules and dependent checks.

---

Next · [Knowledge Base](Knowledge-Base.md)
