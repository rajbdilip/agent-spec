# PAY-105 · Knowledge Base

**Validate an SGD beneficiary before saving**  
[Case index](README.md) · LAB 2.0.0 · 04 / 14

### K1 · authorised exercise extracts

These fictional excerpts are complete for the decisions they support. A source can describe a historical mistake or a rejected option. Reconcile it against [I2](Clarifications.md) before drafting. An incident or screenshot is never sufficient to override policy.

| Pin and clause | Available evidence | Authority and application |
|---|---|---|
| PayeeCheck@2 §3, Submitted details | The customer must hold payee.validate. Use L01 or L02 and a ten-digit ASCII account string. Names allow 1–70 ASCII letters, spaces, apostrophes and hyphens with at least one letter. Only case and repeated or outer spaces may be normalised. | Payee Product owns the input and entitlement decisions in R1 and R2. |
| DirectoryCompare@1 §5, Outcomes | EXACT_ACTIVE_SGD confirms the submitted name against a receiving account. DIFFERENT, ABSENT, CLOSED and INELIGIBLE are completed negative outcomes. The directory can also fail at the transport layer without delivering a comparison. | The directory owner defines these five results. R3 and R4 determine the public mapping and freshness. |
| PayeeHelp@1 §8, Proposed error copy | Tell the customer Account not found when the directory reports ABSENT and Name incorrect when it reports DIFFERENT. Display the stored name to assist correction. | This draft conflicts with the privacy decision. R3 permits one UNCONFIRMED response and R5 precludes retaining customer details in diagnostics. Payee Product rejects the proposed distinctions. |

**Controlled use** · Scope is local to PAY-105. The exercise owner is Payee Product owner. Business rules below rely on I1, I2 and K1 as a set. For any live use retrieve actual page or file versions and confirm the relevant clauses and access.

---

Next · [Feature Spec](Feature-Spec.md)
