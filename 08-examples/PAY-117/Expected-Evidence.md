# PAY-117 · Expected Evidence

**Post and reverse a transfer in the core banking ledger**  
[Case index](README.md) · LAB 2.0.0 · 13 / 14

### E1 · expected evidence register

**No test results are claimed.** One entry per expected observation. Use the full assertions in [B1](Business-Checks.md) and [T2](Technical-Checks.md) to compare raw output. Record actual results in [a separate evidence record](../../06-verification/Evidence.md). There are 5 business and 6 technical cases. Initial execution state for every row is NOT RUN.

| Check / rule | Unit focus | Required proof and observer |
|---|---|---|
| BV1 / R1 R2 | WU-01, WU-04, WU-06 | Match both statement exports and availability to opening book in `posting.csv` |
| BV2 / R1 R3 | WU-01, WU-05, WU-06 | Compare sealed D1 export, D2 statements and receipts in `days.json` |
| BV3 / R2 R4 | WU-01, WU-04, WU-06 | Inspect desk responses and balances in `available.json` |
| BV4 / R2 R3 R4 | WU-05, WU-06 | Reconcile desk history against signed entries in `shortfall.csv` |
| BV5 / R3 R4 | WU-03, WU-05, WU-06 | Join decision history to original and correction in `sequence.json` |
| TV1 / R1 R4 | WU-03, WU-04, WU-06 | Inspect independent primary join and claim plan in `claims.json` |
| TV2 / R2 R3 | WU-05, WU-06 | Correlate lock trace, original link and balance deltas in `races.csv` |
| TV3 / R1 R3 R4 | WU-04, WU-05, WU-06 | Compare committed snapshots around barriers in `faults.json` |
| TV4 / R1 R3 | WU-02, WU-06 | Assert exact replies and journal digest in `grants.json` |
| TV5 / R1 R2 | WU-02, WU-04, WU-06 | Compare decision count and leg sums in `bounds.csv` |
| TV6 / R1 R3 R4 | WU-05, WU-06 | Inspect day gate, timeout and primary snapshots in `locks.json` |

**Provenance** · Bind each artifact to PAY-117 A1, F1, D1, exact candidate, run ID, fixture version, UTC window, producer and protected digest. Retain the failed control and the clean rerun separately. Preserve allowlisted fields only.

**Control** · In an isolated copy of the TV1 journal swap the accounts on the 12500 debit and credit while keeping the amounts equal. TV1 must fail the ordered account comparison even though the total debits and credits still agree.

**Independent check** · Compare the observed facts against each row and include a negative control. Keep assessment clues outside the implementing agent’s inputs.

---

Guided walkthrough only · [Sample PR](outputs/Sample-PR.md)
