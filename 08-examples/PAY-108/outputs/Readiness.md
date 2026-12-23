# PAY-108 · Readiness

**Partition transaction history without losing global uniqueness**  
[Case index](../README.md) · LAB 2.0.0 · 12 / 14

### Expected independent assessment · LAB exercise

This is the supplied answer key for A1 after clarification. Reviewers should reach their own conclusions from the source records and repository context. No live approvals, runtime proofs or permission grants are represented.

| Gate | What the reviewer must verify |
|---|---|
| G1 · authority | Match I2, K1, F1, T1, D1 and A1. Owner is Statements Product and database owner. |
| G2 · business | Customers page through statements, then open an authorised detail. New history keeps arriving during migration. Old and new readers must agree. The operator can switch back without losing a committed append. |
| G3 · engineering | transaction-history@lab-v1 is append-only. Extend the owned MariaDB persistence adapter, migrations and batch runner. Keep API, authorisation, broker and ledger intact. |
| G4 · business proof | Zero missing, extra, changed or duplicate records at one snapshot, including signed totals per tenant, currency and month. Reads and new appends continue. |
| G5 · technical challenge | Introduce +1 and −1 cent drift on distinct copied rows in the isolated snapshot. TV5 must find both mismatches and refuse the switch. |
| G6 · execution | 6 unit records in D1. Check deterministic reset, recovery and the actual selected tests under T1. |
| G7 · evidence | Confirm E1 binds each case to trusted observations on the same candidate. **Hypothetical failure to catch during delivery** · TV5 shows equal totals but two mismatching amounts. A single summary value masks corruption, so cutover stays closed. |
| G8 · delivery | Read A1 rollback prior to review. Review global uniqueness separately from partition pruning. Switch reads only after exact comparison and late-write recovery. Retiring the original table requires another decision. |

| Rule | Business cases | Technical cases | Units carrying rule |
|---|---|---|---|
| R1 | BV1, BV5 | TV1, TV2, TV5 | WU-01, WU-02, WU-04, WU-05, WU-06 |
| R2 | BV3 | TV3 | WU-02, WU-03, WU-06 |
| R3 | BV1, BV2, BV4 | TV6 | WU-01, WU-02, WU-05, WU-06 |
| R4 | BV5 | TV1, TV2, TV4, TV5 | WU-03, WU-04, WU-05, WU-06 |

**Expected verdict** · AGENT READY in the printed LAB, PLAN ONLY. Hold live execution until every exercise binding is replaced, independently checked and authorised. Withhold readiness on any unresolved case or a stale dependency. This is an expected verdict for the rehearsal, not a score from a model run.

---

Next · [Expected Evidence](../Expected-Evidence.md)
