# PAY-110 · Knowledge Base

**Enforce account grants on saved payee lists**  
[Case index](README.md) · LAB 2.0.0 · 04 / 14

### K1 · authorised exercise extracts

These fictional excerpts are complete for the decisions they support. A source can describe a historical mistake or a rejected option. Reconcile it against [I2](Clarifications.md) before drafting. An incident or screenshot is never sufficient to override policy.

| Pin and clause | Available evidence | Authority and application |
|---|---|---|
| PAYEE-ACCESS@5 §2, Staff entitlement | List access requires a verified staff session, payee.list and a PAYEE_READ grant for the exact tenant, staff member and account. A grant runs from its inclusive UTC start to its exclusive end or committed revocation. Supervisors follow the same rule. | The access control lead owns R1 and R2. The protected read uses the principal supplied by the verified session. |
| PAYEE-ACCESS@5 §6, Concealment and audit | Use ACCOUNT_NOT_FOUND for absent and ungranted accounts. Authorised empty accounts remain visible. Obtain one decision acknowledgement before releasing a list and suppress data on audit failure. Record opaque references only. | The servicing owner’s disclosure and audit contract governs R3 and R4. |
| SupervisorDesk@2 §3, Escalations | A supervisor can use the general directory role to inspect any account in the current tenant when taking over a call. | This older desk instruction conflicts with PAYEE-ACCESS@5. R1 rejects the implied override and R3 conceals ungranted accounts from supervisors. |

**Controlled use** · Scope is local to PAY-110. The exercise owner is Account servicing owner. Business rules below rely on I1, I2 and K1 as a set. For any live use retrieve actual page or file versions and confirm the relevant clauses and access.

---

Next · [Feature Spec](Feature-Spec.md)
