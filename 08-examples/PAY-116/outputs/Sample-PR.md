# PAY-116 · Sample PR

**Confirm an Android payment and recover a lost result**  
[Case index](../README.md) · LAB 2.0.0 · 14 / 14

### Draft PR · Confirm an Android payment and recover a lost result

**Summary** · Review the order of approval validation, reservation and dispatch, and the handling of READY on recovery. Ask the service owner to confirm immutable review identity and expiry semantics, and mobile QA to verify the process-death evidence and what a blocked payer sees after access loss.

**Change boundary** · Android Payments owns android-transfer@lab-v1. A screen-local flag disappears with the process. Limit edits to feature/confirm/src/main/, test/ and androidTest/ under the same source root. The protected account store supplies durable conditional writes and the approval broker already binds review details. Leave both shared implementations, transport policy and build configuration untouched.

**Business decision** · For each admitted T1/U1/A/Q70 attempt require exactly one SGD 125.30 total debit instruction including fee and one confirmation POST, even after rotation or process death. For the pre-dispatch crash require zero admissions and no new confirmation until the bank reports expiry.

**Evidence requested** · Attach [E1](../Expected-Evidence.md) with current results for 6 business and 8 technical cases, before/after reproduction, independent control and protected integration. Include reviewed base, head and candidate tuple. A screenshot or passing summary alone cannot establish this.

**Review challenge** · TV2 reports one bank admission, yet the request journal contains two POSTs after rotation. The expected wire count is one. Block the PR because server deduplication concealed a client replay.

**Release and recovery** · Pilot ten lab devices. One duplicate, false decision or identity leak closes confirmation at the service. Preserve reads and protected slots, pause distribution and reconcile unresolved IDs with payment operations. Never resend or downgrade to a client that ignores the slot. Existing installations may require a replacement build. Access loss can leave a payer blocked until support restores authorised review. Product and independent QA decide reopening after reconciliation.

**Status** · Illustrative draft only. HOLD pending actual evidence, reconciliation of any discrepancy and a human review decision. No branch, pull request or application run exists for this example.

---

[Return to the library](../../README.md)
