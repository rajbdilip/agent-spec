# PAY-112 · Technical Context

**Move the receipt service to the approved Spring Boot 3.x baseline**  
[Case index](README.md) · LAB 2.0.0 · 07 / 14

### T1 · engineering facts and limits

Revision `r1` · Technical upgrade · High risk. A runtime change can silently break receipt visibility, identity checks or message acknowledgement across all replicas.

**LAB exercise**. The payments operations owner accepts service continuity, the receipt service lead owns delivery, the platform owner approves the version and independent reliability QA owns verification. Sign-offs are simulated. No actual repository, registry or environment access is granted.

Use independent `receipt-service@lab-v1`. The complete relevant decisions from `PlatformMatrix@12` and `ReceiptContinuity@3` follow. Apply the [Lab rules](../../06-verification/Delivery.md) and [Patterns](../../04-agent-spec/Patterns.md). All version strings with a lab suffix are invented fixture coordinates. They make no claim about public releases, security fixes or support. Exclude feature changes, JDK upgrades, schema changes, broker changes and deployment policy changes.

**Baseline and scope** · receipt-service@lab-v1 permits pom.xml, the build lock and compatibility tests only. Keep Java 21 and the platform-approved mirror. All lab version strings are synthetic.

**Size** · M because this is a bounded component change with interacting cases. Risk is assessed separately from size.

### Architecture, interfaces, data and failure handling

Use `JAVA-CLEAN@1` (java-spring-clean-architecture), `HTTP@1` and `MQ-BOUNDARY@1`. The service team may edit only `pom.xml`, `build/dependencies.lock` and compatibility tests under `src/test/java/bank/receipts/`. Application logic, migrations, security configuration, scanner policy, OpenShift manifests and the private fixture mirror are read-only. Stop for a revised plan if a source or configuration change is necessary.

**Version decision.** The existing Maven parent `org.springframework.boot:spring-boot-starter-parent` is `3.4.900-lab.1`. Replace it with exactly `3.4.901-lab.2`, the only approved candidate for the fixture's Java 21 runtime. The inherited `spring-boot-dependencies` BOM, `spring-boot-maven-plugin` and every existing `org.springframework.boot` module must resolve to that same target. No added or removed coordinates and no other dependency or plugin version changes are authorised. Regenerate the lock using the existing build process. Use only the pinned lab mirror catalogue `BootMirror@12` with verified artifact digests. No version ranges, public fallback, manual digest editing or independent overrides. Keep the baseline Maven wrapper, runtime image and JVM options fixed. Compare the effective model, resolved graph and packaged libraries independently.

**Preserved service.** Start with no inbox, receipt, ledger or notification rows. Publish one persistent UTF-8 JSON message to `RECEIPT.ISSUED.V1` with body `{"eventId":"E7","tenant":"A","owner":"U1","receiptId":"RC7","currency":"SGD","amountMinor":12500}`. All fields are required. Correlate by event ID. The existing consumer inserts the unique inbox key (tenant, eventId) and receipt (tenant, receiptId) in one MariaDB transaction, then acknowledges. An identical duplicate is acknowledged without another insert. A failed commit rolls back both records. Missing fields also prevent acknowledgement. The lab broker redelivers an unacknowledged message after five seconds, with three total attempts before quarantine. For read tests preload the same committed receipt and inbox row.

`GET /v1/receipts/RC7` as U1 in A returns 200 `{"id":"RC7","currency":"SGD","amountMinor":12500}` with `Cache-Control: no-store`. Missing identity returns 401 `UNAUTHENTICATED`, absent or inaccessible receipt 404 `NOT_FOUND` and database failure 503 `UNAVAILABLE`. Errors contain only `code`. Existing OpenShift probes use `/actuator/health/readiness` and `/actuator/health/liveness` internally. Database loss must remove readiness without forcing a restart.

### Harness and delivery boundary

Characterise both interfaces on the pinned image. The target-version assertion must reject that image. Change the parent and refresh the lock, then run every row plus the existing full build and integration suites. Add controlled consumer interruption and broker observation to the compatibility harness. Independent QA verifies the packaged inventory and reads the database outside the service. Stop on a missing mirror binding, extra graph change, unexplained baseline failure or unavailable observer. Attach sanitised evidence digests, the dependency diff and both image digests to the PR. Omit credentials and raw message headers.

**Test context** · [Business fixtures](Business-Checks.md) apply alongside [technical fixtures](Technical-Checks.md). [Shared operations](../../06-verification/Delivery.md) bind the named checks to the lab. Do not infer access to a real application.

---

Next · [Agent Spec](Agent-Spec.md)
