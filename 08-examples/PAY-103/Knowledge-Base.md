# PAY-103 · Knowledge Base

**Filter payment history by debit or credit**  
[Case index](README.md) · LAB 2.0.0 · 04 / 14

### K1 · authorised exercise extracts

These fictional excerpts are complete for the decisions they support. A source can describe a historical mistake or a rejected option. Reconcile it against [I2](Clarifications.md) before drafting. An incident or screenshot is never sufficient to override policy.

| Pin and clause | Available evidence | Authority and application |
|---|---|---|
| ACTIVITY-SEARCH@2 §1, booked movement | The direction on each booking determines the movement. Record a reversal separately with its own direction. Sending no filter preserves the existing search. | The approved business definition governs R1 and the omission case in R2. |
| ACTIVITY-SEARCH@2 §2, account boundary and paging | Validate access before reporting query errors. Reject malformed or repeated direction values. Count all matching bookings within the authorised tenant and account before selecting a page. Count and rows must reflect one read point. | The active service contract governs R2, R3 and R4, including responses with no rows. |
| Daily netting worksheet@1 §4, reversal pairs | When a debit and its complete reversal both fall inside the statement period, suppress both from the net movement worksheet. | The reconciliation lead limits this instruction to the worksheet. Applying it to R1 would hide E02 and E04 from the analyst's search. |

**Controlled use** · Scope is local to PAY-103. The exercise owner is Cash management product owner. Business rules below rely on I1, I2 and K1 as a set. For any live use retrieve actual page or file versions and confirm the relevant clauses and access.

---

Next · [Feature Spec](Feature-Spec.md)
