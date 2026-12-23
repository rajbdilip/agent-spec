# PAY-113 · Feature Spec

**Show the bank trace on a completed transfer receipt**  
[Case index](README.md) · LAB 2.0.0 · 05 / 14

### F1 · Product route · agreed for the exercise

**Owner** · Payments product owner. The BA maintains F1. [Intent](Business-Intent.md), [source extracts](Knowledge-Base.md), [owner decisions](Clarifications.md) are its versioned inputs. Each R ID is local to PAY-113.

**Current situation** · Customers can see the payment reference but need a separate bank-issued trace for support.

**Need** · Support needs customers to quote the correct bank reference from a completed FAST receipt. A customer should still see the ordinary receipt when the reference is unavailable.

**Scope and exclusions** · English iOS receipt and the read path through Gateway, Processor and Core. Exclude other channels, exported statements and all payment commands.

**Actors and access** · Authenticated sender viewing an English iOS receipt. Rights, data constraints and failure decisions follow the applicable rules below.

### Target journey and transitions

Sender opens receipt. Establish entitlement before enrichment. If an eligible valid trace arrives in budget, show it once. Otherwise keep the base receipt. Clear the field on navigation or account change. The switch suppresses new retrieval.

**State and outcome summary** · Open receipt → verify ownership and eligibility → optionally enrich → clear on context change.

### Requirements and decision rules

**R1** An authenticated sender needs a reference to quote to support. On opening their own completed SGD FAST transfer, show exactly one “Bank reference” row below the amount when the settled bank record has a usable trace. Preserve every character, including leading zeroes. The existing payment ID stays visible.

**R2** Use the sender, payment and final state from bank records. A pending, failed, non-FAST, non-SGD or unsettled payment never qualifies. No recipient access, cross-account disclosure or guessed replacement value is allowed.

**R3** Missing, invalid or late trace data leaves the original receipt usable with no extra row, placeholder or alert. Failure to retrieve the underlying receipt still shows its existing error. A fresh open reads again. Never retain a prior customer's reference.

**R4** Old clients continue to get their original receipt. Support staged releases and immediate suppression on subsequent requests once the server switch is off. No payment or balance changes, events, caching or reference in analytics.

### Acceptance and protected behaviour

Exactly one correct reference for the eligible owner on supported versions. Zero wrong-owner disclosures and zero broken legacy receipts across 16 version combinations.

Preserve legacy clients, verify a late result is discarded and test switch-off.

**Harm to prevent** · A stale callback shows one customer's trace to another or a slow optional read breaks access to the original receipt.

| Case / rule | Situation and action | Expected outcome | Prohibited result |
|---|---|---|---|
| BV1 / R1 | Open default receipt twice | Each shows SGD 25.00, P700 and one Bank reference FT0000000700 | Duplicate row or lost zeroes |
| BV2 / R2 | Separately set Processor status PENDING or FAILED, rail GIRO or currency USD | Original detail only, zero D calls | Trace or blank row |
| BV3 / R2 | U8 opens P700, then P800 | Existing 404 screen then only U8's trace, one D call total | U7 data at either step |
| BV4 / R3 | Independently remove D row, set UNSETTLED, corrupt last digit to X, delay D to 120 ms | Four original receipts with no warning | Trace or failed receipt |
| BV5 / R3, R4 | Open P700, switch B off everywhere, reopen, then fail base read | One trace, then none, then existing 503 error | Prior row on reopen or error |

[Business checklist B1](Business-Checks.md) is part of this feature revision. It supplies the full seed, observation methods and evidence. Keep the R and BV identifiers intact.

**Decision boundary** · Preserve every existing outcome outside this scope. No other permission, fee, processing deadline or jurisdiction is implied. Technical constraints and dependencies are supplied separately by the TFO. No unresolved material business question remains in this synthetic revision. Payments product owner owns changes. An independent reviewer records the decision against this exact revision.

---

Guided walkthrough only · [Feature Review](outputs/Feature-Review.md)
