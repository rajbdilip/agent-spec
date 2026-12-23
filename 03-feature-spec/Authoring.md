# Author a Feature Spec from a rough request

Start with the incident, sponsor brief, business requirements document or accepted intent in its original form. Keep the author’s words available to the reviewer. The [generation procedure](../07-skills/feature-spec-generation-skill/SKILL.md) gives the review sequence. The steps below show how to make the decisions concrete.

## 1. Separate the problem from the proposed fix

Consider a fictional request from the retail scheduling owner.

> People call support to stop a future-dated SGD transfer. Let them cancel it in the app before it goes out. A customer who cancels should be sure it won’t be sent.

The owner, journey, harm and desired result are identifiable. Analysis can begin. The phrase “before it goes out” leaves several possible cut-offs. Preserve that ambiguity as a question.

A request saying only “Add a Cancel button” without an identified product, owner or objective cannot establish what is being cancelled or what the action should achieve. Return HOLD with the missing facts. If instead the question is how the service enforces an agreed cut-off, pass it to engineering.

## 2. Build a source map before writing rules

Collect the current journey, approved process, role matrix, source of business state and representative incident. Log exact scope, version, effective dates, authority and conflicting clauses. The [source guide](Knowledge-Base.md) supplies the fictional extracts for the cancellation example.

Write the observed case as a short timeline. A customer sees “Scheduled”, calls support and receives a reference. That timeline establishes both the current workaround and a missing fact. Did the reference confirm cancellation or just receipt of the call?

## 3. Ask questions that distinguish real outcomes

| Weak question | Decision question | Consequence and owner |
| --- | --- | --- |
| When is it too late? | A customer taps at 08:59:59.900. The scheduler decides at 09:00:00.000. Which time governs, in which zone, and is equality allowed? | The scheduling owner decides whether the instruction can still be sent. |
| What about access? | The owner lost cancellation permission after opening the detail. Can they still confirm? What can they see? | The entitlement owner decides whether today’s request is denied and what stays private. |
| Should we retry? | The customer sees no answer after the scheduler has cancelled S7. What action is safe and what proves finality? | Operations decides whether to refresh, retry or escalate. An incorrect message can cause a duplicate instruction. |

Offer competing readings with a worked example. Keep the question open until the applicable authority settles it. Continue documenting unaffected behaviour.

## 4. Write the business contract

Give a capability one short verb phrase, such as “Cancel an eligible transfer”. Use the rules for the precise choices. In the fictional case the authorised extracts support these statements.

**R1** At the decision instant only a current owner with cancellation permission can act. Refuse everyone else with “Unavailable” and no transfer details.

**R2** A scheduled transfer may be cancelled strictly before 09:00:00 at UTC+08:00 on its scheduled date. At or after the cut-off refuse with “Too late to cancel”. A confirmed cancellation excludes the instruction from dispatch.

**R3** For an authorised repeat on a cancelled transfer show “Already cancelled” without another change. For an instruction in processing show “Too late to cancel”. Evaluate these states before testing the clock.

**R4** An absent reply leaves the customer uncertain. Show “Cancellation unconfirmed” and offer Check status. An authoritative cancelled read establishes cancellation. Never submit a second cancellation automatically.

These rules cover one decision slice. They do not settle such product questions as what to show if an authoritative read remains unavailable for an hour. If that case is in scope, mark the affected recovery row blocked and assign the escalation question.

## 5. Try to make the draft fail

Write the equality case before the success case. Then change just one fact at a time, including ownership, permission, prior state and reply delivery. Use the [decision table](Decision-Tables.md) to detect overlapping branches. Protect the obvious existing promise that a payment already in processing cannot be recalled through this journey.

Use [acceptance examples](Acceptance.md) to specify what someone else can observe. A message saying “Cancelled” establishes what the customer saw. Dispatch records covering the complete scheduled run establish whether the instruction was actually excluded.

## 6. Prepare an independent handoff

- Run the content check against the raw intent and actual extracts. Keep findings and the original wording.
- Repair one round of omissions or transcription errors directly supported by the sources. If the clerk wrote “at or before” where the controlling clause says “strictly before”, record the clause, corrected R ID and affected BV rows.
- Put material unresolved choices first, with owner and affected cases. A proposed answer stays a proposal. Return HOLD when a decision is missing. Otherwise submit DRAFT FOR FEATURE REVIEW and list outstanding independent decisions.
- Freeze the feature, exact intent, extracts, decision record, trace index, revision changes and advisory findings. A fresh reviewer follows [Verification](Verification.md) without needing the author’s conversation.

If an Engineer later discovers the scheduler can dispatch at 08:55, reopen the business conflict. A five-minute change hidden in a technical plan would invalidate the customer promise.
