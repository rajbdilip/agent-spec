# PAY-115 · Clarifications

**Rename or remove a saved beneficiary on iOS**  
[Case index](README.md) · LAB 2.0.0 · 03 / 14

### Decision record I2 · simulated

The original request remains intact. The owning roles below have settled the listed interpretations for this exercise. Each decision supersedes any contrary informal suggestion in the sources.

| Finding | Decision owner | Agreed interpretation |
|---|---|---|
| I-1 | Retail payments product owner | R1 and R3 show bank and masked ending alongside the nickname, including on the confirmation sheet. R4 binds the change to the selected record and displayed revision. A changed revision needs a new choice. |
| I-2 | Scheduled payments service owner | R3 refuses removal while an active schedule uses the beneficiary. Leave both B8 and S2 intact and explain the dependency. |
| I-3 | Beneficiary service owner | R4 requires an acknowledged 204 to claim success. On timeout retain the unconfirmed notice, issue one fresh read and never repeat the write automatically. R5 discards replies from a prior session. |

**Clarified outcome** · The manager opens A and distinguishes the two Rent entries by bank and ending. Rename validates the draft before Save. Remove shows a separate confirmation. The service checks rights, revision and any schedule dependency. A confirmed change reloads the list. A stale selection requires a new choice and a lost reply keeps an unconfirmed notice beside the latest read. A viewer can inspect the list without seeing management actions.

**Handoff** · The BA may prepare F1. Carry forward the [source ledger](Knowledge-Base.md). Material changes to a decision reopen its rules and dependent checks.

---

Next · [Knowledge Base](Knowledge-Base.md)
