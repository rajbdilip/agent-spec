# PAY-107 · Business Intent

**Connect domestic transfers to a new clearing network**  
[Case index](README.md) · LAB 2.0.0 · 01 / 14

### Request I1 · Domestic Payments product owner

> I want us to send funded domestic payments through RIVER. A customer sending SGD 125.50 to account 0000123456 should see the correct result even if the network reply takes time. I need our operations desk to track any payment whose final status we cannot establish.

**Observed problem** · A funded instruction needs a controlled handoff to the additional domestic network.

**People and service** · Domestic processor, clearing adapter and reconciliation operator.

**Boundary** · Add a RIVER adapter for funded domestic SGD payments to an existing clearing service. Keep route selection, funding, the bridge ledger, notifications, fraud controls and other rail adapters unchanged.

**Success signal** · For P7001, observe at most one submission and one applied terminal result. All unresolved examples retain the single hold and reach one review case by the end of their scheduled checks.

**Outcome to prevent** · Resubmission after an uncertain response could settle twice. Releasing the hold on a provisional or mismatched response could expose the bank to an unfunded settlement.

Product route. Discover remaining policy details before specifying the solution. No implementation decision is implied.

---

Guided walkthrough only · [Intent Review](outputs/Intent-Review.md)
