# PAY-107 · Feature Review

**Connect domestic transfers to a new clearing network**  
[Case index](../README.md) · LAB 2.0.0 · 06 / 14

### Worked peer review of F1

**Prior wording, rejected** · If the network cannot find a payment, return the money to the sender.

**Counterexample** · A 404 at the first inquiry can precede a valid acceptance. The initial credit may still settle.

**Correction applied** · R2 and R3 retain the hold and allow inquiry only. BV3 requires one unresolved case without a terminal result, and BV5 covers a conflicting success response.

| Check | Disposition and basis |
|---|---|
| F1 · sources | I1, I2 and K1 reconciled for the exercise. The controlling role is Domestic Payments product owner. |
| F2 · actor and scope | Domestic processor, clearing adapter and reconciliation operator. Add a RIVER adapter for funded domestic SGD payments to an existing clearing service. Keep route selection, funding, the bridge ledger, notifications, fraud controls and other rail adapters unchanged. |
| F3 · rules | Processing → final network decision or unresolved status → reconcile by original identity. |
| F4 · adverse journey | An uncertain send cannot justify a second credit or an invented rejection. |
| F5 · proof | For P7001, observe at most one submission and one applied terminal result. All unresolved examples retain the single hold and reach one review case by the end of their scheduled checks. |
| F6 · decision | F1 reflects the scoped exercise decisions in I2. The TFO owns technical dependencies. |

| Rule | Worked acceptance cases |
|---|---|
| R1 | BV1, BV4 |
| R2 | BV1, BV2, BV3, BV5 |
| R3 | BV3, BV5 |
| R4 | BV2, BV4 |

**FEATURE READY · LAB**. This is a worked example of the expected assessment after correction, not a human endorsement or an implementation grant. Recheck from the original inputs in independent trials.

---

Next · [Technical Context](../Technical-Context.md)
