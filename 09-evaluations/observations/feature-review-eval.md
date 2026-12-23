# NC-44 · Independent LAB review · HOLD

Subject B0, frozen for review. Applied feature-spec-verification-skill 2.0.0 to Intake-case.md only. No implementation authority.

## Six checks

- **F1 Fail.** Sponsor memo M1, SchedulePolicy@8 §4 and binding Product decision D7 control. B0 invents reference-based authority, inclusive browser time and automatic resubmission. Incident FAQ@2 §1 is superseded. Disregard its phone clock, assumed acknowledgement and self-approval. Alternative M0 is out of scope.
- **F2 Fail.** B0’s “signed-in user” omits M1’s domestic SGD payer, ownership and D7’s state limits. It misses M1’s goal of preventing outdated dispatch despite lost confirmation while preserving ordinary transfers.
- **F3 Fail.** B0’s “at or before” contradicts §4. A browser reading 08:59:59 could wrongly permit cancellation when the bank decides at 09:00:00.
- **F4 Fail.** B0’s timeout “Cancelled” can conceal a live instruction. Missing paths include entitlement loss, account switch, duplicate clicks, late replay and ordinary transfer.
- **F5 Fail.** No rule or BV IDs, examples or independent observations. “No further action” cannot prove dispatch prevention.
- **F6 Hold.** LAB accepts §4 and D7. No independent product agreement on B0 exists. The product owner should confirm the corrected revision. Engineering chooses locking mechanics.

## Proposed rule and example coverage

All mappings below are missing in B0. Use separate synthetic scheduled domestic SGD records due 15 June 2026. Unless varied, the authenticated, entitled owner requests cancellation at 08:59:59. Times are bank time in Asia/Singapore at the locked decision on that date.

| Rule → example | Condition | Required outcome |
|---|---|---|
| R1 → BV1 | 08:59:59 | CANCELLED, “Cancelled” only after confirmation |
| R1 → BV2, BV3 | 09:00:00, 09:00:01 | Stay scheduled, “Too late to cancel” |
| R2 → BV4–7 | Signed out, entitlement revoked, different owner after account switch, unknown reference | Sign-in, “Not allowed”, “Not found”, “Not found” respectively. No change |
| R3 → BV8–9 | Confirmation lost with and without commit | “Checking status”, read-only refresh, no automatic resubmission or unconfirmed success |
| R4 → BV10–12 | Double click, authorised 09:01 replay, 09:02 replay after revocation | One cancellation, still CANCELLED, “Not allowed” with record unchanged |
| R5 → BV13–15 | Fresh second schedule before cutoff, ordinary transfer, other state | Evaluate independently as BV1, preserve existing journey, prohibit mutation |

For each record, support counts cancellations and dispatches through the dispatch run. Expect 1/0 for committed cancellations including replays, zero new cancellations on denial or failed commit. Compare displayed success against counts. For BV8–9 confirm the actual state before displaying any final outcome. BA should capture the ordinary journey baseline and verify refresh submits no cancellation.

## Repairs by harm

1. BA must enforce ownership, entitlement and indistinguishable denials (§4, D7).
2. BA must replace false success and retry with D7 recovery and single-commit guarantees.
3. BA must correct the cutoff, scope and preserved paths, then attach the examples for product review.

Invalidate B0 as a candidate. No existing R/BV IDs to retire.
