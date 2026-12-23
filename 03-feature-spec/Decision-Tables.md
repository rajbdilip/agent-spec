# Decision tables for boundaries and competing events

Use a table when more than one condition can change the answer. Keep a process flow for who acts next and a state table for what changed. A customer’s message and the actual state can differ after a lost reply.

## Start with the decision

“Can the user cancel?” hides the important facts. Ask instead, “At the scheduler’s decision instant, what must this customer see and what happens to this specific transfer?”

The [fictional source bundle](Knowledge-Base.md) defines three states in scope and a rights check. Define authorised as both current ownership and current cancellation permission. The clock is the scheduler’s clock, with the scheduled date at UTC+08:00. In this example the scheduled date is 18 March 2027. Use millisecond resolution to test the boundary.

| Case | Authorised | Current state | Decision time on scheduled date | Customer outcome when reply arrives | Effect | Rule and check |
| --- | --- | --- | --- | --- | --- | --- |
| A | No | Any | Any | Unavailable, no details | None | R1, BV4 |
| B | Yes | CANCELLED | Any | Already cancelled | No additional cancellation | R3, BV5 |
| C | Yes | PROCESSING | Any | Too late to cancel | No recall | R3, BV6 |
| D | Yes | SCHEDULED | Earlier than 09:00:00.000 | Cancelled | Change once to CANCELLED and exclude from dispatch | R2, BV1 |
| E | Yes | SCHEDULED | Exactly 09:00:00.000 | Too late to cancel | Remain SCHEDULED | R2, BV2 |
| F | Yes | SCHEDULED | Later than 09:00:00.000 | Too late to cancel | Remain SCHEDULED | R2, BV3 |

“Any” means the value cannot change the answer for that row. An unknown state outside the agreed set would require a new decision. It cannot inherit the nearest convenient row. Equality is shown separately so a reviewer can challenge it even though E and F agree.

## Keep outcome and observation separate

| Initial fact | Event | Business state | Customer knowledge | Next action |
| --- | --- | --- | --- | --- |
| SCHEDULED and eligible | Decision succeeds, reply lost | CANCELLED | Cancellation unconfirmed | Check status under R4 |
| Prior result uncertain | Authoritative read says CANCELLED | CANCELLED | Cancellation confirmed | End, BV7 |
| Prior result uncertain | Status remains unavailable | No new conclusion | Still uncertain | Q1 requires an owner decision on recovery, BV8 blocked |

The first row describes one controlled scenario in which the observer knows the decision succeeded. An absent reply alone gives the customer no information about whether the scheduler acted.

## Test the table itself

1. **Coverage.** The three states, two authority outcomes and three time relations give 18 abstract combinations. A covers nine, B and C cover three each and D–F cover one each. Expand authority separately to test an owner without permission and a permitted non-owner. Counting logical combinations does not prove the underlying input set is complete.
2. **Overlap.** “Too late at 09:00” without a state condition would conflict with an authorised repeat after cancellation. At 09:01, CANCELLED must still give Already cancelled. A revoked customer instead receives Unavailable. Make the authority and state conditions explicit.
3. **Clock.** A tap at 08:59:59.900 followed by a decision at 09:00:00.000 belongs to E. A test using the tap time would endorse the wrong result. The cut-off equals 01:00:00 UTC on the same date.
4. **Competing events.** If processing begins before the decision, C governs. If cancellation completes first, the instruction cannot enter dispatch. If the order cannot be established by the authoritative party, ask for a business tie-break. Engineering can select the enforcement mechanism.
5. **Missing values.** Test omitted facts separately from an explicit negative. Missing proof of permission cannot justify displaying details. Ask the owner about the correct customer response for an unavailable rights service if it falls within scope.

## Reusable row shape

| Case | Conditions and units | Decision instant | Expected visible result | Allowed state or effect | Prohibited effect | R and BV IDs |
| --- | --- | --- | --- | --- | --- | --- |
| [Identifier] | [Material values only] | [Clock or event order] | [Literal outcome] | [Count or state] | [Failure to catch] | [Trace] |

For a numeric threshold such as a fictional maximum of SGD 50.00, use SGD 49.99, 50.00 and 50.01 when cents are the smallest accepted unit. A value of 50.001 tests input precision. Decide that separately before making a range comparison. Never assume rounding is allowed.

Turn each material branch into [acceptance examples](Acceptance.md). A combined test is acceptable if the expected result for each input remains independently visible.
