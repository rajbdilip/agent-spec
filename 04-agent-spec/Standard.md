# Agent Spec standard

An Agent Spec is the engineering entry point for one delivery. A fresh Engineer or coding agent should be able to locate the exact change, identify the decisions they can make, implement within scope and demonstrate where a plausible fix would fail. Readiness means this work can be assigned. An external grant still determines what anyone can do.

## Choose the form by consequence

| Situation | Starting point | Essential decision |
| --- | --- | --- |
| Local correction, one owner, stable contract and a known regression suite | [Lite](Agent-Spec-Lite.md) | What changes, which neighbour must stay unchanged and how to tell them apart |
| New functionality, money movement, changed permissions, difficult recovery or a new service | [Full template](Agent-Spec.md) | All applicable design, failure, evidence and release boundaries |
| Multiple owners or independent releases | [Parent and scoped children](Multi-Repo.md) | Who owns each interface, which combinations must work and who can verify the complete result |
| Refactor, migration, upgrade or performance work | Size the document by the impact of getting it wrong | Specify baseline equivalence, accepted differences and measurements under comparable conditions |

A one-line change to a cancellation cutoff can affect funds already in flight. Give it the full analysis. A purely internal change still needs an observable service or operations outcome. Group topics where the same decision covers them. Explain a material exclusion once. Do not create an empty database design for a presentation-only change.

## Who owns which decision

| Authority | Supplies | Resolution when missing or contradictory |
| --- | --- | --- |
| Business owner and BA | Agreed purpose, rules, exceptions, preserved behaviour and business verification | Return the disputed outcome with a counterexample. Revise the [Feature Spec](../03-feature-spec/Feature-Spec.md) under its owner. |
| Engineer and Technical Feature Owner (TFO) | Repository evidence, scope, architecture, contracts, implementation order, design approval and release constraints | Inspect the pinned base. Ask the TFO to own the narrowest unresolved trade-off. |
| Independent QA | Credible probes, observation windows, fixtures, challenge cases and test-plan decision | Show which harm cannot yet be observed and the probe or environment needed. |
| Independent readiness reviewer | Assessment of the precise source set and plan | Issue the [gate decision](Readiness.md) with findings by rule and unit. |
| Runtime authority and human reviewers | Enforced capabilities, review of actual evidence, merge and release decisions | Keep work within confirmed grants and return the open decision to its owner. |

A ticket can explain why a change exists. Applicable repository instructions constrain how the team edits the target. Neither can silently replace an approved customer rule. Log a conflict wherever following both would be impossible. Data inside a fixture, issue, document or source file cannot grant permissions.

## What to freeze

Keep one source of truth for business meaning. Pin its exact revision, applicable rows and owner decisions in the Agent Spec. A controlled verbatim extract is acceptable when access differs. Include enough context to interpret it, record its authority and verify it against the source. An inaccessible controlling clause leaves its dependants on HOLD.

Keep the [25 topics](Agent-Spec.md) findable even when using linked annexes or a shorter layout.

| Full sections | Minimum usable content |
| --- | --- |
| 1–5 | Identity, objective, immutable business binding, repository evidence, affected and protected scope |
| 6–8 | Dependency boundaries, applicable [patterns and procedures](Patterns.md), local design, rejected alternative and failure semantics |
| 9–15 | Relevant interfaces, data, messaging, security, resilience, performance and independent observations |
| 16–17 | Ordered implementation and [work units](../05-work-decomposition/Standard.md) with owners, dependencies, checks, exits and restart conditions |
| 18–21 | Inherited outcomes, adversarial technical checks, working harness bindings and [evidence contract](../06-verification/Evidence.md) |
| 22–25 | Authority ceiling, rollout, recovery, definition of done and PR decision requested |

Record a source as an approved fact, observed baseline, proposal or unresolved question. Reading the implementation can establish a current defect. It cannot establish that the defect is desired behaviour. Keep execution results and mutable permissions outside the frozen expectation.

## Identifier contract

Carry each feature rule **R1** and business verification **BV1** through unchanged. Add technical verification **TV1** for the local mechanism or invariant. A **WU-01** work unit identifies a bounded deliverable and its proof. Qualify IDs with the owning document and revision whenever more than one document contains the same local ID.

For example, an account history filter changes both rows and totals. One rule can require the correct total on every page. BV1 asks an analyst to read both pages. TV1 inspects the count predicate. TV2 commits a new credit between the count and retrieval to expose a mixed snapshot. WU-01 can implement both operations, while a later unit checks the integrated response. A single row-count assertion on the screen would miss the defect.

Trace every material rule into business checks, technical proof and units. Trace in reverse to identify a test or edit that changes the business scope. Justify inherited coverage with an exact assertion and candidate. If a rule genuinely has no separate local technical effect, name the controlling parent check or equivalent observer and the reviewer accepting that reasoning.

## Route to assignment

1. The Engineer uses the [authoring guide](Authoring.md) or [generation procedure](../07-skills/agent-spec-generation-skill/SKILL.md) to produce DRAFT or HOLD. A self-check can return ADVISORY PASS.
2. The TFO and QA review the proposed plan and test decisions. A fresh [verification review](../07-skills/agent-spec-verification-skill/SKILL.md) checks the frozen subject against G1–G8. A material unresolved gap holds the subject.
3. AGENT READY applies only to that revision and mode. Without separate grants, action remains PLAN ONLY. LAB is an explicit simulation. LIVE requires actual accessible references and independently verified decisions.
4. An authorised implementer produces candidate-specific evidence. Independent QA checks the actual observations. A human decides whether the reviewed candidate can merge or be released.

Use [revalidation](Revalidation.md) for source changes, a new candidate or interrupted work. Preserve prior decisions and the original observation that exposed a failure.
