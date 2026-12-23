# PAY-117 · Technical Checks

**Post and reverse a transfer in the core banking ledger**  
[Case index](README.md) · LAB 2.0.0 · 11 / 14

### T2 · technical acceptance

Use [T1](Technical-Context.md) for all environment, interface and data definitions and [B1](Business-Checks.md) for shared fixture values. Keep credentials and customer data out of all artifacts.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| TV1 / R1 R4 | Race identical posts on two replicas, then reuse T41 with 12501 | Two POSTED T41, then CONFLICT. Counts 1,1,2. DR A1 and CR B1 each 12500 | Duplicate movement or changed decision | Inspect independent primary join and claim plan in `claims.json` |
| TV2 / R2 R3 | Race T41 against T42 for 12500 from A1 to C1. Race X51 and X52 against winner | One POSTED, one INSUFFICIENT, one REVERSED, one ALREADY_REVERSED. Counts 4,2,4 and opening balances | Overdraft or double correction | Correlate lock trace, original link and balance deltas in `races.csv` |
| TV3 / R1 R3 R4 | For each command independently abort after first leg and first balance update. Separately lose commit reply after durable success. Retry each | Initial RETRY_SAME_REF. Before retry deltas 0,0,0 for aborts or 1,1,2 for lost reply. All end with deltas 1,1,2 | Partial journal or second balance change | Compare committed snapshots around barriers in `faults.json` |
| TV4 / R1 R3 | Post T41, revoke grant and replay. Omit second approval on X51. Add amount to reversal separately | DENIED, DENIED, INVALID. Counts 1,1,2 | Receipt disclosure or new decision | Assert exact replies and journal digest in `grants.json` |
| TV5 / R1 R2 | With A1 booked 1005000 try 0, 1, 1000000, 1000001, same account, USD, inactive B1 separately | INVALID, POSTED, POSTED, INVALID, INVALID, INVALID, INELIGIBLE. Only successes move their exact amounts | Non-SGD entry or rejected movement | Compare decision count and leg sums in `bounds.csv` |
| TV6 / R1 R3 R4 | Post, hold reversal after shared day lock, start close then release reversal. Separately block A1 beyond lock timeout during post | D1 includes both journals before close. Blocked post returns RETRY_SAME_REF and counts 0,0,0 | Split dates or dangling claim | Inspect day gate, timeout and primary snapshots in `locks.json` |

**Control that must fail** · In an isolated copy of the TV1 journal swap the accounts on the 12500 debit and credit while keeping the amounts equal. TV1 must fail the ordered account comparison even though the total debits and credits still agree.

**Final gate** · Rerun against the exact integrated candidate and preserve every attempt. A missing fixture is BLOCKED. No selected tests is NOT RUN.

---

Guided walkthrough only · [Readiness](outputs/Readiness.md)
