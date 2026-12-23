# Lab repository instructions · Registry 1

**Scope** · Synthetic specification exercises in this kit. In a real assignment read the target repository's actual instructions and approved team skills from the pinned base. These reference profiles are compact stand-ins, with behaviour and acceptance rules. They grant no authority. They do not install or replace the team's implementation skills.

## Selection

Resolve the applicable project root and nested instructions for every path. Record precedence according to the team's approved client policy. A conflicting control is a HOLD until the owner resolves it. A pattern constrains design, a skill explains how to apply and check it, the spec owns change-specific decisions. If the approved skill is unavailable, use an explicitly approved inline alternative or hold. Never guess equivalence from the name. Record pattern version, skill revision, repo commit, allowed exceptions and enforcement evidence.

| Lab profile | Where it applies | Implementation contract | Required proof |
|---|---|---|---|
| JAVA-CLEAN@1 | Spring Boot and Java, lab procedure `java-spring-clean-architecture` | Input adapter validates representation. Application orchestrates one use case and owns transaction semantics. Domain owns invariants and imports no persistence or HTTP types. Output adapters implement inward-facing ports. Keep existing modules and error translation. | Dependency boundary check, domain examples, adapter contract and an integration test using the real storage engine for concurrency claims. |
| HTTP@1 | Inbound and outbound API | Verify caller and resource ownership, validate before side effects, preserve public representation and literal errors, bound calls, distinguish refusal from uncertainty. Do not expose internal IDs beyond the approved schema. | Positive and unauthorised requests, negative serialization, consumer compatibility and a timeout. |
| SQL-CHANGE@1 | Persistence | Write only through owned ports. Pin engine and migration history. Explicit constraints, units, isolation, lock order, recovery and data ownership. Prefer additive change, backfill, verify then retire separately. | Database-native plan, constraint conflict, signed counts and independent reconciliation at the same boundary. |
| MQ-BOUNDARY@1 | Queues and adapters | Explicit schema, message identity, correlation, durable handoff, deduplication, unknown outcome and quarantine. A network acknowledgement has only its contracted meaning. | Capture messages independently, exercise redelivery, crash and malformed input. |
| ANGULAR@1 | Web channel | Component renders states from a typed service. Separate network adapter. Session change invalidates pending responses. Accessible feedback and keyboard access. | Component tests, contract fixture and a browser journey with denied and late responses. |
| IOS@1 | iOS channel | UI owns presentation only. Isolate networking, map DTOs to domain values, scope async work to the active identity and screen, clear sensitive state. | View-state tests, stale callback challenge, accessibility and device or approved simulator journey. |
| ANDROID@1 | Android channel | Screen observes immutable state from a lifecycle-aware holder. Use a repository boundary, explicit cancellation and account-scoped storage. | Rotation, recreation, stale response, denied state and accessibility checks. |

These proofs are selected by affected risk. An unchanged boundary can use its existing approved regression suite with rationale. Additional team rules may be stricter. Preserve build logic, CI, credentials, test oracles, security policy, downstream systems and data outside allowed paths. Tests use isolated data. Non-production fixtures never authorize reading real customers.

## Worked binding for PAY-102

In the exercise `transfer-admission@lab-v1` imports this file at revision 1. Apply JAVA-CLEAN@1 to application and persistence boundaries, HTTP@1 to the existing POST and SQL-CHANGE@1 to the MariaDB transaction. The standard cannot decide if a corrected amount is a new instruction. R2 makes that decision. The TFO supplies the unique claim and transaction plan. TV2 rejects misclassification and TV3 rejects split commits. The agent chooses internal class names.

When there is no matching pattern, replace the missing decision locally. For example, a legacy batch requires a record header with the business date, one trailer containing count and sum, immutable source identity, restart at the last committed batch and a mismatch quarantine. Specify those and their tests, then ask the architecture owner whether to promote the design after the pilot.
