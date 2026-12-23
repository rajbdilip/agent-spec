# PAY-104 · Feature Review

**Schedule a one-off SGD remittance**  
[Case index](../README.md) · LAB 2.0.0 · 06 / 14

### Worked peer review of F1

**Prior wording, rejected** · A schedule can be cancelled until the worker picks it up.

**Counterexample** · At 09:00 with the worker down two users would see a false cancellation promise.

**Correction applied** · R3 and BV3 require locking at 09:00, independently of worker health.

| Check | Disposition and basis |
|---|---|
| F1 · sources | I1, I2 and K1 reconciled for the exercise. The controlling role is Retail Remittances. |
| F2 · actor and scope | Single-signature retail customer using an active account and saved payee. Authenticated web, domestic SGD and active saved payees. Existing immediate flow stays intact. No recurrence, editing, FX or settlement changes. |
| F3 · rules | Schedule → cancel before cutoff or recheck at 09:00 → submitted, declined or missed. |
| F4 · adverse journey | Protect immediate transfers. No dispatch at or after 10:00. Repeat ticks can recover a failed attempt before expiry but cannot create a second admission. |
| F5 · proof | An eligible schedule produces one accepted transfer, a successful cancellation produces zero and an expired job never runs late. |
| F6 · decision | F1 reflects the scoped exercise decisions in I2. The TFO owns technical dependencies. |

| Rule | Worked acceptance cases |
|---|---|
| R1 | BV1, BV2, BV8, BV9 |
| R2 | BV2, BV6, BV8, BV9, BV10 |
| R3 | BV3, BV6, BV10 |
| R4 | BV4, BV5, BV7 |
| R5 | BV4, BV5, BV7, BV9 |

**FEATURE READY · LAB**. This is a worked example of the expected assessment after correction, not a human endorsement or an implementation grant. Recheck from the original inputs in independent trials.

---

Next · [Technical Context](../Technical-Context.md)
