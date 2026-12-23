# PAY-104 · Feature Spec

**Schedule a one-off SGD remittance**  
[Case index](README.md) · LAB 2.0.0 · 05 / 14

### F1 · Product route · agreed for the exercise

**Owner** · Retail Remittances. The BA maintains F1. [Intent](Business-Intent.md), [source extracts](Knowledge-Base.md), [owner decisions](Clarifications.md) are its versioned inputs. Each R ID is local to PAY-104.

**Current situation** · The browser supports immediate transfers only.

**Need** · I want customers to schedule a one-off transfer ahead of payday and cancel it before we send it. For example, enter SGD 125.00 on May 1 for May 2.

**Scope and exclusions** · Authenticated web, domestic SGD and active saved payees. Existing immediate flow stays intact. No recurrence, editing, FX or settlement changes.

**Actors and access** · Single-signature retail customer using an active account and saved payee. Rights, data constraints and failure decisions follow the applicable rules below.

### Target journey and transitions

Customer chooses Later or retains Now. A valid schedule creates an identity without moving money. Before cutoff the owner can cancel. During the execution window eligibility determines submission or decline. An unsubmitted schedule at expiry becomes missed. Submitted links to the ordinary tracker.

**State and outcome summary** · Schedule → cancel before cutoff or recheck at 09:00 → submitted, declined or missed.

### Requirements and decision rules

- **R1** A single-signature customer can schedule a transfer from their active SGD account to their own active saved domestic payee. Reuse immediate-payment approval bound to the full instruction including date. Accept 1 to 1,000,000 cents inclusive. Use the bank clock in `Asia/Singapore`. Allow tomorrow through calendar day 30 inclusive, including weekends and holidays. At 23:59 on 2027-05-01 the last date is May 31. Reject invalid inputs before saving.
- **R2** Show “Scheduled for 09:00 Singapore time” with date, SGD amount and existing masked payee label. Save the approved payee revision. Do not hold funds, reserve a limit or post a transfer. After a lost confirmation show “Schedule unconfirmed” and offer only same-key retry. A replay by the same authorised owner with identical typed fields returns the original identity and current state even if the original date is now ineligible. Reject changed details under the key. A separately approved fresh key is a new intent. Require current scheduling permission and source ownership before replay. Never disclose details on denial.
- **R3** Only the owner with active scheduling rights can read or cancel. A cancellation timeout calls for refreshing the schedule, never creating a replacement. Under the schedule lock, cancellation succeeds strictly before 09:00 on the chosen date. A repeated successful cancellation remains successful. At or after cutoff a still-scheduled item is locked for execution, even when the worker is down.
- **R4** From 09:00 inclusive to 10:00 exclusive, recheck eligibility, payee revision, current available funds, sanctions and daily limit using existing transfer policy. A changed or disabled payee, closed or restricted account, insufficient funds, blocked transfer or exhausted limit means terminal `DECLINED`. Never substitute new payee details. Technical admission faults leave work retryable. While still scheduled after cutoff display “Pending execution. Refresh status.” with no cancellation or resubmission action. At 10:00 or later mark remaining unsubmitted work `MISSED`.
- **R5** Authorize at most one transfer per schedule. Show `SUBMITTED` with a link to the normal transfer tracker after durable acceptance. Settlement remains pending. Show “Cancelled”, “Declined” or “Missed” for the corresponding terminal states. For declined or missed items show “No transfer submitted. Review before scheduling again.”

### Acceptance and protected behaviour

An eligible schedule produces one accepted transfer, a successful cancellation produces zero and an expired job never runs late.

Protect immediate transfers. No dispatch at or after 10:00. Repeat ticks can recover a failed attempt before expiry but cannot create a second admission.

**Harm to prevent** · Execution of a cancelled or expired instruction or payment to an altered beneficiary.

| Case / rule | Situation and action | Expected outcome | Prohibited result |
|---|---|---|---|
| BV1 / R1 | At May 1 23:59 submit dates May 1, 2, 31 and June 1 with distinct keys | 422, 201, 201, 422 in order | Date shifting over Sunday |
| BV2 / R1 R2 | Enter 125.00 for May 2 and approve in browser | Detail shows date, 09:00, SGD 125.00 and masked label | Balance, hold, limit change or immediate transfer |
| BV3 / R3 | On May 2 cancel one item at 08:59:59. At 09:00 with the worker paused repeat that cancellation and attempt a first cancellation of a second item | First returns 200 Cancelled twice with one committed cancellation, second returns 409 | Submission of cancelled item |
| BV4 / R4 R5 | Before 09:00 change B1 to revision 5, then tick at 09:00 | Declined with review message | Submission to either revision |
| BV5 / R4 R5 | Tick at 09:00 with normal fixture, then again at 09:00:15 and 10:00 and refresh | Submitted with working tracker link to one transfer for 12,500 cents | Settlement claim or another transfer |
| BV6 / R2 R3 | Lose create reply after commit. Retry unchanged, then alter amount by one cent on that key. Remove permission and retry. As C2 with own permission read C1’s schedule. | Schedule unconfirmed then same ID, conflict, 403 and 404. One schedule and zero transfers. | New schedule or disclosure on denial |
| BV7 / R4 R5 | Keep admission unavailable from 09:00 to 10:00. Restore it, tick at 10:00 and 10:01. Separately restore at 09:59:44 before the 09:59:45 tick. In two more trials restrict the account or leave only 12499 cents before execution. | Pending execution with refresh only during the outage, then Missed. Early restoration permits one timely submission. Both business refusals show Declined. Declined and Missed show the review guidance. | Admission during outage, cancellation after cutoff, duplicate or late submission |
| BV8 / R1 R2 | Use 0, 1, 2, 999999, 1000000 and 1000001 cents in separate creations with matching proof. Try a valid amount with a changed approved date. | Reject, accept, accept, accept, accept, reject. Last altered approval gives 403. Four saved schedules, zero admissions. | Charging at creation, accepting tampered approval or rounding |
| BV9 / R1 R2 R5 | Compare a default Now payment of SGD 125 on old and new browsers with fresh valid immediate fixtures | Same immediate confirmation and one admission each, no schedule | Immediate flow delayed until the next day |
| BV10 / R2 R3 | After creation remove source ownership alone and replay K. Separately create two fresh approved schedules with identical details and different keys. Lose the cancellation reply on the first at 08:30 Singapore time on May 2. | 404 without disclosure for the first trial. Two distinct schedules in the second. Refresh shows the original cancelled and the other scheduled. | Suppressed second intent, retry mutation after cancellation timeout or new schedule |

[Business checklist B1](Business-Checks.md) is part of this feature revision. It supplies the full seed, observation methods and evidence. Keep the R and BV identifiers intact.

**Decision boundary** · Preserve every existing outcome outside this scope. No other permission, fee, processing deadline or jurisdiction is implied. Technical constraints and dependencies are supplied separately by the TFO. No unresolved material business question remains in this synthetic revision. Retail Remittances owns changes. An independent reviewer records the decision against this exact revision.

---

Guided walkthrough only · [Feature Review](outputs/Feature-Review.md)
