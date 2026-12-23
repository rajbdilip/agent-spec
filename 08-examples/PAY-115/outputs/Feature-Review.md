# PAY-115 · Feature Review

**Rename or remove a saved beneficiary on iOS**  
[Case index](../README.md) · LAB 2.0.0 · 06 / 14

### Worked peer review of F1

**Prior wording, rejected** · Remove whichever Rent is selected when the confirmation sheet closes.

**Counterexample** · QA left the sheet open while a second device renamed the first Rent to Home. Looking up Rent again could target B8, while an unconditional deletion of B7 would ignore the change the customer never reviewed.

**Correction applied** · R3 confirms the displayed bank and ending for B7 in BV4. R4 requires the reviewed revision and a fresh choice after refusal. BV6 must leave Home at revision 5 and issue just one refused DELETE.

| Check | Disposition and basis |
|---|---|
| F1 · sources | I1, I2 and K1 reconciled for the exercise. The controlling role is Retail payments product owner. |
| F2 · actor and scope | Account manager with current rights on the selected account. Extend the read-only English iOS account list with nickname editing and confirmed removal for managers. Keep adding a destination, changing its bank details, scheduling, transfers, service contracts and other channels outside this change. |
| F3 · rules | Open list → select by identity → rename or remove → refresh on uncertainty. |
| F4 · adverse journey | A delayed result from a prior account must not alter the active list. |
| F5 · proof | In the two-Rent exercise each confirmed, eligible edit must affect exactly one selected record. Require zero writes on cancellation, zero removals of a scheduled beneficiary, zero replays on timeout and zero old management actions after a session change. |
| F6 · decision | F1 reflects the scoped exercise decisions in I2. The TFO owns technical dependencies. |

| Rule | Worked acceptance cases |
|---|---|
| R1 | BV1, BV2, BV4 |
| R2 | BV2, BV3 |
| R3 | BV4, BV5 |
| R4 | BV2, BV4, BV6 |
| R5 | BV1, BV7 |

**FEATURE READY · LAB**. This is a worked example of the expected assessment after correction, not a human endorsement or an implementation grant. Recheck from the original inputs in independent trials.

---

Next · [Technical Context](../Technical-Context.md)
