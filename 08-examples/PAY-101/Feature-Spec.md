# PAY-101 · Feature Spec

**Show a network-accepted payment as processing**  
[Case index](README.md) · LAB 2.0.0 · 05 / 14

### F1 · Product route · agreed for the exercise

**Owner** · Retail payments product owner. The BA maintains F1. [Intent](Business-Intent.md), [source extracts](Knowledge-Base.md), [owner decisions](Clarifications.md) are its versioned inputs. Each R ID is local to PAY-101.

**Current situation** · The bank reports completion on receipt of a network acknowledgement, before settlement.

**Need** · A payer saw Completed as soon as the network acknowledged their transfer. Please show that money is still on the way. P12 for SGD 25.00 has an acknowledgement and no settlement.

**Scope and exclusions** · One detail screen's underlying read response. Keep list, search, exports, settlement and existing error handling stable.

**Actors and access** · Payer reads a transfer in their own tenant. Rights, data constraints and failure decisions follow the applicable rules below.

### Target journey and transitions

An entitled payer opens and refreshes the detail. Preserve the amount and ID. Show processing until the settlement record is committed. A read outage must remain distinguishable from an unknown status.

**State and outcome summary** · NET_ACCEPTED → PROCESSING. SETTLED → COMPLETED. No clock changes finality.

### Requirements and decision rules

**R1** A payer viewing a payment accepted by the network must see `PROCESSING` while settlement is outstanding. The example payment `P12` has a network acknowledgement but no settlement record. The current detail response incorrectly says `COMPLETED`.

**R2** The following table is exhaustive for the detail response. Use the persisted state on each read. Neither elapsed time nor an acknowledgement timestamp establishes completion.

| Stored state | Public status |
| --- | --- |
| `CREATED` | `PENDING` |
| `NET_ACCEPTED` | `PROCESSING` |
| `SETTLED` | `COMPLETED` |
| `REJECTED` | `FAILED` |
| `CANCELLED` | `CANCELLED` |
| Any unrecognised value or null | `UNKNOWN` |

**R3** A payment belonging to another tenant and an absent payment remain indistinguishable. A caller without a valid identity must authenticate. A caller without payment read permission gets no details.

**R4** Looking up a payment never advances its state, posts entries, sends messages or invites a retry. Every other response field, error and existing access audit obligation stays unchanged.

### Acceptance and protected behaviour

Zero false completions across the full state table. A committed settlement is reflected on the next detail read.

Age the acknowledgement by 24 hours. Keep search and access denial intact.

**Harm to prevent** · A payer assumes the recipient has the funds and releases goods.

| Case / rule | Situation and action | Expected outcome | Prohibited result |
|---|---|---|---|
| BV1 / R1 | A1 opens P12 immediately and again after advancing the lab clock 24 hours without settlement. | Both responses say PROCESSING for SGD 25.00. | Either response says COMPLETED. |
| BV2 / R2 | After acceptance, the fixture settles P12 and commits. A1 refreshes. | The next read says COMPLETED for P12. | Stale PROCESSING response. |
| BV3 / R2 | Reset P12 in turn to CREATED, REJECTED and CANCELLED. A1 opens each. | Respectively PENDING, FAILED and CANCELLED. | Completion for any case. |
| BV4 / R3 | A1 requests P13 and missing P99. | Both give 404 PAYMENT_NOT_FOUND. | Amount, status or existence clue in either body. |
| BV5 / R4 | A1 refreshes P12 ten times with zero starting ledger and outbox rows. | Ten identical detail results. Both counts stay zero. | Payment state change. |

[Business checklist B1](Business-Checks.md) is part of this feature revision. It supplies the full seed, observation methods and evidence. Keep the R and BV identifiers intact.

**Decision boundary** · Preserve every existing outcome outside this scope. No other permission, fee, processing deadline or jurisdiction is implied. Technical constraints and dependencies are supplied separately by the TFO. No unresolved material business question remains in this synthetic revision. Retail payments product owner owns changes. An independent reviewer records the decision against this exact revision.

---

Guided walkthrough only · [Feature Review](outputs/Feature-Review.md)
