# PAY-118 · Knowledge Base

**Process IBM MQ return notices without duplicate investigations**  
[Case index](README.md) · LAB 2.0.0 · 04 / 14

### K1 · authorised exercise extracts

These fictional excerpts are complete for the decisions they support. A source can describe a historical mistake or a rejected option. Reconcile it against [I2](Clarifications.md) before drafting. An incident or screenshot is never sufficient to override policy.

| Pin and clause | Available evidence | Authority and application |
|---|---|---|
| ReturnAdvice@3 §2 | A return reference identifies one immutable return throughout the switch feed. One payment may have several returns. On republish the transport identifiers can change. | The switch contract determines R1 and R2. |
| QueueHandling@5 §8 | Preserve invalid, conflicting and exhausted notices with their original evidence. After three backouts the worker moves the next delivery to review before attempting business processing. Reconcile the register before recovery. | Messaging and Operations jointly own R3 and R4. |
| Desk replay note@1 §3 | If an item appears on the review queue, create a case manually because the consumer failed. | The supervisor withdraws this instruction under R4. A database commit may precede the failed acknowledgement. |

**Controlled use** · Scope is local to PAY-118. The exercise owner is Returns Operations lead. Business rules below rely on I1, I2 and K1 as a set. For any live use retrieve actual page or file versions and confirm the relevant clauses and access.

---

Next · [Feature Spec](Feature-Spec.md)
