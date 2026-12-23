# PAY-113B · Negotiate the receipt field at the Gateway

## 1. Decision record

Revision `r1`. API enhancement with high risk of exposing a bank reference to an unintended caller or a legacy client. The digital payments product owner owns disclosure rules, the Gateway lead owns API delivery and the independent API QA lead verifies the boundary.

**LAB exercise**. All sign-offs simulated, no actual access. Synthetic baseline `pay-gateway@lab-v1`. Applicable `ReceiptSupport@1`, `ReceiptTrace@1` and `TraceCases@1` terms are inline. Follow [Lab rules](../../06-verification/Delivery.md), [Patterns](../../04-agent-spec/Patterns.md) and [parent PAY-113 r1](Agent-Spec.md). Neighbours are [Mobile A](PAY-113A.md), [Processor C](PAY-113C.md) and [Core D](PAY-113D.md). Scope covers receipt reads, the feature switch and cross-repo contract fixtures. Exclude payment commands, authentication policy changes and public access to Core.

## 2. Business contract

**R1** A signed-in sender requesting their own completed SGD FAST receipt can receive its bank trace only when both client opt-in and the Gateway switch are active. A request header never authorizes access.

**R2** Clients without a recognized opt-in and all clients during suppression receive exactly the existing receipt fields. A malformed or absent optional value also leaves the original receipt intact. Do not show blanks, invent a trace or turn an optional lookup failure into a failed payment.

**R3** Preserve sender identity and existing receipt errors. Do not reveal a receipt for a different payment or allow any caller to substitute another sender. Never cache or log receipt details.

**R4** Operations can suppress the field without an app update. Switching off prevents new enrichment calls on each updated replica and filters unexpected extra response fields even when a downstream component still supplies them.

## 3. Engineer plan

Apply `JAVA-CLEAN@1` and `HTTP@1`. Extend the existing Spring Boot route and Processor adapter under `src/main/java/lab/edge/receipt/`, public schema `api/receipt.yaml` and OpenShift option in `deploy/openshift/gateway.yaml`. Keep the existing server session check, trusted delegation mechanism and one-second Processor timeout. One read per authenticated open, no retries or direct Core calls.

**ReceiptTrace@1.** The public GET `/v1/payments/P700/receipt` maps to internal GET `/internal/v1/payments/P700/receipt` for the same path ID. Validate the session first. Build the internal request from allowed fields, authenticated Gateway service identity and the validated sender delegation. Discard caller identity, delegation and forwarding headers. No session gives empty 401 with no Processor call. Preserve empty 403 for invalid internal delegation, 404 for absent or unowned receipt and 503 for unavailable base. Timeout, mismatched ID, malformed required fields or unexpected status yields empty 503. Set `Cache-Control: no-store` on success and errors.

Read a single switch snapshot on admission. `receiptTraceEnabled` defaults false, including absent or invalid config. Only explicit true plus exactly one `Receipt-Detail` whose HTTP whitespace-trimmed value equals `bank-trace-v1` qualifies. Header names are case insensitive. Reject duplicate or comma-combined values for opt-in even if identical. Forward a single canonical header on qualification, none otherwise. Old B ignores the header. Old C returns base regardless.

**TraceCases@1.** Start with two owned records and zero calls. U7 owns P700, U8 owns P800 for 3100 minor units with FT0000000800. Both are completed SGD FAST and settled. Default to U7, switch true, canonical header, new C returning at 30 ms. Its enriched 200 response is below. The five fields before `bankTrace` are the full original body.

```json
{"paymentId":"P700","status":"COMPLETED","rail":"FAST","currency":"SGD","amountMinor":2500,"bankTrace":"FT0000000700"}
```

Construct the output from the five validated fields. Only on a qualifying request with the exact three eligibility values shown, append a trace that fully matches FT and ten ASCII digits, uppercase and untrimmed. Ignore malformed optional values and all unrecognized keys. Keep metrics limited to aggregate outcomes. A switch change does not rewrite in-flight responses. Wait for all replicas to acknowledge off and drain outstanding calls before declaring suppression complete.

## 4. Business verification

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| BV1 / R1 | U7 opens P700, then U8 opens P800 with opt-in | Two enriched 200s with the correct literal IDs, amounts and traces | Swapped trace or changed amount | Compare each public object to QA's two fixtures, `gateway-owners.json` |
| BV2 / R2, R4 | Omit header, disable switch, then use legacy C in separate trials | All three 200 bodies equal the five-field base | Extra key, null or failed receipt | Assert parsed key and value equality, `legacy.json` |
| BV3 / R2 | Stub C with sample plus unknown field and independently vary status to PENDING, rail to GIRO, currency to USD or trace to a number | Four original five-field objects reflecting changed base values | Bank trace or unknown field | Assert response projection against four expected objects, `projection.json` |
| BV4 / R3 | U8 requests P700 with U7 identity header, then no session requests P700 | Empty 404 then empty 401 | Receipt data, second call to C | Compare public responses and C's delegated principal journal, `denials.json` |
| BV5 / R4 | Open before and after all replicas switch off while C always sends enrichment | First response enriched, second base only | Trace after suppression | Compare ordered client payload keys and replica acknowledgements, `gateway-switch.json` |

## 5. Technical verification

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| TV1 / R1, R2 | Send lowercase header name with padded valid value, then duplicate, comma list, uppercase value and unknown token separately | Five C calls, only first has one canonical header and returns enrichment | Raw pass-through or 400 | Inspect normalized outbound headers and public key sets, `headers.json` |
| TV2 / R2 | Inject null, lowercase prefix, nine digits, eleven digits, final newline and a Unicode digit | Six base 200 responses | Coercion, trimming or data loss | Compare bodies to frozen base, `format.json` |
| TV3 / R3 | C returns wrong payment ID, missing amount, 403, 404, 503, then stalls beyond 1 s in separate calls | Empty 503, 503, 403, 404, 503, 503. All no-store | Body leak, retry or direct Core call | Assert six C calls, zero D egress and exact envelopes, `errors.json` |
| TV4 / R4 | Start with missing then invalid flag, then toggle true to false during a blocked C call and issue a fresh read | Only third request carries opt-in and can enrich | Stale switch on fourth request | Join observed configuration generations and wire assertions, `admission.json` |
| TV5 / R3 | Run 20 simultaneous reads per sender, reverse response order | 40 correct no-store responses and 40 C calls | Cross-session pairing, cache insert, raw header credentials or trace in telemetry | Compare by request nonce, inspect cache spy and scan sinks, `gateway-isolation.json` |

## 6. Execution and evidence

The integration lead freezes `contract.yaml` and `cases.json` in `contracts/receipt-trace/v1/` before parallel work and records both digests in the parent manifest. Bind rows to `src/test/java/lab/edge/receipt/`. Extend existing authenticated route tests with a raw-header client, controllable downstream and replica switch observer. Characterize the old base and fail BV1 first. Demonstrate BV5 catches a deliberately unfiltered response. Replay frozen contracts against old and candidate A and C. The separate parent checks in `journeys/receipt/` require all four builds. Supply contract, build and sanitized result digests to the parent PR manifest. Stop on digest drift, unobservable header merging, failed controls or exposure.

## 7. Rollout and handoff

Require D and C compatibility evidence first. Deploy B disabled, verify every replica returns base on ten opted-in requests, then allow A's lab rollout. Any unintended field, misrouted identity or base regression blocks activation. Disable across replicas, drain and confirm zero opted-in downstream calls on ten fresh requests per replica. Revert the Gateway image if necessary. No data migration or compensating payment applies. In-flight responses remain a residual exposure window. Operations and independent QA verify suppression before the human release decision.


## 8. Parent binding and local work

This is WU-04 of the [joined plan D1](Work-Units.md) under [A1](Agent-Spec.md). Use the local R, BV and TV identifiers in this file prefixed with PAY-113B in the evidence store. Their numbers have local meaning. Parent IDs refer separately to [F1](Feature-Spec.md) and the joined journey. Start only against the frozen WU-01 contract. The local owner runs all local checks above and supplies the build digest, scope, cases and recovery state. A missing proof, mismatched digest or failed invariant stops handoff. Preserve the original evidence and recheck the base before resuming. Parent WU-06 requires all four scoped results plus the independent matrix. No execution grant.
