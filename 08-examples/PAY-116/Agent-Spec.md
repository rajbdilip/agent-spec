# PAY-116 · Agent Spec

**Confirm an Android payment and recover a lost result**  
[Case index](README.md) · LAB 2.0.0 · 08 / 14

### A1 · single assignment entry point · M

Revision `r1`. High-risk Android defect. After a process restart the customer can see Confirm again for a payment already sent. The retail transfers owner decides recovery, the Android lead owns the change and independent payments QA accepts the journey.

**LAB exercise**. Simulated sign-offs only. No actual access to accounts, devices or repositories. Use independent `android-transfer@lab-v1`, [Lab rules](../../06-verification/Delivery.md) and [Patterns](../../04-agent-spec/Patterns.md). The complete applicable decisions from `PaymentReview@4` and `ConfirmAPI@3` follow. Scope covers English Android review and recovery for domestic SGD payments. Exclude creating instructions, changing authentication, server changes, cancellations and ledger posting.

**Goal** · For each admitted T1/U1/A/Q70 attempt require exactly one SGD 125.30 total debit instruction including fee and one confirmation POST, even after rotation or process death. For the pre-dispatch crash require zero admissions and no new confirmation until the bank reports expiry.

**Authoritative behaviour** · [Feature Spec F1](Feature-Spec.md) and [business checks B1](Business-Checks.md) in this case, fixed to kit 2.0.0. Resolve the named rule, fixture and authority versions before editing. This file and its named annexes comprise A1. Underlying exercise references retain their original identifiers. An inaccessible required source is a hold.

**Scope** · Android Payments owns android-transfer@lab-v1. A screen-local flag disappears with the process. Limit edits to feature/confirm/src/main/, test/ and androidTest/ under the same source root. The protected account store supplies durable conditional writes and the approval broker already binds review details. Leave both shared implementations, transport policy and build configuration untouched.

**Harm to prevent** · A customer seeing Confirm again after a lost reply could start a second payment. Marking an accepted but processing transfer as completed could also cause the merchant to release goods prematurely.

### Technical plan

Apply `ANDROID@1` and `HTTP@1`. The current click handler keeps submission state only on the screen. Android Payments owns `feature/confirm/src/{main,test,androidTest}/`. Move immutable screen state to the existing lifecycle-aware holder. Use the repository, authenticated no-store client, approval broker and encrypted account store. Keep build logic, shared storage and session infrastructure unchanged.

GET `/v3/accounts/{account}/reviews/{review}` returns the object in the shared verification fixture. Require matching IDs, masked labels as illustrated, nonblank beneficiary, literal SGD, whole amount 1–1000000 and fee 0–500 cents, and a listed state. Add using integer cents. A review ID permanently identifies immutable details within the account. Initial read failures show “Unable to load review” with Retry. A 401 on any request returns to sign-in. Any 403 or 404 shows “Access unavailable. Contact support.” Clear details on all three, preserving any recovery reference.

After approval atomically reserve the account's single empty recovery slot with just the review ID. Require durable acknowledgement and recheck active identity before sending. POST once to the review path plus `/confirm` with an empty body and the broker's single-use `Approval` header bound to the reviewed fields. The service atomically rechecks ownership, proof and expiry. It admits each review at most once and returns its current full review. Admission requires READY. Only a matching 200 object in an R3 state resolves the attempt. Reject changed details when the reviewed snapshot is available. All other outcomes except access failures follow R4. Each request times out at three seconds inclusive. No automatic transport retries or polling.

On entry inspect the slot before enabling review. An occupied slot triggers one GET for that ID. Compare and clear only its matching reference on an R3 decision. Failed recovery reads preserve R4. Unreadable storage shows “Cannot confirm safely” without a request. Failed clearance keeps the R3 result read-only and retries recovery on re-entry. Serialize actions and permit one active request. Preserve in-flight state through rotation. Invalidate the screen generation before cancellation on departure or identity change, including approval callbacks. Redact references, proofs and details from diagnostics and saved UI state.

### Work assignments and acceptance trace

Read [the work units and dependencies](Work-Units.md). Keep these steps within the confirmed owner and path boundaries. The TFO coordinates the integrated result.

| Rule | Business cases | Technical cases | Units carrying rule |
|---|---|---|---|
| R1 | BV1, BV6 | TV1 | WU-01, WU-03, WU-05 |
| R2 | BV1, BV2 | TV2, TV3, TV6, TV8 | WU-01, WU-02, WU-03, WU-04, WU-05 |
| R3 | BV1, BV3, BV4, BV5, BV6 | TV2, TV4, TV8 | WU-01, WU-02, WU-03, WU-04, WU-05 |
| R4 | BV3, BV4, BV5 | TV3, TV4, TV5, TV7, TV8 | WU-02, WU-03, WU-04, WU-05 |
| R5 | BV5 | TV5, TV6, TV7 | WU-02, WU-03, WU-04, WU-05 |

[Business verification B1](Business-Checks.md) · [technical verification T2](Technical-Checks.md) · [expected artifacts](Expected-Evidence.md). Check the exact expected outputs and forbidden effects in the linked rows.

### Execution limits and proof

Characterize the broker and expose BV5 on the old build. Add virtual-time repository tests and instrumented device cases with true process termination. QA compares access-scoped service admissions with the request journal. A control that treats recovered READY as fresh must fail BV4. Replay against the protected service. Stop on an unobservable persistence barrier, mutable review IDs or a surviving control. Supply redacted traces, proof-presence flags, build, device and row digests for review.

**Independent challenge** · In an isolated build make a recovered READY response clear the protected reference and display Confirm. BV4 must detect the enabled action immediately after the first check. TV3 must detect loss of the reservation before bank expiry even when the customer never taps Confirm again.

**Action ceiling** · PLAN ONLY for this lab. Before live use the Engineer must bind the repository instructions, operation registry, exact plan and controlled action grant under [the delivery rules](../../06-verification/Delivery.md). A separately authorised fork, commit, push, draft PR or bounded CI repair never grants merge or deployment. Recheck base, assignment and candidate at each checkpoint.

### Rollout, rollback and handoff

Pilot ten lab devices. One duplicate, false decision or identity leak closes confirmation at the service. Preserve reads and protected slots, pause distribution and reconcile unresolved IDs with payment operations. Never resend or downgrade to a client that ignores the slot. Existing installations may require a replacement build. Access loss can leave a payer blocked until support restores authorised review. Product and independent QA decide reopening after reconciliation.

**Definition of done** · Every affected unit has its exit evidence. The exact final candidate passes every B1 and T2 row, applicable build and scan checks, independent QA and protected integration. No unexplained skip, stale approval or unowned residual harm. Write a review summary with current evidence links and a disposition for each remaining risk. An authorised human decides whether to merge.

---

Next · [Work Units](Work-Units.md)
