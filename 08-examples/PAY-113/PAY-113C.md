# PAY-113C · Enrich an owned receipt through Processor

## 1. Decision record

Revision `r1`. Service orchestration enhancement. High risk because an extra dependency could disrupt existing receipts or attach another payment's reference. The transfer product owner owns eligibility, the Processor lead owns the read path and independent payments QA verifies timing and isolation.

**LAB exercise**. Simulated sign-offs only. No actual system access. Synthetic baseline `pay-processor@lab-v1`. The relevant rules of `ReceiptSupport@1`, `ReceiptTrace@1` and `TraceCases@1` are inline. [Parent PAY-113 r1](Agent-Spec.md) joins [Mobile A](PAY-113A.md), [Gateway B](PAY-113B.md), this child and [Core D](PAY-113D.md). Apply [Lab rules](../../06-verification/Delivery.md) and [Patterns](../../04-agent-spec/Patterns.md). Change receipt reads only. No transfer commands, schema changes, event publishing, background refresh or reconciliation.

## 2. Business contract

**R1** A sender opening their completed SGD FAST transfer through an opted-in Gateway may see its exact, settled bank trace. A valid reference adds one field. The original payment ID, amount, status, rail and currency are unchanged.

**R2** Return the original receipt without a Core lookup if the request does not opt in, the payment is ineligible or the time budget is insufficient. Do not query Core to decide who owns a payment.

**R3** Do not delay the receipt by more than 120 ms waiting for the reference. Late, absent, invalid or unavailable references leave an ordinary successful receipt. A failed base read still fails. No automatic retries.

**R4** No caller can request another sender's trace, override a payment identity or cause a payment write by opening the receipt. Each request stands alone. No stored results or sensitive telemetry.

## 3. Engineer plan

Apply `JAVA-CLEAN@1` and `HTTP@1`. Extend `src/main/java/lab/processor/receipt/` in the existing Spring Boot service, its receipt contract `api/internal-receipt.yaml` and internal Core client binding `deploy/openshift/processor.yaml`. The current handler reads an owner-scoped snapshot from MariaDB `payment_receipt`, uniquely keyed by `payment_id`. Keep this query and release its connection before network I/O. Final COMPLETED records have immutable ID, sender, rail, currency and amount. Use the snapshot for the full response.

**ReceiptTrace@1.** For `GET /internal/v1/payments/P700/receipt` accept only trusted Gateway identity plus validated delegated sender, otherwise empty 403. Match the selected payment and delegated sender together. Empty 404 covers absent or unowned, empty 503 covers failed storage. All responses have `Cache-Control: no-store`. The existing 200 JSON is below.

```json
{"paymentId":"P700","status":"COMPLETED","rail":"FAST","currency":"SGD","amountMinor":2500}
```

Require one `Receipt-Detail: bank-trace-v1` with case-insensitive name and exact value after HTTP whitespace trimming. Missing, repeated, comma-combined or unknown values are base-only. Require exact COMPLETED, FAST and SGD. The existing request budget is 1,000 ms from admission, capped by any shorter propagated deadline. If remaining time at dispatch is at most 120 ms, skip enrichment. Otherwise issue one authenticated `GET /internal/v1/payments/P700/bank-trace` with Processor service identity and a Core-audience delegation for the same authenticated sender. Never forward a token issued to Processor. No redirects, retries or identity from caller-supplied headers.

Accept only Core 200 JSON with matching payment ID and a string fully matching uppercase FT and ten ASCII digits. Example `{"paymentId":"P700","bankTrace":"FT0000000700"}`. Ignore unknown keys. Append only `bankTrace`. Require a fully read, decoded and validated response strictly before 120 ms from dispatch on a monotonic clock. At equality the deadline wins. Complete once, cancel outstanding I/O and discard late completions. On any other outcome including legacy 404, rejected delegation, bad payload or transport failure, return base 200. Count one outcome per request using only `skipped`, `included`, `absent` (404), `timeout`, `invalid` (unusable 200), `denied` (403), `unavailable` (other failure) or `base_error`. Surface denied outcomes to service operations.

**TraceCases@1.** Two receipts and matching settled rows. U7 owns P700 above. U8 owns P800 for 3100 minor units, FT0000000800, otherwise identical. Reset all counters. Unless overridden, opt in for U7 on P700, read base in 20 ms and return Core success 10 ms later. Use controlled virtual time.

## 4. Business verification

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| BV1 / R1 | Read each sender's own receipt once | Two 200s, each adds precisely its own trace and preserves five base values | Amount change or extra fields | Compare parsed responses to QA seed projections, `enriched.json` |
| BV2 / R2 | Remove opt-in or separately change status to PENDING, FAILED, rail to GIRO or currency to USD | Five base-only results, five skipped outcomes | Any Core request | Compare Gateway-facing fixtures and Core ingress counter, `skips.json` |
| BV3 / R3 | Simulate legacy 404, 403, 503, reset connection and stall at Core | Five original 200s, optional wait at most 120 ms each | Alert to customer, retry or trace | Compare exact bodies and elapsed clock intervals, `degraded.json` |
| BV4 / R3, R4 | U8 requests P700, U7 requests missing P900, then fail the base store for U7 P700 | Empty 404, 404, 503, no Core calls | Success or inferred ownership | Assert wire outcomes and ingress count, `base-errors.json` |
| BV5 / R3, R4 | First read gets Core 503, fresh read succeeds | Base then correct enriched receipt, two Core calls | Cached failure or asynchronous update to first response | Assert two distinct response histories, `reopen.json` |

## 5. Technical verification

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| TV1 / R2, R3 | Pin remaining budgets to 119, 120 and 121 ms at lookup, return after 10 ms | Two skipped, one included, one outbound GET total | Deadline consumed by skipped lookup | Assert monotonic dispatch journal and outcome deltas, `budget.json` |
| TV2 / R3 | Complete Core validation at 119, 120 and 121 ms separately, deliver callbacks despite cancellation | Response times from admission 139, 140, 140 ms, one included and two timeouts | Late change, duplicate metric or retry | Assert response completion and timer history through 2 s, `processor-deadline.json` |
| TV3 / R1, R4 | Return P800 for P700, then separately missing, numeric, padded, Unicode-digit or short trace, then broken JSON | Seven invalid outcomes with exact base objects | Coercion or borrowed value | Assert response equality and metric counts, `invalid.json` |
| TV4 / R2, R4 | Invalid service, missing delegation, duplicate opt-in, canonical request plus spoofed U8 identity | Empty 403 twice, base once, enriched once. D sees U7 once | DB read on first two, raw identity forwarded | Compare query count of two and delegated context spy, `delegation.json` |
| TV5 / R4 | Interleave 20 opens per owner, hold Core until all 40 reads finish, then release in reverse order | Zero checked-out receipt connections while waiting, 40 correct results | Ledger, receipt or outbox delta, sensitive logs or cached trace | Assert pool gauge, DB snapshots, sink scan and nonce joins, `concurrency.json` |

## 6. Execution and evidence

Bind scenarios under `src/test/java/lab/processor/receipt/` to existing owner-scoped MariaDB tests. Add a virtual clock, cancellable Core double and independent response recorder. Establish old 404 behaviour and BV1 failure. Deliberately accept the equality case to prove TV2 detects the defect. Run all rows, receipt regressions and frozen B/D contract replays, including a protected read with actual candidate D. Submit commit, fixture and sanitized evidence digests for the parent manifest. Stop on timing ambiguity, contract drift, missing telemetry or a database connection held across the call.

## 7. Rollout and handoff

Require D provider evidence and B consumer compatibility before enabling C traffic. Deploy behind B's disabled switch. Use an isolated authenticated Gateway test client directly against C for ten successful opt-ins and ten Core timeouts. Ordinary opens through disabled B must make zero calls to D. Any wrong pairing, extra dispatch, base error or optional wait above 120 ms stops rollout. Disable B across replicas, drain and verify ten subsequent base-only reads make zero Core calls. Revert C if needed. No stored trace to backfill or undo. Repeated denied outcomes can hide a service integration failure from customers. Operations and independent QA inspect the counters before human approval.


## 8. Parent binding and local work

This is WU-03 of the [joined plan D1](Work-Units.md) under [A1](Agent-Spec.md). Use the local R, BV and TV identifiers in this file prefixed with PAY-113C in the evidence store. Their numbers have local meaning. Parent IDs refer separately to [F1](Feature-Spec.md) and the joined journey. Start only against the frozen WU-01 contract. The local owner runs all local checks above and supplies the build digest, scope, cases and recovery state. A missing proof, mismatched digest or failed invariant stops handoff. Preserve the original evidence and recheck the base before resuming. Parent WU-06 requires all four scoped results plus the independent matrix. No execution grant.
