# PAY-116 · Technical Context

**Confirm an Android payment and recover a lost result**  
[Case index](README.md) · LAB 2.0.0 · 07 / 14

### T1 · engineering facts and limits

Revision `r1`. High-risk Android defect. After a process restart the customer can see Confirm again for a payment already sent. The retail transfers owner decides recovery, the Android lead owns the change and independent payments QA accepts the journey.

**LAB exercise**. Simulated sign-offs only. No actual access to accounts, devices or repositories. Use independent `android-transfer@lab-v1`, [Lab rules](../../06-verification/Delivery.md) and [Patterns](../../04-agent-spec/Patterns.md). The complete applicable decisions from `PaymentReview@4` and `ConfirmAPI@3` follow. Scope covers English Android review and recovery for domestic SGD payments. Exclude creating instructions, changing authentication, server changes, cancellations and ledger posting.

**Baseline and scope** · Android Payments owns android-transfer@lab-v1. A screen-local flag disappears with the process. Limit edits to feature/confirm/src/main/, test/ and androidTest/ under the same source root. The protected account store supplies durable conditional writes and the approval broker already binds review details. Leave both shared implementations, transport policy and build configuration untouched.

**Size** · M because this is a bounded component change with interacting cases. Risk is assessed separately from size.

### Architecture, interfaces, data and failure handling

Apply `ANDROID@1` and `HTTP@1`. The current click handler keeps submission state only on the screen. Android Payments owns `feature/confirm/src/{main,test,androidTest}/`. Move immutable screen state to the existing lifecycle-aware holder. Use the repository, authenticated no-store client, approval broker and encrypted account store. Keep build logic, shared storage and session infrastructure unchanged.

GET `/v3/accounts/{account}/reviews/{review}` returns the object in the shared verification fixture. Require matching IDs, masked labels as illustrated, nonblank beneficiary, literal SGD, whole amount 1–1000000 and fee 0–500 cents, and a listed state. Add using integer cents. A review ID permanently identifies immutable details within the account. Initial read failures show “Unable to load review” with Retry. A 401 on any request returns to sign-in. Any 403 or 404 shows “Access unavailable. Contact support.” Clear details on all three, preserving any recovery reference.

After approval atomically reserve the account's single empty recovery slot with just the review ID. Require durable acknowledgement and recheck active identity before sending. POST once to the review path plus `/confirm` with an empty body and the broker's single-use `Approval` header bound to the reviewed fields. The service atomically rechecks ownership, proof and expiry. It admits each review at most once and returns its current full review. Admission requires READY. Only a matching 200 object in an R3 state resolves the attempt. Reject changed details when the reviewed snapshot is available. All other outcomes except access failures follow R4. Each request times out at three seconds inclusive. No automatic transport retries or polling.

On entry inspect the slot before enabling review. An occupied slot triggers one GET for that ID. Compare and clear only its matching reference on an R3 decision. Failed recovery reads preserve R4. Unreadable storage shows “Cannot confirm safely” without a request. Failed clearance keeps the R3 result read-only and retries recovery on re-entry. Serialize actions and permit one active request. Preserve in-flight state through rotation. Invalidate the screen generation before cancellation on departure or identity change, including approval callbacks. Redact references, proofs and details from diagnostics and saved UI state.

### Harness and delivery boundary

Characterize the broker and expose BV5 on the old build. Add virtual-time repository tests and instrumented device cases with true process termination. QA compares access-scoped service admissions with the request journal. A control that treats recovered READY as fresh must fail BV4. Replay against the protected service. Stop on an unobservable persistence barrier, mutable review IDs or a surviving control. Supply redacted traces, proof-presence flags, build, device and row digests for review.

**Test context** · [Business fixtures](Business-Checks.md) apply alongside [technical fixtures](Technical-Checks.md). [Shared operations](../../06-verification/Delivery.md) bind the named checks to the lab. Do not infer access to a real application.

---

Next · [Agent Spec](Agent-Spec.md)
