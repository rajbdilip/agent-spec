# PAY-106 · Agent Spec

**Build a daily payment limit service from scratch**  
[Case index](README.md) · LAB 2.0.0 · 08 / 14

### A1 · single assignment entry point · XL

Revision `r1` · New service · High risk. Two simultaneous payments could spend the same remaining allowance. **LAB exercise**. Retail Risk owns the policy, the Limits team owns the service and on-call response, and independent Payments QA owns acceptance. Approvals are simulated. No actual access or provisioning authority is granted.

Start with an empty synthetic target `payment-limits@lab-v1` and approved starter `service-starter@lab-v1`. The relevant decisions from `RetailCaps@5` and `OrchestratorPort@2` follow. Apply [Lab rules](../../06-verification/Delivery.md) and [Patterns](../../04-agent-spec/Patterns.md). Serve only newly enrolled lab customers with no prior usage. Deliver the service, contracts, simulator, schema, manifests and runbook. Exclude actual routing changes, legacy migration, FX, corporate users, money movement and customer screens.

**Goal** · No payment above remaining capacity is authorised. A confirmed reservation counts once even after repeated requests.

**Authoritative behaviour** · [Feature Spec F1](Feature-Spec.md) and [business checks B1](Business-Checks.md) in this case, fixed to kit 2.0.0. Resolve the named rule, fixture and authority versions before editing. This file and its named annexes comprise A1. Underlying exercise references retain their original identifiers. An inaccessible required source is a hold.

**Scope** · Bootstrap payment-limits@lab-v1 from service-starter@lab-v1 in an empty target. Own API, schema, simulator, manifests and runbook. No production dependency or external route.

**Harm to prevent** · Two concurrent payments both consume the same allowance, or an uncertain instruction releases capacity too early.

### Technical plan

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

**Service workstreams** · [Foundation](Foundation.md) · [Policy](Policy.md) · [Reservations](Reservations.md) · [Operations](Operations.md)

### Work assignments and acceptance trace

Read [the work units and dependencies](Work-Units.md). Keep these steps within the confirmed owner and path boundaries. The TFO coordinates the integrated result.

| Rule | Business cases | Technical cases | Units carrying rule |
|---|---|---|---|
| R1 | BV1, BV4 | TV4, TV5, TV7 | WU-01, WU-02, WU-03, WU-04, WU-05, WU-07, WU-08 |
| R2 | BV1, BV2, BV3 | TV2, TV7 | WU-03, WU-04, WU-08 |
| R3 | BV3, BV4, BV5 | TV1, TV3 | WU-02, WU-03, WU-04, WU-05, WU-06, WU-08 |
| R4 | BV5, BV6 | TV3, TV6 | WU-01, WU-02, WU-05, WU-06, WU-07, WU-08 |
| R5 | BV6 | TV2, TV4, TV5, TV6, TV7 | WU-01, WU-02, WU-03, WU-04, WU-05, WU-06, WU-07, WU-08 |

[Business verification B1](Business-Checks.md) · [technical verification T2](Technical-Checks.md) · [expected artifacts](Expected-Evidence.md). Check the exact expected outputs and forbidden effects in the linked rows.

### Execution limits and proof

First build the starter and fail the new consumer contract against its empty routes. Add a controlled clock, real MariaDB integration suite, concurrent request barriers and orchestrator simulator. Run all rows, schema validation and starter deployment checks. QA independently recomputes daily totals from committed decisions. Removing owner serialisation must fail TV1 under a forced simultaneous read. Attach candidate image and evidence digests, contract diff and sanitised per-row results. Stop for an unverified identity boundary, non-atomic audit or caller that dispatches without a reservation.

**Independent challenge** · Force a lost update by letting 20 attempts read one snapshot without locking. TV1 must reject more than three successful 30000-cent reservations against 100000.

**Action ceiling** · PLAN ONLY for this lab. Before live use the Engineer must bind the repository instructions, operation registry, exact plan and controlled action grant under [the delivery rules](../../06-verification/Delivery.md). A separately authorised fork, commit, push, draft PR or bounded CI repair never grants merge or deployment. Recheck base, assignment and candidate at each checkpoint.

### Rollout, rollback and handoff

Provision an isolated schema, migrate, deploy dark and run both consumer simulations before enabling a test cohort. Alert on reservations older than 15 minutes. Operations compares each with authoritative transfer state before orchestrator resolution. Any overspend, duplicate decision or 503 rate above 1% over five minutes with at least 100 calls blocks new submissions. Keep reconciliation available. Restore the last schema-compatible image or isolate the first release and fix forward. Preserve decisions and receipts. Uncertain payments can reduce available capacity until resolved. Retail Risk and independent QA approve reopening after reconciling every affected payment.

**Definition of done** · Every affected unit has its exit evidence. The exact final candidate passes every B1 and T2 row, applicable build and scan checks, independent QA and protected integration. No unexplained skip, stale approval or unowned residual harm. Write a review summary with current evidence links and a disposition for each remaining risk. An authorised human decides whether to merge.

---

Next · [Work Units](Work-Units.md)
