# PAY-109 · Knowledge Base

**Extract transfer amount validation without changing decisions**  
[Case index](README.md) · LAB 2.0.0 · 04 / 14

### K1 · authorised exercise extracts

These fictional excerpts are complete for the decisions they support. A source can describe a historical mistake or a rejected option. Reconcile it against [I2](Clarifications.md) before drafting. An incident or screenshot is never sufficient to override policy.

| Pin and clause | Available evidence | Authority and application |
|---|---|---|
| AMOUNT-CHECKS@7 §2, Format and scale | Accept only SGD and JPY. The amount must have 1–18 characters with ASCII digits and at most one period between digit groups. Permit two fractional digits for SGD and zero for JPY. Check currency, syntax, precision and range in that order. | The product owner’s decision table controls R2 and R3 across both channels. |
| AMOUNT-CHECKS@7 §4, Range and clients | Accept positive amounts up to SGD 10000.00 or JPY 1000000 inclusive. Retail uses 422 and a code for a rejected amount. Assisted service uses 200 with valid false and a reason. A successful check creates no transfer. | The signed exercise contract governs R1, R2 and R4. The two clients retain distinct response shapes. |
| AdviserTraining@2 §5, Whole yen | A whole-yen amount can be entered with a trailing decimal zero. The screen should ignore that zero. | The training example contradicts AMOUNT-CHECKS@7. R3 explicitly rejects JPY 1.0. A change to that policy would require a separate business decision. |

**Controlled use** · Scope is local to PAY-109. The exercise owner is Domestic transfers product owner. Business rules below rely on I1, I2 and K1 as a set. For any live use retrieve actual page or file versions and confirm the relevant clauses and access.

---

Next · [Feature Spec](Feature-Spec.md)
