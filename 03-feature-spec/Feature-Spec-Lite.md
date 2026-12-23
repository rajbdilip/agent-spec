# [Feature ID] · [One bounded outcome]

> Copy the six blocks below. The section numbers in parentheses map to the [full template](Feature-Spec.md). Use the full form if a change introduces new entitlements, financial effects, competing state changes or unresolved dependencies that need their own tables.

## Decision and reason (1–2)

[Revision, date, LIVE or explicitly requested LAB, source intent and intake verdict. Identify the business owner, BA and independent reviewer. Describe the observed problem, harm and measurable success. State the authoring status.]

## Boundary and example (3–6)

[Name the actor, eligibility, trigger, channel, current observation, target result and excluded paths. Work through one literal example. Identify what must remain unchanged.]

## Rules and journey (7–12)

**R1** [The precise changed outcome, trigger, data meaning and visible result.]

**R2** [What stays true for another state, a denied action or an exception, with a safe next step.]

[Add applicable rules. Describe the short flow including failures, repeats and any state changes. Give the reason if no state or data changes.]

## Dependencies and protections (13–15, 19)

[Name the relied-on service or source, what its response means, any service, accessibility, privacy and control obligations and who confirms them. State which assumptions remain open and their effect.]

## Acceptance and preservation (16–18)

[State the acceptance decision and protected outcome in one sentence. Define an isolated starting state, fixture data, time and observation window. Add rows until every rule has a business check.]

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| BV1 / R1 | [Exact actor, condition and action] | [Literal changed result] | [Plausible wrong outcome] | [Observer, independent comparison and artifact] |
| BV2 / R2 | [Preserved or denied case] | [Exact unchanged result] | [Regression] | [Observer, comparison and artifact] |

## Sources and decisions (20–21)

| Intent or source, version and clause | Applicable fact and owner | Rule and check | Question or decision and impact |
| --- | --- | --- | --- |
| [Exact reference and extract] | [Fact] | [R and BV IDs] | [Answer, authority and date or open ID] |

[State the version delta, advisory findings, outstanding approvals and any invalidated evidence. Record the independent review separately.]

---

## Worked example · A transfer list label

**LAB example only.** These are synthetic sources and proposed checks. This example ends before independent review.

**Decision and reason.** LBL-4 r1, 18 March 2027. Intent LBL-4-I r1 is READY FOR BA in this exercise. The retail history owner wants to prevent customers from reading “Sent” as a claim that a scheduled transfer has executed. The channel BA prepares the draft for an independent QA analyst. Target zero misleading labels in the three stated journeys. Status DRAFT FOR FEATURE REVIEW.

**Boundary and example.** In the English mobile history list, customer A owns S4, a scheduled SGD 12.00 transfer. Today the row reads “Sent”. It should read “Scheduled”. Completed payments, receipt detail, scheduling and all other languages are outside the edit. Existing access filtering continues to apply.

**R1** On an authorised history read, a scheduled transfer has the visible and spoken list label “Scheduled”. Preserve the reference and amount.

**R2** A completed transfer retains “Sent”. A customer cannot see another customer’s row. Reading the list never changes the source status.

**Dependencies and protections.** The history service supplies the existing status and authorised rows. This wording change adds no state transition, external request, retained field or timing obligation. The display must keep the current spoken reading order of reference, amount and status. An unavailable history retains its existing “History unavailable” message and Refresh action under R2.

**Acceptance.** Both the visual and spoken rendering must agree with the source status. Start each check from a fresh list and the stated source snapshot. Observe the complete render and one refresh. Use synthetic references only.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| BV1 / R1 R2 | A opens and refreshes history with only S4 scheduled | Both renders show and announce S4, SGD 12.00, Scheduled in that order | Sent or a changed source status | QA compares both trees to before and after history snapshots in `scheduled-review.txt` |
| BV2 / R2 | A owns completed C4 for SGD 12.00. B owns scheduled S4. A opens and refreshes | C4 alone, labelled Sent on both renders | S4, a changed label or status change | QA compares the visible and spoken rows to both ownership records and before and after statuses in `retained-review.txt` |
| BV3 / R2 | History is unavailable on open and available with C4 on Refresh | History unavailable with Refresh, then C4 labelled Sent | Fabricated scheduled row or stale error | QA compares the two screens and unchanged source state in `recovery-review.txt` |

**Sources and decisions.** The history owner’s simulated decision LBL-4-I r1 §1 of 18 March 2027 assigns the Scheduled wording to R1 and BV1. History Guide@2 §5 preserves the completed label, ownership filter, read-only behaviour and unavailable recovery under R2 and BV1–BV3. The exercise guidance applies to this English list only. First draft, no open policy choices or prior evidence. Advisory review added BV3 after identifying a missing outage case. Independent review remains pending.
