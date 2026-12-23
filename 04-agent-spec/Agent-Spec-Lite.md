# [Change ID] · [One bounded correction]

Use this compact form for a small, understood change. Replace the prompts. The section numbers below identify the equivalent topics in the [full template](Agent-Spec.md). Expand if the change affects permissions, irreversible writes, uncertain outcomes, cross-repository coordination or an unresolved interface. Keep the same [readiness gates](Readiness.md).

## Decision and scope · 1–5

| Field | Fill in |
| --- | --- |
| Subject | [revision, supersedes, mode, DRAFT or HOLD, size, risk and reason] |
| Owners | [business or service owner, BA, Engineer, TFO, independent QA, human reviewer and release owner] |
| Binding | [exact feature revision and approved source clauses, owner and FEATURE READY references, plan and test decision records, open decisions] |
| Goal | [observed example at base → required example, success measure and harm] |
| Base and scope | [repo and commit, current call path, allowed production and test paths, protected paths and behaviours, intended PR target] |

## Engineering decision · 6–15

[Pin effective AGENTS.md scopes, applicable pattern, skill and interface. State the smallest change and why the obvious shortcut fails. Give literal inputs and outputs. Explain data, event, access, failure, latency and privacy effects, including which remain unchanged and how to verify that. Note conflicts or missing sources.]

## Plan and unit · 16–17

**WU-01 · [owner and deliverable]**  
[No predecessors or named dependencies. Pin inputs and paths. Characterize the protected neighbour, reproduce the failure, make the change and verify the combined result. Map R1, BV1 and TV1 plus all additional IDs. Name the approved procedure, exit test and evidence location. Give a specific stop condition and a checkpoint that allows another writer to revalidate the base, diff and remaining work.]

Use the [unit record](../05-work-decomposition/Unit.md) when the assignment needs another independently verified step.

## Acceptance and technical proof · 18–19

[Keep original R and BV identifiers and acceptance decisions. Supply exact isolated starting data, clock and observation window. Add rows as needed for the adverse and preserved cases.]

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| BV1 / R1 | [actor and reproduction] | [observable change] | [customer harm] | [independent observer and artifact] |
| TV1 / R1 | [technical counterexample] | [exact assertion] | [bad fix] | [probe and artifact] |

[Identify a deliberate fault that must fail one named assertion. A control that stays green blocks reliance on that check.]

## Execution, evidence and authority · 20–22

[Bind each ID to the exact approved selector or a named test addition under a registered suite. Specify prerequisites, setup, reset, expected selection, first failing observation, protected-neighbour result, rerun, regression, build, scans, protected checks and independent QA. Define the [evidence record](../06-verification/Evidence.md) with candidate, fixture, raw redacted observations, provenance, digest and reviewer.]

[Default PLAN ONLY. Identify the separate assignment needed for each action, workspace and branch, expiry, limits, remote-state check and stop conditions. Escalate if a second owner or wider edit is needed.]

## Release and review · 23–25

[Owner, rollout step, stop threshold and window, recovery action and verification. State which effects survive rollback. Define done for the current candidate and required independent gates. Draft the PR summary with exact scope, evidence, residual risk and human decision. Keep publication and merge decisions separate.]

## Example of the right scale

**Too vague** · “Fix the typo everywhere. Run the tests.”

**Bounded** · “On the English receipt detail only, replace ‘Benificiary’ with ‘Beneficiary’. Preserve the name, masked account and row order. Compare the visible and accessibility labels on the same synthetic receipt. Preserve the original export bytes. Stop if the label key is shared with exports.”

This fragment illustrates scope. A complete Lite assignment still needs the actual source pins, decisions, operation bindings, release owner and evidence plan above.
