# PAY-105 · Intent Review

**Validate an SGD beneficiary before saving**  
[Case index](../README.md) · LAB 2.0.0 · 02 / 14

**READY FOR BA · analysis only**. I1 identifies the sponsor, actor and intended change. An attacker could learn whether an account exists by comparing wrong-name and missing-account responses. A stale match could also mislead a customer after an account closes. The following questions require a decision before FEATURE READY.

| Finding | Question for analysis | Consequence of guessing | Owner |
|---|---|---|---|
| I-1 | Which differences in a submitted name can the comparison ignore? | Case and spacing can vary when a customer types. Dropping punctuation or reordering words would turn Jo-Tan or Tan Jo into a match for JO TAN. | Payee Product owner |
| I-2 | Should an absent account and an unavailable directory produce the same answer? | An absent account is a completed comparison. A network failure leaves the outcome unknown. Separate missing-account wording could also reveal account existence. | Directory service owner and Payee Product owner |
| I-3 | What counts toward the limit when the portal repeats or malforms a request? | A limit per pod can be multiplied by load balancing. Exempting malformed requests also leaves the service exposed to repeated parsing work. | Channel abuse control owner |

**Disposition** · BA TO RESOLVE. Start with I-1. Recover the applicable source revision and take any disputed wording back to Payee Product owner. If this authority or product scope cannot be confirmed, HOLD. The decisions in the next record are additional inputs to this exercise.

---

Next · [Clarifications](../Clarifications.md)
