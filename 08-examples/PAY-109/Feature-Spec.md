# PAY-109 · Feature Spec

**Extract transfer amount validation without changing decisions**  
[Case index](README.md) · LAB 2.0.0 · 05 / 14

### F1 · Service-owner route · agreed for the exercise

**Owner** · Domestic transfers product owner. The BA maintains F1. [Intent](Business-Intent.md), [source extracts](Knowledge-Base.md), [owner decisions](Clarifications.md) are its versioned inputs. Each R ID is local to PAY-109.

**Current situation** · Two entry points maintain parallel amount validation, creating a risk of future divergence.

**Need** · I want our advisers and retail customers to get consistent amount decisions as we maintain both channels. Today both screens reject JPY 1.0, but the same check is maintained twice. I want one set of rules that preserves the responses customers and advisers already rely on.

**Scope and exclusions** · Extract the duplicated amount checks behind retail preview and assisted-service validation into one shared rule. Preserve the two public contracts, currency list and limits. Exclude submission, pricing, FX, eligibility and localisation.

**Actors and access** · Customer using preview and authorised adviser using the staff check. Rights, data constraints and failure decisions follow the applicable rules below.

### Target journey and transitions

The customer enters an amount on preview or an adviser checks it for the customer. Each channel authenticates and binds its own request. The shared rule returns exact minor units or the first rejection reason. Each channel presents that decision in its existing format. Binding errors and service failures retain their own responses. No payment is submitted.

**State and outcome summary** · Read amount → evaluate the shared rule → retain each caller’s existing response.

### Requirements and decision rules

**R1** A customer previewing a transfer and an adviser checking the same amount must get the same validation decision. Success only confirms the amount format and range. Neither check moves money, creates an instruction nor guarantees a transfer.

**R2** Apply these tests in order and return only the first failure. Never trim, round or translate the submitted values.

| Order | Test | Failure reason |
| --- | --- | --- |
| 1 | Currency is exactly `SGD` or `JPY`. | `CURRENCY` |
| 2 | Amount is 1–18 characters, all ASCII digits except an optional single period with digits on both sides. Leading zeroes are valid. | `FORMAT` |
| 3 | Fractional digits do not exceed two for SGD and zero for JPY, including trailing zeroes. | `PRECISION` |
| 4 | Amount is greater than zero and at most SGD 10000.00 or JPY 1000000, inclusive. | `RANGE` |

**R3** A missing or null currency fails step 1. A missing or null amount fails step 2 once currency passes. On success convert exactly to integer minor units. SGD `0001.2` yields 120 and JPY `1` yields 1. SGD `0.000` fails PRECISION before RANGE. JPY `1.0` is invalid even though it represents a whole yen.

**R4** Preserve each channel's existing request binding, error envelope, permission checks and access audit. Do not unify public contracts. Technical failure must never be reported as successful validation.

### Acceptance and protected behaviour

All 180 channel and input combinations must preserve their baseline status and payload and agree with the independent decision table. Six repeated successful checks must create zero payment, ledger or outbox rows.

Preserve channel-specific error precedence and audits under concurrent mixed currencies.

**Harm to prevent** · A permissive decimal conversion could make JPY 1.0 acceptable. A shared error envelope could also cause an adviser client to misread an otherwise correct decision.

| Case / rule | Situation and action | Expected outcome | Prohibited result |
|---|---|---|---|
| BV1 / R1 R3 | Preview SGD `0001.2`, `0.01` and JPY `1`. | Both channels accept with 120, 1 and 1 minor units respectively. | Extra factor of 100 for yen. |
| BV2 / R2 | Check SGD `10000.00`, `10000.01`, JPY `1000000`, `1000001`. | In each pair accept 1000000 minor units then reject with RANGE. | Partial approval or rounding. |
| BV3 / R2 R3 | Check SGD `0.000`, JPY `1.0`, SGD `0.00`. | PRECISION, PRECISION, RANGE in order. | Stripping trailing zeroes. |
| BV4 / R2 R3 | Check unsupported USD with `-1`, both fields absent, then SGD with null amount. | CURRENCY, CURRENCY, FORMAT. | Second reason or channel divergence. |
| BV5 / R1 R4 | Submit SGD `1` three times per channel. | Six approvals and six access audits. | Any new payment, ledger or outbox rows. |

[Business checklist B1](Business-Checks.md) is part of this feature revision. It supplies the full seed, observation methods and evidence. Keep the R and BV identifiers intact.

**Decision boundary** · Preserve every existing outcome outside this scope. No other permission, fee, processing deadline or jurisdiction is implied. Technical constraints and dependencies are supplied separately by the TFO. No unresolved material business question remains in this synthetic revision. Domestic transfers product owner owns changes. An independent reviewer records the decision against this exact revision.

---

Guided walkthrough only · [Feature Review](outputs/Feature-Review.md)
