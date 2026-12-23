# [Change ID] · [One observable outcome]

Copy this template for a delivery. Replace every bracketed prompt. Pin an existing decision once and refer to its exact section elsewhere. When a topic does not apply, give the reason and identify any behaviour still protected. Mark a missing material decision **HOLD** with owner, consequence and affected IDs. Keep observed results in a separate [evidence record](../06-verification/Evidence.md).

## 1. Metadata

| Field | Binding |
| --- | --- |
| Identity | [Agent Spec ID and revision, supersedes, change record, date, LAB or LIVE, DRAFT or HOLD] |
| Classification | [defect, enhancement, new service or technical change, size and rationale, risk with worst plausible harm, reach, detection and reversibility] |
| Accountable people | [business owner, BA, Engineer, Technical Feature Owner (TFO), independent QA, release owner and human reviewer] |
| Delivery | [one repository or parent and child IDs, intended deliverable and PR target] |
| Decision record | [business, technical plan and test decisions, each with owner, exact scope, revision, time and trusted reference, outstanding decisions explicitly identified] |
| Change ledger | [retained, added, changed or retired IDs, reason, dependent decisions and proof affected] |

[Open decision ID, alternatives, smallest question, who decides, affected R/BV/TV/WU IDs and safe work pending resolution. State none if closed.]

## 2. Objective

[Who experiences which problem today? Give one measured example. State the result the customer, service consumer or operator needs, its denominator and measurement window. Explain which unacceptable outcome would still matter if the aggregate target passed.]

## 3. Immutable Feature Spec binding

Bind the original [Feature Spec](../03-feature-spec/Feature-Spec.md). Verify access under the intended reader identity.

[Exact revision, approved snapshot or verbatim embedded extract, locator, integrity reference, scope, upstream intent, business owner decision, independent FEATURE READY record and authority for disputed readings.]

| Feature IDs | Exact source location | Decision carried into this change | Scope and exception |
| --- | --- | --- | --- |
| R1, BV1 | [revision, clause and row] | [original wording or exact reference] | [affected actor, protected outcome or parent obligation] |

[Retain original R and BV IDs. Cover every applicable rule and show who covers an obligation outside a child. Route proposed changes in meaning to the BA before changing dependent work.]

## 4. Repository context

[Record observed facts at repository and immutable base. Trace one request from entry through the relevant dependency to its observable effect. Identify the current failure or limitation and how to reproduce it. For a new service identify the approved starter, empty target, owners and bootstrap boundaries.]

| Authority and purpose | Pin and exact scope | Verified fact and resolution |
| --- | --- | --- |
| Repository instructions | [root and narrower AGENTS.md files at base] | [applicable paths, precedence, protected areas] |
| Contract or design | [file at commit or page at version and clause] | [operation, invariant, change impact] |
| Build and verification | [toolchain, operation registry and environment versions] | [approved setup, test and reset capabilities] |

[Record who read each reference, when, conflicting guidance and the approved fallback or affected HOLD.]

## 5. Scope

| Boundary | Allowed change | Protected behaviour and paths |
| --- | --- | --- |
| [component and owner] | [repository, exact production, test and document paths] | [unaffected clients, data, shared libraries, infrastructure, controls and excluded actions] |

[State what must remain byte-compatible or behaviourally equivalent. Identify why one repository suffices or give the parent and child boundaries.] See the [multi-repository plan](Multi-Repo.md).

## 6. Architecture

Bind applicable [patterns](Patterns.md) at reviewed revisions.

[Show the existing and target ownership, dependency direction, trust boundary and transaction or state owner. State what the pattern decides, the local exception and its approver, and one rejected alternative with its concrete failure or cost. Leave internal naming flexible.]

## 7. Skills

| Procedure and pin | When and where it applies | Required behaviour, permitted exception and proof |
| --- | --- | --- |
| [approved skill name, version and locator] | [work units and paths] | [specific constraint, test, approval or HOLD if unavailable] |

[Where no procedure applies, supply the local decisions and checks. Resolve unavailable mandatory instructions with their owner.]

## 8. Technical design

[Translate each rule into a mechanism. Give a worked successful path and a counterexample. State decision order for invalid, denied, repeated, concurrent and uncertain operations. Define units, clock and equality boundaries when relevant.]

| Rule | Initial state and trigger | Guard and transition | Durable and visible result | Failure and recovery |
| --- | --- | --- | --- | --- |
| R1 | [state, identity, event] | [who decides and when] | [exact change, forbidden effect] | [before and after commitment] |

## 9. API and client contracts

[Pin operation and consumers. Give method, route, identity provenance, permission, field types, required and nullable values, units, literal request, response and ordered errors. Define malformed input, omission, unknown fields, retry and compatibility. For a channel describe visible, denied, empty, delayed and accessible states, focus or lifecycle, and session invalidation.]

## 10. Database and data lifecycle

[Pin engine, version, owner, tables, indexes, constraints, snapshot and transaction boundary. Specify uniqueness scope, isolation, lock order, contention, failure and replay. For a migration include volume, backfill watermark, concurrent writes, reconciliation, retention, recovery and irreversible step. For a read, name the required consistency and forbidden writes.]

## 11. Messaging and integrations

[Pin destination or dependency, direction, producer, consumer, schema version and example. Define business identity versus delivery identity, ordering, acknowledgement meaning, durable handoff, redelivery, deduplication, quarantine, replay owner and reconciliation. Identify limits of test doubles.]

## 12. Security and privacy

[Specify actor, tenant and resource checks before new work and replay, least privilege, approved credential source by reference, protected fields and permitted destinations. Define masking, cache and storage rules, redaction, denial response and audit. Identify a cross-identity or privilege-loss probe. Never include secrets or real customer data.]

## 13. Resilience and recovery

[Allocate deadlines by dependency and end-to-end. State maximum attempts, backoff, expiry, cancellation and fallback. Explain what distinguishes a confirmed refusal from an unknown outcome, how to resolve uncertainty, and how to resume after partial work. Include a deterministic fault and a forbidden retry.]

## 14. Performance and capacity

[Define the existing envelope and required change. When measured, pin workload, distribution, data size, concurrency, resource budget, warm-up, sample count, window, percentile, allowed errors and competing workload. Pair performance with correctness. For no material impact, give the rationale and existing regression guard.]

## 15. Observability and reconciliation

[Identify signals, safe correlation, data source, alert threshold, window and responding owner. Name the independent observation that exposes a misleading success. State how to reconcile the entire population, including missing, duplicate or unlinked effects.]

## 16. Implementation plan

[Order baseline reproduction or characterization, fixture preparation, implementation, integration and recovery rehearsal. Map steps to rules and units. Explain dependency gates, what can proceed in parallel, and the smallest proof required to advance. Describe the intended diff and any migration or consumer sequencing.]

## 17. Work decomposition

> For the optional inline check, write `Entry · inputs` or `WU-01 · inputs` in the second column. Copy the BV rows, including evidence, into section 18. For by-reference behaviour, use the manual trace. See the [two-file example](../07-skills/Verification-scripts.md).

Use the [decomposition standard](../05-work-decomposition/Standard.md) and [unit template](../05-work-decomposition/Unit.md). Give the size rationale separately from risk. Group large deliveries by workstream. Include a final check of the combined candidate.

| Unit and owner | Depends on and inputs | Rules, permitted paths and procedure | Deliverable and invariant | Checks and evidence destination |
| --- | --- | --- | --- | --- |
| WU-01 · [owner] | Entry · [pins and entry criteria] | R1 · [paths, pattern, skill] | [specific change or proof] | BV1 TV1 · [selectors and artifact location] |

| Unit | Exit criterion | Stop condition | Checkpoint and restart check |
| --- | --- | --- | --- |
| WU-01 | [observable fact needed by successors] | [failure or unresolved dependency] | [base, working state, result refs and revalidation] |

[Identify shared writers, ownership of contract changes and final join. Make every dependency and ID resolvable.]

## 18. Inherited business verification

[Bind the original BV rows verbatim or by exact reference. Add execution details without changing the acceptance threshold. Define shared actors, records, counts, time, reset and exceptions for both suites.]

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| BV1 / R1 | [role, exact data, clock and action] | [literal visible outcome, quantity and deadline] | [specific harm and window] | [independent observer, operation and unique artifact] |

## 19. Technical verification

[Cover each material invariant, boundary, denial, compatibility case and protected behaviour. Specify a plausible faulty implementation, the row that must detect it and the exact failing assertion. For absence claims prove observer sensitivity with a positive fixture.]

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| TV1 / R1 | [fixture, deterministic schedule or fault] | [exact value, timing, count or state] | [undesired call, record or disclosure] | [external probe, window and unique artifact] |

## 20. Execution

[Identify isolated environment, toolchain, approved harness, synthetic dataset, clock, dependencies, seed, fault injection, capture, drain and reset. State what exists and what must be added. Define the expected failing baseline separately from the final passing rerun.]

| Check IDs | Suite and selector or specified addition | Environment and owner | Expected selection and assertions |
| --- | --- | --- | --- |
| BV1 TV1 | [registry revision, operation, exact selector and permitted test path] | [local or protected, prerequisites] | [count, no skips, content and limit] |

[Order targeted, build, style, regression, dependency and security checks with protected integration and independent QA. Name stop conditions, cleanup after faults, retry limits and the route for missing capabilities.]

## 21. Evidence contract

[Assign each check an independent observer, producer, protected destination and reviewer. Require spec, feature, unit, environment, fixture, candidate and dependency identities, times, selected tests, expected and actual facts, forbidden effects, redacted artifact, digest and provenance. Preserve failures and superseded runs. State retention and access limits.]

## 22. Agent authority

[Default PLAN ONLY. Identify the external assignment required for each action, allowed workspace, base, writer, branch, target, tools, environment, data, cost, time, expiry and retry limits. Separate local edits and tests from publishing, opening a draft PR, observing CI and bounded repairs. State what to inspect after interruption before repeating any remote action. Stop on drift, ambiguity, unsafe effects or expired authority. Reserve merge, release and production actions for authorised people.]

## 23. Deployment and rollback

[Release owner, rollout order, mixed versions, cohort, enablement, metric with denominator and window, trigger and abort authority. Explain how to limit further harm, recover compatible versions, reconcile committed effects and verify recovery. Identify irreversible writes and residual risk.]

## 24. Definition of done

[Specify the exact deliverable boundary. Require scoped diff, complete rule-to-unit-to-check trace, current candidate evidence, successful negative controls, protected gates, independent QA and resolved blockers for a positive handoff. Distinguish local completion, an authorised draft PR and readiness for human review. Include any combined release proof.]

## 25. PR requirements

[Give target and draft title, exact spec and feature references, scope and protected paths, changed contracts, candidate and evidence index, before/after observations, failures and reruns, deployment and rollback notes, remaining risks and linked PRs. End with the human decision requested. If publishing is unauthorised, prepare the brief only.]

Before handoff request [independent readiness review](Readiness.md). Apply [revalidation](Revalidation.md) when any dependency changes.
