# PAY-117 · Intent Review

**Post and reverse a transfer in the core banking ledger**  
[Case index](../README.md) · LAB 2.0.0 · 02 / 14

**READY FOR BA · analysis only**. I1 identifies the sponsor, actor and intended change. A credit without its matching debit, a second refund, an erased statement entry or a debit against held money would misstate a customer's position. The following questions require a decision before FEATURE READY.

| Finding | Question for analysis | Consequence of guessing | Owner |
|---|---|---|---|
| I-1 | What if B1 has spent or reserved the money? | A guaranteed refund could force an overdraft or consume funds already held for another payment. | Deposit Operations lead |
| I-2 | Which day owns a correction raised after close? | Reopening the old day would change signed totals. Posting today without a link would hide the reason for the credit. | Book controller |
| I-3 | Can an operator retry after losing a reply or after a refusal? | Trying a fresh reference after an uncertain commit could move money twice. Reusing a refusal after a top-up could silently change a prior decision. | Correction desk owner |

**Disposition** · BA TO RESOLVE. Start with I-1. Recover the applicable source revision and take any disputed wording back to Deposit Operations lead. If this authority or product scope cannot be confirmed, HOLD. The decisions in the next record are additional inputs to this exercise.

---

Next · [Clarifications](../Clarifications.md)
