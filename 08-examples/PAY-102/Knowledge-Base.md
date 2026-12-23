# PAY-102 · Knowledge Base

**Prevent duplicate payment instructions on simultaneous retry**  
[Case index](README.md) · LAB 2.0.0 · 04 / 14

### K1 · authorised exercise extracts

These fictional excerpts are complete for the decisions they support. A source can describe a historical mistake or a rejected option. Reconcile it against [I2](Clarifications.md) before drafting. An incident or screenshot is never sufficient to override policy.

| Pin and clause | Available evidence | Authority and application |
|---|---|---|
| Retry policy@7 §4 | One identity per tenant, payer and key for the instruction lifetime. Only SGD is valid. Refuse a changed valid amount or payee. | R1 R2 R3 R5 product authority. |
| Access@3 §9 and glossary@5 §2 | Check current source and beneficiary rights on replay. Acceptance means durable admission. Uncertain outcome must advise same-key retry. | R1 R3 R4, access and operations owners. |
| Device FAQ@2 §5 | Recent attempts remain visible for 24 hours. | This describes device history only. Product rejects the inferred 24-hour server expiry under R5. |

**Controlled use** · Scope is local to PAY-102. The exercise owner is Remittance product owner. Business rules below rely on I1, I2 and K1 as a set. For any live use retrieve actual page or file versions and confirm the relevant clauses and access.

---

Next · [Feature Spec](Feature-Spec.md)
