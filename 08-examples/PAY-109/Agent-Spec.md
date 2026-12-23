# PAY-109 · Agent Spec

**Extract transfer amount validation without changing decisions**  
[Case index](README.md) · LAB 2.0.0 · 08 / 14

### A1 · single assignment entry point · S

Revision `r1` · Internal refactor · Medium risk. Two channels duplicate money validation. A change in rounding, error order or allowed precision could make a previously rejected transfer look eligible.

**LAB exercise**. The domestic transfers product owner owns behaviour, the transfer engineering lead owns the refactor and an independent channel QA analyst owns the comparison. Approvals are simulated. No actual access is granted.

Use the independent fixture `transfer-checks@lab-v1`. The complete preserved behaviour from `AMOUNT-CHECKS@7` is below. Apply [Lab rules](../../06-verification/Delivery.md) and [Patterns](../../04-agent-spec/Patterns.md). Cover retail preview and assisted-service amount checks only. Exclude transfer submission, eligibility checks, FX, pricing, localisation and changes to supported currencies or limits.

**Goal** · All 180 channel and input combinations must preserve their baseline status and payload and agree with the independent decision table. Six repeated successful checks must create zero payment, ledger or outbox rows.

**Authoritative behaviour** · [Feature Spec F1](Feature-Spec.md) and [business checks B1](Business-Checks.md) in this case, fixed to kit 2.0.0. Resolve the named rule, fixture and authority versions before editing. This file and its named annexes comprise A1. Underlying exercise references retain their original identifiers. An inaccessible required source is a hold.

**Scope** · At transfer-checks@lab-v1 the transfers team owns application/preview/ and application/adviser/ below src/main/java/bank/transfers/. Both currently check amounts inline. Put the common decision in domain/amount/ under that root and tests in src/test/java/bank/transfers/. Keep binding, access checks, audits, public mappings and transfer submission outside the shared rule.

**Harm to prevent** · A permissive decimal conversion could make JPY 1.0 acceptable. A shared error envelope could also cause an adviser client to misread an otherwise correct decision.

### Technical plan

Use `JAVA-CLEAN@1` (java-spring-clean-architecture) and `HTTP@1`. The transfers team owns `src/main/java/bank/transfers/application/preview/`, `application/adviser/` under the same transfers root and the new shared rule under `src/main/java/bank/transfers/domain/amount/`. Tests live under `src/test/java/bank/transfers/`. Two inlined checks currently enforce R2. Extract one deterministic rule taking nullable strings and returning minor units or one failure reason. Call it from both paths. Keep HTTP mapping at the edges. No framework, repository, clock, mutable request state or floating-point dependency in the rule.

| Channel and POST route | JSON example | Success | Rule failure |
| --- | --- | --- | --- |
| Retail `/v1/transfers/preview` | `{"currency":"SGD","amount":"1.2"}` | 200 `{"amountMinor":120}` | 422 with only `code` equal to the reason |
| Adviser `/v1/adviser/amount-check` | `{"ccy":"SGD","value":"1.2"}` | 200 `{"valid":true,"minor":120}` | 200 with only `valid:false` and `reason` equal to the reason |

Use retail actor C1 with `transfer.preview` and adviser A1 with `amount.check`, each holding only the indicated permission. On both routes check authentication (401 `UNAUTHENTICATED`) and permission (403 `FORBIDDEN`) before binding. A malformed JSON object, unknown field or non-string value other than null yields 400 `INVALID_REQUEST` before R2. Unexpected application failures remain 500 `INTERNAL_ERROR`. Each of these errors contains only `code`. Preserve one access audit per call. No payment, ledger or outbox rows exist initially.

### Work assignments and acceptance trace

Read [the work units and dependencies](Work-Units.md). Keep these steps within the confirmed owner and path boundaries. The TFO coordinates the integrated result.

| Rule | Business cases | Technical cases | Units carrying rule |
|---|---|---|---|
| R1 | BV1, BV5 | TV1, TV4, TV5 | WU-01, WU-02, WU-03 |
| R2 | BV2, BV3, BV4 | TV1, TV2, TV4 | WU-01, WU-02, WU-03 |
| R3 | BV1, BV3, BV4 | TV1, TV2 | WU-01, WU-02, WU-03 |
| R4 | BV5 | TV1, TV3, TV5 | WU-01, WU-02, WU-03 |

[Business verification B1](Business-Checks.md) · [technical verification T2](Technical-Checks.md) · [expected artifacts](Expected-Evidence.md). Check the exact expected outputs and forbidden effects in the linked rows.

### Execution limits and proof

Before editing, extend the HTTP harness with the Cartesian product of both routes, five currencies (SGD, JPY, `sgd`, null, omitted) and 18 amounts (omitted, null, empty string, `0`, `1`, `01`, `1.0`, `1.00`, `1.001`, `10000.01`, `1000001`, `-1`, `+1`, `1e2`, `1.`, `.1`, space-prefixed 1 and full-width `１`). Freeze baseline results. QA derives expectations separately from R2. Stop on conflict and raise a distinct defect. Extract incrementally and rerun both suites and all rows after each caller moves. A temporary precision check after range must fail BV3. Attach hashes of the corpus, redacted comparison, row evidence and candidate to the PR. Keep tokens out of captures.

**Independent challenge** · Move range validation ahead of precision in an isolated copy. BV3 must reject the new RANGE response for SGD 0.000 on each path. An HTTP-only comparison would miss the changed reason in both channels.

**Action ceiling** · PLAN ONLY for this lab. Before live use the Engineer must bind the repository instructions, operation registry, exact plan and controlled action grant under [the delivery rules](../../06-verification/Delivery.md). A separately authorised fork, commit, push, draft PR or bounded CI repair never grants merge or deployment. Recheck base, assignment and candidate at each checkpoint.

### Rollout, rollback and handoff

Compare the two lab routes on one candidate pod against the pinned image before expanding. One unexplained response or side-effect difference requires reverting the image and replaying the failed case. No schema or data restoration is involved. The corpus cannot prove equivalence for every string. QA reviews the extraction diff and edge cases before the product owner accepts parity.

**Definition of done** · Every affected unit has its exit evidence. The exact final candidate passes every B1 and T2 row, applicable build and scan checks, independent QA and protected integration. No unexplained skip, stale approval or unowned residual harm. Write a review summary with current evidence links and a disposition for each remaining risk. An authorised human decides whether to merge.

---

Next · [Work Units](Work-Units.md)
