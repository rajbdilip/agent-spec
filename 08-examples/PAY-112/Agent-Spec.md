# PAY-112 · Agent Spec

**Move the receipt service to the approved Spring Boot 3.x baseline**  
[Case index](README.md) · LAB 2.0.0 · 08 / 14

### A1 · single assignment entry point · M

Revision `r1` · Technical upgrade · High risk. A runtime change can silently break receipt visibility, identity checks or message acknowledgement across all replicas.

**LAB exercise**. The payments operations owner accepts service continuity, the receipt service lead owns delivery, the platform owner approves the version and independent reliability QA owns verification. Sign-offs are simulated. No actual repository, registry or environment access is granted.

Use independent `receipt-service@lab-v1`. The complete relevant decisions from `PlatformMatrix@12` and `ReceiptContinuity@3` follow. Apply the [Lab rules](../../06-verification/Delivery.md) and [Patterns](../../04-agent-spec/Patterns.md). All version strings with a lab suffix are invented fixture coordinates. They make no claim about public releases, security fixes or support. Exclude feature changes, JDK upgrades, schema changes, broker changes and deployment policy changes.

**Goal** · All expected receipts and authorisations match the baseline. One durable receipt per issuance. Both absolute and relative latency bounds hold.

**Authoritative behaviour** · [Feature Spec F1](Feature-Spec.md) and [business checks B1](Business-Checks.md) in this case, fixed to kit 2.0.0. Resolve the named rule, fixture and authority versions before editing. This file and its named annexes comprise A1. Underlying exercise references retain their original identifiers. An inaccessible required source is a hold.

**Scope** · receipt-service@lab-v1 permits pom.xml, the build lock and compatibility tests only. Keep Java 21 and the platform-approved mirror. All lab version strings are synthetic.

**Harm to prevent** · A runtime change silently accepts an unauthorised read or loses an issuance after acknowledging it.

### Technical plan

Use `JAVA-CLEAN@1` (java-spring-clean-architecture), `HTTP@1` and `MQ-BOUNDARY@1`. The service team may edit only `pom.xml`, `build/dependencies.lock` and compatibility tests under `src/test/java/bank/receipts/`. Application logic, migrations, security configuration, scanner policy, OpenShift manifests and the private fixture mirror are read-only. Stop for a revised plan if a source or configuration change is necessary.

**Version decision.** The existing Maven parent `org.springframework.boot:spring-boot-starter-parent` is `3.4.900-lab.1`. Replace it with exactly `3.4.901-lab.2`, the only approved candidate for the fixture's Java 21 runtime. The inherited `spring-boot-dependencies` BOM, `spring-boot-maven-plugin` and every existing `org.springframework.boot` module must resolve to that same target. No added or removed coordinates and no other dependency or plugin version changes are authorised. Regenerate the lock using the existing build process. Use only the pinned lab mirror catalogue `BootMirror@12` with verified artifact digests. No version ranges, public fallback, manual digest editing or independent overrides. Keep the baseline Maven wrapper, runtime image and JVM options fixed. Compare the effective model, resolved graph and packaged libraries independently.

**Preserved service.** Start with no inbox, receipt, ledger or notification rows. Publish one persistent UTF-8 JSON message to `RECEIPT.ISSUED.V1` with body `{"eventId":"E7","tenant":"A","owner":"U1","receiptId":"RC7","currency":"SGD","amountMinor":12500}`. All fields are required. Correlate by event ID. The existing consumer inserts the unique inbox key (tenant, eventId) and receipt (tenant, receiptId) in one MariaDB transaction, then acknowledges. An identical duplicate is acknowledged without another insert. A failed commit rolls back both records. Missing fields also prevent acknowledgement. The lab broker redelivers an unacknowledged message after five seconds, with three total attempts before quarantine. For read tests preload the same committed receipt and inbox row.

`GET /v1/receipts/RC7` as U1 in A returns 200 `{"id":"RC7","currency":"SGD","amountMinor":12500}` with `Cache-Control: no-store`. Missing identity returns 401 `UNAUTHENTICATED`, absent or inaccessible receipt 404 `NOT_FOUND` and database failure 503 `UNAVAILABLE`. Errors contain only `code`. Existing OpenShift probes use `/actuator/health/readiness` and `/actuator/health/liveness` internally. Database loss must remove readiness without forcing a restart.

### Work assignments and acceptance trace

Read [the work units and dependencies](Work-Units.md). Keep these steps within the confirmed owner and path boundaries. The TFO coordinates the integrated result.

| Rule | Business cases | Technical cases | Units carrying rule |
|---|---|---|---|
| R1 | BV5 | TV1 | WU-01, WU-04 |
| R2 | BV1, BV2, BV4 | TV5 | WU-02, WU-04 |
| R3 | BV3 | TV2, TV3, TV6 | WU-03 |
| R4 | BV4 | TV4, TV5 | WU-02, WU-04 |

[Business verification B1](Business-Checks.md) · [technical verification T2](Technical-Checks.md) · [expected artifacts](Expected-Evidence.md). Check the exact expected outputs and forbidden effects in the linked rows.

### Execution limits and proof

Characterise both interfaces on the pinned image. The target-version assertion must reject that image. Change the parent and refresh the lock, then run every row plus the existing full build and integration suites. Add controlled consumer interruption and broker observation to the compatibility harness. Independent QA verifies the packaged inventory and reads the database outside the service. Stop on a missing mirror binding, extra graph change, unexplained baseline failure or unavailable observer. Attach sanitised evidence digests, the dependency diff and both image digests to the PR. Omit credentials and raw message headers.

**Independent challenge** · Substitute a stale Boot library in a disposable inventory after dependency resolution. TV1 must reject a graph that disagrees with the packaged runtime.

**Action ceiling** · PLAN ONLY for this lab. Before live use the Engineer must bind the repository instructions, operation registry, exact plan and controlled action grant under [the delivery rules](../../06-verification/Delivery.md). A separately authorised fork, commit, push, draft PR or bounded CI repair never grants merge or deployment. Recheck base, assignment and candidate at each checkpoint.

### Rollout, rollback and handoff

Rehearse one candidate beside one baseline replica before replacing the remainder. A single visibility breach, lost or duplicate receipt, valid event in quarantine or missed probe or latency target halts expansion. Close reads on disclosure. Drain candidate consumers, restore the retained image and reconcile inbox keys, receipts and pending deliveries before resuming. Keep committed rows intact. Quarantine replay requires an operator decision. The short load test leaves peak traffic unproven. Platform, operations and independent QA review that risk before promotion.

**Definition of done** · Every affected unit has its exit evidence. The exact final candidate passes every B1 and T2 row, applicable build and scan checks, independent QA and protected integration. No unexplained skip, stale approval or unowned residual harm. Write a review summary with current evidence links and a disposition for each remaining risk. An authorised human decides whether to merge.

---

Next · [Work Units](Work-Units.md)
