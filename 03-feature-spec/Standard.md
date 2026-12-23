# Feature Spec standard

A Feature Spec records the business decisions an Engineer must preserve. Someone who did not attend discovery should be able to decide what happens to a specific customer, identify who authorised it and explain how to catch a wrong result.

## Choose the form

| Situation | Use | What deserves the space |
| --- | --- | --- |
| A bounded correction with one authority and unchanged side effects | [Lite](Feature-Spec-Lite.md) | Before and after example, exclusion, failure and preserved case |
| New behaviour, money movement, access changes, competing policies or uncertain outcomes | [Full template](Feature-Spec.md) | Permissions, state, timing, conflicts, failures and independent proof |
| Several products share a decision | One reviewed business contract with a scoped table | Identify which rows each consumer inherits, applicable versions and the cross-channel check |
| Internal improvement or upgrade | Whichever form fits the consequences | Name the service owner and consumer, invariant, baseline, adverse operating condition and measurable target |

A small change can carry a large risk. Changing one comparison at a payment cut-off deserves the full boundary analysis. An existing document can provide all 21 topics in a different layout. Supply a short cross-reference for grouped topics and explain exclusions. Avoid maintaining parallel versions of the same rule.

## Ownership and decisions

| Role | Responsible for | Boundary |
| --- | --- | --- |
| Sponsor or authorised business owner | Intended outcome, applicability, competing policy choices and accepted risk | A proposed rule remains open until its authority is established |
| Business Analyst (BA) | Source reconciliation, wording, examples, traceability and revisions | Cannot infer an approval from an old ticket or a successful trial |
| Independent reviewer and QA | Challenge the business meaning, observers and counterexamples | A review of examples establishes whether they can test a decision. Results come later. |
| Engineer and Technical Feature Owner (TFO) | Feasibility, design choices, technical safeguards and implementation checks | Return any change to the customer or operator outcome for a business decision |

A story is useful when it clarifies the need. A second story that simply paraphrases this contract creates another place for the rule to diverge.

## Minimum contract

1. Pin the intent and the applicable parts of each source. Record the actor, problem, harm, current and target examples, exclusions, authority and decision date.
2. Give every testable obligation a stable rule ID such as **R1**. Include preserved behaviour, material performance and protection obligations. State the condition, decision instant, units, allowed result and what must never happen.
3. For every rule supply one or more **BV** business verification rows. Use the same ID where the same proof is referenced again. One row can cover multiple rules if it proves a separate fact for each. Include a positive case, an adverse or denied path and a preserved path across the contract.
4. Expose unknowns and conflicting evidence. Keep an affected BV row blocked until its owner settles the business answer. A missing engineering design choice alone does not hold a business decision.
5. Freeze the revision and source set. The next document uses these exact R and BV IDs. When several features use R1, identify the feature and revision alongside the local ID.

## Review route

| Point | Permitted outcome | Meaning |
| --- | --- | --- |
| Intake | READY FOR BA or HOLD | Start analysis when the outcome, owner, scope, actor and risk are identifiable. Carry unresolved policy into discovery. |
| [Generation](../07-skills/feature-spec-generation-skill/SKILL.md) | DRAFT FOR FEATURE REVIEW or HOLD | The BA has assembled the supported contract. Material gaps remain visible. |
| Embedded content check | ADVISORY PASS or HOLD | The author can prepare a revision for review. List independent decisions still needed. |
| [Independent verification](../07-skills/feature-spec-verification-skill/SKILL.md) | FEATURE READY or HOLD | The exact business revision and its supporting decisions are fit for engineering refinement, or named gaps prevent that handoff. |

Use LIVE unless an exercise is explicitly requested. Label every simulated decision in LAB. An independent review verifies the applicable owners’ agreement. It cannot create it. No verdict here grants repository access, implementation, publication, merge or release rights.

## Revision discipline

Keep the ID when the same obligation changes, annotate its before and after meaning and advance the feature revision. For a split, record the retired ID and both successors. Never reuse a retired ID for a new obligation. Keep the original intent intact. A changed source warrants checking applicability even if the feature text did not change.

Suppose a cancellation deadline moves from 09:00 to 08:30. Mark the affected cut-off rule, its examples, the customer-facing explanation and any evidence calculated from the old time for review. Recheck references to the old deadline in adverse paths and downstream plans. Record the unaffected ownership rule and why it stands. A fresh verdict applies to the complete revised subject.

## Working references

Use [Authoring](Authoring.md) to develop a first draft, [Knowledge Base](Knowledge-Base.md) to resolve authority, [Decision Tables](Decision-Tables.md) for combinations and [Acceptance](Acceptance.md) for observable outcomes. [Verification](Verification.md) provides a review form. [Domains](Domains.md) offers targeted questions for different types of change.
