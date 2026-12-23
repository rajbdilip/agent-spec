# PAY-102 · Feature Review

**Prevent duplicate payment instructions on simultaneous retry**  
[Case index](../README.md) · LAB 2.0.0 · 06 / 14

### Worked peer review of F1

**Prior wording, rejected** · A matching receipt on both devices proves that no duplicate was sent.

**Counterexample** · An extra transfer can be committed without its own receipt.

**Correction applied** · R1 requires one journal instruction in BV1. TV1 independently scans for unjoined transfers.

| Check | Disposition and basis |
|---|---|
| F1 · sources | I1, I2 and K1 reconciled for the exercise. The controlling role is Remittance product owner. |
| F2 · actor and scope | Authenticated payer with current source and beneficiary rights. Immediate authenticated domestic SGD remittances. Exclude settlement redesign, reversing historic duplicates and UI changes. |
| F3 · rules | Submit → accepted, refused or uncertain. Same-key retry recovers one committed result. |
| F4 · adverse journey | Independently count every admission. A repeated response is insufficient proof. |
| F5 · proof | The journal records exactly one instruction for the original amount on a successful same-request replay. In the SGD 125.00 fixture, one key yields one instruction for SGD 125.00 and two deliberate keys yield two totalling SGD 250.00. |
| F6 · decision | F1 reflects the scoped exercise decisions in I2. The TFO owns technical dependencies. |

| Rule | Worked acceptance cases |
|---|---|
| R1 | BV1, BV5 |
| R2 | BV2 |
| R3 | BV3, BV5 |
| R4 | BV4 |
| R5 | BV5 |

**FEATURE READY · LAB**. This is a worked example of the expected assessment after correction, not a human endorsement or an implementation grant. Recheck from the original inputs in independent trials.

---

Next · [Technical Context](../Technical-Context.md)
