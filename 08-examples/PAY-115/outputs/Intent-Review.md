# PAY-115 · Intent Review

**Rename or remove a saved beneficiary on iOS**  
[Case index](../README.md) · LAB 2.0.0 · 02 / 14

**READY FOR BA · analysis only**. I1 identifies the sponsor, actor and intended change. Removing the other Rent because its row moved would leave the customer with the wrong destination. Replaying a stale action could also erase a change made from another device. The following questions require a decision before FEATURE READY.

| Finding | Question for analysis | Consequence of guessing | Owner |
|---|---|---|---|
| I-1 | What identifies the intended beneficiary when two rows have the same name? | A name or row position may match the wrong record after another device edits the list. The customer needs a visible distinction and the app needs a stable selection. | Retail payments product owner |
| I-2 | Can customers remove an entry that a scheduled payment still uses? | Some customers expect removing a saved shortcut to leave a schedule untouched. Others expect it to cancel the next payment. | Scheduled payments service owner |
| I-3 | What should the app report if a save times out and the next read shows the requested name? | A write may have committed without a reply. A second device could also have chosen that name. Inferring success or replaying the request obscures which action took effect. | Beneficiary service owner |

**Disposition** · BA TO RESOLVE. Start with I-1. Recover the applicable source revision and take any disputed wording back to Retail payments product owner. If this authority or product scope cannot be confirmed, HOLD. The decisions in the next record are additional inputs to this exercise.

---

Next · [Clarifications](../Clarifications.md)
