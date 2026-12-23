# [Spec and revision] · Candidate evidence

Default to LIVE. LAB requires an explicit simulation request. Label any positive exercise conclusion **REVIEW READY (LAB, simulation only)**. No review verdict grants merge or release authority.

**Decision requested** · [HOLD / REVIEW READY, strongest remaining risk and decision for reviewer]

| Subject | Immutable binding |
|---|---|
| Change | [approved feature, spec, graph revision, qualified WU IDs, repos, base, head, exact tested merge candidate or version tuple] |
| Execution | [run ID, producer, trusted CI record, operation registry, fixture/toolchain, UTC window, cleanup] |
| Scope | [diff summary, protected paths intact, unexpected changes, before/after reproduction, known limitations] |

| Work unit, rule and check | Selector and environment | Expected and forbidden | Observed values and time window | Result | Artifact, producer and integrity |
|---|---|---|---|---|---|
| [R1 / BV1] | [exact operation] | [predicate] | [actual, no inference] | [PASS / FAIL / BLOCKED / NOT RUN / STALE] | [redacted URI, trusted digest and source] |
| [R1 / TV1] | [exact operation] | [predicate] | [actual] | [result] | [proof] |

**Gates** · [selected/executed/skipped counts, lint, build, regression, scans, protected integration, contract combinations and result per candidate. Retain failed attempts.]

**Independent QA** · [observer, negative control and actual trip, independent expected result, source, discrepancies and reruns]

**Human review** · [consequential code locations, unresolved risks, rollout, abort condition, data recovery and explicit human decision needed]

**Actions** · [branch/PR or plan-only, last known state, expiry, pending work, invalidation trigger, owner. Never paste keys, customer details or raw logs.]
