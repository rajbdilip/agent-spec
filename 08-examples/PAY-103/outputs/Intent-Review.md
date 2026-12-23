# PAY-103 · Intent Review

**Filter payment history by debit or credit**  
[Case index](../README.md) · LAB 2.0.0 · 02 / 14

**READY FOR BA · analysis only**. I1 identifies the sponsor, actor and intended change. If the count includes E07 for another tenant, an analyst can infer another customer's activity even when the page itself contains only permitted lines. The following questions require a decision before FEATURE READY.

| Finding | Question for analysis | Consequence of guessing | Owner |
|---|---|---|---|
| I-1 | Does reversing a debit remove the original from the debit list? | A net reconciliation report could discard both lines. A booked-entry search must let an analyst locate each movement. | Cash management product owner |
| I-2 | If a client sends direction twice, can we use its first value? | Different clients may send identical or opposing values. Binding the first value silently changes the question the analyst asked. | Payment history API owner |
| I-3 | What does the counter mean when the requested page is empty or a new booking arrives? | Page length, all authorised bookings and matches across all pages can yield three different numbers. Separate reads could disagree within a single response. | Reconciliation operations lead |

**Disposition** · BA TO RESOLVE. Start with I-1. Recover the applicable source revision and take any disputed wording back to Cash management product owner. If this authority or product scope cannot be confirmed, HOLD. The decisions in the next record are additional inputs to this exercise.

---

Next · [Clarifications](../Clarifications.md)
