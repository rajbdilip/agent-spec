# PAY-113 · Knowledge Base

**Show the bank trace on a completed transfer receipt**  
[Case index](README.md) · LAB 2.0.0 · 04 / 14

### K1 · authorised exercise extracts

These fictional excerpts are complete for the decisions they support. A source can describe a historical mistake or a rejected option. Reconcile it against [I2](Clarifications.md) before drafting. An incident or screenshot is never sufficient to override policy.

| Pin and clause | Available evidence | Authority and application |
|---|---|---|
| ReceiptSupport@1 §1 | Display Bank reference below the amount on eligible sender receipts only. Preserve leading zeroes. | R1 R2 product owner. |
| ReceiptTrace@1 §2 | Optional enrichment must never delay the base beyond the agreed budget. Old clients remain unchanged. | R3 R4 service agreement. |
| Support proposal@0 | Copy the payment ID if no official reference is available. | Reject under R1 R3. An identifier from another namespace is misleading. |

**Controlled use** · Scope is local to PAY-113. The exercise owner is Payments product owner. Business rules below rely on I1, I2 and K1 as a set. For any live use retrieve actual page or file versions and confirm the relevant clauses and access.

---

Next · [Feature Spec](Feature-Spec.md)
