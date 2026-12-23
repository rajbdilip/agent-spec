# PAY-114 · Feature Spec

**Review and approve a corporate payment in Angular**  
[Case index](README.md) · LAB 2.0.0 · 05 / 14

### F1 · Product route · agreed for the exercise

**Owner** · Corporate Payments Product owner. The BA maintains F1. [Intent](Business-Intent.md), [source extracts](Knowledge-Base.md), [owner decisions](Clarifications.md) are its versioned inputs. Each R ID is local to PAY-114.

**Current situation** · A checker must leave the existing payment detail to approve an instruction.

**Need** · I want our corporate checkers to approve a payment from its detail screen. Today C2 can inspect P40 for SGD 1,250.05 but must leave the portal to approve it. I want C2 to see exactly what is being authorised and know whether approval succeeded.

**Scope and exclusions** · Extend the English corporate web detail for a single SGD payment. Keep the existing approval service, signing policy and execution flow. Leave batch work, editing and rejection outside this change.

**Actors and access** · Eligible corporate checker distinct from the maker. Rights, data constraints and failure decisions follow the applicable rules below.

### Target journey and transitions

C2 reads P40 and reviews the account, beneficiary, amount and reference in a keyboard-accessible dialog. Cancel returns to the detail. Confirm locks the controls while the existing service checks the mandate and version. A conflict sends C2 back through a fresh review. A lost reply allows a status read only. A confirmed approval still awaits execution. Changing organisation closes the dialog and clears prior messages.

**State and outcome summary** · Review current version → confirm or cancel → show definitive outcome or query status.

### Requirements and decision rules

**R1** Show the payment reference, masked debit account, beneficiary, exact SGD amount with two decimal places and status to an authorised viewer. Offer Review approval only for a pending payment when the service permits this viewer to approve and the viewer is different from the maker. On pending records a maker or viewer without approval rights sees “View only”. A refused read or approval clears all details and shows “Access unavailable”.

**R2** Review approval opens a dialog repeating all four payment details. Cancel or Escape returns focus to Review approval without submitting. Only Confirm approval submits the reviewed version. Lock both actions immediately until the request finishes. Never resubmit automatically.

**R3** On confirmed approval or an approved read replace the actions with “Approved. Execution pending.” Never imply funds moved. A changed version closes the dialog, removes old details and displays “Payment changed. Reload to review.” Reload fetches fresh details. Require a new review and explicit confirmation.

**R4** On an uncertain submission show “Approval unconfirmed. Check status.” Offer only a read-only Check status action within this open detail. A fresh approved record confirms approval. A pending record or failed status check leaves the outcome unresolved. An access refusal always takes precedence.

**R5** Support keyboard use and announce progress and results. Clear the previous view on navigation, organisation change or sign-out. No late result may update the new view. Never retain details in browser storage or diagnostics.

### Acceptance and protected behaviour

One approval for each confirmed eligible review in the success trials, zero approvals on refusal or cancellation, and zero repeat submissions after a lost reply.

Never approve changed details silently or display the prior organisation’s payment.

**Harm to prevent** · A checker could review SGD 1,250.05 and unknowingly approve SGD 1,251.05 after an amendment, or another organisation could see the first organisation’s beneficiary.

| Case / rule | Situation and action | Expected outcome | Prohibited result |
|---|---|---|---|
| BV1 / R1 R2 R3 | C2 opens, reviews and confirms | Detail and dialog show P40, ••••0042, Acorn Tools, SGD 1,250.05. Then Approved. Execution pending. | Changed amount or settlement claim |
| BV2 / R1 | Open as M1, V3 and then with GET 403 | Two View only screens then Access unavailable without details | Review control or POST |
| BV3 / R2 R5 | Use keyboard only. Escape once, cancel once, then confirm | Focus returns twice. Third dialog announces submission and focuses approval result | Earlier submission or focus escape |
| BV4 / R2 R3 | Amend during review. Confirm, reload, review again and confirm | Conflict message alone with Reload. Next dialog shows SGD 1,251.05. One approval at version 9 | Silent acceptance of changed amount |
| BV5 / R3 R4 | Lose the reply after commit. Wait 5 seconds then Check status | Unconfirmed then approved. Two GETs and one POST | Second approval or premature success |

[Business checklist B1](Business-Checks.md) is part of this feature revision. It supplies the full seed, observation methods and evidence. Keep the R and BV identifiers intact.

**Decision boundary** · Preserve every existing outcome outside this scope. No other permission, fee, processing deadline or jurisdiction is implied. Technical constraints and dependencies are supplied separately by the TFO. No unresolved material business question remains in this synthetic revision. Corporate Payments Product owner owns changes. An independent reviewer records the decision against this exact revision.

---

Guided walkthrough only · [Feature Review](outputs/Feature-Review.md)
