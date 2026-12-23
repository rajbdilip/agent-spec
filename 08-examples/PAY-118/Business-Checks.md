# PAY-118 · Business Checks

**Process IBM MQ return notices without duplicate investigations**  
[Case index](README.md) · LAB 2.0.0 · 10 / 14

### B1 · feature acceptance

**Business objective** · One case per distinct valid return reference after normal processing. Every exhausted or rejected delivery remains traceable to one review message. No duplicate case, missing notice or automatic refund in the recovery trials.

**Observer scope** · Trusted return feed, investigation handler and restricted review operator. [F1](Feature-Spec.md) governs the business meaning. Use the named synthetic fixture in [T1](Technical-Context.md) if a precondition is defined there. Start each case from clean state unless its own sequence specifies otherwise.

For both suites start with empty queues, inbox and case register, no alerts and zero financial calls. Use two replicas, an open gate and the approved switch connection. M1 carries `{"returnId":"RT7001","paymentId":"P700","amountMinor":1250,"currency":"SGD"}`. M1 through M8 have distinct 24-byte message IDs filled with the matching byte 01 through 08 in hex and the same 24-byte correlation ID filled with AA. Default BackoutCount is zero. Deliver sequentially unless raced. Reset between independent trials. For TV2 hold both consumers until the failed worker’s transactions resolve and the pre-redelivery snapshot is captured. Observe after drain or at the stated paused barrier. Counts are input messages, committed inbox rows, desk cases and review messages, in order.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| BV1 / R1 | Deliver M1 then M2 with RT7002 and unchanged payment and amount | Two OPEN cases for SGD 12.50 each. Counts 0,2,2,0 | Merging on payment or initiating a refund | Sum desk export and inspect payment spy in `distinct.csv` |
| BV2 / R2 | Deliver M1, close its case, restart workers, send M2 with fields reversed and extra whitespace | Same CLOSED case, counts 0,1,1,0 | Reopening or a second case | Compare desk IDs and status history in `closed.json` |
| BV3 / R2 R3 | Deliver M1 then M2 for 1251 under RT7001 | Original SGD 12.50 only, one CONFLICT with M2 evidence and alert. Counts 0,1,1,1 | Overwriting the first amount | Verify case and inbox contain M1 at 1250 while independent CONFLICT decode preserves M2 at 1251, both RT7001 in `changed.json` |
| BV4 / R1 R3 | Send M1 with zero cents then valid M2 under RT7001 | One INVALID for M1, one OPEN case for M2. Counts 0,1,1,1 | Invalid claim or blocked valid work | Inspect desk and restricted review timeline in `invalid.json` |
| BV5 / R4 | Keep storage unavailable through three attempts on M1 and allow fourth delivery | One EXHAUSTED at count three and alert. Counts 0,0,0,1 | Fourth storage attempt or lost notice | Compare desk, broker and storage counters in `exhausted.json` |

**Negative observation** · Two distinct returns on one payment stay distinct. Never infer that a backed-out message has no recorded case. Keep the observer working for the full relevant window before concluding a side effect was absent.

---

Next · [Technical Checks](Technical-Checks.md)
