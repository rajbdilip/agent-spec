# PAY-114 · Business Checks

**Review and approve a corporate payment in Angular**  
[Case index](README.md) · LAB 2.0.0 · 10 / 14

### B1 · feature acceptance

**Business objective** · One approval for each confirmed eligible review in the success trials, zero approvals on refusal or cancellation, and zero repeat submissions after a lost reply.

**Observer scope** · Eligible corporate checker distinct from the maker. [F1](Feature-Spec.md) governs the business meaning. Use the named synthetic fixture in [T1](Technical-Context.md) if a precondition is defined there. Start each case from clean state unless its own sequence specifies otherwise.

Start each trial with empty sinks and zero calls and approvals. Checker C2 in organisation A opens P40. Unless overridden, a valid pending submission commits and a simulated pre-commit error leaves the record pending. The isolated service returns this record in 20 ms.

```json
{"ref":"P40","debit":"••••0042","beneficiary":"Acorn Tools","amountMinor":125005,"currency":"SGD","maker":"M1","canApprove":true,"status":"PENDING","version":7}
```

Maker M1 and viewer V3 receive false permission. Organisation B's C2 sees the same reference with “Birch Parts”, 900 cents and false permission. Default approval commits at 10 ms after dispatch and replies at 20 ms with P40, version 8 and APPROVED. Subsequent reads show the updated record with false permission. A maker amendment changes the pending amount to 125105 cents and version to 8. A subsequent valid approval returns version 9. Refusals and conflicts never commit. Use a virtual clock, a request journal, an independent service ledger and a recorder of focus, live regions and every rendered state. Observe delayed callbacks even after cancellation. Start each variant independently unless a sequence is specified.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| BV1 / R1 R2 R3 | C2 opens, reviews and confirms | Detail and dialog show P40, ••••0042, Acorn Tools, SGD 1,250.05. Then Approved. Execution pending. | Changed amount or settlement claim | Compare both projections, final copy and one ledger approval in `review.json` |
| BV2 / R1 | Open as M1, V3 and then with GET 403 | Two View only screens then Access unavailable without details | Review control or POST | Compare accessible actions, denial tree and journal in `viewers.json` |
| BV3 / R2 R5 | Use keyboard only. Escape once, cancel once, then confirm | Focus returns twice. Third dialog announces submission and focuses approval result | Earlier submission or focus escape | Compare focus, live text and cumulative POST counts 0, 0, 1 in `keyboard.json` |
| BV4 / R2 R3 | Amend during review. Confirm, reload, review again and confirm | Conflict message alone with Reload. Next dialog shows SGD 1,251.05. One approval at version 9 | Silent acceptance of changed amount | Compare ordered screens, posted versions 7 then 8 and ledger in `amendment.json` |
| BV5 / R3 R4 | Lose the reply after commit. Wait 5 seconds then Check status | Unconfirmed then approved. Two GETs and one POST | Second approval or premature success | Compare timed text, calls and single commit in `lost-reply.json` |

**Negative observation** · Never approve changed details silently or display the prior organisation’s payment. Keep the observer working for the full relevant window before concluding a side effect was absent.

---

Next · [Technical Checks](Technical-Checks.md)
