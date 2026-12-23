# PAY-109 · Feature Review

**Extract transfer amount validation without changing decisions**  
[Case index](../README.md) · LAB 2.0.0 · 06 / 14

### Worked peer review of F1

**Prior wording, rejected** · Reject zero amounts before checking the number of decimal places.

**Counterexample** · A QA analyst tries SGD 0.000. The draft returns RANGE while both existing channels are required to return PRECISION. Testing only 0.00 would miss the change.

**Correction applied** · R2 and R3 put precision ahead of range. BV3 requires PRECISION for SGD 0.000 and JPY 1.0, then RANGE for SGD 0.00 in both envelopes.

| Check | Disposition and basis |
|---|---|
| F1 · sources | I1, I2 and K1 reconciled for the exercise. The controlling role is Domestic transfers product owner. |
| F2 · actor and scope | Customer using preview and authorised adviser using the staff check. Extract the duplicated amount checks behind retail preview and assisted-service validation into one shared rule. Preserve the two public contracts, currency list and limits. Exclude submission, pricing, FX, eligibility and localisation. |
| F3 · rules | Read amount → evaluate the shared rule → retain each caller’s existing response. |
| F4 · adverse journey | Preserve channel-specific error precedence and audits under concurrent mixed currencies. |
| F5 · proof | All 180 channel and input combinations must preserve their baseline status and payload and agree with the independent decision table. Six repeated successful checks must create zero payment, ledger or outbox rows. |
| F6 · decision | F1 reflects the scoped exercise decisions in I2. The TFO owns technical dependencies. |

| Rule | Worked acceptance cases |
|---|---|
| R1 | BV1, BV5 |
| R2 | BV2, BV3, BV4 |
| R3 | BV1, BV3, BV4 |
| R4 | BV5 |

**FEATURE READY · LAB**. This is a worked example of the expected assessment after correction, not a human endorsement or an implementation grant. Recheck from the original inputs in independent trials.

---

Next · [Technical Context](../Technical-Context.md)
