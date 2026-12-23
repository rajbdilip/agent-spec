# PAY-115 · Knowledge Base

**Rename or remove a saved beneficiary on iOS**  
[Case index](README.md) · LAB 2.0.0 · 04 / 14

### K1 · authorised exercise extracts

These fictional excerpts are complete for the decisions they support. A source can describe a historical mistake or a rejected option. Reconcile it against [I2](Clarifications.md) before drafting. An incident or screenshot is never sufficient to override policy.

| Pin and clause | Available evidence | Authority and application |
|---|---|---|
| PayeeCare@3 §2, customer controls | Only managers can rename or remove. Show bank and masked ending beside duplicate nicknames. Trim outer spaces and limit nicknames to 24 ASCII letters, digits or single internal spaces. Confirm removal separately. Expose the same details and actions to VoiceOver without retaining the data after exit. | The product owner approves the customer experience in R1, R2, R3 and R5. |
| SavedRecipients@2 §5, conditional changes | The service verifies current rights and the selected revision. A 204 confirms the write. A 412 leaves a changed record untouched. A 409 on removal protects an active schedule. A missing response carries no commitment about the outcome. | This is the current mutation contract for R3 and R4. The iOS client must preserve the service's authority. |
| Mobile support crib sheet@1 §6, lost save responses | If the customer sees the requested name on refresh after a lost connection, reassure them the save succeeded. Otherwise have the app send the same request again. | The service owner rejected both instructions for R4. A matching name does not identify the writer and an automatic replay lacks a fresh customer decision. |

**Controlled use** · Scope is local to PAY-115. The exercise owner is Retail payments product owner. Business rules below rely on I1, I2 and K1 as a set. For any live use retrieve actual page or file versions and confirm the relevant clauses and access.

---

Next · [Feature Spec](Feature-Spec.md)
