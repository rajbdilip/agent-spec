# PAY-117 · Feature Spec

**Post and reverse a transfer in the core banking ledger**  
[Case index](README.md) · LAB 2.0.0 · 05 / 14

### F1 · Product route · agreed for the exercise

**Owner** · Deposit Operations lead. The BA maintains F1. [Intent](Business-Intent.md), [source extracts](Knowledge-Base.md), [owner decisions](Clarifications.md) are its versioned inputs. Each R ID is local to PAY-117.

**Current situation** · The ledger needs to preserve original entries across corrections and business days.

**Need** · I need our transfer desk to move money between two accounts without separately adjusting each balance. If we send SGD 125.00 from A1 to B1 in error, the correction desk needs a way to put the money back. Both customers should be able to follow what happened on their statements.

**Scope and exclusions** · One bank’s SGD deposit book currently supports individual adjustments. Add internal transfers and full error corrections. Keep external settlement, historical repair, fees, interest and approval workflows outside the change.

**Actors and access** · Transfer desk for original postings and separately authorised correction desk. Rights, data constraints and failure decisions follow the applicable rules below.

### Target journey and transitions

The transfer desk presents an approved instruction. Core checks both accounts and available funds, then returns either a refusal or the posted reference with both statements updated. A lost response sends the desk back to that same reference. For a confirmed error, the correction desk obtains dual approval. Core debits the recipient and credits the original sender on the open day or returns a shortfall to the desk without moving funds.

**State and outcome summary** · Check mandate and funds → post balanced legs or refuse → reverse once with a separate decision.

### Requirements and decision rules

**R1** Only the transfer desk may post an approved transfer. Only the correction desk with separate dual approval may reverse it. Check current authority for the exact instruction on every call. Use distinct active SGD deposit accounts and positive whole cents from 1 through 1,000,000. Both accounts are bank liabilities. A debit reduces the sender's deposit and a credit increases the recipient's deposit by the same amount. Post both legs and both balance changes together.

**R2** Available funds equal booked balance less active holds. The debited account must cover the full amount, including on reversal. Equality suffices. Never change a hold. If the recipient has spent the money, decline the correction and refer the decision to the desk. Never fund a shortfall from another account.

**R3** Reverse a posted transfer once, in full. Derive both opposite legs from the original. On the current open business day append a linked journal, even if the original day has closed. Preserve both statement entries and the original receipt. A second correction with a different reference is refused. A missing or declined transfer cannot be reversed.

**R4** A reference binds its exact details and first committed decision, including business refusals, for the life of this exercise. Exact retries return that decision. Changed details under the same reference are a conflict. A fresh attempt after a refusal requires a new approved reference. After uncertainty the desk retries only the original instruction unchanged.

For SGD 125.00 from A1 to B1, A1 falls from SGD 200.00 to SGD 75.00 and B1 rises from SGD 30.00 to SGD 155.00. A full correction restores both if there is no other activity.

### Acceptance and protected behaviour

Every approved, funded transfer moves the exact amount once. For T41 and its successful correction, four signed entries across two accounts reconcile to zero net movement on each account with the opening holds intact.

Reconcile both accounts by day. Never overwrite a prior-day posting.

**Harm to prevent** · A credit without its matching debit, a second refund, an erased statement entry or a debit against held money would misstate a customer's position.

| Case / rule | Situation and action | Expected outcome | Prohibited result |
|---|---|---|---|
| BV1 / R1 R2 | Post T41 | A1 available 2500, booked 7500. B1 available and booked 15500. D1 statements show −12500 and +12500 | Hold change or C1 entry |
| BV2 / R1 R3 | Post, close D1, reverse on D2, replay T41 | Opening balances restored. D2 debit B1 and credit A1 reference T41. Replay returns POSTED T41. Counts 2,2,4 | D1 rewrite or repost |
| BV3 / R2 R4 | Post 15000 and 15001 separately. For 15001 release the hold after refusal and retry | First succeeds with zero available. Second gives INSUFFICIENT twice and counts 1,0,0 | Spending held funds or changing a decision |
| BV4 / R2 R3 R4 | Post, place B1 hold 3001, reverse, release hold, retry X51 then use X52 | Two INSUFFICIENT replies, then REVERSED X52. Counts 3,2,4 | Partial credit or retrospective X51 success |
| BV5 / R3 R4 | Reverse before posting, post T41, retry X51, then reverse with X52 and X53 | NO_POST, POSTED, NO_POST, REVERSED, ALREADY_REVERSED. Counts 4,2,4 | Third journal |

[Business checklist B1](Business-Checks.md) is part of this feature revision. It supplies the full seed, observation methods and evidence. Keep the R and BV identifiers intact.

**Decision boundary** · Preserve every existing outcome outside this scope. No other permission, fee, processing deadline or jurisdiction is implied. Technical constraints and dependencies are supplied separately by the TFO. No unresolved material business question remains in this synthetic revision. Deposit Operations lead owns changes. An independent reviewer records the decision against this exact revision.

---

Guided walkthrough only · [Feature Review](outputs/Feature-Review.md)
