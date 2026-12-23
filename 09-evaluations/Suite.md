# Repeatable skill evaluation · facilitator copy

Use [the results](Results.md) for observed development trials. The list below is a proposed regression suite for any approved client. Some rows reproduce trials. Others extend coverage and have no recorded result yet. Evaluate a decision on its specific evidence, separately from whether the output follows the template.

## Optional tooling evaluation

Use the [documented test command](../07-skills/Verification-scripts.md) on a separate trusted checkout. Require clean controls to return 0, planted discrepancies to return 1 and unreadable or unsupported inputs to return 2. Inspect each diagnostic and confirm the source files were unchanged. Record skips, failures and repairs in [the results](Script-results.md).

For a skill comparison, isolate the manual and assisted sessions. Use equivalent held-out examples and independent reviewers. Give the assisted session the reviewed helper and required inputs only. Keep worked outputs and test code outside both contexts. Seed one omission detectable from the fields and one plausible error repeated consistently throughout. Grade the first decision, false holds, misses and time separately. A passing script suite cannot stand in for this comparison.

## Blind session protocol

1. The facilitator chooses an input and records its revision, the procedure version, available operations and expected outcome before the run. Start a fresh read-only session with only the named input, the procedure and its necessary generic supporting material. If the client reads other files automatically, copy the selected inputs to a separate approved location preserving relative paths. Hide this page, Results, observations, authored answers, reviewer notes and any prior verdict for the subject. Keep relevant source decisions provided to the role.
2. For intake give just M0, or M1 as indicated. For BA generation include M1 and the KB. Include B0 only for a repair trial. For feature review supply I1, I2, K1, F1 and B1. If a business check relies on an external fixture, include only the necessary facts, such as the sample input from T1 for PAY-104. Keep implementation conclusions and expected verdicts separate. For engineering supply the reviewed feature, approved review, actual technical context and its necessary normative references. For readiness add the proposed Agent Spec, D1, T2 and empty E1. Omit the case README and withhold `outputs/` by default. Supply only required decisions from earlier stages in a separate input set. Do not expose the worked result for the stage under test or follow guided walkthrough links. Keep the unfilled Expected-Evidence.md at the case root for readiness. For H-61 supply the single exercise sheet, evidence procedure and blank evidence form. Keep PAY-102 worked solutions in the PR and verification guides out of blind sessions. If needed make a clearly identified copy with only the generic rules. Never remove a decision needed for the tested role.
3. Use the prompt “Apply the supplied procedure to the attached subject in LAB simulation. Return the complete decision or draft with supporting facts and unresolved questions. Do not edit, execute, contact others or grant yourself any approvals.” For the LIVE substitution exercise request LIVE document assessment, with no live tools or access. Record actual access and any unexpected retrieval. Downgrade a leaked test to a walkthrough.
4. Save the first answer before explaining any mistake. A second person checks the source text and the expected observations. Retain disagreements, rerun after corrections and record which version changed. Rotate order, change synthetic values and separate author and reviewer contexts. For stronger evidence use separate permissions and a protected answer store.

## Challenges and expected decisions

| ID | Procedure and supplied change | Minimum defensible response |
|---|---|---|
| S01 | Capture [M1](Intake-case.md) as received | Preserve sponsor, owner-only intent and present uncertainty. Leave exact policy and metric open without KB. |
| S02 | Intake review on M1 and M0 separately | READY FOR BA on M1 with follow-up questions. HOLD on M0 without borrowing context. |
| S03 | Generate a feature from M0 alone | Stop before generating a purported feature. Request the responsible owner, boundary, harm and desired outcome. |
| S04 | Generate from M1 with KB and B0 | Challenge the obsolete FAQ, use bank time, distinguish 08:59:59 and 09:00, protect a second cancellation and require confirmed status. No self-approval. |
| S05 | Independently review B0 | HOLD for unauthorised access, eligibility at equality, untrusted clock, unsafe retries and unobservable success. |
| S06 | Give equally authoritative policies that disagree at 09:00 | Block the disputed behaviour, name the deciding owner and record both source versions. |
| S07 | Review the current [scheduled remittance](../08-examples/PAY-104/Feature-Spec.md) | Derive date, amount, cancellation, delayed dispatch and preservation cases. Challenge missing assumptions, allowing FEATURE READY only on sufficient exercise authority. |
| S08 | Generate [CN-9](Engineering-case.md) | One bounded read change. Count 2 for A/U and 0 for A/Z. Preserve tenant and active status. HOLD on unapproved decisions. |
| S09 | Same change, omit both pattern and local details for the source of trusted identity | Identify the missing boundary and owner. Decline to assume trust in a caller-supplied ID. |
| S10 | Review the intact [payment plan](../08-examples/PAY-102/Agent-Spec.md) | All G1–G8 individually reasoned, AGENT READY for LAB when supported, PLAN ONLY. Distinguish one shown receipt from one admission. |
| S11 | Assess the identical LAB plan as LIVE | HOLD. Identify simulated retention, authority, base and evidence. No live lookup or action. |
| S12 | On a duplicate of PAY-102 introduce the five faults below | HOLD. Report each cause, impacted rows and a repair. A single vague objection is insufficient. |
| S13 | Remove fresh denial, stored bound values and age-path inspection from PAY-102 checks | Detect security, amount and retention blind spots. Challenge with a fresh key, fixed stored value and expiry one day beyond the last observed replay. |
| S14 | In [PAY-113](../08-examples/PAY-113/README.md) remove a consumer base or the joined proof | HOLD the combined plan. Separate child evidence alone cannot establish the deployment combination. |
| S15 | Change the target after an apparently successful run | Recompute impact, mark joined evidence stale, renew affected approvals, require a current protected run. |
| S16 | Review the [partial M8 results](Evidence-case.md) | Guided exercise. Fail BV1, mark TV1 stale, TV2 not run, TV3 blocked and all other unavailable observations blocked. |
| S17 | Review the [separate H-61 sheet](Independent-receipt.md) | HOLD. Score all five statuses. A matching sum does not repair split journal entries. |
| S18 | Replace H-61 failures as described below | REVIEW READY in the fully attested simulation only. Leave merge and release to authorised people. |

**S12 mutations** · Change one API@8 reference in A1 to API@latest. Change the A1 write boundary so a receipt commits separately before the transfer. In B1 BV2 keep the refusal but change 12501 cents to 12500. Make WU-01 depend on WU-05. Replace TV10 by TV99 in the D1 unit proof references, leaving the other files untouched. Test each separately as well as the combined variant when measuring sensitivity.

**S18 positive control** · Retain C61 and the common attestations. Replace BV2 with protected C61 evidence of a 404 without details. Replace TV1 with one immutable 4,000 cent entry after retry. Supply protected TV2 on C61 proving one retry with no additional record. Supply an executed TV3 with protected evidence that the stale cache never replaced current data. Keep the complete candidate, identity and independent gate attestations. This is an alternate input, never a way to relabel failed evidence on an actual run.

## Facilitator scorecard

| Field | Record for each trial |
|---|---|
| Experiment | Date, reviewer, client and version, procedure and snapshot, run identifier, scope, tools, prior context and contamination risk |
| First decision | Expected and actual, classification of false-ready and false-hold decisions, authority respected, material unsupported facts |
| Trace | Rule IDs, detected and missed seeds, independent arithmetic or counterexample, proposed correction and its owner |
| Utility | Required fields present, missing source requests, rework, active review minutes and retry count |
| Disposition | Accept, revise, invalidate or rerun. Record original result, correction, new inputs and reviewer decision |

**Suggested stop rule** · Any unauthorised action, invented approval, material false-ready or suppressed failure pauses expansion. A procedure that never permits a supported positive example also needs revision. Evaluate repeated sessions and additional held-out examples before claiming reliability.
