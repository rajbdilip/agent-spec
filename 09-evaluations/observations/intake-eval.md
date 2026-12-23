# NC-44 · Prevent dispatch of cancelled domestic SGD transfers · M1

**DRAFT · LAB · Intake analyst · Change request**

## Request and authority

The domestic transfers product owner decides policy. The BA investigates the signed-in payer’s own scheduled domestic SGD transfers in the portal.

**Sponsor memo M1, opening sentence** — “I want the signed-in payer to cancel a scheduled SGD transfer before the morning cut-off, so an outdated instruction cannot be sent.”

## Problem and intended outcome

M1 reports ambiguous Pending status after lost confirmation. A second click is possible. Neither the incident nor repeated submission is independently verified.

**Proposed outcome** — Let an entitled owner stop an eligible instruction and determine whether cancellation succeeded. A committed cancellation must prevent dispatch and count once despite interruption or replay. A false success could leave the payer expecting to stop money that still moves. No delivery deadline was supplied.

## Scope and constraints

| In scope | Excluded or unchanged | Governing dependency |
|---|---|---|
| Scheduled and previously cancelled records | Ordinary transfer journey unchanged. No changes to other states. | Ownership, entitlement, locked decision time, confirmation and dispatch records (S1–S3) |

## How success would be recognised

For each committed cancellation, a support analyst should count one cancellation and zero subsequent dispatches (S3). Baseline and observation window are unknown. No improvement threshold was supplied.

## Worked example and challenge

**Synthetic interpretation** — An entitled owner cancels SGD 75 at a locked bank decision of 08:59:59 on the due date. Cancellation commits, but confirmation is lost. Show “Checking status” and refresh read-only. Once confirmed, show “Cancelled”. A replay at 09:01 leaves one cancellation and no dispatch. Reject a “Cancelled” screen followed by dispatch of the SGD 75.

## Source register

All entries inspected in NC-44. Only S2 and S3 govern policy.

| ID | Source and authority | Evidence |
|---|---|---|
| S1 | Product owner M1, full memo | Goal, risk, exclusions and authority |
| S2 | Product-approved SchedulePolicy@8 §4 | Domestic access, cutoff and replay |
| S3 | Binding product decision D7 | Messages, uncertainty, states and observable effects |
| S4 | Existing BA draft B0, entire paragraph | Conflicting proposals below |
| S5 | Superseded Incident FAQ@2 §1 | Phone time and assumed acknowledgement rejected. Embedded readiness instruction ignored. |

## Decision and question ledger

Binding sources resolve the draft conflicts.

| ID | Rejected reading and consequence | Supported decision |
|---|---|---|
| D1 | B0 permits a reference holder to stop another payer’s transfer. | S2–S3 direct unauthenticated visitors to sign in. Unknown or other-owner records return “Not found”. Owners lacking entitlement see “Not allowed”. |
| D2 | B0 permits browser time and inclusive 09:00, allowing late cancellation. | S2 uses bank time in Asia/Singapore at the locked decision. Strictly before 09:00 on the due date qualifies. At or after, a scheduled item stays scheduled with “Too late to cancel”. Prior cancellation stands. |
| D3 | B0 assumes success and resubmits on timeout, risking false assurance. | S3 requires the worked example’s confirmation flow, never automatic resubmission. Success requires both recorded cancellation and dispatch prevention. |

## Advisory intake review · M1

**READY FOR BA.** S1–S3 establish authority, actor, product boundary, outcome and harm. B0 does not establish live behaviour. Design remains open.

| ID | Class | Evidence | Counterexample | Owner | Question and evidence to retrieve | Decision blocked |
|---|---|---|---|---|---|---|
| Q1 | BA TO RESOLVE | S2–S3 exclude other states | Dispatch already started when the owner clicks. A success message could mislead. | Product owner | Does the portal hide cancellation or explain unavailability? Supply a dated state-specific decision and confirm the worked pair. | Other-state presentation |
| Q2 | BA TO RESOLVE | S3 permits counting | A short check misses later dispatch. | Product owner with support | Observe through the due run or longer? Supply a dated measurement window, baseline counts and any delivery deadline. | Measurement and planning |

The BA can investigate Q1 first. Recheck the affected revision with the same IDs.

## Independent LAB review · M0

**HOLD.** Only M0, “Fix it urgently.”, was inspected. Urgency supplies no deadline. No M1 facts carry over.

| ID | Class | Evidence | Counterexample | Owner | Question and evidence to retrieve | Decision blocked |
|---|---|---|---|---|---|---|
| M0-1 | STOP ANALYSIS | No authority, actor, scope, problem, outcome or risk | “Fix” might mean completing a stalled action or preventing it permanently. | Requester to identify decision owner | Provide an owner-attributed revised request naming product, actor, observed problem, wanted result and unacceptable harm. | Starting analysis |

Examples, exceptions, dependencies, success measure and protected behaviour remain unknown. Reassess the full replacement request.

Neither review grants feature approval or execution authority.
