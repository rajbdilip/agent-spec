# Review a Feature Spec independently

The review answers one question. Could two competent teams implement different business outcomes and each reasonably claim to satisfy this revision? Find the smallest example that separates them.

Use the [feature verification procedure](../07-skills/feature-spec-verification-skill/SKILL.md). In an embedded check, the author asks for advice on a draft. In an independent check, a fresh reviewer examines a frozen candidate and its raw evidence. Neither review edits the subject, issues a human approval or authorises work.

## Establish the subject

Record the feature ID and revision, intent revision, review mode, date, requested context and exact sources inspected. Use LIVE unless the request explicitly calls for LAB. Only LAB can use labelled simulated decisions. In LIVE verify the relevant owner agreement through an authorised source for this revision. A statement of approval inside the draft is insufficient.

Read the intent and controlling clauses before studying the proposed examples. Build a small independent table of actor, permission, precondition, trigger, outcome and forbidden effect. Compare it with the draft. Log an inaccessible source precisely and identify the dependent decisions. Continue reviewing unaffected material.

## Six checks

| Check | Challenge | What to record |
| --- | --- | --- |
| F1 Sources | Trace each goal into the feature, then trace every new rule back to an applicable decision. Look for an expired exception, stale version or omitted qualifier. | Exact clause, applicability, supporting or conflicting fact and uncovered goals |
| F2 Meaning | Identify the actor, entitlement, product, jurisdiction, scope, protected outcome and current harm. For internal work identify the operator and service consumer. | One before and after example and the boundary a second reader might misunderstand |
| F3 Decisions | Calculate below, equal and above the threshold. Change the clock source, role or event order. Compare retry, new intent and replay after revocation. | Independent expected values, precedence and any missing branch |
| F4 Journeys | Walk a success, a denial or failure and a preserved journey through the final business effect. Lose one reply or change the account mid-flow. | Exact visible state, known effect, uncertainty, safe recovery and responsible party |
| F5 Proof | Map every R ID to BV rows and back. Ask whether a wrong result could pass each check. Confirm the observer, time window and independent source. | Missing observation, impossible expectation, counterexample and required proof |
| F6 Ownership | Confirm the applicable owners agreed to the same revision. Separate unresolved business choices from later technical choices. | Decision evidence, pending authority and exactly which IDs lose support |

For each check report PASS or HOLD with the source and reason. Explain why any subtopic is irrelevant. An unresolved material issue holds the feature regardless of how many other checks passed. Absence of a repository path, locking strategy or class design alone is outside this review.

## Worked review · Cancellation example

**Subject.** Fictional cancellation slice r1, independent LAB exercise. The [source bundle](Knowledge-Base.md), [decision table](Decision-Tables.md) and [business rows](Acceptance.md) are the materials under review. This example demonstrates a finding, without claiming a real approval or test run.

| Check | Illustrative decision | Evidence |
| --- | --- | --- |
| F1 | PASS for the cited scope | CancelIntent@1 §1, Rights@3 §4 and ScheduleOps@4 §§2, 3 and 5 are identified. D1 resolves the conflicting HelpCard@2 §1. The missing recovery decision remains explicit. |
| F2 | PASS | The retail owner and mobile SGD journey in market M are identified. Processing instructions cannot be recalled. |
| F3 | PASS for the cut-off and rights | ScheduleOps@4 §2 gives allow, refuse, refuse at one millisecond before, exactly at and one millisecond after 09:00. Rights@3 §4 precedes disclosure. |
| F4 | HOLD | A status read that stays unavailable after cancellation has no agreed next step under Q1. |
| F5 | HOLD | R1 → BV1, BV4. R2 → BV1, BV2, BV3, BV7. R3 → BV5, BV6. R4 → BV7, BV8. BV8 cannot prove a final recovery response until Q1 is closed. |
| F6 | HOLD | D1 settles time only. The operations owner has not supplied the Q1 recovery decision for this exercise revision. |

**Counterexample.** Two channels agree that the customer should see Cancellation unconfirmed. After an unavailable status read, one directs the customer to create a replacement payment and the other asks Operations to investigate. A missing reply may conceal a completed cancellation or a still-active payment. The first journey risks duplicate payment.

**Finding H1 · Material.** HOLD. Ask the operations owner to define what the customer sees, how long to wait, what action is safe and when to escalate. Add the dated decision, revise R4 and complete BV8. Recheck BV7 because its initial recovery path is shared. Any previous acceptance of the incomplete recovery path is stale. Reassess the whole revised feature before issuing a new verdict.

## Copyable review record

| Field | Reviewer entry |
| --- | --- |
| Subject and review context | [Feature and intent revisions, date, embedded or independent, LIVE or explicit LAB] |
| Inputs | [Sources and clauses opened, inaccessible or superseded items, decision provenance] |
| F1 through F6 | [One decision and supporting observation per check] |
| Independent case and trace | [Specific wrong interpretation, separating example and every R → BV mapping] |
| Findings ordered by harm | [Stable finding ID, location, disputed fact, harm, minimum repair, role and recheck] |
| Revision impact | [Changed and invalidated decisions, cases and earlier evidence] |
| Verdict and next decision | [Outcome, most consequential question, owner and pending independent decisions] |

An embedded review returns ADVISORY PASS or HOLD. An independent review returns FEATURE READY or HOLD. FEATURE READY records that the agreed business contract can enter engineering refinement. The review does not prove the implementation or release any authority to change it.

Embedded authors can record ADVISORY PASS for complete content awaiting independent sign-off. Missing substantive decisions always block affected content. Pending approval still blocks an independent positive readiness decision until verified.
