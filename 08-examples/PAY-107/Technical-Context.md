# PAY-107 · Technical Context

**Connect domestic transfers to a new clearing network**  
[Case index](README.md) · LAB 2.0.0 · 07 / 14

### T1 · engineering facts and limits

Revision `r1` · External integration · High risk. A lost network reply could cause duplicate settlement or an incorrect release of funds. **LAB exercise**. Domestic Payments owns outcomes, the Clearing Adapters team owns delivery and support, and independent Network QA owns acceptance. Sign-offs are simulated. No actual access or network credentials are granted.

Use synthetic `clearing-adapters@lab-v1`, `RiverNetwork@1` and `PaymentBridge@3`. The relevant network and bridge agreements appear in full below. Apply [Lab rules](../../06-verification/Delivery.md) and [Patterns](../../04-agent-spec/Patterns.md). Add the fictional RIVER rail for already authorised and funded instructions. Exclude routing decisions, ledger posting, customer notifications, fraud policy, FX, refunds and manual case resolution.

**Baseline and scope** · clearing-adapters@lab-v1 already supplies an IBM MQ inbox, outbox, restricted cases and TLS support for another rail. Scope the new work to bank/clearing/river, test resources under river, the owned migration tree and disabled deploy/openshift/river bindings. Preserve bridge deduplication, other adapters and credential policy.

**Size** · L because this is separate failure modes and integration decisions. Risk is assessed separately from size.

### Architecture, interfaces, data and failure handling

Use `JAVA-CLEAN@1` (java-spring-clean-architecture), `MQ-BOUNDARY@1`, `HTTP@1` and `SQL-CHANGE@1`. The existing service has an IBM MQ inbox, transactional event outbox, restricted case store and client TLS configuration for a different rail. Add the RIVER adapter under `src/main/java/bank/clearing/river/`, contract fixtures in `src/test/resources/river/`, migration in `src/main/resources/db/migration/` and disabled-by-default lab bindings under `deploy/openshift/river/`. Leave other adapters unchanged.

### Bridge to network

Consume persistent UTF-8 JSON from `RIVER.SEND.V1` with the existing bridge-only producer ACL. The complete sample is `{"rail":"RIVER","paymentId":"P7001","bank":"L01","account":"0000123456","amountMinor":12550,"currency":"SGD"}`. Require exactly those distinct non-null fields, payment ID matching `[A-Z0-9]{1,32}` globally unique across the bridge, bank L01 or L02, ten ASCII account digits and integer cents. Preserve case. Validate before dispatch.

Use the existing protected inbox to store typed fields and receipt time. On the fixture’s MariaDB primary use InnoDB at READ COMMITTED. Insert one `river_dispatch` row keyed by payment ID with state READY in the same transaction. Lock inbox before dispatch and dispatch before outbox. Index dispatch by state and next due time. Acknowledge MQ only after commit. Compare all typed fields on duplicate. For invalid or conflicting messages persist a restricted quarantine case keyed by MQ message ID with reason INVALID or CONFLICT before acknowledging. On storage failure roll back MQ delivery using the fixture's five attempts at 30-second intervals then protected dead-letter queue and alert.

One worker per replica scans every second. Under a row lock claim READY once and commit state UNCERTAIN with UTC attempt time T before crossing the network boundary. Build the mutually authenticated request below using the pinned RIVER simulator. Use exact two-decimal formatting without grouping or rounding.

```http
POST /v1/credits
Idempotency-Key: P7001
Content-Type: application/json

{"reference":"P7001","bank":"L01","account":"0000123456","amount":"125.50","currency":"SGD"}
```

Disable automatic retry and redirects. Enforce a two-second total deadline per call. A reply must finish before that deadline. A valid HTTP 200 on POST or GET has precisely `{"reference":"P7001","amount":"125.50","currency":"SGD","status":"SETTLED"}` with matching string fields and status SETTLED, REJECTED or ACCEPTED. HTTP 202 with the same shape and ACCEPTED is also valid on POST. Conflicting present values on these successful HTTP statuses trigger review. Missing fields, unknown states, malformed replies and all other HTTP statuses are inconclusive, including lookup 404.

### Reconciliation and result delivery

For UNCERTAIN rows issue `GET /v1/credits/P7001` at T+30, +120 and +600 seconds. Persist the claimed lookup slot before each call under the row lock. Never repeat a claimed slot, including on crash. After downtime use the latest elapsed unclaimed slot and skip earlier ones. If the final slot remains unanswered at its actual claim time plus two seconds, or gives an inconclusive response or ACCEPTED, commit REVIEW and one case keyed by payment ID. This also handles a crash between initial claim and POST. Never resubmit.

Record attempt times, HTTP classes and decision codes without account details. Apply only responses for the current slot while UNCERTAIN. On a valid final result atomically transition and insert a unique outbox entry keyed by payment ID. Publish persistent JSON to `RIVER.RESULT.V1`, for example `{"eventId":"RIVER-P7001","paymentId":"P7001","status":"SETTLED"}`. Use REJECTED for a rejection. The existing bridge deduplicates event IDs before applying financial effects. Keep rows for the lab lifetime. Alert on unresolved cases, dead letters or outbox age over 60 seconds.

### Harness and delivery boundary

Characterise the existing rail. Add a failing RIVER contract fixture, a strict network simulator, a controllable clock and crash barriers to the MQ and MariaDB integration suite. Run all rows plus existing rail regressions. QA independently authors wire examples and counts network requests. Enabling one POST retry on timeout must fail BV3. Attach sanitised event counts, schema diff and per-row evidence digests to the PR. Exclude account data, certificates and payload logs. Stop if automatic retries cannot be disabled or bridge deduplication is absent.

**Test context** · [Business fixtures](Business-Checks.md) apply alongside [technical fixtures](Technical-Checks.md). [Shared operations](../../06-verification/Delivery.md) bind the named checks to the lab. Do not infer access to a real application.

---

Next · [Agent Spec](Agent-Spec.md)
