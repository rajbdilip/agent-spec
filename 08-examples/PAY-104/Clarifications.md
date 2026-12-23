# PAY-104 · Clarifications

**Schedule a one-off SGD remittance**  
[Case index](README.md) · LAB 2.0.0 · 03 / 14

### Decision record I2 · simulated

The original request remains intact. The owning roles below have settled the listed interpretations for this exercise. Each decision supersedes any contrary informal suggestion in the sources.

| Finding | Decision owner | Agreed interpretation |
|---|---|---|
| I-1 | Product | R1 allows tomorrow through day 30 inclusive, Singapore dates including holidays. |
| I-2 | Operations | R3 checks bank time under lock. At 09:00 cancellation is locked. |
| I-3 | Payments risk | R4 and R5 recheck the saved payee and capacity. Never submit after the window. Show declined or missed. |
| I-4 | Retail Remittances | R2 and R3 require current permission and ownership. A changed payload cannot reuse the request key. A fresh approved key represents another intent. Unknown creation uses same-key retry. Unknown cancellation only refreshes. For an owner who remains authorised, an exact same-key creation replay returns the existing ID and current state even when the date is no longer eligible for creation. An already committed cancellation remains successful on repeat, including after cutoff. The lock-time cutoff applies only to a first cancellation. |
| I-5 | Payments risk | R4 and R5 keep the original pending, allow refresh only and expose a terminal missed status with no late admission. |

**Clarified outcome** · Customer chooses Later or retains Now. A valid schedule creates an identity without moving money. Before cutoff the owner can cancel. During the execution window eligibility determines submission or decline. An unsubmitted schedule at expiry becomes missed. Submitted links to the ordinary tracker.

**Handoff** · The BA may prepare F1. Carry forward the [source ledger](Knowledge-Base.md). Material changes to a decision reopen its rules and dependent checks.

---

Next · [Knowledge Base](Knowledge-Base.md)
