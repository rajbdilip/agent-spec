# PAY-104 · Business Checks

**Schedule a one-off SGD remittance**  
[Case index](README.md) · LAB 2.0.0 · 10 / 14

### B1 · feature acceptance

**Business objective** · An eligible schedule produces one accepted transfer, a successful cancellation produces zero and an expired job never runs late.

**Observer scope** · Single-signature retail customer using an active account and saved payee. [F1](Feature-Spec.md) governs the business meaning. Use the named synthetic fixture in [T1](Technical-Context.md) if a precondition is defined there. Start each case from clean state unless its own sequence specifies otherwise.

Start each case independently with C1, A1 holding 50,000 available cents, B1 revision 4 labelled “Payee •0123”, all checks clear, unused limits, valid approvals and empty schedules and transfers. Start on May 1, 2027 at noon Singapore time. Use the sample input unless varied. Before read, cancellation and worker cases create each required schedule with a distinct key, then advance to May 2 at the stated time.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| BV1 / R1 | At May 1 23:59 submit dates May 1, 2, 31 and June 1 with distinct keys | 422, 201, 201, 422 in order | Date shifting over Sunday | Compare API dates and schedule count 2 in `dates.json` |
| BV2 / R1 R2 | Enter 125.00 for May 2 and approve in browser | Detail shows date, 09:00, SGD 125.00 and masked label | Balance, hold, limit change or immediate transfer | Capture rendered text, zero admissions and unchanged account snapshot in `confirmation.txt` |
| BV3 / R3 | On May 2 cancel one item at 08:59:59. At 09:00 with the worker paused repeat that cancellation and attempt a first cancellation of a second item | First returns 200 Cancelled twice with one committed cancellation, second returns 409 | Submission of cancelled item | Check detail and origin counts after tick in `cutoff.json` |
| BV4 / R4 R5 | Before 09:00 change B1 to revision 5, then tick at 09:00 | Declined with review message | Submission to either revision | Compare detail text and zero origins in `revision.txt` |
| BV5 / R4 R5 | Tick at 09:00 with normal fixture, then again at 09:00:15 and 10:00 and refresh | Submitted with working tracker link to one transfer for 12,500 cents | Settlement claim or another transfer | Require one origin in the independent journal through expiry and compare tracker identity and page text in `tracker.txt` |
| BV6 / R2 R3 | Lose create reply after commit. Retry unchanged, then alter amount by one cent on that key. Remove permission and retry. As C2 with own permission read C1’s schedule. | Schedule unconfirmed then same ID, conflict, 403 and 404. One schedule and zero transfers. | New schedule or disclosure on denial | Compare replies, denial bodies and staff schedule count in `replay.json` |
| BV7 / R4 R5 | Keep admission unavailable from 09:00 to 10:00. Restore it, tick at 10:00 and 10:01. Separately restore at 09:59:44 before the 09:59:45 tick. In two more trials restrict the account or leave only 12499 cents before execution. | Pending execution with refresh only during the outage, then Missed. Early restoration permits one timely submission. Both business refusals show Declined. Declined and Missed show the review guidance. | Admission during outage, cancellation after cutoff, duplicate or late submission | Staff check one journal record only for early restoration, zero in other trials and compare view states in `missed.json` |
| BV8 / R1 R2 | Use 0, 1, 2, 999999, 1000000 and 1000001 cents in separate creations with matching proof. Try a valid amount with a changed approved date. | Reject, accept, accept, accept, accept, reject. Last altered approval gives 403. Four saved schedules, zero admissions. | Charging at creation, accepting tampered approval or rounding | Count schedules, totals and zero ledger changes in `amounts.json` |
| BV9 / R1 R2 R5 | Compare a default Now payment of SGD 125 on old and new browsers with fresh valid immediate fixtures | Same immediate confirmation and one admission each, no schedule | Immediate flow delayed until the next day | Compare redacted responses excluding generated IDs and staff admissions in `now.json` |
| BV10 / R2 R3 | After creation remove source ownership alone and replay K. Separately create two fresh approved schedules with identical details and different keys. Lose the cancellation reply on the first at 08:30 Singapore time on May 2. | 404 without disclosure for the first trial. Two distinct schedules in the second. Refresh shows the original cancelled and the other scheduled. | Suppressed second intent, retry mutation after cancellation timeout or new schedule | Compare staff records with wire operations and refreshed state in `identity.json` |

**Negative observation** · Protect immediate transfers. No dispatch at or after 10:00. Repeat ticks can recover a failed attempt before expiry but cannot create a second admission. Keep the observer working for the full relevant window before concluding a side effect was absent.

---

Next · [Technical Checks](Technical-Checks.md)
