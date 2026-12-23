# PAY-103 · Feature Review

**Filter payment history by debit or credit**  
[Case index](../README.md) · LAB 2.0.0 · 06 / 14

### Worked peer review of F1

**Prior wording, rejected** · Return the number of credits on the current page as total.

**Counterexample** · QA requested page 2 of size 2 on A. There are three credits and no rows on that page. Reporting zero makes the account indistinguishable from empty C.

**Correction applied** · R3 defines total before paging. BV4 requires zero for C and three for A with both item lists empty. BV1 checks the same total on the first two pages.

| Check | Disposition and basis |
|---|---|
| F1 · sources | I1, I2 and K1 reconciled for the exercise. The controlling role is Cash management product owner. |
| F2 · actor and scope | Cash management analyst entitled to the selected account. Extend the existing single-account payment history API and its published query contract. Keep current consumers working when they omit direction. Exclude channel screens, exports, index changes, historical rewrites and new access rights. |
| F3 · rules | Select account and direction → display matching entries → continue within that selection. |
| F4 · adverse journey | Preserve unfiltered clients and compare every page, including tied entries. |
| F5 · proof | Across the seven-entry exercise, both credit pages must report three matches, the debit search must report two, and all five original A entries must survive an unfiltered read. Permit zero out-of-scope rows or counts. |
| F6 · decision | F1 reflects the scoped exercise decisions in I2. The TFO owns technical dependencies. |

| Rule | Worked acceptance cases |
|---|---|
| R1 | BV1, BV2 |
| R2 | BV3, BV5 |
| R3 | BV1, BV2, BV4, BV5 |
| R4 | BV6 |

**FEATURE READY · LAB**. This is a worked example of the expected assessment after correction, not a human endorsement or an implementation grant. Recheck from the original inputs in independent trials.

---

Next · [Technical Context](../Technical-Context.md)
