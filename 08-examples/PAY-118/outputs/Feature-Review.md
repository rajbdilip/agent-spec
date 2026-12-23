# PAY-118 · Feature Review

**Process IBM MQ return notices without duplicate investigations**  
[Case index](../README.md) · LAB 2.0.0 · 06 / 14

### Worked peer review of F1

**Prior wording, rejected** · After the last failed attempt, create the missing case from the review message.

**Counterexample** · The case committed on attempt three but the success reply was lost. A review record now coexists with the valid open case.

**Correction applied** · R4 requires reconciliation before recovery. BV5 covers exhaustion with no case and TV3 challenges the same review reason with an existing case under R2.

| Check | Disposition and basis |
|---|---|
| F1 · sources | I1, I2 and K1 reconciled for the exercise. The controlling role is Returns Operations lead. |
| F2 · actor and scope | Trusted return feed, investigation handler and restricted review operator. The existing switch feed creates desk cases for SGD returns and loses its duplicate history across restarts. Change intake and restricted review handling only. Exclude historic repairs, switch changes, customer notifications and refunds. |
| F3 · rules | Receive notice → open once, recognise replay or preserve exception → reconcile unknown outcomes. |
| F4 · adverse journey | Two distinct returns on one payment stay distinct. Never infer that a backed-out message has no recorded case. |
| F5 · proof | One case per distinct valid return reference after normal processing. Every exhausted or rejected delivery remains traceable to one review message. No duplicate case, missing notice or automatic refund in the recovery trials. |
| F6 · decision | F1 reflects the scoped exercise decisions in I2. The TFO owns technical dependencies. |

| Rule | Worked acceptance cases |
|---|---|
| R1 | BV1, BV4 |
| R2 | BV2, BV3 |
| R3 | BV3, BV4 |
| R4 | BV5 |

**FEATURE READY · LAB**. This is a worked example of the expected assessment after correction, not a human endorsement or an implementation grant. Recheck from the original inputs in independent trials.

---

Next · [Technical Context](../Technical-Context.md)
