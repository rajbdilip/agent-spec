# PAY-116 · Business Checks

**Confirm an Android payment and recover a lost result**  
[Case index](README.md) · LAB 2.0.0 · 10 / 14

### B1 · feature acceptance

**Business objective** · For each admitted T1/U1/A/Q70 attempt require exactly one SGD 125.30 total debit instruction including fee and one confirmation POST, even after rotation or process death. For the pre-dispatch crash require zero admissions and no new confirmation until the bank reports expiry.

**Observer scope** · Payer reviewing one authorised payment on Android. [F1](Feature-Spec.md) governs the business meaning. Use the named synthetic fixture in [T1](Technical-Context.md) if a precondition is defined there. Start each case from clean state unless its own sequence specifies otherwise.

Reset both suites per trial. Payer U1 in T1 opens A with Q70, empty slots, no calls, approvals or payments. The server returns

```json
{"account":"A","review":"Q70","source":"••••0042","beneficiary":"Orchid Books","ending":"••••0017","currency":"SGD","amountMinor":12505,"feeMinor":25,"state":"READY"}
```

Both masks require four bullets then four ASCII digits. U1's other review Q71 uses 900 cents. U2's A has its own Q70 for Birch Cafe, 700 cents and ending ••••3288. Each simulated request replies at 20 ms. The broker approves 10 ms after Confirm. Reservation and dispatch follow immediately unless faulted. Admission at 10 ms after dispatch changes READY to PROCESSING and records one payment. Reads return current state. Completion requires a separate bank event. Rejections and access refusals before admission create no payment. At server second 60, remaining READY reviews become EXPIRED permanently. A virtual clock controls all barriers. Count GETs from first open. Await each action unless timed. For interrupted admissions, kill at 15 ms after dispatch and restart at 100 ms unless varied.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| BV1 / R1 R2 R3 | Review Q70, confirm, then bank completes and payer reopens Q70 | ••••0042, Orchid Books ••••0017, SGD 125.05 plus SGD 0.25 gives SGD 125.30. Processing then completed | Completion before bank event or extra payment | Compare the rendered values to the independent committed service record for T1/U1/A/Q70. Assert one instruction with amount 12505, fee 25 and total debit 12530 cents in `amounts.json` |
| BV2 / R2 | Cancel approval then leave | Review unlocked after cancellation, empty recovery slot | POST or admission | Inspect action tree, store and request journal in `cancel.json` |
| BV3 / R3 R4 | Lose reply after admission. Wait 3 s from dispatch then Check status | Unknown warning then Payment processing, two GETs, one POST, empty slot | Repeated submission or completion claim | Compare timed screens and request counts in `lost.json` |
| BV4 / R3 R4 | Drop submission before admission. Check after timeout and again at server second 61 | Warning persists on READY, then expired message, slot cleared, zero payments | Confirm while unresolved or local expiry decision | Compare service states, slot and button history in `expired.json` |
| BV5 / R3 R4 R5 | Kill after admission before reply. Reopen via Q71 as U1 | First read after restart targets Q70. Show Payment processing, then clear slot | Q71 action or second POST | Inspect navigation, slot and server journal in `restart.json` |
| BV6 / R1 R3 | Use TalkBack at 200% font on 360 dp portrait, confirm with bank rejection | All details in R1 order, Confirm reachable, decline announced once, no payment | Clipped amount or resubmit action | Record scroll bounds, speech order and zero admissions in `talkback.txt` |

**Negative observation** · A restart or late reply must not trigger another admission. Keep the observer working for the full relevant window before concluding a side effect was absent.

---

Next · [Technical Checks](Technical-Checks.md)
