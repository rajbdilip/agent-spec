# PAY-114 · Knowledge Base

**Review and approve a corporate payment in Angular**  
[Case index](README.md) · LAB 2.0.0 · 04 / 14

### K1 · authorised exercise extracts

These fictional excerpts are complete for the decisions they support. A source can describe a historical mistake or a rejected option. Reconcile it against [I2](Clarifications.md) before drafting. An incident or screenshot is never sufficient to override policy.

| Pin and clause | Available evidence | Authority and application |
|---|---|---|
| CheckerMandate@3 §4, Separation of duties | A maker may read their own instruction but cannot approve it. The checker needs an active mandate for the current organisation. Approval does not establish execution. | The mandate owner governs eligibility and payment status under R1 and R3. |
| ApprovalAPI@2 §7, Conditional approval | An approval submits the reviewed version. The service checks the mandate and pending version in one operation. A stale version returns 409 with no approval. A completed transition increments the version once. | The service owner defines the version contract underlying R2 and R3. R4 handles an absent reply. |
| WebReview@4 §6, Generic recovery | A failed detail action normally offers the same action again. Reopening another organisation must discard all previous details and pending notifications. | R5 retains the isolation rule. Product rejects the generic retry for approvals under R4 because the service may already have committed. |

**Controlled use** · Scope is local to PAY-114. The exercise owner is Corporate Payments Product owner. Business rules below rely on I1, I2 and K1 as a set. For any live use retrieve actual page or file versions and confirm the relevant clauses and access.

---

Next · [Feature Spec](Feature-Spec.md)
