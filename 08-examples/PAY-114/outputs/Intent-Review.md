# PAY-114 · Intent Review

**Review and approve a corporate payment in Angular**  
[Case index](../README.md) · LAB 2.0.0 · 02 / 14

**READY FOR BA · analysis only**. I1 identifies the sponsor, actor and intended change. A checker could review SGD 1,250.05 and unknowingly approve SGD 1,251.05 after an amendment, or another organisation could see the first organisation’s beneficiary. The following questions require a decision before FEATURE READY.

| Finding | Question for analysis | Consequence of guessing | Owner |
|---|---|---|---|
| I-1 | What happens when the maker changes the amount after the checker opens the dialog? | A payment reference can stay the same across amendments. Sending only the reference authorises a record the checker never saw. | Corporate Payments Product owner |
| I-2 | Can a checker submit again if the portal receives no answer? | A lost response can hide a committed approval. Offering a second confirmation risks duplicate action and obscures the true outcome. | Approval service owner |
| I-3 | Who may act if the same person can make and check different payments? | A generic checker role may coexist with authorship of this specific payment. Role membership alone cannot establish separation of duties. | Corporate mandate owner |

**Disposition** · BA TO RESOLVE. Start with I-1. Recover the applicable source revision and take any disputed wording back to Corporate Payments Product owner. If this authority or product scope cannot be confirmed, HOLD. The decisions in the next record are additional inputs to this exercise.

---

Next · [Clarifications](../Clarifications.md)
