# PAY-116 · Feature Review

**Confirm an Android payment and recover a lost result**  
[Case index](../README.md) · LAB 2.0.0 · 06 / 14

### Worked peer review of F1

**Prior wording, rejected** · If the app restarts and the bank still shows READY, let the customer confirm again.

**Counterexample** · QA killed the app after saving Q70 and before dispatch. The same READY read could occur if the first request had already left the phone but had not yet reached the bank. The screen cannot distinguish these cases.

**Correction applied** · R2 preserves the reference before dispatch and R4 keeps recovery read-only after READY. BV4 requires the warning until authoritative expiry. BV5 recovers the original review ahead of Q71 when the first request was admitted.

| Check | Disposition and basis |
|---|---|
| F1 · sources | I1, I2 and K1 reconciled for the exercise. The controlling role is Retail transfers product owner. |
| F2 · actor and scope | Payer reviewing one authorised payment on Android. Replace the screen-only handling of confirmation in the English Android domestic SGD flow. Reuse immutable reviews, the existing approval broker and protected local storage. Exclude review creation, cross-device coordination, authentication changes, cancellations, server changes and accounting entries. |
| F3 · rules | Review debit and fee → confirm once → inspect status if outcome is uncertain. |
| F4 · adverse journey | A restart or late reply must not trigger another admission. |
| F5 · proof | For each admitted T1/U1/A/Q70 attempt require exactly one SGD 125.30 total debit instruction including fee and one confirmation POST, even after rotation or process death. For the pre-dispatch crash require zero admissions and no new confirmation until the bank reports expiry. |
| F6 · decision | F1 reflects the scoped exercise decisions in I2. The TFO owns technical dependencies. |

| Rule | Worked acceptance cases |
|---|---|
| R1 | BV1, BV6 |
| R2 | BV1, BV2 |
| R3 | BV1, BV3, BV4, BV5, BV6 |
| R4 | BV3, BV4, BV5 |
| R5 | BV5 |

**FEATURE READY · LAB**. This is a worked example of the expected assessment after correction, not a human endorsement or an implementation grant. Recheck from the original inputs in independent trials.

---

Next · [Technical Context](../Technical-Context.md)
