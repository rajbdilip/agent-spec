# PAY-113 · Technical Context

**Show the bank trace on a completed transfer receipt**  
[Case index](README.md) · LAB 2.0.0 · 07 / 14

### T1 · engineering facts and limits

Revision `r1`. Cross-application enhancement. High confidentiality risk because a reference from another payment could reach the wrong customer. The Payments product owner accepts the outcome, the payments integration lead owns the design and the independent journey QA lead decides whether the evidence supports release.

**LAB exercise**. Sign-offs are simulated. No actual repository, account or environment access is granted. The synthetic brief `ReceiptSupport@1` is reproduced in [F1](Feature-Spec.md). Applies only to the iOS English receipt detail view and its read path. Excludes Android, exports, statements, notifications and every payment command. [Lab rules](../../06-verification/Delivery.md) and [Patterns](../../04-agent-spec/Patterns.md) apply.

**Baseline and scope** · Four release owners coordinate ios-pay, pay-gateway, pay-processor and bank-core at lab-v1. Only the receipt read path may change. The parent owns shared fixtures and the joined candidate matrix.

**Size** · XL because this is several independently reviewed delivery boundaries. Risk is assessed separately from size.

### Architecture, interfaces, data and failure handling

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

### Harness and delivery boundary

Characterize baseline receipt and denial first. Add a four-component journey runner and controllable delay proxy to B's existing receipt smoke suite. Prove BV1 fails on baseline. Make TV4 detect deliberately swapped responses. Run all rows against pinned builds in an isolated lab with independent QA seed expectations. Stubs alone cannot close this parent.

Use B's integration commit for the parent evidence path. Join each run by opaque run ID, ordered A–D commit and build digests, contract and case digests, flag state and row ID. Include each child PR's evidence digest, actual versions per matrix cell and sanitized observations in the review manifest. Keep only assertions and opaque aliases outside the harness. Stop for drift, a missing child result, an unexplained call or a failed negative control.

**Test context** · [Business fixtures](Business-Checks.md) apply alongside [technical fixtures](Technical-Checks.md). [Shared operations](../../06-verification/Delivery.md) bind the named checks to the lab. Do not infer access to a real application.

---

Next · [Agent Spec](Agent-Spec.md)
