# PAY-116 · Work Units

**Confirm an Android payment and recover a lost result**  
[Case index](README.md) · LAB 2.0.0 · 09 / 14

### Decomposition D1 · M

This change involves a bounded component change with interacting cases. Dependencies govern sequencing. Concurrent analysis is possible only for independent inputs. Edits sharing files, a schema, test namespace or deployment state must be serialised. Work on isolated components can start against frozen contracts. A test involving a later component is staged as a fixture now and repeated after integration.

| ID | Lead or stream | Delivery target | Depends on |
|---|---|---|---|
| WU-01 | Android Engineer | Validate and present the immutable review | Entry |
| WU-02 | Android Engineer | Reserve the attempted review before submission | WU-01 |
| WU-03 | Android Engineer | Bind approval and dispatch exactly once | WU-01, WU-02 |
| WU-04 | Android Engineer | Recover by reading only the attempted review | WU-02, WU-03 |
| WU-05 | Channel QA | Verify the device journey against service admissions | WU-04 |

**Scope inherited by each unit** · [Technical context T1](Technical-Context.md), [Feature Spec F1](Feature-Spec.md) and [patterns](../../04-agent-spec/Patterns.md). Android Payments owns android-transfer@lab-v1. A screen-local flag disappears with the process. Limit edits to feature/confirm/src/main/, test/ and androidTest/ under the same source root. The protected account store supplies durable conditional writes and the approval broker already binds review details. Leave both shared implementations, transport policy and build configuration untouched.

**Exit rule** · Exercise only. During an authorised run, show the unit’s named observable change and record each listed assertion in the [business](Business-Checks.md) and [technical](Technical-Checks.md) checklists. Keep expected baseline failures separate. An isolated result never closes an outstanding integration check. Store run, base, head, dependency digests, selected checks and redacted proof at the checkpoint. Revalidate them on restart.


### WU-01 · Validate and present the immutable review

**Owner and prerequisites** · Android Engineer. Entry. Rules R1, R2, R3.

**Input and boundary** · Use PaymentReview@4, ConfirmAPI@3, ANDROID@1 and HTTP@1 in the review adapter and rendering paths under feature/confirm/src/main/ and the feature tests.

**Work and exit** · Validate identity, masks, currency and integer amounts before rendering. Show the exact total and expose bank outcomes separately, including the difference between processing and completion.

**Proof** · BV1, BV6, TV1. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if the service can change approved fields under the same review ID. Resume with an immutable review fixture and an independent amount and fee comparison.

### WU-02 · Reserve the attempted review before submission

**Owner and prerequisites** · Android Engineer. WU-01. Rules R2, R3, R4, R5.

**Input and boundary** · Use PaymentReview@4 and ANDROID@1 in the confirmation repository and account-store adapter in feature/confirm/src/main/ with matching test sources.

**Work and exit** · Read the protected account slot on entry. Reserve an empty slot durably only for an approved review and prevent dispatch after sign-out or persistence failure. Remove only the matching ID after a bank decision.

**Proof** · BV2, TV3, TV5, TV8. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if durable reservation or scoped conditional clearance is unavailable. Resume when process-death capture can distinguish a stored reference from an in-memory callback.

### WU-03 · Bind approval and dispatch exactly once

**Owner and prerequisites** · Android Engineer. WU-01, WU-02. Rules R1, R2, R3, R4, R5.

**Input and boundary** · Apply ConfirmAPI@3, HTTP@1 and ANDROID@1 to the lifecycle holder, broker integration and confirmation client in feature/confirm/src/main/ and its tests.

**Work and exit** · Serialize taps, keep state over rotation, bind the proof to the displayed review and require the recorded reference before one bodyless POST. Suppress late approvals and clear details on denied access.

**Proof** · BV1, BV2, BV6, TV2, TV6, TV7. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop on a second broker prompt, implicit transport retry or surviving proof. Resume with ordered broker and request counts across both rotation points.

### WU-04 · Recover by reading only the attempted review

**Owner and prerequisites** · Android Engineer. WU-02, WU-03. Rules R2, R3, R4, R5.

**Input and boundary** · Use ConfirmAPI@3 §7 and ANDROID@1 in the confirmation entry route and repository under feature/confirm/src/main/ and its tests.

**Work and exit** · Prioritise the stored review over a newly selected payment. Keep READY, delayed replies and failed status reads unresolved. Release the account block only on an authoritative decision and preserve the reference across identity changes.

**Proof** · BV3, BV4, BV5, TV3, TV4, TV5, TV7, TV8. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if recovery can reach Confirm while the protected slot is occupied. Resume with the READY-to-EXPIRED sequence and the admitted Q70 recovery trace.

### WU-05 · Verify the device journey against service admissions

**Owner and prerequisites** · Channel QA. WU-04. Rules R1, R2, R3, R4, R5.

**Input and boundary** · Use PaymentReview@4, ConfirmAPI@3 and ANDROID@1 in feature/confirm/src/androidTest/ with the protected payment fixture.

**Work and exit** · Exercise true process death on both sides of dispatch, TalkBack, rapid taps, rotation and principal changes. Compare UI actions and the account store against transport counts as well as service admissions.

**Proof** · BV1, BV3, BV4, BV5, BV6, TV2, TV3, TV5, TV6. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if the harness only recreates an activity or can see admissions but not outbound attempts. Resume with distinct process identities and an independent request journal.

### Combined exit

After the last dependency, run every B1 and T2 row on one candidate or named version tuple and record independent QA. The individual assertions above define the minimum local focus. The final run supersedes none of the preserved failures. Use the [checkpoint form](../../05-work-decomposition/Checkpoint.md).

---

Next · [Business Checks](Business-Checks.md)
