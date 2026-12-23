# PAY-108 · Intent Review

**Partition transaction history without losing global uniqueness**  
[Case index](../README.md) · LAB 2.0.0 · 02 / 14

**READY FOR BA · analysis only**. I1 identifies the sponsor, actor and intended change. A January statement loses one midnight transaction or includes it twice. A replay posts another event. The following questions require a decision before FEATURE READY.

| Finding | Question for analysis | Consequence of guessing | Owner |
|---|---|---|---|
| I-1 | Which time determines the statement month? | UTC and local midnight split the same record differently. | Statements Product |
| I-2 | Can an ID be reused in another month? | A per-month key could silently weaken uniqueness. | Data owner |
| I-3 | Do we pause the service? | A write during backfill may be missed by a watermark. | Service owner |

**Disposition** · BA TO RESOLVE. Start with I-1. Recover the applicable source revision and take any disputed wording back to Statements Product and database owner. If this authority or product scope cannot be confirmed, HOLD. The decisions in the next record are additional inputs to this exercise.

---

Next · [Clarifications](../Clarifications.md)
