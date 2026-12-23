# PAY-106 · Intent Review

**Build a daily payment limit service from scratch**  
[Case index](../README.md) · LAB 2.0.0 · 02 / 14

**READY FOR BA · analysis only**. I1 identifies the sponsor, actor and intended change. Two concurrent payments both consume the same allowance, or an uncertain instruction releases capacity too early. The following questions require a decision before FEATURE READY.

| Finding | Question for analysis | Consequence of guessing | Owner |
|---|---|---|---|
| I-1 | When does an increase start? | Proof time and server approval can differ by five minutes. | Risk |
| I-2 | Which day owns a delayed confirmation? | Midnight could move spend to a second day. | Product |
| I-3 | What if payment status is unknown? | Automatically freeing a reservation may allow overspending. | Operations |

**Disposition** · BA TO RESOLVE. Start with I-1. Recover the applicable source revision and take any disputed wording back to Retail Risk. If this authority or product scope cannot be confirmed, HOLD. The decisions in the next record are additional inputs to this exercise.

---

Next · [Clarifications](../Clarifications.md)
