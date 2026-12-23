# PAY-109 · Intent Review

**Extract transfer amount validation without changing decisions**  
[Case index](../README.md) · LAB 2.0.0 · 02 / 14

**READY FOR BA · analysis only**. I1 identifies the sponsor, actor and intended change. A permissive decimal conversion could make JPY 1.0 acceptable. A shared error envelope could also cause an adviser client to misread an otherwise correct decision. The following questions require a decision before FEATURE READY.

| Finding | Question for analysis | Consequence of guessing | Owner |
|---|---|---|---|
| I-1 | Must the channels return the same HTTP status for the same invalid amount? | The retail client branches on a 422 while the adviser client expects a successful HTTP call with a negative business result. | Channel contract owners |
| I-2 | Can the shared rule normalise numeric strings before checking them? | Converting to a numeric value first discards significant trailing zeroes and may hide an overlength input or an unsupported fractional scale. | Domestic transfers product owner |
| I-3 | Which fault should be returned when more than one check fails? | Checking zero first changes the reason for SGD 0.000. Trying to parse an amount before checking currency changes missing-field behaviour. | Domestic transfers product owner |

**Disposition** · BA TO RESOLVE. Start with I-1. Recover the applicable source revision and take any disputed wording back to Domestic transfers product owner. If this authority or product scope cannot be confirmed, HOLD. The decisions in the next record are additional inputs to this exercise.

---

Next · [Clarifications](../Clarifications.md)
