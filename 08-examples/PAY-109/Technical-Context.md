# PAY-109 · Technical Context

**Extract transfer amount validation without changing decisions**  
[Case index](README.md) · LAB 2.0.0 · 07 / 14

### T1 · engineering facts and limits

Revision `r1` · Internal refactor · Medium risk. Two channels duplicate money validation. A change in rounding, error order or allowed precision could make a previously rejected transfer look eligible.

**LAB exercise**. The domestic transfers product owner owns behaviour, the transfer engineering lead owns the refactor and an independent channel QA analyst owns the comparison. Approvals are simulated. No actual access is granted.

Use the independent fixture `transfer-checks@lab-v1`. The complete preserved behaviour from `AMOUNT-CHECKS@7` is below. Apply [Lab rules](../../06-verification/Delivery.md) and [Patterns](../../04-agent-spec/Patterns.md). Cover retail preview and assisted-service amount checks only. Exclude transfer submission, eligibility checks, FX, pricing, localisation and changes to supported currencies or limits.

**Baseline and scope** · At transfer-checks@lab-v1 the transfers team owns application/preview/ and application/adviser/ below src/main/java/bank/transfers/. Both currently check amounts inline. Put the common decision in domain/amount/ under that root and tests in src/test/java/bank/transfers/. Keep binding, access checks, audits, public mappings and transfer submission outside the shared rule.

**Size** · S because this is a small behaviour change or extraction with a regression boundary. Risk is assessed separately from size.

### Architecture, interfaces, data and failure handling

Use `JAVA-CLEAN@1` (java-spring-clean-architecture) and `HTTP@1`. The transfers team owns `src/main/java/bank/transfers/application/preview/`, `application/adviser/` under the same transfers root and the new shared rule under `src/main/java/bank/transfers/domain/amount/`. Tests live under `src/test/java/bank/transfers/`. Two inlined checks currently enforce R2. Extract one deterministic rule taking nullable strings and returning minor units or one failure reason. Call it from both paths. Keep HTTP mapping at the edges. No framework, repository, clock, mutable request state or floating-point dependency in the rule.

| Channel and POST route | JSON example | Success | Rule failure |
| --- | --- | --- | --- |
| Retail `/v1/transfers/preview` | `{"currency":"SGD","amount":"1.2"}` | 200 `{"amountMinor":120}` | 422 with only `code` equal to the reason |
| Adviser `/v1/adviser/amount-check` | `{"ccy":"SGD","value":"1.2"}` | 200 `{"valid":true,"minor":120}` | 200 with only `valid:false` and `reason` equal to the reason |

Use retail actor C1 with `transfer.preview` and adviser A1 with `amount.check`, each holding only the indicated permission. On both routes check authentication (401 `UNAUTHENTICATED`) and permission (403 `FORBIDDEN`) before binding. A malformed JSON object, unknown field or non-string value other than null yields 400 `INVALID_REQUEST` before R2. Unexpected application failures remain 500 `INTERNAL_ERROR`. Each of these errors contains only `code`. Preserve one access audit per call. No payment, ledger or outbox rows exist initially.

### Harness and delivery boundary

Before editing, extend the HTTP harness with the Cartesian product of both routes, five currencies (SGD, JPY, `sgd`, null, omitted) and 18 amounts (omitted, null, empty string, `0`, `1`, `01`, `1.0`, `1.00`, `1.001`, `10000.01`, `1000001`, `-1`, `+1`, `1e2`, `1.`, `.1`, space-prefixed 1 and full-width `１`). Freeze baseline results. QA derives expectations separately from R2. Stop on conflict and raise a distinct defect. Extract incrementally and rerun both suites and all rows after each caller moves. A temporary precision check after range must fail BV3. Attach hashes of the corpus, redacted comparison, row evidence and candidate to the PR. Keep tokens out of captures.

**Test context** · [Business fixtures](Business-Checks.md) apply alongside [technical fixtures](Technical-Checks.md). [Shared operations](../../06-verification/Delivery.md) bind the named checks to the lab. Do not infer access to a real application.

---

Next · [Agent Spec](Agent-Spec.md)
