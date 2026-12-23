# Write an intent an analyst can use

Start with the owner's words. Keep a short original extract and write a separate plain-language interpretation. The analyst should be able to disagree with the interpretation without losing the request.

## Turn a request into an outcome

1. Find the person or service facing a problem and the moment it arises. For an incident, separate what somebody saw from their theory of the cause.
2. Ask what the owner would recognise as a successful result. Find the closest plausible failure that could look successful to the wrong observer.
3. Bound the affected product, users, market and process step. Name one neighbouring behaviour that must survive. Record known dependencies and any genuine deadline with its source.
4. Pair a synthetic example with a harmful alternative. Identify who could tell the difference. Preserve any unknown measure or policy as a question.
5. Use [Intent Lite](Intent-Lite.md), the [full form](Intent.md) or a [BRD map](BRD-Mapping.md). Return the draft and [advisory review](Verification.md) together.

## Weak and stronger requests

These are fictional rewrites. Treat proposed wording as an interpretation until the relevant owner confirms it.

| Weak wording | Stronger wording | What the BA can investigate |
| --- | --- | --- |
| “Add retries.” | “After a lost confirmation a payer must be able to recover the original SGD 125.00 submission. A deliberate second payment of the same amount must remain possible.” | How to distinguish recovery from a new instruction across devices |
| “Fix the duplicate messages.” | “The returns desk needs one case per return. A second return on the same payment must open its own case.” | Which business reference survives republishing and how a closed case behaves |
| “Reverse the transfer.” | “When a transfer was posted in error, the correction desk needs a controlled way to return the money and preserve both statement histories.” | What to do if the recipient has already spent the funds |
| “Make search faster.” | “A support agent must find an account's newest matching transfers during the morning peak without losing older matches or seeing another account.” | Current waiting time, target population, access boundary and peak workload |
| “Upgrade Spring Boot.” | “The platform owner requires the approved runtime for receipt processing. During replacement only entitled users can read a receipt and each issuance produces one durable receipt.” | Exact mandate, mixed-version behaviour and recovery obligations |

## Make the measure hard to misread

For a submission retry, “no customer complaints” misses duplicates the customer has yet to see. “Both screens show one receipt” can conceal two accepted instructions.

A useful proposed measure for the analyst to confirm is **one distinct accepted instruction totalling SGD 125.00** for each accepted example retried after a lost response. The observer checks the operations journal after both attempts resolve. A separate example intentionally submits twice and expects two distinct instructions totalling SGD 250.00. A blanket duplicate filter would fail the second example.

For a live service indicator, specify the numerator, eligible population, period and data owner. Report an unknown baseline as unknown. A worked example alone cannot establish a production target or incident frequency.

## Ask the first three questions that matter

Suppose a correction desk asks to undo a posted transfer. Start with the highest cost of guessing.

1. **Deposit Operations** · If the recipient has SGD 124.99 available against a SGD 125.00 correction, should the desk refuse it or use an approved exception process? A wrong assumption could create an overdraft. Retrieve the available-funds rule.
2. **Book controller** · If the original day has closed, which day should show the correction? Reopening yesterday could alter signed totals. Retrieve the correction policy for closed days.
3. **Correction desk** · If the first confirmation disappears, how should staff distinguish recovery from a fresh correction? A second refund is possible. Retrieve the operating procedure for uncertain results.

Keep further questions in the ledger. Ask at most three material questions per round. A familiar engineering pattern cannot supply these business answers.

## What to hand over

Give the BA the primary request, exact source locators, protected outcome, synthetic example, current review and unresolved questions with owners. Keep suspected causes and implementation ideas clearly labelled. If a privileged source is inaccessible, identify the specific extract needed. Never paste customer details or credentials into the brief.
