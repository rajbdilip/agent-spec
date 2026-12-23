# PAY-102 · Feature Spec

**Prevent duplicate payment instructions on simultaneous retry**  
[Case index](README.md) · LAB 2.0.0 · 05 / 14

### F1 · Product route · agreed for the exercise

**Owner** · Remittance product owner. The BA maintains F1. [Intent](Business-Intent.md), [source extracts](Knowledge-Base.md), [owner decisions](Clarifications.md) are its versioned inputs. Each R ID is local to PAY-102.

**Current situation** · A second writer can admit a payment behind an apparently matching receipt.

**Need** · When Send times out, our customers sometimes retry from a different device. I want one SGD 125.00 transfer to B7 to produce just one instruction. Another intentional payment of SGD 125.00 must still be possible.

**Scope and exclusions** · Immediate authenticated domestic SGD remittances. Exclude settlement redesign, reversing historic duplicates and UI changes.

**Actors and access** · Authenticated payer with current source and beneficiary rights. Rights, data constraints and failure decisions follow the applicable rules below.

### Target journey and transitions

After authorisation a submission can be refused, accepted or remain uncertain to the caller. Retry the same identity to recover a committed receipt. A failed transaction can be retried. A new key represents a new instruction. A revoked payer sees no prior details.

**State and outcome summary** · Submit → accepted, refused or uncertain. Same-key retry recovers one committed result.

### Requirements and decision rules

A payer who loses the submission response can retry safely. “Accepted” means the bank has durably received one instruction. It says nothing about settlement. The business measure counts distinct instructions for one request, even if both receipts look the same.

- **R1 · Same request.** Within one tenant and authenticated payer, the same request key and exact validated payment details mean the same submission across devices, replicas, timeouts and restarts. Return the original receipt reference and original acceptance result on replay, even after downstream progress or a later loss of new-admission eligibility, provided access is still authorised. Create one instruction and one logical dispatch event in total.
- **R2 · Changed request.** If any valid payment detail changes under that identity, refuse reuse. Keep the first committed instruction untouched. Never disclose the original details in the error or turn the second request into a new transfer. Corrected details require a new key.
- **R3 · Separate instructions.** Two different keys mean two intentional instructions even for an identical amount. Losing source or beneficiary access alone also blocks replay. A different authorised payer or tenant has a separate key space. Always check current access before revealing an earlier result.
- **R4 · Uncertain outcome.** When the service cannot establish whether admission committed, advise retrying with the same key. Never claim success or definitive rejection without proof. After a proven rollback, the same key may be retried. An uncommitted attempt cannot send money.
- **R5 · Duration and exclusions.** In this exercise retain the binding for the life of the instruction, with no expiry or reuse. An attempt with a missing key, malformed data or no authority creates nothing. Only SGD is accepted. A different currency is malformed for this product and rejected before key comparison. Keep existing eligibility rules for new instructions. Real retention requires a separately approved policy.

**Worked decision.** Payer A in tenant T submits SGD 125.00 to B7 from S1. Two devices reuse K. Either device may win. Once both requests finish successfully, both show the same receipt, and operations sees SGD 125.00 instructed. A second request for SGD 125.01 under K is refused. A new K2 permits a second SGD 125.00 instruction.

### Acceptance and protected behaviour

The journal records exactly one instruction for the original amount on a successful same-request replay. In the SGD 125.00 fixture, one key yields one instruction for SGD 125.00 and two deliberate keys yield two totalling SGD 250.00.

Independently count every admission. A repeated response is insufficient proof.

**Harm to prevent** · Two transfers leave behind a single apparently correct receipt, or a legitimate second transfer is suppressed.

| Case / rule | Situation and action | Expected outcome | Prohibited result |
|---|---|---|---|
| BV1 / R1 | Lose the first response after commit. A retries K on another device. | Retry shows ACCEPTED with the committed reference. Staff sees one instruction for SGD 125.00. | Second instruction or a settled claim. |
| BV2 / R2 | Submit successfully, then submit 12501 cents on K. | Refusal KEY_REUSED. Staff still sees the original SGD 125.00. | New instruction, mutation or leaked original details. |
| BV3 / R3 | Submit the original amount on K and K2. | Two distinct receipts, two instructions totalling SGD 250.00. | Deduplication by amount. |
| BV4 / R4 | Service loses primary access before commit, rolls back and recovers. Retry K once. | First reply RETRY_SAME_KEY, zero admissions before retry, one afterwards. | Success during outage or a request for a new key. |
| BV5 / R1 R3 R5 | Accept K, mark transfer settled in fixture, replay K at both 31 days and 366 days then revoke A's transfer permission only and repeat. | Original ACCEPTED receipt on both dates then FORBIDDEN. Still one transfer. | New payment or disclosure after revocation. |

[Business checklist B1](Business-Checks.md) is part of this feature revision. It supplies the full seed, observation methods and evidence. Keep the R and BV identifiers intact.

**Decision boundary** · Preserve every existing outcome outside this scope. No other permission, fee, processing deadline or jurisdiction is implied. Technical constraints and dependencies are supplied separately by the TFO. No unresolved material business question remains in this synthetic revision. Remittance product owner owns changes. An independent reviewer records the decision against this exact revision.

---

Guided walkthrough only · [Feature Review](outputs/Feature-Review.md)
