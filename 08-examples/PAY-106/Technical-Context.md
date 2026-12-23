# PAY-106 · Technical Context

**Build a daily payment limit service from scratch**  
[Case index](README.md) · LAB 2.0.0 · 07 / 14

### T1 · engineering facts and limits

Revision `r1` · New service · High risk. Two simultaneous payments could spend the same remaining allowance. **LAB exercise**. Retail Risk owns the policy, the Limits team owns the service and on-call response, and independent Payments QA owns acceptance. Approvals are simulated. No actual access or provisioning authority is granted.

Start with an empty synthetic target `payment-limits@lab-v1` and approved starter `service-starter@lab-v1`. The relevant decisions from `RetailCaps@5` and `OrchestratorPort@2` follow. Apply [Lab rules](../../06-verification/Delivery.md) and [Patterns](../../04-agent-spec/Patterns.md). Serve only newly enrolled lab customers with no prior usage. Deliver the service, contracts, simulator, schema, manifests and runbook. Exclude actual routing changes, legacy migration, FX, corporate users, money movement and customer screens.

**Baseline and scope** · Bootstrap payment-limits@lab-v1 from service-starter@lab-v1 in an empty target. Own API, schema, simulator, manifests and runbook. No production dependency or external route.

**Size** · XL because this is several independently reviewed delivery boundaries. Risk is assessed separately from size.

### Architecture, interfaces, data and failure handling

Use `JAVA-CLEAN@1` (java-spring-clean-architecture), `HTTP@1` and `SQL-CHANGE@1`. Create one Spring Boot application under `src/main/java/bank/limits/` with domain, application and adapter packages. Copy the starter's pinned Java 21 Maven build, wrapper, dependency management, platform identity filters, container build and CI definitions. Use its Web, Validation, Security, JDBC, MariaDB, Flyway, Actuator and Testcontainers dependencies. Replace sample routes, image name and service identity with `payment-limits`. Own `api/limits.yaml`, `src/main/resources/db/migration/V1__limits.sql`, `src/test/`, `deploy/openshift/` and `ops/runbook.md`. No shared schema, broker, public route or live dependency.

### HTTP contract

Use strict JSON and no-store responses. Derive tenant from the verified identity. Customer routes derive customer from subject. Require `limits.read` or `limits.write` respectively. Only the authenticated `payments-orchestrator` workload with `limits.reserve` can use internal routes. Customer and payment IDs are 1–40 uppercase ASCII letters or digits. Reject extra, duplicate, null and mistyped input fields.

| Request | Success |
| --- | --- |
| GET `/v1/me/limit` | 200 with current snapshot |
| PUT same path with `{"limitMinor":150000,"revision":0}`, UUID `Idempotency-Key` and platform step-up bound to subject, key and body | 200 with mutation receipt `{"revision":1}`. Refresh with GET |
| PUT `/internal/v1/customers/C1/reservations/P1` with `{"amountMinor":60000}` | 200 with `{"paymentId":"P1","amountMinor":60000,"day":"2027-05-01","state":"RESERVED"}` or the same shape with DENIED, CONFIRMED or RELEASED |
| PUT same reservation path plus `/outcome` with `{"state":"CONFIRMED"}` or `{"state":"RELEASED"}` | 200 with reservation shape. Repeating the same final decision succeeds |

At 2027-05-01 08:00 Singapore time, increase the default to 150,000 and reserve 60,000. The GET response is shown below.

```json
{"day":"2027-05-01","limitMinor":100000,"pendingMinor":150000,"effectiveAt":"2027-05-01T12:00:00Z","usedMinor":60000,"remainingMinor":40000,"revision":1}
```

Both pending fields are null when inactive. Initial revision is zero. Increment once per accepted change, including cancellation. Activation itself leaves revision unchanged. Replays with identical typed fields return the stored receipt after access checks, before revision or proof reuse checks. A new change needs a platform proof no older than five minutes.

Errors contain only `code`. Use 401 `UNAUTHENTICATED`, 403 `FORBIDDEN` for wrong role or proof, 400 `INVALID_REQUEST` for malformed or out-of-range input, 404 `NOT_FOUND` for absent outcome target, 409 `CONFLICT` for stale revision, key or amount mismatch, or illegal transition, and 503 `UNAVAILABLE` on dependency or commit uncertainty. A DENIED decision returns 200 and authorises nothing.

### Storage and operations

On the starter’s MariaDB InnoDB primary use composite tenant/customer keys throughout. Store `policy` with effective base, pending amount, UTC activation and revision. Store `change_receipt` keyed additionally by request key with input and resulting revision, `reservation` keyed additionally by payment ID with amount, day, state and timestamps, and append-only `decision_audit` with operation, actor reference, request ID, old and new values and UTC time. Use BIGINT cents and revisions. Index reservations by owner, day and state and separately by state and creation time. Keep records for the lab lifetime.

Serialize mutations through the owner policy row, inserting defaults on first write. Under READ COMMITTED lock it before sampling UTC database time or reading decisions. A single consistent snapshot suffices for GET, with absent rows meaning defaults. Derive matured increases on read and fold them into the base on the next successful change. Sum RESERVED and CONFIRMED rows for the sampled day. Commit decision, receipt where applicable and audit together. A unique key enforces one decision per owner/payment. Replays produce no further decision audit.

Run Flyway as a separate pre-deployment job with DDL rights. Use two non-root OpenShift pods with a DML-only identity, restricted audit insert rights, TLS material and database credentials from mounted lab secrets. Restrict ingress to gateway, orchestrator and monitoring, egress to DNS, identity and database. Liveness checks process health, readiness checks database and schema version. Expose aggregate decision counts, oldest reservation age, error rate and latency without customer labels. Use the starter’s one-second database deadline. The simulator waits two seconds, holds on timeout and retries once with the same ID before opening a case.

### Harness and delivery boundary

First build the starter and fail the new consumer contract against its empty routes. Add a controlled clock, real MariaDB integration suite, concurrent request barriers and orchestrator simulator. Run all rows, schema validation and starter deployment checks. QA independently recomputes daily totals from committed decisions. Removing owner serialisation must fail TV1 under a forced simultaneous read. Attach candidate image and evidence digests, contract diff and sanitised per-row results. Stop for an unverified identity boundary, non-atomic audit or caller that dispatches without a reservation.

**Test context** · [Business fixtures](Business-Checks.md) apply alongside [technical fixtures](Technical-Checks.md). [Shared operations](../../06-verification/Delivery.md) bind the named checks to the lab. Do not infer access to a real application.

---

Next · [Agent Spec](Agent-Spec.md)
