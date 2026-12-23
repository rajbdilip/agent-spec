# PAY-112 · Intent Review

**Move the receipt service to the approved Spring Boot 3.x baseline**  
[Case index](../README.md) · LAB 2.0.0 · 02 / 14

**READY FOR BA · analysis only**. I1 identifies the sponsor, actor and intended change. A runtime change silently accepts an unauthorised read or loses an issuance after acknowledging it. The following questions require a decision before FEATURE READY.

| Finding | Question for analysis | Consequence of guessing | Owner |
|---|---|---|---|
| I-1 | Which release qualifies? | A floating patch can change the resolved graph. | Platform owner |
| I-2 | What if an old worker dies after commit? | A new replica may repeat an effect. | Receipt owner |
| I-3 | Is an error-free run sufficient? | Reads may still be slower or readiness may lie. | Operations |

**Disposition** · BA TO RESOLVE. Start with I-1. Recover the applicable source revision and take any disputed wording back to Payments operations and platform owners. If this authority or product scope cannot be confirmed, HOLD. The decisions in the next record are additional inputs to this exercise.

---

Next · [Clarifications](../Clarifications.md)
