# PAY-107 · Feature Spec

**Connect domestic transfers to a new clearing network**  
[Case index](README.md) · LAB 2.0.0 · 05 / 14

### F1 · Product route · agreed for the exercise

**Owner** · Domestic Payments product owner. The BA maintains F1. [Intent](Business-Intent.md), [source extracts](Knowledge-Base.md), [owner decisions](Clarifications.md) are its versioned inputs. Each R ID is local to PAY-107.

**Current situation** · A funded instruction needs a controlled handoff to the additional domestic network.

**Need** · I want us to send funded domestic payments through RIVER. A customer sending SGD 125.50 to account 0000123456 should see the correct result even if the network reply takes time. I need our operations desk to track any payment whose final status we cannot establish.

**Scope and exclusions** · Add a RIVER adapter for funded domestic SGD payments to an existing clearing service. Keep route selection, funding, the bridge ledger, notifications, fraud controls and other rail adapters unchanged.

**Actors and access** · Domestic processor, clearing adapter and reconciliation operator. Rights, data constraints and failure decisions follow the applicable rules below.

### Target journey and transitions

The bridge hands over a funded transfer already showing Processing. The adapter preserves the account digits and sends one credit. A final match lets the bridge complete the transfer or fail it and release the hold. A missing answer starts status inquiries. A mismatch goes directly to operations. If inquiries end without a decision, the customer stays in Processing and the desk receives one case for reconciliation.

**State and outcome summary** · Processing → final network decision or unresolved status → reconcile by original identity.

### Requirements and decision rules

**R1** Accept only RIVER instructions for domestic SGD payments from 1 to 2,000,000 cents inclusive. Preserve the payer's exact amount and the beneficiary account's leading zeros. A payment reference represents one immutable instruction. Identical redelivery produces no new submission. Conflicting reuse or invalid input goes to operations without overriding the original.

**R2** A payment already shows “Processing” when the bridge sends it. Network acceptance, missing replies and lookup failures keep it processing. Only a matching final `SETTLED` or `REJECTED` response may tell the bridge to complete or fail the payment respectively. Never release funds on ambiguous evidence.

**R3** Make at most one submission attempt. After uncertainty use only status lookups with the same reference. After the last inconclusive lookup raise one review case and leave the customer status unchanged. An authenticated response with inconsistent identity, amount or currency requires immediate review.

**R4** Persist at most one logical terminal result per payment. Persist exactly one on a validated matching final decision and none while unresolved or in REVIEW. Transport redelivery must preserve the same event identity. Retain enough evidence for operations to reconcile every submitted or possibly submitted payment. The adapter never alters balances or asks another network to take over.

### Acceptance and protected behaviour

For P7001, observe at most one submission and one applied terminal result. All unresolved examples retain the single hold and reach one review case by the end of their scheduled checks.

An uncertain send cannot justify a second credit or an invented rejection.

**Harm to prevent** · Resubmission after an uncertain response could settle twice. Releasing the hold on a provisional or mismatched response could expose the bank to an unfunded settlement.

| Case / rule | Situation and action | Expected outcome | Prohibited result |
|---|---|---|---|
| BV1 / R1 R2 | Send example, return 202 ACCEPTED, then 200 SETTLED at +30 | Processing with hold until lookup, then completed for SGD 125.50 | Early settlement |
| BV2 / R2 R4 | Return matching 200 REJECTED on submission | One failed payment and one bridge hold release | Lookup, settlement or adapter ledger write |
| BV3 / R2 R3 | Lose POST response. Return 404 twice and ACCEPTED at +600. Advance to +900 | Processing, hold intact, one REVIEW case | Resubmission or terminal event |
| BV4 / R1 R4 | Deliver same instruction three times then change amount by one cent under same ID | Original amount submitted once, one CONFLICT case | Replacement or second debit |
| BV5 / R2 R3 | Return SETTLED with a different reference, amount or currency in separate runs | Three immediate review outcomes, each still processing | Applying another payment's result |

[Business checklist B1](Business-Checks.md) is part of this feature revision. It supplies the full seed, observation methods and evidence. Keep the R and BV identifiers intact.

**Decision boundary** · Preserve every existing outcome outside this scope. No other permission, fee, processing deadline or jurisdiction is implied. Technical constraints and dependencies are supplied separately by the TFO. No unresolved material business question remains in this synthetic revision. Domestic Payments product owner owns changes. An independent reviewer records the decision against this exact revision.

---

Guided walkthrough only · [Feature Review](outputs/Feature-Review.md)
