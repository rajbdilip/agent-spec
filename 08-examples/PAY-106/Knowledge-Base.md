# PAY-106 · Knowledge Base

**Build a daily payment limit service from scratch**  
[Case index](README.md) · LAB 2.0.0 · 04 / 14

### K1 · authorised exercise extracts

These fictional excerpts are complete for the decisions they support. A source can describe a historical mistake or a rejected option. Reconcile it against [I2](Clarifications.md) before drafting. An incident or screenshot is never sufficient to override policy.

| Pin and clause | Available evidence | Authority and application |
|---|---|---|
| RetailCaps@5 §1 | Default 100000 cents pooled by tenant and customer. Select 0 to 500000. Singapore midnight resets the spending day. | R1 R2 risk owner. |
| OrchestratorPort@2 §4 | Only the payments orchestrator reserves and finalises. Confirm after acceptance. Release only on a definitive failure. | R3 R4 R5 integration owner. |
| Pilot sketch@1 | Expire outstanding approvals after five minutes. | R4 rejects automatic release. The five minutes measure proof freshness for changes only. |

**Controlled use** · Scope is local to PAY-106. The exercise owner is Retail Risk. Business rules below rely on I1, I2 and K1 as a set. For any live use retrieve actual page or file versions and confirm the relevant clauses and access.

---

Next · [Feature Spec](Feature-Spec.md)
