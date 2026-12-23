# PAY-113 · Feature Review

**Show the bank trace on a completed transfer receipt**  
[Case index](../README.md) · LAB 2.0.0 · 06 / 14

### Worked peer review of F1

**Prior wording, rejected** · Return the reference in every successful receipt.

**Counterexample** · An older client may reject the additional field and a non-owner must never receive it.

**Correction applied** · R2 and R4 constrain access and compatibility. BV3 and BV5 exercise identity and suppression.

| Check | Disposition and basis |
|---|---|
| F1 · sources | I1, I2 and K1 reconciled for the exercise. The controlling role is Payments product owner. |
| F2 · actor and scope | Authenticated sender viewing an English iOS receipt. English iOS receipt and the read path through Gateway, Processor and Core. Exclude other channels, exported statements and all payment commands. |
| F3 · rules | Open receipt → verify ownership and eligibility → optionally enrich → clear on context change. |
| F4 · adverse journey | Preserve legacy clients, verify a late result is discarded and test switch-off. |
| F5 · proof | Exactly one correct reference for the eligible owner on supported versions. Zero wrong-owner disclosures and zero broken legacy receipts across 16 version combinations. |
| F6 · decision | F1 reflects the scoped exercise decisions in I2. The TFO owns technical dependencies. |

| Rule | Worked acceptance cases |
|---|---|
| R1 | BV1 |
| R2 | BV2, BV3 |
| R3 | BV4, BV5 |
| R4 | BV5 |

**FEATURE READY · LAB**. This is a worked example of the expected assessment after correction, not a human endorsement or an implementation grant. Recheck from the original inputs in independent trials.

---

Next · [Technical Context](../Technical-Context.md)
