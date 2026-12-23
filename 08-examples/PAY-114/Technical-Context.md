# PAY-114 · Technical Context

**Review and approve a corporate payment in Angular**  
[Case index](README.md) · LAB 2.0.0 · 07 / 14

### T1 · engineering facts and limits

Revision `r1` · New web journey · High risk. A checker could approve an amount changed by a maker or mistake approval for settlement. Corporate Payments Product owns the decision, the web channel lead owns delivery and independent channel QA accepts the journey.

**LAB exercise**. Simulated sign-offs only. No actual access is granted. Use `corporate-web@lab-v1` and the complete applicable terms of `CheckerMandate@3`, `ApprovalAPI@2` and `WebReview@4` below. Apply [Lab rules](../../06-verification/Delivery.md) and [Patterns](../../04-agent-spec/Patterns.md). Cover English single-payment SGD detail only. Exclude batch approvals, editing, rejection, step-up changes, server changes and execution.

**Baseline and scope** · At corporate-web@lab-v1 the web team owns a read-only Angular feature in src/app/payments/detail/, colocated tests and e2e/payments/detail/. The existing authenticated transport supplies organisation context and request protection. Keep the server’s atomic version check, session infrastructure, mandate policy and execution service outside the edit.

**Size** · M because this is a bounded component change with interacting cases. Risk is assessed separately from size.

### Architecture, interfaces, data and failure handling

Use `ANGULAR@1` and `HTTP@1`. Extend the existing read-only feature at `src/app/payments/detail/`, its colocated tests and `e2e/payments/detail/` only. Keep the typed view state separate from the HTTP adapter. Reuse the authenticated session, active organisation, request protection and non-caching transport. Bind each operation to the current session, organisation, reference and open generation. Invalidate synchronously before cancellation, including errors and active dialogs. Ignore expired callbacks even on the same reference.

Use the existing GET `/v2/payments/{ref}`. The [P40 fixture in B1](Business-Checks.md) gives the complete 200 shape. Require the selected reference, nonempty string labels and maker, a masked account of four bullets plus four ASCII digits, positive safe integer version and cents, literal SGD, boolean permission and PENDING or APPROVED status. Render labels as text. Invalid reads, 5xx or transport failures show “Cannot load payment” with Reload, except during R4. A 401 clears the session and returns to sign-in. A 403 or 404 follows R1.

POST once to the same path plus `/approval` with just the reviewed integer `version` in a JSON object. The service rechecks identity, maker, mandate and pending version atomically. A successful transition records one approval and increments version. Only a 200 with exactly the selected `ref`, next `version` and `status` APPROVED confirms success. A 409 follows R3. Apply the same access errors as GET. All other POST outcomes follow R4. Each request expires at 5 seconds inclusive. Disable read actions while pending. No polling.

Use a labelled modal with initial focus on Cancel, trapped Tab order and a live “Submitting approval” status. Ignore Escape during submission. Move focus to the result heading on completion. Dismissal or navigation cannot reverse an accepted approval.

### Harness and delivery boundary

Characterise existing reads and show the missing review action fails BV1. Extend the component and browser suites with controllable delayed replies. Run all rows and existing payment navigation checks. QA owns expected text and ledger assertions. Deliberately accepting callbacks by reference alone must fail TV5. Stop if the API lacks atomic version enforcement or observations miss a frame. Attach redacted row digests, contract version and candidate to the PR. Exclude session data.

**Test context** · [Business fixtures](Business-Checks.md) apply alongside [technical fixtures](Technical-Checks.md). [Shared operations](../../06-verification/Delivery.md) bind the named checks to the lab. Do not infer access to a real application.

---

Next · [Agent Spec](Agent-Spec.md)
