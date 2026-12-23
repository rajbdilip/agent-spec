# PAY-107 · Knowledge Base

**Connect domestic transfers to a new clearing network**  
[Case index](README.md) · LAB 2.0.0 · 04 / 14

### K1 · authorised exercise extracts

These fictional excerpts are complete for the decisions they support. A source can describe a historical mistake or a rejected option. Reconcile it against [I2](Clarifications.md) before drafting. An incident or screenshot is never sufficient to override policy.

| Pin and clause | Available evidence | Authority and application |
|---|---|---|
| RiverNetwork@1 §4 | RIVER accepts domestic SGD credits of 1 to 2000000 cents with an exact ten-digit account. ACCEPTED is provisional. Matching SETTLED and REJECTED are final. A missing status record gives no settlement decision. | The network agreement governs R1, R2 and the lookup interpretation in R3. |
| PaymentBridge@3 §7 | Keep funding reserved during uncertainty. Permit one submission attempt. Use the same payment reference for inquiry. Apply a terminal event once by event ID even if transport repeats it. | Domestic Payments and the bridge owner govern R2, R3 and R4. |
| Previous rail recovery card@2 §5 | Resend a credit when its first status lookup returns 404. | The adapter owner excludes this older rail rule. R3 treats a RIVER 404 as inconclusive and permits only further scheduled lookups. |

**Controlled use** · Scope is local to PAY-107. The exercise owner is Domestic Payments product owner. Business rules below rely on I1, I2 and K1 as a set. For any live use retrieve actual page or file versions and confirm the relevant clauses and access.

---

Next · [Feature Spec](Feature-Spec.md)
