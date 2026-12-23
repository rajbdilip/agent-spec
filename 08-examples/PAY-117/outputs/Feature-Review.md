# PAY-117 · Feature Review

**Post and reverse a transfer in the core banking ledger**  
[Case index](../README.md) · LAB 2.0.0 · 06 / 14

### Worked peer review of F1

**Prior wording, rejected** · A reversal restores the sender’s balance once the original transfer is found.

**Counterexample** · B1 has 15500 booked but 3001 on hold. Returning 12500 would spend one cent beyond availability and could create an unfunded credit.

**Correction applied** · R2 and R3 require full cover before either correction leg. BV4 preserves the refusal on the old reference under R4 and permits a fresh approved attempt after release.

| Check | Disposition and basis |
|---|---|
| F1 · sources | I1, I2 and K1 reconciled for the exercise. The controlling role is Deposit Operations lead. |
| F2 · actor and scope | Transfer desk for original postings and separately authorised correction desk. One bank’s SGD deposit book currently supports individual adjustments. Add internal transfers and full error corrections. Keep external settlement, historical repair, fees, interest and approval workflows outside the change. |
| F3 · rules | Check mandate and funds → post balanced legs or refuse → reverse once with a separate decision. |
| F4 · adverse journey | Reconcile both accounts by day. Never overwrite a prior-day posting. |
| F5 · proof | Every approved, funded transfer moves the exact amount once. For T41 and its successful correction, four signed entries across two accounts reconcile to zero net movement on each account with the opening holds intact. |
| F6 · decision | F1 reflects the scoped exercise decisions in I2. The TFO owns technical dependencies. |

| Rule | Worked acceptance cases |
|---|---|
| R1 | BV1, BV2 |
| R2 | BV1, BV3, BV4 |
| R3 | BV2, BV4, BV5 |
| R4 | BV3, BV4, BV5 |

**FEATURE READY · LAB**. This is a worked example of the expected assessment after correction, not a human endorsement or an implementation grant. Recheck from the original inputs in independent trials.

---

Next · [Technical Context](../Technical-Context.md)
