# PAY-117 · Knowledge Base

**Post and reverse a transfer in the core banking ledger**  
[Case index](README.md) · LAB 2.0.0 · 04 / 14

### K1 · authorised exercise extracts

These fictional excerpts are complete for the decisions they support. A source can describe a historical mistake or a rejected option. Reconcile it against [I2](Clarifications.md) before drafting. An incident or screenshot is never sufficient to override policy.

| Pin and clause | Available evidence | Authority and application |
|---|---|---|
| DepositBook@4 §2 | Both deposits are credit-balance liabilities. Debit the sender and credit the recipient in equal cents. Available funds exclude active holds. Apply the same availability test to the correction debit. | The book controller owns R1 and R2. |
| Corrections@2 §6 | An independently approved correction uses the original pair in reverse on the open day. Keep the original and the correction linked. A reference retains the first committed decision even when declined. | The correction desk owns R1, R3 and R4. |
| Adjustment handbook@1 §9 | To correct a draft single-account adjustment before close, replace the provisional line and reuse its reference. | The controller excludes this draft-only procedure. R3 and R4 govern committed transfer decisions and forbid replacement. |

**Controlled use** · Scope is local to PAY-117. The exercise owner is Deposit Operations lead. Business rules below rely on I1, I2 and K1 as a set. For any live use retrieve actual page or file versions and confirm the relevant clauses and access.

---

Next · [Feature Spec](Feature-Spec.md)
