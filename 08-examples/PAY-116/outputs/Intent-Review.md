# PAY-116 · Intent Review

**Confirm an Android payment and recover a lost result**  
[Case index](../README.md) · LAB 2.0.0 · 02 / 14

**READY FOR BA · analysis only**. I1 identifies the sponsor, actor and intended change. A customer seeing Confirm again after a lost reply could start a second payment. Marking an accepted but processing transfer as completed could also cause the merchant to release goods prematurely. The following questions require a decision before FEATURE READY.

| Finding | Question for analysis | Consequence of guessing | Owner |
|---|---|---|---|
| I-1 | What counts as a completed payment after the bank accepts a confirmation? | A successful admission can mean the bank will process the instruction. The recipient may still be waiting for funds. | Retail transfers product owner |
| I-2 | Does a bank read of READY after timeout mean it is safe to try again? | The first submission could still be in flight, or the phone may have closed after reserving the attempt and before sending anything. | Transfer service owner |
| I-3 | Which payment should reopen if the customer signs out and another payer uses the device? | Deleting the attempt on sign-out loses recovery. One shared pending reference would expose someone else's review and prevent the next payer from confirming. | Mobile identity owner |

**Disposition** · BA TO RESOLVE. Start with I-1. Recover the applicable source revision and take any disputed wording back to Retail transfers product owner. If this authority or product scope cannot be confirmed, HOLD. The decisions in the next record are additional inputs to this exercise.

---

Next · [Clarifications](../Clarifications.md)
