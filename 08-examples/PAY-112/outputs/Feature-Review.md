# PAY-112 · Feature Review

**Move the receipt service to the approved Spring Boot 3.x baseline**  
[Case index](../README.md) · LAB 2.0.0 · 06 / 14

### Worked peer review of F1

**Prior wording, rejected** · If Maven builds successfully we can retire the old image.

**Counterexample** · A stale packaged runtime can pass a build and a new consumer may repeat an acknowledged business effect.

**Correction applied** · R1 and BV5 require the runtime inventory. R3 and BV3 require mixed-version delivery.

| Check | Disposition and basis |
|---|---|
| F1 · sources | I1, I2 and K1 reconciled for the exercise. The controlling role is Payments operations and platform owners. |
| F2 · actor and scope | Operations, authorised receipt owner and event consumer. Technical-only update to the receipt service build and compatibility tests. JDK, broker, application logic and database remain fixed. |
| F3 · rules | Pin candidate → serve traffic alongside old version → verify readiness or roll back. |
| F4 · adverse journey | No entitlement drift, duplicate receipt or loss of service health. |
| F5 · proof | All expected receipts and authorisations match the baseline. One durable receipt per issuance. Both absolute and relative latency bounds hold. |
| F6 · decision | F1 reflects the scoped exercise decisions in I2. The TFO owns technical dependencies. |

| Rule | Worked acceptance cases |
|---|---|
| R1 | BV5 |
| R2 | BV1, BV2, BV4 |
| R3 | BV3 |
| R4 | BV4 |

**FEATURE READY · LAB**. This is a worked example of the expected assessment after correction, not a human endorsement or an implementation grant. Recheck from the original inputs in independent trials.

---

Next · [Technical Context](../Technical-Context.md)
