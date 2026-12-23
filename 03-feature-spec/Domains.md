# Domain questions for the BA

Select questions that change an acceptance decision. These are fictional prompts for discovery. A local owner must supply any actual threshold, right, market obligation or response commitment.

## Money movement and financial records

| Vague requirement | Question that changes the rule | Proof worth requesting |
| --- | --- | --- |
| Prevent duplicate payments | How do we distinguish a retry after a lost reply from a second intended transfer of the same amount? What if the amount changes? | Compare instruction identities, debit counts, amounts and beneficiary outcomes through the retry period. Include two genuine payments. |
| Show success once accepted | Which party accepted what? Can the network still reject or return the instruction? | Pair the status timeline with the authoritative settlement record. Challenge a late rejection and an out-of-order notice. |
| Apply the daily limit | Which person or account shares the limit, which clock resets it, and do pending, cancelled or reversed payments count? | Work through a balance one minor unit below the limit and two competing instructions. Reconcile reservations and final usage. |
| Round the fee correctly | Which currency, rounding mode and stage govern each calculation? Are tax and fee rounded separately? | Calculate a half-unit boundary and the reversal by hand. Compare customer display, postings and totals. |

A technical suggestion such as “put a lock around the balance” leaves the business winner unresolved. Ask which competing payment may proceed and what the other customer sees. Engineering can decide how to enforce that choice.

## Access, privacy and channel behaviour

- **Delegation.** Separate permission to view, prepare, approve and release. Ask whether a maker can also be a checker on another instruction. Change the role after opening a record and before confirming.
- **Organisation boundaries.** Reuse the same synthetic payment reference in two organisations. Switch organisation while a reply is outstanding. Inspect visible data and spoken notifications from the switch onward.
- **Concealment.** Decide whether a denied caller may learn that an account exists. Compare an unowned account, an absent account and an authorised empty account. Identify the permitted audit observer.
- **Accessibility.** Replace “easy to use” with a journey. A keyboard user opens a review dialog, cancels it, returns to the original action, retries and hears the outcome once. Define the expected reading order and preserved focus.
- **Regulatory applicability.** Identify market, product, customer category, purpose, effective date and authority. Obtain the approved policy interpretation. Keep a suspected obligation open until the responsible owner confirms its scope.

## Time, integration and recovery

A customer starts a transfer before a cut-off and the service decides afterwards. Determine which timestamp controls the result, how a non-business day changes the date and whether equality is permitted. For an example with an explicit clock, see the [cancellation decision table](Decision-Tables.md).

For each external response write down what has been established and what remains unknown. A delivery receipt can establish delivery of a message while the business instruction is still pending. Ask who can establish the final result, which event wins if replies arrive out of order, what the customer can do safely and when an operator takes over.

For file or batch processing, specify the business date, expected population, duplicates, late arrivals, partial acceptance and balancing of count and value. If 100 instructions are submitted, 97 accepted and two rejected, one is unaccounted for. Identify its owner and whether the batch can be declared complete. Keep currencies separate in monetary totals.

## Engineering-led changes

A business contract can protect an operating service even when there is no new screen. Start with the service owner, the consumer, the current failure or mandate and the outcome that must survive.

| Change | Useful decision | Example of a false success |
| --- | --- | --- |
| Performance | Fix the workload mix, timing endpoints, failure treatment, per-class targets and cost to concurrent writers. | Overall latency improves while sparse accounts get slower or some pages lose rows. |
| Data migration | Define cut-off, ongoing writes, totals by currency and business date, uniqueness, replay behaviour and recovery owner. | Source and destination counts match despite one missing instruction and one duplicate. |
| Refactor | Preserve accepted inputs, rejection precedence, public output, audit and side effects across every existing consumer. | All HTTP statuses match while a rejection reason changes or an amount gains a factor of 100. |
| Upgrade | Identify mandatory baseline, supported consumers, startup and recovery commitments, compatibility and fallback limits. | The service starts but can no longer read a previously accepted record. |
| New service | Establish who may consume it, initial state, ownership, expiry, service hours, outage behaviour and reconciliation. | The first call succeeds while a restart loses earlier decisions. |
| Multi-channel change | Pin a shared business decision and describe each affected journey, older consumer and transitional state. | Every individual team accepts its example while the combined journey exposes a field to an ineligible viewer. |

## Decide how far to specify

Record the observable outcome, its authority and the [business check](Acceptance.md). Preserve a technical constraint only when the responsible owner has made it part of the outcome, such as a mandated consumer compatibility level. Detailed implementation choices, repositories, work units and test commands belong in later engineering work. An unresolved customer consequence always returns to the decision owner.
