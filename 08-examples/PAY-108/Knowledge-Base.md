# PAY-108 · Knowledge Base

**Partition transaction history without losing global uniqueness**  
[Case index](README.md) · LAB 2.0.0 · 04 / 14

### K1 · authorised exercise extracts

These fictional excerpts are complete for the decisions they support. A source can describe a historical mistake or a rejected option. Reconcile it against [I2](Clarifications.md) before drafting. An incident or screenshot is never sufficient to override policy.

| Pin and clause | Available evidence | Authority and application |
|---|---|---|
| HistoryStorage@4 §1 | Rows are immutable, IDs global and references unique within tenant. Value changes on replay are conflicts. | R1 R2 data authority. |
| HistoryQueries@2 §3 | Preserve account protection and the local statement interval. Continue existing cursors. | R3 statements authority. |
| Migration sketch@1 | A successful aggregate sum permits switching reads. | R1 R4 reject totals alone. Compare all keys and fields before switching. |

**Controlled use** · Scope is local to PAY-108. The exercise owner is Statements Product and database owner. Business rules below rely on I1, I2 and K1 as a set. For any live use retrieve actual page or file versions and confirm the relevant clauses and access.

---

Next · [Feature Spec](Feature-Spec.md)
