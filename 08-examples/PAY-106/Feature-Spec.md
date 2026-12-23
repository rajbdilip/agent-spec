# PAY-106 · Feature Spec

**Build a daily payment limit service from scratch**  
[Case index](README.md) · LAB 2.0.0 · 05 / 14

### F1 · Product route · agreed for the exercise

**Owner** · Retail Risk. The BA maintains F1. [Intent](Business-Intent.md), [source extracts](Knowledge-Base.md), [owner decisions](Clarifications.md) are its versioned inputs. Each R ID is local to PAY-106.

**Current situation** · New customers have no pooled policy or reservation service in this exercise.

**Need** · Customers need a daily cap shared across their domestic accounts. A customer who has spent SGD 600 against SGD 1,000 should have only SGD 400 available. We also need protection when someone raises a cap.

**Scope and exclusions** · Newly enrolled retail SGD customers within tenant, with no migration. The service owns limits and decisions. Payment execution, UI and actual routing remain outside.

**Actors and access** · Owner with fresh approval for cap changes, payment orchestrator for reservations. Rights, data constraints and failure decisions follow the applicable rules below.

### Target journey and transitions

An owner views the available balance or confirms a cap change. The orchestrator reserves capacity before submission. On acceptance it confirms, on definitive failure it releases. Unknown outcomes stay reserved. An increase is pending for twelve hours and may be replaced.

**State and outcome summary** · Change cap → immediate decrease or pending increase. Reserve → confirm, release or reconcile.

### Requirements and decision rules

**R1** Pool all outbound domestic SGD payments across one customer's accounts within a tenant. Each Singapore calendar day begins at local midnight, including weekends. Use the bank clock. Amounts are integer SGD cents. Default daily cap is 100,000. The customer may choose 0 through 500,000 inclusive. Zero blocks new payments.

**R2** A decrease takes effect immediately, even below existing use, and clears a pending increase. An increase takes effect exactly 12 elapsed hours after approval. Approval time is the server decision time sampled under the policy row lock. The step-up proof timestamp only determines freshness. A replacement increase restarts the wait. Setting the current effective amount cancels any pending increase. Never revoke existing reservations on a limit change. Return the effective cap, pending cap and effective time, today's usage and remaining allowance. Remaining is the greater of zero and cap minus usage.

**R3** Payment orchestration must reserve before submitting a transfer. Approve an amount from 1 through 500,000 only when it fits, including exact equality. Count reserved and confirmed amounts once against the day of reservation. A denial is final for that payment ID. An identical replay returns the current decision, including after midnight. Changed terms require a new payment ID.

**R4** Only the orchestrator may confirm after durable transfer acceptance or release after definitive failure. Keep a reservation on timeout or uncertain outcome. Never release it automatically. Confirmation leaves usage unchanged. Release restores capacity to the original day only. A confirmed payment remains counted even after refund. Conflicting final decisions fail.

**R5** Only the authenticated owner can view or change a cap. Require fresh step-up approval for every new change. On any unavailable decision the orchestrator must hold the payment and retry using the same ID. Every durable decision must be traceable.

### Acceptance and protected behaviour

No payment above remaining capacity is authorised. A confirmed reservation counts once even after repeated requests.

A five-minute-old proof must not move the twelve-hour waiting period earlier. Preserve prior-day decisions.

**Harm to prevent** · Two concurrent payments both consume the same allowance, or an uncertain instruction releases capacity too early.

| Case / rule | Situation and action | Expected outcome | Prohibited result |
|---|---|---|---|
| BV1 / R1 R2 | Read defaults then perform the worked change and reservation | Default remaining 100000 then exact sample snapshot | Immediate increase |
| BV2 / R2 | Request 150000 at 08:00, replace by 140000 at 09:00, read at 20:59:59 then 21:00 | 100000 then 140000, revision 2, pending cleared at activation | Early activation |
| BV3 / R2 R3 | Reserve 60000. Request 150000, set 100000, then set zero. Separately reserve 60000, request 150000 and directly decrease to zero. Read again at the former activation time | Both cases keep effective cap zero, pending cancelled, used 60000, remaining zero, next cent denied | Revoked reservation |
| BV4 / R1 R3 | Reserve 60000 and 40000 for two account payments, then 1 | Two reservations and one denial, remaining zero | Separate allowance per account |
| BV5 / R3 R4 | Reserve P1 for 60000 at 23:59. Next day reserve P2 for 30000, replay P1, then release P1 | Replay shows prior day, today's usage remains 30000 | Credit to new day |
| BV6 / R4 R5 | Lose reservation reply after commit and retry P1, then confirm twice | Simulator submits once after retry, usage 60000, state CONFIRMED | Submission during uncertainty |

[Business checklist B1](Business-Checks.md) is part of this feature revision. It supplies the full seed, observation methods and evidence. Keep the R and BV identifiers intact.

**Decision boundary** · Preserve every existing outcome outside this scope. No other permission, fee, processing deadline or jurisdiction is implied. Technical constraints and dependencies are supplied separately by the TFO. No unresolved material business question remains in this synthetic revision. Retail Risk owns changes. An independent reviewer records the decision against this exact revision.

---

Guided walkthrough only · [Feature Review](outputs/Feature-Review.md)
