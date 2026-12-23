# PAY-114 · Agent Spec

**Review and approve a corporate payment in Angular**  
[Case index](README.md) · LAB 2.0.0 · 08 / 14

### A1 · single assignment entry point · M

Revision `r1` · New web journey · High risk. A checker could approve an amount changed by a maker or mistake approval for settlement. Corporate Payments Product owns the decision, the web channel lead owns delivery and independent channel QA accepts the journey.

**LAB exercise**. Simulated sign-offs only. No actual access is granted. Use `corporate-web@lab-v1` and the complete applicable terms of `CheckerMandate@3`, `ApprovalAPI@2` and `WebReview@4` below. Apply [Lab rules](../../06-verification/Delivery.md) and [Patterns](../../04-agent-spec/Patterns.md). Cover English single-payment SGD detail only. Exclude batch approvals, editing, rejection, step-up changes, server changes and execution.

**Goal** · One approval for each confirmed eligible review in the success trials, zero approvals on refusal or cancellation, and zero repeat submissions after a lost reply.

**Authoritative behaviour** · [Feature Spec F1](Feature-Spec.md) and [business checks B1](Business-Checks.md) in this case, fixed to kit 2.0.0. Resolve the named rule, fixture and authority versions before editing. This file and its named annexes comprise A1. Underlying exercise references retain their original identifiers. An inaccessible required source is a hold.

**Scope** · At corporate-web@lab-v1 the web team owns a read-only Angular feature in src/app/payments/detail/, colocated tests and e2e/payments/detail/. The existing authenticated transport supplies organisation context and request protection. Keep the server’s atomic version check, session infrastructure, mandate policy and execution service outside the edit.

**Harm to prevent** · A checker could review SGD 1,250.05 and unknowingly approve SGD 1,251.05 after an amendment, or another organisation could see the first organisation’s beneficiary.

### Technical plan

Use `ANGULAR@1` and `HTTP@1`. Extend the existing read-only feature at `src/app/payments/detail/`, its colocated tests and `e2e/payments/detail/` only. Keep the typed view state separate from the HTTP adapter. Reuse the authenticated session, active organisation, request protection and non-caching transport. Bind each operation to the current session, organisation, reference and open generation. Invalidate synchronously before cancellation, including errors and active dialogs. Ignore expired callbacks even on the same reference.

Use the existing GET `/v2/payments/{ref}`. The [P40 fixture in B1](Business-Checks.md) gives the complete 200 shape. Require the selected reference, nonempty string labels and maker, a masked account of four bullets plus four ASCII digits, positive safe integer version and cents, literal SGD, boolean permission and PENDING or APPROVED status. Render labels as text. Invalid reads, 5xx or transport failures show “Cannot load payment” with Reload, except during R4. A 401 clears the session and returns to sign-in. A 403 or 404 follows R1.

POST once to the same path plus `/approval` with just the reviewed integer `version` in a JSON object. The service rechecks identity, maker, mandate and pending version atomically. A successful transition records one approval and increments version. Only a 200 with exactly the selected `ref`, next `version` and `status` APPROVED confirms success. A 409 follows R3. Apply the same access errors as GET. All other POST outcomes follow R4. Each request expires at 5 seconds inclusive. Disable read actions while pending. No polling.

Use a labelled modal with initial focus on Cancel, trapped Tab order and a live “Submitting approval” status. Ignore Escape during submission. Move focus to the result heading on completion. Dismissal or navigation cannot reverse an accepted approval.

### Work assignments and acceptance trace

Read [the work units and dependencies](Work-Units.md). Keep these steps within the confirmed owner and path boundaries. The TFO coordinates the integrated result.

| Rule | Business cases | Technical cases | Units carrying rule |
|---|---|---|---|
| R1 | BV1, BV2 | TV1, TV3 | WU-01, WU-02, WU-03, WU-04 |
| R2 | BV1, BV3, BV4 | TV2 | WU-02, WU-04 |
| R3 | BV1, BV4, BV5 | TV2, TV4 | WU-02, WU-03, WU-04 |
| R4 | BV5 | TV3, TV4 | WU-02, WU-03, WU-04 |
| R5 | BV3 | TV5, TV6 | WU-02, WU-04 |

[Business verification B1](Business-Checks.md) · [technical verification T2](Technical-Checks.md) · [expected artifacts](Expected-Evidence.md). Check the exact expected outputs and forbidden effects in the linked rows.

### Execution limits and proof

Characterise existing reads and show the missing review action fails BV1. Extend the component and browser suites with controllable delayed replies. Run all rows and existing payment navigation checks. QA owns expected text and ledger assertions. Deliberately accepting callbacks by reference alone must fail TV5. Stop if the API lacks atomic version enforcement or observations miss a frame. Attach redacted row digests, contract version and candidate to the PR. Exclude session data.

**Independent challenge** · In an isolated candidate accept callbacks by payment reference alone. TV5 forces organisation A’s late P40 read into B’s P40 screen after Birch Parts appears. A single Acorn Tools frame or stale error must fail the state and accessibility history comparison.

**Action ceiling** · PLAN ONLY for this lab. Before live use the Engineer must bind the repository instructions, operation registry, exact plan and controlled action grant under [the delivery rules](../../06-verification/Delivery.md). A separately authorised fork, commit, push, draft PR or bounded CI repair never grants merge or deployment. Recheck base, assignment and candidate at each checkpoint.

### Rollout, rollback and handoff

Pilot with one lab organisation. One stale render, duplicate submission or incorrect result suspends access to the new action. Restore the read-only bundle, invalidate open views and reconcile outstanding approvals against the service ledger. Never replay or reverse them. An unresolved response can still require operator investigation. Product and QA review conflict handling, accessibility and reconciliation before widening access.

**Definition of done** · Every affected unit has its exit evidence. The exact final candidate passes every B1 and T2 row, applicable build and scan checks, independent QA and protected integration. No unexplained skip, stale approval or unowned residual harm. Write a review summary with current evidence links and a disposition for each remaining risk. An authorised human decides whether to merge.

---

Next · [Work Units](Work-Units.md)
