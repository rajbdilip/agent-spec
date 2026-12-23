# PAY-104 · Intent Review

**Schedule a one-off SGD remittance**  
[Case index](../README.md) · LAB 2.0.0 · 02 / 14

**READY FOR BA · analysis only**. I1 identifies the sponsor, actor and intended change. Execution of a cancelled or expired instruction or payment to an altered beneficiary. The following questions require a decision before FEATURE READY.

| Finding | Question for analysis | Consequence of guessing | Owner |
|---|---|---|---|
| I-1 | Is the date inclusive? | Tomorrow, calendar day 30 and a weekend could be treated differently. | Product |
| I-2 | Which instant wins a cancellation race? | A web click may occur before cutoff and reach the bank later. | Operations |
| I-3 | What if details change or the worker fails? | Silent substitution can redirect money. A late retry can spend tomorrow's funds. | Payments risk |
| I-4 | Does a retry survive access changes? | A prior approval might expose someone else’s schedule. | Retail Remittances |
| I-5 | What should an owner do while the worker retries? | A replacement instruction could send funds twice. | Payments risk |

**Disposition** · BA TO RESOLVE. Start with I-1. Recover the applicable source revision and take any disputed wording back to Retail Remittances. If this authority or product scope cannot be confirmed, HOLD. The decisions in the next record are additional inputs to this exercise.

---

Next · [Clarifications](../Clarifications.md)
