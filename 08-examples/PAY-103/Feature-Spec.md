# PAY-103 · Feature Spec

**Filter payment history by debit or credit**  
[Case index](README.md) · LAB 2.0.0 · 05 / 14

### F1 · Product route · agreed for the exercise

**Owner** · Cash management product owner. The BA maintains F1. [Intent](Business-Intent.md), [source extracts](Knowledge-Base.md), [owner decisions](Clarifications.md) are its versioned inputs. Each R ID is local to PAY-103.

**Current situation** · Analysts have to inspect both directions to locate a single class of entries.

**Need** · I need our reconciliation analysts to pull just incoming or outgoing bookings for one account. Today they scan every page and mark the lines by hand. On account A I want the analyst to find the three credits across two pages of size two and know how many to reconcile.

**Scope and exclusions** · Extend the existing single-account payment history API and its published query contract. Keep current consumers working when they omit direction. Exclude channel screens, exports, index changes, historical rewrites and new access rights.

**Actors and access** · Cash management analyst entitled to the selected account. Rights, data constraints and failure decisions follow the applicable rules below.

### Target journey and transitions

The analyst chooses A and CREDIT. The service verifies identity and account access, validates the page and direction, then returns E04 and E03 with total 3. The analyst retrieves E01 on the next page. A fourth credit posted after that search appears on refresh. The same analyst asking for B gets the same unavailable response as for a missing account, even with a malformed filter.

**State and outcome summary** · Select account and direction → display matching entries → continue within that selection.

### Requirements and decision rules

**R1** An authorised analyst can narrow a single account's payment history to money debited from it (`DEBIT`) or credited to it (`CREDIT`). Direction belongs to the booked entry. For example, the credit that reverses a debit belongs in CREDIT results. Both amounts are recorded as positive magnitudes.

**R2** Omission returns the existing unfiltered list. A single decoded value must match one of the two uppercase names exactly. Empty, padded, lower-case, unknown, comma-separated or repeated values, even identical repeats, produce 400 `INVALID_DIRECTION`. Never silently broaden a malformed filter.

**R3** Restrict results to the authorised tenant and account, then filter, count, sort and page. `total` counts every matching entry before paging. An empty match returns 200 with an empty list and zero total. A page past the last match retains the true total. A caller who lacks access learns neither matching rows nor their count.

**R4** One response must be internally consistent. A later request may include new bookings. Searches must not change balances, bookings or downstream work.

The fixture starts with the seven entries below on 2026-01-12 UTC. Analyst `U1` in tenant T1 can read accounts A and C only. Account C is empty. All entries are SGD 10.00. E04 reverses E02.

| Tenant | Account | Entry | Booked UTC | Direction |
| --- | --- | --- | --- | --- |
| T1 | A | E05 | 10:04 | DEBIT |
| T1 | A | E04 | 10:03 | CREDIT |
| T1 | A | E03 | 10:03 | CREDIT |
| T1 | A | E02 | 10:02 | DEBIT |
| T1 | A | E01 | 10:01 | CREDIT |
| T1 | B | E06 | 10:05 | CREDIT |
| T2 | A | E07 | 10:06 | CREDIT |

### Acceptance and protected behaviour

Across the seven-entry exercise, both credit pages must report three matches, the debit search must report two, and all five original A entries must survive an unfiltered read. Permit zero out-of-scope rows or counts.

Preserve unfiltered clients and compare every page, including tied entries.

**Harm to prevent** · If the count includes E07 for another tenant, an analyst can infer another customer's activity even when the page itself contains only permitted lines.

| Case / rule | Situation and action | Expected outcome | Prohibited result |
|---|---|---|---|
| BV1 / R1 R3 | U1 searches A for CREDIT, size 2, pages 0 and 1. | E04 then E03, followed by E01. Both totals are 3. | Omission of the reversal, duplicates or foreign entries. |
| BV2 / R1 R3 | U1 searches A for DEBIT with defaults. | E05 then E02, total 2. | Credit or netting of E02. |
| BV3 / R2 | U1 opens A without a filter or paging fields. | E05, E04, E03, E02, E01, total 5, page 0, size 20. | New default selection. |
| BV4 / R3 | Request CREDIT on C and then on A at page 2, size 2. | Both return 200 with empty items. Totals are 0 and 3 respectively. | Error for either empty page. |
| BV5 / R2 R3 | U1 enters `credit` for A and then for B. | 400 INVALID_DIRECTION for A and 404 ACCOUNT_NOT_FOUND for B. | Either response contains items or total. |
| BV6 / R4 | U1 requests all credits, then refreshes after the fixture posts a new SGD 10.00 credit E08 on A at 10:07 UTC. | Total changes from 3 to 4. E08 is first on refresh. Only the fixture increases A's balance by SGD 10.00. | Extra booking or work created by search. |

[Business checklist B1](Business-Checks.md) is part of this feature revision. It supplies the full seed, observation methods and evidence. Keep the R and BV identifiers intact.

**Decision boundary** · Preserve every existing outcome outside this scope. No other permission, fee, processing deadline or jurisdiction is implied. Technical constraints and dependencies are supplied separately by the TFO. No unresolved material business question remains in this synthetic revision. Cash management product owner owns changes. An independent reviewer records the decision against this exact revision.

---

Guided walkthrough only · [Feature Review](outputs/Feature-Review.md)
