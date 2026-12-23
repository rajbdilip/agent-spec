# PAY-108 · Feature Review

**Partition transaction history without losing global uniqueness**  
[Case index](../README.md) · LAB 2.0.0 · 06 / 14

### Worked peer review of F1

**Prior wording, rejected** · The migration is complete if the totals reconcile.

**Counterexample** · An error of one cent in two opposite directions preserves totals and corrupts two entries.

**Correction applied** · R1 and BV1 protect statement contents. TV5 must detect both changed records.

| Check | Disposition and basis |
|---|---|
| F1 · sources | I1, I2 and K1 reconciled for the exercise. The controlling role is Statements Product and database owner. |
| F2 · actor and scope | Account holder or authorised reader and the migration operator. Existing history table, sole append path, account statements and lookup. No retention change, ledger adjustment or destructive retirement. |
| F3 · rules | Existing reader → concurrent append and copy → compare → switch reads or revert. |
| F4 · adverse journey | Preserve signed amounts, global keys, entitlements and previously issued cursors. |
| F5 · proof | Zero missing, extra, changed or duplicate records at one snapshot, including signed totals per tenant, currency and month. Reads and new appends continue. |
| F6 · decision | F1 reflects the scoped exercise decisions in I2. The TFO owns technical dependencies. |

| Rule | Worked acceptance cases |
|---|---|
| R1 | BV1, BV5 |
| R2 | BV3 |
| R3 | BV1, BV2, BV4 |
| R4 | BV5 |

**FEATURE READY · LAB**. This is a worked example of the expected assessment after correction, not a human endorsement or an implementation grant. Recheck from the original inputs in independent trials.

---

Next · [Technical Context](../Technical-Context.md)
