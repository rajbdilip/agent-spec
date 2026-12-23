# CN-9 · Count only the caller’s active payees

## 1–3. Decision record, objective and immutable feature

**LAB simulation · HOLD · PLAN ONLY.** CN-9/A1, graph 1, initial draft, 2026-12-23. Change record [CN-9, kit 2.0.0](../../09-evaluations/Engineering-case.md), SHA-256 `7496c4102813a242c37639cf9c08215bd0f96b789dceafed20dbb78d29e398a3`. Lines 5–16 bind F1 unchanged, including R1–R3 and BV1–BV2. Lines 18–22 bind T1. All decisions below are simulated.

**Confirmed.** Directory Operations owns OwnerView@4 §3 as supplied in F1. Independent peer FEATURE READY applies to F1 alone. The BA routes any change of meaning back to this owner. T1 names independent QA as observer. **Unresolved.** TFO approval of A1 is pending. QA acceptance of the proposed additions is unrecorded. No decision timestamps supplied.

**XS defect, high disclosure risk.** One read predicate and its regression checks share one release boundary. Every tenant with multiple owners is exposed to plausible but incorrect counts. A disclosed count cannot be recalled. Require zero incorrect contributions across every checked response, including responses whose totals happen to match. One discrepancy stops rollout.

## 4–7. Baseline, scope, architecture and procedures

**Observed baseline from T1.** Directory@lab-v1, Java 21 Spring Boot. Customer report → existing identity and permission middleware → count use case → read port → count adapter → MariaDB payee → existing response mapper. The tenant-only predicate selects IDs 1–4 for both A/U and A/Z in §18. Predicted baseline counts are 4 and 4. No execution claimed.

**Proposed.** The Engineer may change only the count module’s read adapter and matching count tests. Protect every other path, including middleware, application and domain, clients, schema, build, CI, policies, QA observer and fixtures. One repository suffices because the interface stays fixed. Stop if the adapter lacks trusted subject context.

[Registry 1](../../04-agent-spec/Patterns.md) supplies LAB scope rules and JAVA-CLEAN@1 with java-spring-clean-architecture for WU-01. Keep orchestration and transaction ownership inward, storage behind the existing port and domain free of transport and persistence dependencies. HTTP@1 protects access, serialization and errors. Verify both in TV2–TV3. No exceptions. [DEL-1](../../06-verification/Delivery.md) governs all checks. These profiles and T1 stand in for checkout, scoped AGENTS.md, exact paths and runner in LAB only. Missing or conflicting real equivalents block live substitution.

## 8–15. Proposed design, contracts and operational limits

Use the unchanged bodyless `GET /v1/beneficiaries/count`. Preserve existing input validation, unknown-field handling and representation. Evaluate in order on every call, including repeats.

| First matching condition | Payee queries | Required wire outcome |
|---|---:|---|
| R2 invalid or missing identity | 0 | 401 empty |
| R2 missing payee.read | 0 | 403 empty |
| R2 store unavailable or query times out | ≤1 | 503 empty |
| R1 otherwise | 1 | 200, only integer count, including 0 |

R3 requires Cache-Control no-store throughout. Return no names, IDs or error details. Use existing middleware identity exclusively. For each authorised read, count rows satisfying tenant = authenticated tenant **and** owner = authenticated subject **and** status = ACTIVE with bound parameters at one statement snapshot. Fetch no names or individual rows. Filtering after a tenant-wide aggregate cannot recover ownership. Preserve isolation, locks and data lifecycle. No writes, cache, migrations, messaging, UI, new dependencies or consumer changes.

Maintain the two-second platform query timeout, existing cancellation and request deadline. Never retry internally, serve stale results or map an outage to zero. Discard late values. A fresh request after recovery repeats both access checks. Concurrent requests have separate caller contexts. One scalar query still returns one value. Retain the timeout guard and review the native plan for scan regressions before release. No throughput improvement claimed.

## 16–17. Proposed unit graph and recovery

**WU-01 · Engineer · no predecessors.** Sole writer and exclusive sandbox. Inputs §§1–7, scope §4–7, all R/BV/TV rows below, procedure §20. Enter only with reviewed A1, accepted checks and valid assignment. Add regression probes, capture the specific baseline failure, correct the adapter predicate, rerun all checks. Do not split this coupled fix across writers.

Local exit requires scoped diff and all local proofs in §21. Integrated exit requires §24. Stop on unexpected baseline, drift, missing capability, expiry or failed control. Preserve an external [checkpoint](../../05-work-decomposition/Checkpoint.md) after reproduction and each verified snapshot with pins, last confirmed effect, diff, attempts, evidence and remaining rights. On restart reconcile workspace, target, remote effects and permissions before resuming. Changed dependencies require impact review and fresh affected evidence.

## 18–20. Verification and execution contract

Use new CN-9 logical selectors under CountIT@1 in the permitted tests. For each row restore an isolated run namespace at 2026-12-01T00:00:00Z. Seed only A/U ACTIVE 1,2 and archived 3, A/V ACTIVE 4, B/U ACTIVE 5. Clear counters. All calls use §9’s GET with payee.read unless specified. Keep sequences together. Capture responses, drain and advance 60 seconds after the last action, inspect late calls and writes, then remove faults and restore. Separate BV2 scenarios reset independently.

| Selector / rules | Required observation and forbidden effect | Observer / file |
|---|---|---|
| BV1 / R1 R3 | A/U then A/Z receive 200 with 2 then 0. Compare {1,2} and ∅. Reject residual counts and identities. | Authorised support with QA / counts.json |
| BV2 / R2 R3 | Guest, unentitled A/U and entitled A/U with forced store timeout receive empty 401, 403, 503 respectively. Reject data or fallback zero. | QA access matrix / failures.json |
| TV1 / R1 | Independently derive qualifying fixture IDs for A/U, A/Z, A/V, B/U. Compare counts 2,0,1,1 against {1,2}, ∅, {4}, {5}. Review actual predicate for equal-total substitutions. Inject A/U result 3 separately. Observer must reject 3 ≠ 2. | QA / membership.json |
| TV2 / R2 R3 | Under timeout, guest and unentitled requests issue zero queries. Entitled A/U issues one, times out at 2 s and receives empty 503. Restore store, expect one read returning 2, then remove entitlement and require 403 with zero reads. Reject retries and stale data. | QA / access.json |
| TV3 / R1 R2 R3 | Repeat BV1/BV2 and a consecutive authorised A/U pair, both returning 2. Assert §9 wire shape and no-store on every response, one fresh query per success including repeated A/U and no writes throughout. Confirm query counter on success and write detector on isolated setup inserts before reset. Inspect protected diff, domain boundaries and adapter for cache or logging additions. Review the MariaDB plan against baseline. | QA and independent maintainer / contract.json |

Run targeted baseline BV1 first, then all five selectors with the control, zero skips. Follow with regression, build, style, dependency and security gates. Repeat all five on the exact protected merge candidate using real middleware and isolated MariaDB. Local fault doubles prove only injected paths. Missing observer signals or infrastructure failures block proof.

## 21–22. Evidence and authority

Use trusted restricted `evidence/CN-9/A1/<commit>/<ID>/` per DEL-1. Engineer and CI retain each attempt including failures, control rejection, pins, WU, base/head/target/candidate, environment, seed, selector counts, UTC window, expected, actual and forbidden observations, status, cleanup, producer and artifact digest. QA independently checks all rows for the maintainer. Retain redacted metadata only outside protected artifacts. No secrets, customer identifiers or raw logs.

No execution or publication rights. Require externally bounded assignment covering workspace, writer, branch, target, tools, synthetic data, time, cost and expiry. Separate push and single draft PR permission from CI observation and repair. DEL-1 ceilings if granted are three observations within 15 minutes and one scoped repair with fresh proof. After interruption inspect remote head and existing PR before any retry. Reuse matching state. Stop on uncertainty. Never force push.

## 23–25. Rollout, completion and draft brief

Operations isolates old replicas before enabling the corrected endpoint. Check all four TV1 identities before enablement and every minute for 15 minutes with isolated probes. Require zero mismatches per scheduled probe and complete observations. Disable on any discrepancy or missing proof. Review prior exposure using approved records and escalate unknown scope. Keep disabled until a verified safe build passes again. Reverting to the leaking version cannot restore confidentiality.

Draft only, target pending assignment. **CN-9 · Restrict active payee count to signed-in owner.** Bind F1/A1, WU-01 scope, unchanged interface, baseline, diff, candidate, failed and repeated checks, evidence index and rollback limits above. Human review requires resolved holds, exact candidate protected gates and independent QA. Ask the maintainer to confirm trusted subject propagation and containment before deciding merge. Release remains with Operations.

## Advisory assessment

**LAB / HOLD / PLAN ONLY.** No implementation or execution. Subject CN-9/A1. Basis §§1–7. No conflicting instructions. Feature advisory PASS. F1 sources and F2 intent match §3. F3 decisions and F4 journeys cover denial and recovery. F5 proof follows below. F6 ownership is explicit in F1/T1.

| Gate | Assessment and consequence |
|---|---|
| G1 | HOLD §1, pending plan and test decisions prevent handoff |
| G2 | PASS §§3,8, stable ownership and exclusions |
| G3 | PASS §§4–17, bounded single writer |
| G4 | PASS §18, observable success and failure |
| G5 | PASS §19, falsifiable counts and access |
| G6 | PASS §§17–20, deterministic reset and recovery |
| G7 | PASS §21, candidate-bound evidence |
| G8 | PASS §§23–25, disable and reconcile |

| Source | WU-01 trace to §§18–20 observers and artifacts | Bad fix exposed |
|---|---|---|
| F1 R1 | BV1 TV1 TV3 | Owner-only within tenant includes archived 3 |
| F1 R2 | BV2 TV2 TV3 | Query before denial |
| F1 R3 | BV1 BV2 TV2 TV3 | Cached prior owner response |

**Finding F-01, blocking, §1.** TFO must accept A1 or return constraints before WU-01. QA must confirm the challenge set or identify missing capability. All IDs depend on these decisions. Obtain fresh independent agent review against the frozen revision. No approvals invalidated.

**Ledger.** Retain R1–R3, BV1–BV2. Add TV1–TV3 and WU-01. No semantic changes. Author checked linked case, procedures 2.0.0, registry, DEL-1 and decomposition on draft date. Author also checked [Readiness](../../04-agent-spec/Readiness.md) and [Revalidation](../../04-agent-spec/Revalidation.md). No mandatory LAB text missing. Changed rules require new BA and peer decisions. Changed base or profiles reopen TFO review and baseline. Changed tests reopen QA review and controls. Each requires a new binding and full independent review. A new head or target makes prior candidate proof stale. Repeat protected checks on the actual combination.
