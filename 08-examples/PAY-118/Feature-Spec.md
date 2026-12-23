# PAY-118 · Feature Spec

**Process IBM MQ return notices without duplicate investigations**  
[Case index](README.md) · LAB 2.0.0 · 05 / 14

### F1 · Product route · agreed for the exercise

**Owner** · Returns Operations lead. The BA maintains F1. [Intent](Business-Intent.md), [source extracts](Knowledge-Base.md), [owner decisions](Clarifications.md) are its versioned inputs. Each R ID is local to PAY-118.

**Current situation** · A redelivered return can be mistaken for another investigation.

**Need** · I keep seeing two investigations for the same returned payment after our switch retries a notice. I want the desk to see only one case for a return of SGD 12.50, even after a restart. The team also needs to find notices we could not process.

**Scope and exclusions** · The existing switch feed creates desk cases for SGD returns and loses its duplicate history across restarts. Change intake and restricted review handling only. Exclude historic repairs, switch changes, customer notifications and refunds.

**Actors and access** · Trusted return feed, investigation handler and restricted review operator. Rights, data constraints and failure decisions follow the applicable rules below.

### Target journey and transitions

The switch delivers a return. The desk sees a new open case, an unchanged existing case on retry, or a restricted review item for conflicting or unreadable facts. A storage interruption allows redelivery. After three backouts the supervisor checks review evidence against the case register, including closed cases. If review storage fails, intake pauses until the queue owner and desk reconcile the outstanding notice.

**State and outcome summary** · Receive notice → open once, recognise replay or preserve exception → reconcile unknown outcomes.

### Requirements and decision rules

**R1** Open one investigation per valid return reference. Two notices about the same payment can describe different returns. For example, two distinct returns of SGD 12.50 each on payment P700 require two cases totalling SGD 25.00. No notice moves money or changes customer status.

**R2** The switch owns a globally unique immutable return reference. Resending the same facts under that reference must leave the original case untouched, even after closure or a transport identity change. Different valid facts under that reference require conflict review. Never replace the original or create another investigation.

**R3** Keep malformed notices and conflicts in a restricted review queue with their original evidence and reason. Keep one review record per offending physical message, including separate republished copies. A bad notice cannot reserve a return reference or block a later valid notice when review storage is healthy.

**R4** Never discard a notice because storage, processing or acknowledgement failed. After three backed-out deliveries, send the next delivery for review before normal processing. Exhaustion describes delivery history. A case may already exist. Operations must reconcile against the register before deciding any recovery. Stop consumption if review evidence cannot be saved.

### Acceptance and protected behaviour

One case per distinct valid return reference after normal processing. Every exhausted or rejected delivery remains traceable to one review message. No duplicate case, missing notice or automatic refund in the recovery trials.

Two distinct returns on one payment stay distinct. Never infer that a backed-out message has no recorded case.

**Harm to prevent** · A duplicate investigation could lead two agents to refund the same return. A notice acknowledged too early could disappear before anyone sees a case.

| Case / rule | Situation and action | Expected outcome | Prohibited result |
|---|---|---|---|
| BV1 / R1 | Deliver M1 then M2 with RT7002 and unchanged payment and amount | Two OPEN cases for SGD 12.50 each. Counts 0,2,2,0 | Merging on payment or initiating a refund |
| BV2 / R2 | Deliver M1, close its case, restart workers, send M2 with fields reversed and extra whitespace | Same CLOSED case, counts 0,1,1,0 | Reopening or a second case |
| BV3 / R2 R3 | Deliver M1 then M2 for 1251 under RT7001 | Original SGD 12.50 only, one CONFLICT with M2 evidence and alert. Counts 0,1,1,1 | Overwriting the first amount |
| BV4 / R1 R3 | Send M1 with zero cents then valid M2 under RT7001 | One INVALID for M1, one OPEN case for M2. Counts 0,1,1,1 | Invalid claim or blocked valid work |
| BV5 / R4 | Keep storage unavailable through three attempts on M1 and allow fourth delivery | One EXHAUSTED at count three and alert. Counts 0,0,0,1 | Fourth storage attempt or lost notice |

[Business checklist B1](Business-Checks.md) is part of this feature revision. It supplies the full seed, observation methods and evidence. Keep the R and BV identifiers intact.

**Decision boundary** · Preserve every existing outcome outside this scope. No other permission, fee, processing deadline or jurisdiction is implied. Technical constraints and dependencies are supplied separately by the TFO. No unresolved material business question remains in this synthetic revision. Returns Operations lead owns changes. An independent reviewer records the decision against this exact revision.

---

Guided walkthrough only · [Feature Review](outputs/Feature-Review.md)
