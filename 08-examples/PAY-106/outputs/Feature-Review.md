# PAY-106 · Feature Review

**Build a daily payment limit service from scratch**  
[Case index](../README.md) · LAB 2.0.0 · 06 / 14

### Worked peer review of F1

**Prior wording, rejected** · Clear unresolved reservations at midnight.

**Counterexample** · A delayed payment could then leave without a corresponding decision.

**Correction applied** · R3 R4, BV5 and BV6 preserve the original day and require a stable decision across retries.

| Check | Disposition and basis |
|---|---|
| F1 · sources | I1, I2 and K1 reconciled for the exercise. The controlling role is Retail Risk. |
| F2 · actor and scope | Owner with fresh approval for cap changes, payment orchestrator for reservations. Newly enrolled retail SGD customers within tenant, with no migration. The service owns limits and decisions. Payment execution, UI and actual routing remain outside. |
| F3 · rules | Change cap → immediate decrease or pending increase. Reserve → confirm, release or reconcile. |
| F4 · adverse journey | A five-minute-old proof must not move the twelve-hour waiting period earlier. Preserve prior-day decisions. |
| F5 · proof | No payment above remaining capacity is authorised. A confirmed reservation counts once even after repeated requests. |
| F6 · decision | F1 reflects the scoped exercise decisions in I2. The TFO owns technical dependencies. |

| Rule | Worked acceptance cases |
|---|---|
| R1 | BV1, BV4 |
| R2 | BV1, BV2, BV3 |
| R3 | BV3, BV4, BV5 |
| R4 | BV5, BV6 |
| R5 | BV6 |

**FEATURE READY · LAB**. This is a worked example of the expected assessment after correction, not a human endorsement or an implementation grant. Recheck from the original inputs in independent trials.

---

Next · [Technical Context](../Technical-Context.md)
