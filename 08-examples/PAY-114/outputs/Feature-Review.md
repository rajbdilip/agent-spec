# PAY-114 · Feature Review

**Review and approve a corporate payment in Angular**  
[Case index](../README.md) · LAB 2.0.0 · 06 / 14

### Worked peer review of F1

**Prior wording, rejected** · After five seconds, show Approval failed and re-enable Confirm.

**Counterexample** · QA loses the response after the service commits at 10 ms. The checker would see a failure even though P40 is already approved at version 8.

**Correction applied** · R4 and BV5 require an unconfirmed message followed by an explicit status read. R3 limits the resulting message to approval, with execution pending.

| Check | Disposition and basis |
|---|---|
| F1 · sources | I1, I2 and K1 reconciled for the exercise. The controlling role is Corporate Payments Product owner. |
| F2 · actor and scope | Eligible corporate checker distinct from the maker. Extend the English corporate web detail for a single SGD payment. Keep the existing approval service, signing policy and execution flow. Leave batch work, editing and rejection outside this change. |
| F3 · rules | Review current version → confirm or cancel → show definitive outcome or query status. |
| F4 · adverse journey | Never approve changed details silently or display the prior organisation’s payment. |
| F5 · proof | One approval for each confirmed eligible review in the success trials, zero approvals on refusal or cancellation, and zero repeat submissions after a lost reply. |
| F6 · decision | F1 reflects the scoped exercise decisions in I2. The TFO owns technical dependencies. |

| Rule | Worked acceptance cases |
|---|---|
| R1 | BV1, BV2 |
| R2 | BV1, BV3, BV4 |
| R3 | BV1, BV4, BV5 |
| R4 | BV5 |
| R5 | BV3 |

**FEATURE READY · LAB**. This is a worked example of the expected assessment after correction, not a human endorsement or an implementation grant. Recheck from the original inputs in independent trials.

---

Next · [Technical Context](../Technical-Context.md)
