# PAY-114 · Work Units

**Review and approve a corporate payment in Angular**  
[Case index](README.md) · LAB 2.0.0 · 09 / 14

### Decomposition D1 · M

This change involves a bounded component change with interacting cases. Dependencies govern sequencing. Concurrent analysis is possible only for independent inputs. Edits sharing files, a schema, test namespace or deployment state must be serialised. Work on isolated components can start against frozen contracts. A test involving a later component is staged as a fixture now and repeated after integration.

| ID | Lead or stream | Delivery target | Depends on |
|---|---|---|---|
| WU-01 | Angular Engineer | Bind the detail read to the active viewer | Entry |
| WU-02 | Angular Engineer | Make review and confirmation a single guarded action | WU-01 |
| WU-03 | Angular Engineer | Resolve lost replies through a status read | WU-02 |
| WU-04 | Channel QA | Prove isolation across organisation changes | WU-02, WU-03 |

**Scope inherited by each unit** · [Technical context T1](Technical-Context.md), [Feature Spec F1](Feature-Spec.md) and [patterns](../../04-agent-spec/Patterns.md). At corporate-web@lab-v1 the web team owns a read-only Angular feature in src/app/payments/detail/, colocated tests and e2e/payments/detail/. The existing authenticated transport supplies organisation context and request protection. Keep the server’s atomic version check, session infrastructure, mandate policy and execution service outside the edit.

**Exit rule** · Exercise only. During an authorised run, show the unit’s named observable change and record each listed assertion in the [business](Business-Checks.md) and [technical](Technical-Checks.md) checklists. Keep expected baseline failures separate. An isolated result never closes an outstanding integration check. Store run, base, head, dependency digests, selected checks and redacted proof at the checkpoint. Revalidate them on restart.


### WU-01 · Bind the detail read to the active viewer

**Owner and prerequisites** · Angular Engineer. Entry. Rules R1.

**Input and boundary** · Use CheckerMandate@3 §4, ApprovalAPI@2 and ANGULAR@1 with HTTP@1 in the detail HTTP adapter and colocated tests.

**Work and exit** · Map the complete GET shape into typed state and derive eligibility from pending status, permission and maker identity. Reject malformed values and record the active session, organisation, reference and generation.

**Proof** · BV2, TV1. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop on a missing maker or organisation binding in the agreed contract. Resume with the service owner’s confirmed fixture and a distinct M1 and C2 eligibility matrix.

### WU-02 · Make review and confirmation a single guarded action

**Owner and prerequisites** · Angular Engineer. WU-01. Rules R1, R2, R3, R4, R5.

**Input and boundary** · Apply ANGULAR@1 and ApprovalAPI@2 §7 to the detail component, typed service, existing HTTP adapter and colocated tests.

**Work and exit** · Show identical values on the screen and dialog, manage keyboard focus, lock the action synchronously and send only the reviewed version. Verify the next version on success. Clear the old review on conflict or refusal.

**Proof** · BV1, BV3, BV4, TV2, TV3. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if a stale request can approve an amended record. Resume only when the service contract demonstrates a 409 with no approval for version 7 against 8.

### WU-03 · Resolve lost replies through a status read

**Owner and prerequisites** · Angular Engineer. WU-02. Rules R1, R3, R4.

**Input and boundary** · Use ApprovalAPI@2 §7 and HTTP@1 in the detail service, adapter and response-state tests. Apply the R4 exception to WebReview@4 §6.

**Work and exit** · Expire calls at five seconds, reject mismatched success bodies and expose only Check status on uncertainty. Preserve denial precedence and distinguish approval from execution.

**Proof** · BV5, TV3, TV4. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if the transport retries writes. Resume once the journal can prove one POST even after a timeout and two follow-up reads.

### WU-04 · Prove isolation across organisation changes

**Owner and prerequisites** · Channel QA. WU-02, WU-03. Rules R1, R2, R3, R4, R5.

**Input and boundary** · Use WebReview@4 §6 and ANGULAR@1 in the detail lifecycle handling and e2e/payments/detail/ browser suite.

**Work and exit** · Clear active data before cancellation and discard stale success and error callbacks. Exercise keyboard, denied, amended, uncertain and signed-out paths against the independent ledger, DOM and live-region recorders.

**Proof** · BV1, BV2, BV3, BV4, BV5, TV3, TV5, TV6. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if the recorder misses transient frames. Resume with the deliberately late same-reference reply detected and redacted history attached for review.

### Combined exit

After the last dependency, run every B1 and T2 row on one candidate or named version tuple and record independent QA. The individual assertions above define the minimum local focus. The final run supersedes none of the preserved failures. Use the [checkpoint form](../../05-work-decomposition/Checkpoint.md).

---

Next · [Business Checks](Business-Checks.md)
