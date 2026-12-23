# PAY-101 · Knowledge Base

**Show a network-accepted payment as processing**  
[Case index](README.md) · LAB 2.0.0 · 04 / 14

### K1 · authorised exercise extracts

These fictional excerpts are complete for the decisions they support. A source can describe a historical mistake or a rejected option. Reconcile it against [I2](Clarifications.md) before drafting. An incident or screenshot is never sufficient to override policy.

| Pin and clause | Available evidence | Authority and application |
|---|---|---|
| PAYMENT-DISPLAY@4 §2 | Only SETTLED permits COMPLETED. NET_ACCEPTED remains PROCESSING. | Current decision for R1 and R2. |
| AccessView@3 §1 | A caller without payment read permission cannot read the payment. Scope each read to the tenant. | Access owner, R3. |
| Support FAQ@1 §8 | An acknowledged transfer can be described as complete. | Retired wording, superseded for R1. Keep this as the failing example. |

**Controlled use** · Scope is local to PAY-101. The exercise owner is Retail payments product owner. Business rules below rely on I1, I2 and K1 as a set. For any live use retrieve actual page or file versions and confirm the relevant clauses and access.

---

Next · [Feature Spec](Feature-Spec.md)
