# PAY-105 · Feature Spec

**Validate an SGD beneficiary before saving**  
[Case index](README.md) · LAB 2.0.0 · 05 / 14

### F1 · Product route · agreed for the exercise

**Owner** · Payee Product owner. The BA maintains F1. [Intent](Business-Intent.md), [source extracts](Knowledge-Base.md), [owner decisions](Clarifications.md) are its versioned inputs. Each R ID is local to PAY-105.

**Current situation** · The channel needs to compare intended beneficiary details before saving a payee.

**Need** · I want customers to check a beneficiary’s details before saving a new SGD payee. If I enter L01, account 0000123456 and the name Jo Tan, I need to know whether those details match so I can correct a mistake before payment.

**Scope and exclusions** · The current retail service reads and saves payees. Add a comparison endpoint for domestic SGD accounts at L01 and L02 with a consumer contract. Existing save, approval and transfer journeys stay unchanged.

**Actors and access** · Authenticated retail customer authorised to validate a payee. Rights, data constraints and failure decisions follow the applicable rules below.

### Target journey and transitions

A signed-in customer supplies the bank, account string and name. After permission and quota checks, a valid request goes to the directory once. A match confirms that comparison only. Every completed negative comparison prompts a review of all three details. An outage invites a later check and an exhausted allowance waits for the next UTC minute. Saving a beneficiary remains a separate controlled action.

**State and outcome summary** · Enter bank, account and name → check permissions and quota → return a bounded comparison result or uncertainty.

### Requirements and decision rules

**R1** An authenticated retail customer with `payee.validate` can compare a proposed domestic bank, SGD account and supplied holder name. Derive tenant and customer from the verified principal. A match only confirms the directory comparison at request time. The save and payment paths continue to run their existing controls.

**R2** Support synthetic bank codes `L01` and `L02` only. Accept exactly ten ASCII account digits as a string, including leading zeros. Neither field is trimmed. Allow 1–70 characters in the submitted name before normalisation, using ASCII letters, ordinary spaces, apostrophes and hyphens. Require at least one letter. Trim outer spaces, collapse internal runs of spaces and uppercase using the root locale. Preserve apostrophes, hyphens and letter order. Reject unsupported characters. Do not transliterate, reorder or use fuzzy matching.

**R3** Respond `MATCH` only when the directory reports an exact normalised match for an active SGD receiving account. Return the same `UNCONFIRMED` result for a wrong name, missing account, closed account or account unable to receive SGD. Never disclose a registered name, existence flag, confidence score or reason. The consuming screen can respectively say “Details match” and “Check the bank, account number and name”. An unavailable check is a separate retryable error.

**R4** Limit authenticated, authorised attempts to 20 per customer and tenant per UTC clock minute across all pods. Count malformed requests and directory failures. Reject attempt 21 onward until the next minute. A new request, including a repeat, always uses the current directory result when eligible. Store no comparison results.

**R5** Do not create beneficiaries, payment approvals, holds, transfers or business events. Keep account numbers and supplied names out of URLs, diagnostics, telemetry and audit. Audit the request outcome under the existing restricted access policy.

### Acceptance and protected behaviour

Both valid name variants must match, all four non-match classes must return indistinguishable public responses, and no validation may create a payee or payment.

Never disclose the directory's stored name. Verify the shared quota at a minute boundary.

**Harm to prevent** · An attacker could learn whether an account exists by comparing wrong-name and missing-account responses. A stale match could also mislead a customer after an account closes.

| Case / rule | Situation and action | Expected outcome | Prohibited result |
|---|---|---|---|
| BV1 / R1 R2 R3 | Submit the example, then submit “JO TAN” | Two 200 MATCH results | Loss of leading zeros or inferred payment approval |
| BV2 / R2 R3 | Submit “Tan Jo”, “Jo-Tan” and “Jo'Tan” | Three 200 UNCONFIRMED results | Fuzzy match or corrected name |
| BV3 / R3 | Compare the wrong name, then absent, closed and ineligible fixtures | Four identical 200 UNCONFIRMED bodies | Distinct reason, name or account hint |
| BV4 / R3 R4 | Match once, close the account, repeat, then disconnect the directory and repeat | MATCH, UNCONFIRMED, 503 CHECK_UNAVAILABLE | Cached match or false mismatch |
| BV5 / R1 R5 | Start with empty business tables and run one match and one mismatch | Two access audits, unchanged business state | Saved payee, hold, approval, payment or business event |

[Business checklist B1](Business-Checks.md) is part of this feature revision. It supplies the full seed, observation methods and evidence. Keep the R and BV identifiers intact.

**Decision boundary** · Preserve every existing outcome outside this scope. No other permission, fee, processing deadline or jurisdiction is implied. Technical constraints and dependencies are supplied separately by the TFO. No unresolved material business question remains in this synthetic revision. Payee Product owner owns changes. An independent reviewer records the decision against this exact revision.

---

Guided walkthrough only · [Feature Review](outputs/Feature-Review.md)
