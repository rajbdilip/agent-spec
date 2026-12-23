# PAY-116 · Feature Spec

**Confirm an Android payment and recover a lost result**  
[Case index](README.md) · LAB 2.0.0 · 05 / 14

### F1 · Product route · agreed for the exercise

**Owner** · Retail transfers product owner. The BA maintains F1. [Intent](Business-Intent.md), [source extracts](Knowledge-Base.md), [owner decisions](Clarifications.md) are its versioned inputs. Each R ID is local to PAY-116.

**Current situation** · A mobile confirmation can be interrupted after the bank receives an instruction.

**Need** · I want customers paying from Android to know what happened if the app closes just after they confirm. A customer buying from Orchid Books sees SGD 125.05 plus a SGD 0.25 fee. If the connection drops after the bank accepts the payment, I want them to return to that result without paying twice.

**Scope and exclusions** · Replace the screen-only handling of confirmation in the English Android domestic SGD flow. Reuse immutable reviews, the existing approval broker and protected local storage. Exclude review creation, cross-device coordination, authentication changes, cancellations, server changes and accounting entries.

**Actors and access** · Payer reviewing one authorised payment on Android. Rights, data constraints and failure decisions follow the applicable rules below.

### Target journey and transitions

The payer reviews the two masked accounts and total, then approves through the existing broker. The device records the review reference before sending one confirmation. The bank may decline, expire, accept or complete the payment. If the result is missing, reopening this account checks the attempted review before offering a new one. A READY response leaves the outcome unknown. A different payer starts in a separate account context.

**State and outcome summary** · Review debit and fee → confirm once → inspect status if outcome is uncertain.

### Requirements and decision rules

**R1** Show the signed-in payer the masked debit account, beneficiary with masked ending, amount, fee and total debit in SGD with two decimals. Only a valid, fresh READY review with no unresolved attempt permits Confirm. Make the details, action and outcome accessible to TalkBack and large text.

**R2** Confirm locks immediately and invokes the existing approval challenge for that exact review. Cancellation returns to review. Failed approval adds “Approval failed”. Neither submits. Only successful approval permits one submission. Save a recovery reference before sending. If it cannot be saved, show “Cannot confirm safely” and send nothing. Never repeat approval or submission on rotation, reopening or recovery.

**R3** PROCESSING shows “Payment processing” and COMPLETED shows “Payment completed”. REJECTED shows “Payment declined. No payment sent.” EXPIRED shows “Review expired. No payment sent.” None permit confirmation. Only the bank can declare expiry. Leaving the screen cannot cancel a submitted payment.

**R4** On a missing or invalid result show “Outcome unknown. Check status before paying again.” Offer only Check status, a read. A READY response during recovery cannot rule out a request still in flight. Keep the warning and block confirmations for that payer and account on this installation until the service returns an R3 decision. On re-entry recover the unresolved review first, even when opening another payment.

**R5** Clear details on sign-out, account change or denied access. Isolate unresolved references by tenant, payer and debit account across logins. Never expose another identity's attempt or act on an old callback. Retain no approval proof or payment details on disk.

### Acceptance and protected behaviour

For each admitted T1/U1/A/Q70 attempt require exactly one SGD 125.30 total debit instruction including fee and one confirmation POST, even after rotation or process death. For the pre-dispatch crash require zero admissions and no new confirmation until the bank reports expiry.

A restart or late reply must not trigger another admission.

**Harm to prevent** · A customer seeing Confirm again after a lost reply could start a second payment. Marking an accepted but processing transfer as completed could also cause the merchant to release goods prematurely.

| Case / rule | Situation and action | Expected outcome | Prohibited result |
|---|---|---|---|
| BV1 / R1 R2 R3 | Review Q70, confirm, then bank completes and payer reopens Q70 | ••••0042, Orchid Books ••••0017, SGD 125.05 plus SGD 0.25 gives SGD 125.30. Processing then completed | Completion before bank event or extra payment |
| BV2 / R2 | Cancel approval then leave | Review unlocked after cancellation, empty recovery slot | POST or admission |
| BV3 / R3 R4 | Lose reply after admission. Wait 3 s from dispatch then Check status | Unknown warning then Payment processing, two GETs, one POST, empty slot | Repeated submission or completion claim |
| BV4 / R3 R4 | Drop submission before admission. Check after timeout and again at server second 61 | Warning persists on READY, then expired message, slot cleared, zero payments | Confirm while unresolved or local expiry decision |
| BV5 / R3 R4 R5 | Kill after admission before reply. Reopen via Q71 as U1 | First read after restart targets Q70. Show Payment processing, then clear slot | Q71 action or second POST |
| BV6 / R1 R3 | Use TalkBack at 200% font on 360 dp portrait, confirm with bank rejection | All details in R1 order, Confirm reachable, decline announced once, no payment | Clipped amount or resubmit action |

[Business checklist B1](Business-Checks.md) is part of this feature revision. It supplies the full seed, observation methods and evidence. Keep the R and BV identifiers intact.

**Decision boundary** · Preserve every existing outcome outside this scope. No other permission, fee, processing deadline or jurisdiction is implied. Technical constraints and dependencies are supplied separately by the TFO. No unresolved material business question remains in this synthetic revision. Retail transfers product owner owns changes. An independent reviewer records the decision against this exact revision.

---

Guided walkthrough only · [Feature Review](outputs/Feature-Review.md)
