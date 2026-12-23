# PAY-113 · Agent Spec

**Show the bank trace on a completed transfer receipt**  
[Case index](README.md) · LAB 2.0.0 · 08 / 14

### A1 · single assignment entry point · XL

Revision `r1`. Cross-application enhancement. High confidentiality risk because a reference from another payment could reach the wrong customer. The Payments product owner accepts the outcome, the payments integration lead owns the design and the independent journey QA lead decides whether the evidence supports release.

**LAB exercise**. Sign-offs are simulated. No actual repository, account or environment access is granted. The synthetic brief `ReceiptSupport@1` is reproduced in [F1](Feature-Spec.md). Applies only to the iOS English receipt detail view and its read path. Excludes Android, exports, statements, notifications and every payment command. [Lab rules](../../06-verification/Delivery.md) and [Patterns](../../04-agent-spec/Patterns.md) apply.

**Goal** · Exactly one correct reference for the eligible owner on supported versions. Zero wrong-owner disclosures and zero broken legacy receipts across 16 version combinations.

**Authoritative behaviour** · [Feature Spec F1](Feature-Spec.md) and [business checks B1](Business-Checks.md) in this case, fixed to kit 2.0.0. Resolve the named rule, fixture and authority versions before editing. This file and its named annexes comprise A1. Underlying exercise references retain their original identifiers. An inaccessible required source is a hold.

**Scope** · Four release owners coordinate ios-pay, pay-gateway, pay-processor and bank-core at lab-v1. Only the receipt read path may change. The parent owns shared fixtures and the joined candidate matrix.

**Harm to prevent** · A stale callback shows one customer's trace to another or a slow optional read breaks access to the original receipt.

### Technical plan

Engineering selected four independent PRs because each boundary has a separate code owner, build and release. The BA owns R1–R4 without choosing repositories. The baseline reads Mobile → Gateway → Processor. Only Core holds a settled bank trace. Keep that lookup behind Processor's ownership check.

| Delivery unit at r1 | Baseline and profile | Owned change |
| --- | --- | --- |
| [A · Mobile](PAY-113A.md) | `ios-pay@lab-v1` · `IOS@1`, `HTTP@1` | `Payments/Receipt/` request and screen |
| [B · Gateway](PAY-113B.md) | `pay-gateway@lab-v1` · `JAVA-CLEAN@1`, `HTTP@1` | `src/main/java/lab/edge/receipt/` negotiation and suppression |
| [C · Processor](PAY-113C.md) | `pay-processor@lab-v1` · `JAVA-CLEAN@1`, `HTTP@1` | `src/main/java/lab/processor/receipt/` eligibility and bounded read |
| [D · Core](PAY-113D.md) | `bank-core@lab-v1` · `JAVA-CLEAN@1`, `HTTP@1` | `src/main/java/lab/core/settlement/` private read of existing MariaDB data |

**Pinned agreement.** All four owners freeze `ReceiptTrace@1` below and the literal cases `TraceCases@1` before parallel work. B maintains the approved `contract.yaml` and `cases.json` in `contracts/receipt-trace/v1/` and integrated tests in `journeys/receipt/`. Record file digests once at freeze. A consuming PR must reproduce those digests. A semantic change requires a new revision and fresh consumer review.

A requests `GET /v1/payments/P700/receipt`. B calls C at `GET /internal/v1/payments/P700/receipt`. Both return JSON 200 with exactly the base fields below. Only the optional string `bankTrace` may be added. Compare parsed objects.

```json
{"paymentId":"P700","status":"COMPLETED","rail":"FAST","currency":"SGD","amountMinor":2500}
```

A sends one `Receipt-Detail: bank-trace-v1`. Names are case insensitive. After trimming HTTP whitespace, values must match exactly. Missing, repeated or other values mean base only. B forwards the canonical header only with its default-off `receiptTraceEnabled` switch on and valid opt-in. B independently filters the response. Legacy B and C ignore the header and never enrich.

B validates the session. B → C and C → D use existing authenticated service identities and delegated sender context. Ignore caller identity headers. No session gives 401, invalid B → C delegation gives 403, invalid C → D delegation produces an internal 403 that C reduces to a base 200 and unknown or unowned payment gives 404. Base unavailability gives 503. Errors have empty bodies. All responses use `Cache-Control: no-store`.

C reads one owned payment snapshot. For opted-in COMPLETED, FAST, SGD only, with over 120 ms remaining, call D once at `GET /internal/v1/payments/P700/bank-trace`. D verifies ownership, FAST, SGD and SETTLED. A usable result is 200 with `{"paymentId":"P700","bankTrace":"FT0000000700"}`. The trace must fully match uppercase FT and ten ASCII digits without normalization. No match gives 404, storage failure 503. Legacy D returns 404. Only a matching, valid response received strictly before 120 ms qualifies. Otherwise return the base immediately on failure or at the deadline. No retries. B and A independently check eligibility, ID and format. Never log identifiers, credentials or trace values.

**TraceCases@1.** Reset each trial with exactly two immutable completed receipts and two matching settled records. U7 owns the P700 example, U8 owns P800 with amount 3100 and trace FT0000000800. Same rail and currency. Variants change only stated fields. Start counters at zero. Default to all candidates, switch on, U7 opening P700, 20 ms base read and 10 ms Core response. Use a virtual clock for faults. Inject delayed delivery after D responds so transport timing stays independent of storage timing.

**Scoped delivery specs** · [A iOS](PAY-113A.md) · [B Gateway](PAY-113B.md) · [C Processor](PAY-113C.md) · [D Core](PAY-113D.md)

### Work assignments and acceptance trace

Read [the work units and dependencies](Work-Units.md). Keep these steps within the confirmed owner and path boundaries. The TFO coordinates the integrated result.

| Rule | Business cases | Technical cases | Units carrying rule |
|---|---|---|---|
| R1 | BV1 | TV1 | WU-01, WU-02, WU-03, WU-05, WU-06 |
| R2 | BV2, BV3 | TV2, TV4 | WU-01, WU-02, WU-03, WU-04, WU-05, WU-06 |
| R3 | BV4, BV5 | TV3, TV5 | WU-01, WU-02, WU-03, WU-04, WU-05, WU-06, WU-07 |
| R4 | BV5 | TV1, TV4, TV5 | WU-01, WU-04, WU-05, WU-06, WU-07 |

[Business verification B1](Business-Checks.md) · [technical verification T2](Technical-Checks.md) · [expected artifacts](Expected-Evidence.md). Check the exact expected outputs and forbidden effects in the linked rows.

### Execution limits and proof

Characterize baseline receipt and denial first. Add a four-component journey runner and controllable delay proxy to B's existing receipt smoke suite. Prove BV1 fails on baseline. Make TV4 detect deliberately swapped responses. Run all rows against pinned builds in an isolated lab with independent QA seed expectations. Stubs alone cannot close this parent.

Use B's integration commit for the parent evidence path. Join each run by opaque run ID, ordered A–D commit and build digests, contract and case digests, flag state and row ID. Include each child PR's evidence digest, actual versions per matrix cell and sanitized observations in the review manifest. Keep only assertions and opaque aliases outside the harness. Stop for drift, a missing child result, an unexplained call or a failed negative control.

**Independent challenge** · Replay a successful response belonging to the prior sender after changing sessions. BV3 and TV4 must detect disclosure or mispairing.

**Action ceiling** · PLAN ONLY for this lab. Before live use the Engineer must bind the repository instructions, operation registry, exact plan and controlled action grant under [the delivery rules](../../06-verification/Delivery.md). A separately authorised fork, commit, push, draft PR or bounded CI repair never grants merge or deployment. Recheck base, assignment and candidate at each checkpoint.

### Rollout, rollback and handoff

Require D with C consumer checks, C with B, then B disabled with A. Release A after disabled-path smoke. Test the full matrix before enabling one lab cohort. Require 100 of 100 eligible probes correct and 100 of 100 denied or ineligible probes clean. One disclosure, base regression or financial write blocks promotion. Disable B across replicas, drain in-flight calls and verify zero D calls on ten new opens. Revert B, C, D as needed. No data repair is expected. Existing screens may retain a value until closed. Escalate any exposure for investigation. Independent QA and product owner review the joined results before a human release decision.

**Definition of done** · Every affected unit has its exit evidence. The exact final candidate passes every B1 and T2 row, applicable build and scan checks, independent QA and protected integration. No unexplained skip, stale approval or unowned residual harm. Write a review summary with current evidence links and a disposition for each remaining risk. An authorised human decides whether to merge.

---

Next · [Work Units](Work-Units.md)
