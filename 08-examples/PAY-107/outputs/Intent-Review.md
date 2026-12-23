# PAY-107 · Intent Review

**Connect domestic transfers to a new clearing network**  
[Case index](../README.md) · LAB 2.0.0 · 02 / 14

**READY FOR BA · analysis only**. I1 identifies the sponsor, actor and intended change. Resubmission after an uncertain response could settle twice. Releasing the hold on a provisional or mismatched response could expose the bank to an unfunded settlement. The following questions require a decision before FEATURE READY.

| Finding | Question for analysis | Consequence of guessing | Owner |
|---|---|---|---|
| I-1 | Does a network acceptance complete the customer’s transfer? | The receiving network may acknowledge the request before deciding whether it will settle. | Domestic Payments owner |
| I-2 | Can we submit again after a timeout or an empty lookup? | The first call may already have reached RIVER. An empty lookup may precede its appearance in the network journal. | Clearing Operations lead |
| I-3 | How do we handle changed details or an inconsistent result? | A second instruction could overwrite the original. A response from another transfer could incorrectly release its funds. | Payment Bridge owner |

**Disposition** · BA TO RESOLVE. Start with I-1. Recover the applicable source revision and take any disputed wording back to Domestic Payments product owner. If this authority or product scope cannot be confirmed, HOLD. The decisions in the next record are additional inputs to this exercise.

---

Next · [Clarifications](../Clarifications.md)
