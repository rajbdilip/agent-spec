# [Feature ID] · [Outcome in the actor’s words]

> Copy this file for a feature with several decisions or a material risk. Replace bracketed text and add rows as needed. Give a reason for any topic that does not apply. Keep unresolved choices visible. Remove this note and the writing prompts before review.

## 1. Metadata

| Field | Value |
| --- | --- |
| Feature, revision, date and mode | [Stable ID, revision, date, LIVE or explicitly requested LAB] |
| Source intent | [ID, exact revision, location or attached extract, intake review and findings carried forward] |
| Business authority and author | [Who can decide the outcome, who prepared this version] |
| Reviewers | [Independent reviewer, business operations or QA observer, other decision owners as applicable] |
| Status | [HOLD or DRAFT FOR FEATURE REVIEW during authoring. Record the independent verdict separately.] |
| Change and risk | [Change type, people or services affected, impact of an incorrect decision and ability to recover] |
| Revision delta | [Previous revision, added or changed IDs, retired IDs, evidence requiring review] |

## 2. Business context

[Who has the problem, when it arises, an observed example and the harm. State the intended outcome in one sentence. Include any useful story here.]

| Measure | Current observation and source | Target, denominator and period | Who confirms |
| --- | --- | --- | --- |
| [Outcome] | [Value or explicitly unknown] | [Threshold and applicable population] | [Role and business record] |

## 3. Scope

| Dimension | Included | Excluded and why | Must remain unchanged |
| --- | --- | --- | --- |
| [Product, market, channel, population or process] | [Exact boundary] | [Adjacent work] | [Protected behaviour and R ID] |

## 4. Actors and entitlements

| Actor | Authority and ownership required | When checked | Permitted action | Denied or revoked outcome |
| --- | --- | --- | --- | --- |
| [Customer, operator or service] | [Role, account, organisation and delegation] | [At which business event] | [Action and visible data] | [Visible result and forbidden disclosure, R ID] |

[Explain overlapping roles, maker and checker conflicts, changes of account or organisation, and any approved exceptions.]

## 5. Current behaviour

[Describe the observed journey with the smallest reproducible example. Identify its source, date and limits. Separate a reported defect from established behaviour. If this is new, name the existing alternative or absence of service.]

## 6. Target behaviour

[Retell that example after the change. Include what the actor can observe, what happens downstream, when the outcome becomes final and what remains unchanged. Name the worst plausible false success.]

## 7. Functional requirements

| Capability | Trigger and preconditions | Observable deliverable | Governing rules |
| --- | --- | --- | --- |
| [Verb and object] | [Who starts it and in what state] | [What changes or remains available] | R1 |

[Give each distinct capability a row. Keep policy wording in section 8 and refer to its IDs from all other sections.]

## 8. Business rules

> For the optional field check, use one bold rule ID per line and the five-column business verification table. See [supported layouts](../07-skills/Verification-scripts.md).

**R1** [When the named actor takes an action under specified conditions, state the exact outcome, boundary, priority over competing rules and prohibited effect.]

**R2** [State one independently reviewable exception, invariant or preserved behaviour. Add stable IDs for further obligations.]

| Decision case | Material conditions with units | Applied rule and precedence | Outcome | Example |
| --- | --- | --- | --- | --- |
| [Case] | [Include equality or absent value where relevant] | [R IDs] | [One unambiguous decision] | [Literal inputs and result] |

## 9. Process flows

| Step | Actor and starting condition | Action or event | Visible outcome and next step | Rule |
| --- | --- | --- | --- | --- |
| [1] | [Actor and state] | [Trigger] | [Result and next step or end] | [R ID] |
| [1a] | [Alternative condition] | [Denial, interruption or exception] | [Safe next action, escalation or end] | [R ID] |

[Include a successful journey, a failure or denial and a preserved path. State which party takes over at each handoff.]

## 10. State transitions

| Prior state | Event and decision instant | Allowed next state | Forbidden transition or effect | Rule |
| --- | --- | --- | --- | --- |
| [Business state] | [Trigger, conditions and competing event order] | [New state or no change] | [What cannot follow] | [R ID] |

[Distinguish the underlying state from what the customer knows. Specify repeats, late events and terminal states.]

## 11. Data

| Business term | Meaning and authority | Valid values, units and precision | Missing or invalid value | Visibility and lifetime |
| --- | --- | --- | --- | --- |
| [Term] | [Business owner and source] | [Range, scale, time zone, rounding and exact example] | [Consequence, R ID] | [Roles, masking and retention decision] |

[Show how two similar requests are recognised as the same business instruction or two separate intentions, if relevant.]

## 12. Exceptions

| Condition | Known effect or remaining uncertainty | What the actor sees | Safe next action and owner | Rule |
| --- | --- | --- | --- | --- |
| [Denial, bad input, timeout, partial result or duplicate] | [Whether anything took effect] | [Message or outcome] | [Retry, check, wait or escalate and when] | [R ID] |

## 13. Integration expectations

| Party or business service | Information exchanged and timing | What its reply establishes | Missing, late or repeated reply | Rule |
| --- | --- | --- | --- | --- |
| [Authority or consumer] | [Required business facts and freshness] | [Acceptance, confirmation or finality] | [Visible effect, responsibility and recovery] | [R ID] |

[Identify consumers whose existing expectations must survive the change. Leave transport and internal design to engineering.]

## 14. Business non-functional expectations

| Experience or service condition | Population, load or accessibility context | Required outcome and measurement window | Observer | Rule |
| --- | --- | --- | --- | --- |
| [Responsiveness, continuity, accessibility or recovery] | [Who and under what conditions] | [Measurable target or exact observable behaviour] | [Independent source] | [R ID] |

[Flag requested targets awaiting a decision. Preserve applicable service commitments by exact reference.]

## 15. Security and regulatory obligations

| Obligation and authority | Applicability | Required or forbidden behaviour | Review owner and proof | Rule |
| --- | --- | --- | --- | --- |
| [Approved policy, version and clause] | [Market, product, data and effective dates] | [Access, privacy, audit, retention or consent outcome] | [Authorised role and redacted record] | [R ID] |

[Identify unresolved applicability questions. Keep personal records, secrets and live account details out of this file.]

## 16. Acceptance criteria

| Rule | Condition and action | Agreed outcome and invariant | Business checks |
| --- | --- | --- | --- |
| R1 | [Concrete situation] | [Observable success and unacceptable result] | BV1 |
| R2 | [Preserved or adverse situation] | [Exact required behaviour] | BV2 |

[Give the owner a clear decision for each rule. Section 17 defines how someone independent can challenge it.]

## 17. Business verification checklist

[Define synthetic starting records, permissions, time zone and clock, initial counts, reset rules and observation window. Each case starts fresh unless it explicitly continues a sequence. Identify the independent observer and its positive control.]

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| BV1 / R1 | [Actor, starting facts, exact action and time] | [Literal text, count, amount or new state] | [Specific incorrect effect through a stated point] | [Observer, independent comparison and named redacted artifact] |
| BV2 / R2 | [Counterexample or preserved case] | [Expected unchanged fact or denial] | [Damage to detect] | [Observer, comparison and named redacted artifact] |

[Add a row for each material boundary and failure. If a decision is open, label its affected row BLOCKED with the question ID. Record actual results separately.]

## 18. Regressions

| Existing promise and source | Risk introduced by this change | Exact preserved result | Rule and check |
| --- | --- | --- | --- |
| [Existing journey] | [Plausible regression] | [Observable value or count] | [R and BV IDs] |

## 19. Assumptions and dependencies

| Dependency or assumption | Confirmed fact or unresolved claim | Source or person who can confirm | If false or unavailable | Affected IDs |
| --- | --- | --- | --- | --- |
| [External decision, calendar, capability or evidence access] | [Status and validity window] | [Reference or owner] | [Fallback if agreed, otherwise HOLD] | [R and BV IDs] |

## 20. Traceability

| Source ID, title, version and exact clause | Relevant fact and authority | Applicability or superseded clause | Rule | Checks |
| --- | --- | --- | --- | --- |
| [Intent or approved extract with retrievable location] | [Short factual extract and owner] | [Product, market, date and exclusions] | R1 | BV1 |
| [Preserved obligation or decision record] | [Fact and owner] | [Applicable context] | R2 | BV2 |

[Map intent goals in both directions. Explain any intentionally deferred goal. Record source changes and their effects even when the feature wording stays the same.]

## 21. Open questions and decisions

| ID | Competing readings and consequence | Decision owner | Status and answer with dated authority | Blocked or revised IDs |
| --- | --- | --- | --- | --- |
| Q1 | [Smallest unresolved choice and concrete example] | [Role] | [Open or decided, evidence of the decision for this revision] | [R, BV and any earlier decision] |

[Order unresolved questions by harm. If none remain, state that explicitly and retain resolved decisions. Record advisory findings, repairs and pending independent review separately from owner decisions. Attach the frozen source set and exact revision for review.]
