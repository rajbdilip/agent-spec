# PAY-116 · Knowledge Base

**Confirm an Android payment and recover a lost result**  
[Case index](README.md) · LAB 2.0.0 · 04 / 14

### K1 · authorised exercise extracts

These fictional excerpts are complete for the decisions they support. A source can describe a historical mistake or a rejected option. Reconcile it against [I2](Clarifications.md) before drafting. An incident or screenshot is never sufficient to override policy.

| Pin and clause | Available evidence | Authority and application |
|---|---|---|
| PaymentReview@4 §2, approval and disclosure | Show both masked accounts, beneficiary, SGD amount, fee and total before Confirm. Bind approval to the displayed instruction. Cancellation sends nothing. Announce the result accessibly and remove customer details at sign-out. | The approved customer journey governs R1, R2 and R5. |
| ConfirmAPI@3 §7, authoritative status | Each review permanently identifies one instruction for its owner and account. The bank can admit it once. READY can precede a delayed admission. PROCESSING confirms admission, COMPLETED confirms completion and either REJECTED or EXPIRED rules out admission. Remaining READY reviews expire at server second 60. | The active service contract determines R3 and R4. Client elapsed time cannot establish that a payment failed. |
| Android retry note@1 §3, restarting a screen | After restart, restore the original Confirm button if the service still shows READY. Rely on the payment service to reject duplicate attempts. | The payments owner rejected this earlier recovery rule for R2 and R4. The new flow must preserve the attempted review and use reads only, even when the service can deduplicate writes. |

**Controlled use** · Scope is local to PAY-116. The exercise owner is Retail transfers product owner. Business rules below rely on I1, I2 and K1 as a set. For any live use retrieve actual page or file versions and confirm the relevant clauses and access.

---

Next · [Feature Spec](Feature-Spec.md)
