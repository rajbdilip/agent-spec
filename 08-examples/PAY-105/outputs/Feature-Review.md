# PAY-105 · Feature Review

**Validate an SGD beneficiary before saving**  
[Case index](../README.md) · LAB 2.0.0 · 06 / 14

### Worked peer review of F1

**Prior wording, rejected** · When the directory returns 404, tell the customer that the details do not match.

**Counterexample** · The directory owner distinguishes its business reply ABSENT from a failed HTTP call. QA disconnects the directory immediately after a genuine non-match. The draft gives the same advice despite having no comparison.

**Correction applied** · R3 and BV3 require identical UNCONFIRMED results for the four completed negative comparisons. R3, R4 and BV4 require a fresh 503 CHECK_UNAVAILABLE during an outage.

| Check | Disposition and basis |
|---|---|
| F1 · sources | I1, I2 and K1 reconciled for the exercise. The controlling role is Payee Product owner. |
| F2 · actor and scope | Authenticated retail customer authorised to validate a payee. The current retail service reads and saves payees. Add a comparison endpoint for domestic SGD accounts at L01 and L02 with a consumer contract. Existing save, approval and transfer journeys stay unchanged. |
| F3 · rules | Enter bank, account and name → check permissions and quota → return a bounded comparison result or uncertainty. |
| F4 · adverse journey | Never disclose the directory's stored name. Verify the shared quota at a minute boundary. |
| F5 · proof | Both valid name variants must match, all four non-match classes must return indistinguishable public responses, and no validation may create a payee or payment. |
| F6 · decision | F1 reflects the scoped exercise decisions in I2. The TFO owns technical dependencies. |

| Rule | Worked acceptance cases |
|---|---|
| R1 | BV1, BV5 |
| R2 | BV1, BV2 |
| R3 | BV1, BV2, BV3, BV4 |
| R4 | BV4 |
| R5 | BV5 |

**FEATURE READY · LAB**. This is a worked example of the expected assessment after correction, not a human endorsement or an implementation grant. Recheck from the original inputs in independent trials.

---

Next · [Technical Context](../Technical-Context.md)
