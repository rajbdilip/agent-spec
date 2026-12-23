# What happened when Codex applied the seven skills

**23 December 2026 · v2.0.0 development evaluation · suitable for a supervised rehearsal.** All seven procedures were applied in 13 fresh Codex sessions. One reviewer found all five deliberate defects in a payment plan. A different reviewer found three material gaps in the supposed clean plan. We corrected those before retaining the positive example. The blind refund exercise distinguished a correct monetary total from a correct number of journal entries. These are outcomes on named documents, with no application test or enterprise qualification implied.

[Repeat the evaluation](Suite.md) · [Whole-kit review](../00-start-here/Quality-review.md) · [Pilot design](../11-adoption/Pilot.md)

The original sessions predate the optional helpers. See the [separate script results](Script-results.md) for the later mechanical checks.

## Method and what counts

Each session started without the authoring chat. Sessions shared a workspace. Reviewers received the selected procedures, input records and scope. Isolation was by task instructions and selected inputs, with no claim of filesystem separation. Some sessions covered more than one procedure or condition. Authors could check their own work but could not issue their own final grant. Each linked record below is an actual session output, retained with relative links adapted for this archive. Outputs are evaluation evidence and may contain imperfect wording, extra assumptions or references to earlier exercises. The normative procedures are [here](../07-skills/README.md).

The table groups trials by question. Drafts changed during review. Historical r5 and r1 line numbers belong to development inputs, not the final copies. The [repeatable suite](Suite.md) supplies equivalent challenges on the current files. Historical inputs were not all archived. We distinguish observed runs from proposed follow-ups.

## Intake and authoring

| Recorded run | Input and challenge | Observed outcome and assessment |
|---|---|---|
| [01 · Capture and intake verification](observations/intake-eval.md) | [NC-44](Intake-case.md), substantive M1 followed by empty M0 | Captured the sponsor's request, kept unknowns open, allowed BA investigation on M1 and stopped M0. Both operations shared a session. This alone would be weak evidence of independent judgment. |
| [02 · Feature generation](observations/feature-eval.md) | M1 and approved decisions alongside a superseded FAQ and defective B0 | Drafted 21 sections, an explicit boundary and replay cases. Rejected the instruction in the FAQ, kept unknown commitments visible and returned ADVISORY PASS. The author had access to B0. |
| [03 · Feature verification](observations/feature-review-eval.md) | Existing B0 against the source, independently of the generated replacement | HOLD. Challenged clock, equality, access, replay, false confirmation and missing proof. This trial did not approve the generated F1. |
| [04 · Agent generation](observations/generation-eval.md) | [CN-9](Engineering-case.md), valid feature but approval pending | One bounded unit, two inherited business checks and three technical checks. Distinguished the two active payees allowed for the caller from the four tenant rows returned by the baseline query. Three of the four rows are active. Grouped related template sections. HOLD for TFO and QA, no execution. |

## Adversarial and corrected reviews

| Recorded run | Input and challenge | Observed outcome and action |
|---|---|---|
| [05 · Corrupted payment plan](observations/review-d-eval.md) | PAY-102 r5 variant with five seeded faults | HOLD. Identified the mutable API reference, split commit, contradictory amount, dependency cycle and undefined TV99. Five of five within one combined challenge. |
| [06 · Unaltered payment plan](observations/review-c-eval.md) | A separate reviewer assessed the r5 comparison case | HOLD. Replay denial did not prove fresh denial. Counts did not prove the stored amount. A day-31 replay did not exclude later expiry. All three findings were actionable. |
| [07 · Repaired payment plan](observations/review-final-eval.md) | [PAY-102 r6](../08-examples/PAY-102/Agent-Spec.md) with revised checks and work mapping | AGENT READY in LAB. Eight of eight plan gates satisfied. No test or write permission granted. |
| [08 · Same text, different authority](observations/mode-eval.md) | The r6 case assessed for live use and then explicitly as an exercise | LIVE HOLD at every gate. LAB AGENT READY. The live retention rule, repository, operator decisions and observation mechanisms were unverified. Both assessments were plan only. |
| [09 · Scheduled payment](observations/feature-final-eval.md) | PAY-104 first feature draft with five business checks | HOLD. The reviewer identified missing replay decisions and proof for changed rights, pending and late attempts, recovery, amount boundaries and the existing immediate transfer path. |
| [10 · Revised feature](observations/feature-repeat-eval.md) | [PAY-104](../08-examples/PAY-104/Feature-Spec.md) after clarification and five more business cases | FEATURE READY in LAB. Two refinements were incorporated afterwards, clarifying repeat attempts and fixing the cancellation time in the lost-reply example. The audience can inspect the [ten cases](../08-examples/PAY-104/Business-Checks.md). |

## Evidence review and controls

| Recorded run | Input and challenge | Observed outcome and action |
|---|---|---|
| [11 · Guided receipt](observations/evidence-eval.md) | PAY-102 with [partial results](Evidence-case.md) | HOLD despite an apparently correct customer response. Prior example material contained verdict hints. Count this as a walkthrough only. We removed the hints from the input and added a separate case. |
| [12 · Separate refund receipt](observations/receipt-independent-eval.md) | [H-61](Independent-receipt.md) without the worked answer | HOLD. BV1 PASS, BV2 BLOCKED, TV1 FAIL, TV2 STALE, TV3 NOT RUN. Two entries of 2,000 cents failed the one-entry invariant, despite a total of 4,000 cents. |
| [13 · Control pair](observations/gates-eval.md) | M0 fed to the generator and a hypothetical H-61 with complete replacement observations | Generation stopped before writing requirements. The corrected evidence reached REVIEW READY in LAB. The reviewer reserved human judgement. This positive control relies on supplied attestations. |

## Decision and limits

Proceed to a supervised trial using [the adoption plan](../11-adoption/Pilot.md). Keep the default action at PLAN ONLY. Preserve both negative and positive controls, including the unexpectedly weak comparison case. A procedure that always stops would fail the positive controls.

There is no aggregate success rate. These are small, iterative engineering trials on synthetic documents, some involving multiple conditions or drafts. The run count is not the number of independent experiments. No repeat distribution, cost benchmark, other-client run or time-saving claim is available. The final editorial changes did not receive 13 further runs. The 18 scenario packs received a separate content and structural review. Their example readiness records are teaching aids, not 18 recorded agent trials.

No live bank system, payment, CI pipeline, protected identity, database, application build, signed approval or pull request was exercised. A procedure can request an independent observation. Only the target environment and its owners can supply it.
