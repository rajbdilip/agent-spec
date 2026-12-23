# How to write a check that can prove a change

**Definition of done for one rule** · A reviewer can tell what was attempted, what should have happened, what actually happened, what must have been absent, who observed it and which exact candidate the observation concerns. If any consequential part is unknown, record the gap.

[Reusable rows](../04-agent-spec/Agent-Spec.md) · [Independent readiness review](Review.md) · [Evidence record](Evidence.md) · [Full payment example](../08-examples/PAY-102/Agent-Spec.md)

## Separate the questions

| Decision | Inputs | Decision maker | Passing answer |
|---|---|---|---|
| Is the story sufficiently precise? | Intent, policy and examples | BA with business decision owner | A decision for each material business ambiguity |
| Can an agent implement and challenge this revision? | Spec, approved plan, tests and pinned dependencies | Independent readiness reviewer | Every material outcome has both a design and a credible way to falsify it |
| Did this particular change work? | Code, immutable run results, independent checks | Engineer and QA in separate roles | Current observations meet the frozen expectations |
| Should it merge? | Evidence summary, diff, residual risk and target state | Human reviewer with authority | Acceptable consequences and all required controls satisfied |

A positive answer at one stage does not answer the next. A missing runtime grant constrains action even if the input is ready. A screenshot may be appropriate evidence of a screen but cannot establish a committed database fact.

## Author a row backwards from the harm

Consider a payment that was posted twice. A writer can trivially return the first receipt again while producing a second payment. Start by naming the independent source that would expose this.

| Element | Weak request | Executable expectation for PAY-102 |
|---|---|---|
| Identity | “Retry same payment” | Tenant T, payer A, UUID K, S1 to B7, 12,500 SGD cents. Vary only whitespace and field order. |
| Initial state | “Fresh account” | Zero matching receipts, transfers or events. Two isolated replicas share one MariaDB primary. |
| Action | “Try concurrency” | Hold both after access checks before claim, release together. Reverse first arrival across 100 fresh runs. |
| Business fact | “Success” | One admission totalling SGD 125.00 and the same receipt for both callers. No representation of settlement. |
| Technical fact | “No duplicates” | Per pair one 201 and one 200. Join the receipt, transfer and event. Each table delta equals one. Also scan for unjoined rows. |
| Observer | “Validate response” | Read committed data through a separate connection and reconcile the staff journal against the request fixture. |
| Negative control | “All green” | Add an orphan transfer in a disposable copy while leaving both replies unchanged. The observer must fail. |
| Evidence | “Attach logs” | Keep a redacted run-by-run report identifying candidate, fixture, timings, expected and actual values and the retained control failure. |

The barrier makes a failure reachable. Repetition exercises scheduling variation. Neither proves every possible interleaving. The TFO still reviews the uniqueness constraint and transaction boundary. Reviewers should reject a claim of mathematical certainty from a finite race test.

## Business checklist · BA with QA

- [ ] Name the person, entitlement, relevant account or product and starting state. Include an actor who lacks access.
- [ ] Specify the exact outcome, currency, units, rounding, deadline, local clock and visibility where they apply. Test the equality case as well as both sides.
- [ ] Give a negative case and the precise outcome that must be absent. Include an independent way to count or observe it.
- [ ] State what happens after interruption, duplicate, competing action or a late result. Distinguish unknown from refused and accepted from settled.
- [ ] Preserve previously valid behaviour outside scope. Show a second legitimate action that an overbroad guard would suppress.
- [ ] Ask how a customer or staff member would tell that the change worked if the primary screen were misleading.

## Technical checklist · Engineer with QA

- [ ] Identify affected endpoints, table constraints, event schema, permission boundary, callers and old versions. Probe the contract with exact values and malformed input.
- [ ] Exercise required state transitions and one forbidden transition. Include failure immediately before and after irreversible effects. Check recovery and idempotency.
- [ ] Verify fault detection with a failing baseline, deliberately bad fixture or approved perturbation. Distinguish a product assertion failure from a missing environment.
- [ ] Capture all relevant side effects over a defined window. Drain asynchronous work. A zero count needs a positive control and an observer capable of seeing the harm.
- [ ] Bind project-approved operations for compile, lint, security, unit, integration, contract and regression checks. Confirm expected tests were selected and inspect the results. Record setup, seed version, cleanup and owner.
- [ ] Separate author checks from protected integration and independent QA. Verify real dependencies for claims mocks cannot establish.
- [ ] For thresholds specify data distribution, rate and concurrency, warm-up, window, percentile, resource allocation and permitted error fraction. A lower latency with more failed requests is a regression.
- [ ] Pin all candidates including the merge target. Record known environmental differences. Repeat affected observations after a change. Account for rollback, previously committed records and reconciliation.

Only include applicable checks in the assignment. Record the reason for excluding a material category. A payment display fix has no new transaction boundary but still needs a check that reading it causes no posting.

## Translate a checklist into repository operations

A logical ID does not select a real test. Here is a **fictional worked registry entry** showing what the service team supplies in live use. These names are illustrative. The kit contains no target application or application test runner. The [optional evidence comparison](../07-skills/delivery-evidence-review-skill/references/Evidence-inputs.md) inspects supplied test records only.

| Field | Binding for TV1 |
|---|---|
| Operation owner and binding | Payments team, registry release 18, operation RetryRaceIT in the approved integration suite, test method simultaneousReplay |
| Prerequisites | Checkout at approved base, integration profile, two isolated app instances, same disposable primary, broker spy, no external egress |
| Preparation | Restore dataset RaceEmpty@2, fix clock and verify no orphan rows. Prove the observer detects a known orphan in a separate copy. |
| Run | Select that method using the existing test runner. Wait for barrier readiness from each replica. Release and record the pair. Fail on missing participant. |
| Required output | One selected test, zero skips, 100 pair observations. For each check both responses, join, orphan count, event type and time bounds. Persist all pairs, including failures. |
| Cross-check | QA independently reads the primary and keyed journal. A CI pass with fewer than 100 observations remains incomplete. |
| Reset | Capture evidence, release barrier, dispose of database and broker namespace. On timeout mark BLOCKED and quarantine the fixture. |

If a test does not exist, specify the new test, allowed location and approved suite that will execute it. If the environment cannot simulate the claimed failure, request a fixture or a different proof before implementation. Do not fabricate a command from a ticket. Teams can supply approved exact invocations in their own trusted operation registry.

## Domain-specific evidence choices

| Situation | Outcome to prove | Probe and adversarial case | Review focus |
|---|---|---|---|
| Payments | One admitted amount for one identity | Compare journal, receipt and distinct event identity after timeouts and retry. Hide a second transfer behind the same receipt. | Atomicity and money already in flight |
| Channel | Only the active customer sees current information | Switch account before a delayed response returns. Record screen and session state. Inspect accessibility and telemetry. | Residual leakage and misleading copy |
| Core ledger | Balances reconcile per currency and business date | Compare opening plus signed postings to closing. Inject offsetting errors across accounts so an aggregate-only check would pass. | Reversals, posting date and reconciliation granularity |
| Integration | A lost acknowledgement does not create a new instruction | Suppress acknowledgement, redeliver and observe business identity in downstream journal. | Duplicate versus unknown, query before replay |
| Data migration | All intended rows survive with unchanged ownership | Compare key sets, per-currency totals and record contents at one watermark. Substitute a duplicate key for a missing key. | Writes during cutover and rollback boundary |
| Refactor or platform change | Same decisions under new code or runtime | Run a frozen corpus against both builds. Review deliberate differences and exercise old/new peers. | Semantics, dependency drift, contingency |
| Performance | More throughput without sacrificing correctness | Replay identical skew and requests. Check latency plus exact returned IDs and concurrent writer delay. | Data representativeness and hidden errors |

## Result policy

A report with exit status zero and no selected tests is NOT RUN. An inaccessible result is BLOCKED. A passing report on an older head is STALE. A credible contradictory observation is FAIL even if a different assertion passed. PASS requires the full predicate and current trustworthy observation. Report multiple reasons when they coexist. No average, confidence score or manual tick cancels a material failure.

**A useful reviewer brief** · “HOLD. Candidate M8 shows two journal records totalling SGD 250.00 for one SGD 125.00 submission. BV1 failed. TV1 refers to M7. TV2 selected zero tests. TV3 evidence is inaccessible. Examine the receipt and transfer transaction boundary. Preserve the failure and rerun against one corrected candidate.” See [the underlying exercise](../09-evaluations/Evidence-case.md).

**Revalidation** · Changing a business limit invalidates the dependent boundary cases, examples, implementation decisions and evidence. A new head requires current candidate evidence. A changed target requires re-evaluating the tested merge result. Editorial clarification can keep the prior semantic decision only when the owner records why meaning is unchanged. Keep history and link the replacement. Never edit the original expectation to fit a failing implementation.
