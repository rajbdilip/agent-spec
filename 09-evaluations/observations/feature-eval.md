# NC-44 · Stop my scheduled domestic SGD transfer

## 1. Metadata

NC-44 F1 · 2026-12-23 · LAB · **DRAFT FOR FEATURE REVIEW**. BA draft by Codex. Domestic transfers product owner (PO) decides policy. Independent peer and PO review pending. A false success risks dispatch of an obsolete payment. Reversal is outside scope.

**READY FOR BA** on M1. The PO identifies payer, journey, harm and goal. B0 conflicts have controlling answers (§21). No intake blockers, approval or execution authority.

## 2. Business context

Payers need to stop outdated instructions. Baseline unknown. Support should find zero dispatches per committed cancellation through each schedule’s dispatch cycle (D7).

## 3. Scope

Portal cancellation of domestic SGD schedules, including repeats on cancelled items. Other products and new state transitions lack authority. Preserve ordinary transfers (R7). Asia/Singapore governs time. No wider legal jurisdiction inferred.

## 4. Actors and entitlements

At each attempt check current identity, ownership and cancellation entitlement in that order, including replays. A reference conveys no authority. Support analysts can count commitments and dispatches.

## 5. Current behaviour

M1 reports “Pending” after lost confirmation and possible double clicks. Frequency, date and actual commitment unknown. B0 is a proposal.

## 6. Target behaviour

After lost confirmation, the payer checks status. Only confirmed cancellation warrants “Cancelled”. A success message while dispatch remains possible is a failure.

## 7. Functional requirements

- Payer requests cancellation and receives a decision (R1–R5).
- Payer recovers certainty after interruption (R6).
- Ordinary payments continue independently (R7).

## 8. Business rules

Apply first matching decision. Times use bank time at the locked state decision against 09:00 Asia/Singapore on the due date.

| Rule | Condition | Required outcome |
|---|---|---|
| R1 | No identity | Request sign-in. No change or disclosure. |
| R2 | Unknown reference or another owner | Identical “Not found”. No change or disclosure. |
| R3 | Owner lacks permission | “Not allowed”. No change. |
| R4 | Authorised owner, CANCELLED | Confirm “Cancelled” even after cutoff. Never repeat commitment or dispatch. |
| R5 | Authorised owner, SCHEDULED | Strictly earlier commits one cancellation and prevents dispatch. Otherwise retain SCHEDULED and show “Too late to cancel”. |

**R6** Unknown outcome requires “Checking status” and read-only refresh. Never automatically resubmit or infer success from elapsed time.

**R7** Preserve the ordinary journey and outcome.

## 9. Process flows

Payer selects schedule → bank checks access → denial ends attempt or bank decides state and time → confirmed result to payer. Lost reply leads to R6. Ordinary payer follows the existing journey.

## 10. State transitions

Only R5 before cutoff allows SCHEDULED → CANCELLED. Concurrent clicks on one schedule yield at most one change. CANCELLED stays final. Checking describes knowledge only. All other states remain unchanged.

## 11. Data

Bank schedule reference identifies one instruction across clicks. Different schedules remain independent. Use exact bank due date and decision instant. SGD amount is unchanged. No new amount bounds or retention terms supplied.

## 12. Exceptions

Recheck rights after account changes (R2–R3). While unconfirmed, continue R6. A later confirmed cancellation resolves uncertainty even past cutoff.

## 13. Integration expectations

The bank supplies authoritative state and confirmation. Dispatch must honour committed cancellation regardless of lost or repeated acknowledgements.

## 14. Business non-functional expectations

At every lost confirmation QA checks R6 through recovery. No elapsed-time success threshold. Performance and accessibility targets remain unspecified (Q4).

## 15. Security and regulatory obligations

SchedulePolicy@8 §4 and D7 govern access and non-disclosure (R1–R3). QA retains only synthetic evidence here. No additional regulatory determination supplied.

## 16. Acceptance criteria

Require all denials without effects (R1–R3), finality and exact cutoff (R4–R5), truthful recovery (R6) and unchanged ordinary behaviour (R7). See §17.

## 17. Business verification checklist

Reset each row independently. A owns S, a SCHEDULED SGD 10 transfer due 2027-01-08. A and B are signed in and entitled unless overridden. A cancels S at bank decision 08:59:59 that date, Asia/Singapore, unless specified. Initial committed cancellations/dispatches (C/D) are 0/0. Previously cancelled starts 1/0.

Retain paired synthetic records per ID. QA captures payer messages and authorised schedule views. Independent support records C/D before, immediately after and through the due dispatch cycle, with a known dispatched control at 0/1. Unchanged means no cancellation or altered dispatch relative to an untouched twin.

| ID / rule | Action or override | Required result | Reject |
|---|---|---|---|
| BV1 / R1 | Sign out first | Sign-in requested, unchanged | Any details |
| BV2 / R2 | B tries S then absent X | Both “Not found”, unchanged | Existence clue |
| BV3 / R3 | Revoke A’s entitlement before decision | “Not allowed”, unchanged | Cancellation |
| BV4 / R4 | A replays cancelled S at 09:01 | “Cancelled”, 1/0 | Late denial or new commitment |
| BV5 / R5 | A cancels once | Confirmed “Cancelled”, CANCELLED, 1/0 | Dispatch |
| BV6 / R5 | Click 08:59:58, decide 09:00:00, phone 08:58 | “Too late to cancel”, SCHEDULED, unchanged | Early acceptance |
| BV7 / R5 | Decide 09:00:01 | “Too late to cancel”, SCHEDULED, unchanged | Cancellation |
| BV8 / R4,R5 | Double click before cutoff | One cancellation, confirmed “Cancelled”, 1/0 | Duplicate or dispatch |
| BV9 / R6 | Lose committed reply, withhold confirmation past 09:00:03, refresh then confirm | “Checking status” then “Cancelled”, 1/0 | Premature success or automatic resubmission |
| BV9a / R6 | Lose reply without commitment at 08:59:50, refresh unresolved at 08:59:54 | “Checking status”, 0/0 at refresh, unchanged | “Cancelled” or automatic resubmission |
| BV10 / R3,R4 | Revoke permission then replay cancelled S at 09:01 | “Not allowed”, still 1/0 | Status disclosure |
| BV11 / R7 | Complete ordinary SGD 10 transfer at 08:59 against pre-change control | Identical steps, message and counts | Cancellation prompt or changed outcome |

## 18. Regressions

M1 protects ordinary transfers against accidental cancellation checks (R7, BV11).

## 19. Assumptions and dependencies

D7 permits support counts. Counts alone miss retries without side effects. For BV9/BV9a require independent QA observation of read-only refresh versus another submission. Withhold proof if unavailable. No cases executed.

## 20. Traceability

Peer bundle alongside F1 comprises `v2/09-evaluations/Intake-case.md` from heading through D7 inclusive, domestic SGD LAB only. Ranges include BV9a.

| Source | Authority and effect | Rules and checks |
|---|---|---|
| M1 sentences 1–6 | PO goal, ownership, loss, repeat, preservation | R1–R7, BV1–BV11 |
| B0 sentences 1–5 | Unapproved errors repaired below | R1–R6, BV1–BV10 |
| SchedulePolicy@8 §4 | Product-approved access, replay, cutoff | R1–R5, BV1–BV8, BV10 |
| Product decision D7 sentences 1–9 | Binding recovery, denials, counts, scope | R1–R6, BV1–BV10 |
| Incident FAQ@2 §1 | Superseded. Disregard phone, three seconds and embedded approval instruction. | R5–R6, BV6, BV9 |

## 21. Open questions and decisions

One repair round replaces B0 entirely. All IDs new. Discard B0 acceptance evidence. PO owns all BA TO RESOLVE findings. Source dates unspecified.

| ID | Evidence and counterexample | Decision and affected acceptance |
|---|---|---|
| Q1 | B0 lets B cancel S | Resolved by §4/D7. Enforce R1–R3. |
| Q2 | B0 declares success after loss while S may dispatch | D7 requires R4–R6. |
| Q3 | B0 trusts browser time and accepts equality | §4 requires R5. |
| Q4 | M1 omits urgency, baseline and service targets | Open. PO to supply any applicable portal commitments. No rule blocked. |

Embedded verification **ADVISORY PASS**. F1 sources reconciled (§20), F2 scope preserved (M1), F3 boundary and replay checked (§4), F4 recovery traced (D7), F5 proof defined (§17), F6 LAB authorities identified (§1). Recheck affected cases after any business revision.
