# Acceptance criteria and business verification

An acceptance criterion states the promise the owner will accept. A business verification row gives another person enough information to show that the promise was broken. Keep the observation plan separate from the results collected for a particular implementation.

## Improve a vague criterion

“Cancellation works before the cut-off” leaves the decision clock, equality and downstream effect unresolved.

**R2 criterion.** For an authorised scheduled transfer, a scheduler decision strictly before 09:00:00 UTC+08:00 on its scheduled date cancels the instruction once and excludes it from dispatch. A decision at or after the cut-off leaves it scheduled and reports “Too late to cancel”.

This needs at least three timed cases. A cancellation message alone cannot show whether the transfer was sent.

## Worked checklist · Fictional cancellation journey

Read the [source clauses](Knowledge-Base.md) and [decision table](Decision-Tables.md) for the example. This is a proposed checklist with one deliberately blocked decision. No checks have been run.

**Fixture.** Each row or independent variant starts with customer A, current owner and permitted to cancel S7, a scheduled SGD 25.00 instruction due 18 March 2027. B has cancellation permission for B’s own transfers only. Times are on that date at UTC+08:00. Start with zero cancellations and zero dispatches for S7 unless stated. Control the decision instant independently of the tap. Capture the immediate response and the scheduler’s ordered history before any later processing.

**Observation.** The test schedule has one complete dispatch run from 10:00 to 10:15 with no later attempts. An unaffected scheduled transfer P8 is dispatched once in that run. Operations checks its presence and the closed run totals before accepting a claim that S7 was absent. A seeded audit entry verifies the cancellation history observer. Channel QA independently records visible text and actions. Keep only synthetic references, timestamps, state changes and counts. A missing history or an incomplete dispatch record makes the corresponding check inconclusive.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| BV1 / R1 R2 | A confirms S7. Decision at 08:59:59.999 | Cancelled, exactly one change to CANCELLED and zero S7 dispatches through run close | A success message with S7 later sent | Channel QA compares the message. Operations matches one transition, zero S7 and one P8 in the closed run in `early-review.txt` |
| BV2 / R2 | A taps at 08:59:59.900. Decision at 09:00:00.000 | Too late to cancel, S7 still SCHEDULED immediately after the decision | Cancellation based on tap time or equality | QA matches both times and text to the scheduler history with zero cancellations in `equal-review.txt` |
| BV3 / R2 | A confirms with decision at 09:00:00.001 | Too late to cancel, S7 still SCHEDULED immediately after the decision | Grace period through the minute | QA compares decision time, text and zero cancellation count in `late-review.txt` |
| BV4 / R1 | At 08:55 B attempts S7. Separately revoke A’s permission between opening and confirming at 08:55. Repeat the revoked trial with S7 already CANCELLED | All three attempts give Unavailable without transfer details and leave the starting state unchanged | Amount, reference, prior status or a new cancellation disclosed or applied | QA compares each denial screen with a clean reference screen. Operations confirms zero new transitions in `rights-review.txt` |
| BV5 / R3 | S7 already has one cancellation. A repeats at 09:01 | Already cancelled, one cancellation total and zero S7 dispatches | Additional cancellation or a cut-off error | QA checks the message and Operations compares the original event and closed run in `repeat-review.txt` |
| BV6 / R3 | S7 is already PROCESSING. A requests cancellation at 08:55 | Too late to cancel, no recall and no cancellation | Treating a pre-cut-off time as sufficient | QA compares the reply with Operations’ ordered history and recall count through run close in `processing-review.txt` |
| BV7 / R2 R4 | A confirms at 08:55. Suppress the reply after cancellation. Signal the missing reply, then use Check status at 08:56 | Cancellation unconfirmed with Check status, then confirmed cancelled. One cancellation request and one change | Automatic resubmission or S7 in the dispatch run | QA compares the ordered screens. Operations checks request count, history and closed run in `lost-review.txt` |
| BV8 / R4 | Same lost reply as BV7. The status read stays unavailable | BLOCKED by Q1. Operations must decide the recovery message, interval and escalation point | Invented confirmation or automatic cancellation retry | QA can observe the no-retry condition. Hold the complete outcome pending Q1 in `outage-review.txt` |

## Judge the observer

| Promise | Convincing but weak evidence | Stronger independent observation |
| --- | --- | --- |
| No duplicate debit | One receipt is visible | Compare before and after postings by instruction, amount, currency and entry type through the full retry window |
| No account disclosure | A denial message is shown | Review every visible and spoken state after access changes, including delayed responses. Use an authorised view to prove the observer sees the protected value. |
| No missed statement entries | Each page contains 50 records | Compare the complete ordered set, distinct count and ending position against an independent seed |
| A response-time limit is met | Average of completed actions | Count all scheduled actions including failures, split by agreed population and compare the specified percentile and window |

## Challenge before review

Ask what would still look successful if the implementation were wrong. In BV1, deliberately include S7 in a sample dispatch record despite the cancellation message. A reviewer following the proposed comparison must reject that result. Removing P8 should make the absence claim unproven. If either challenge looks green, improve the observer before seeking acceptance.

Business rows can name an approved report, operator record or reviewed interaction. Engineering later selects the test mechanism. If no independent way exists to see a material outcome, keep the affected row blocked and name the missing observation.
