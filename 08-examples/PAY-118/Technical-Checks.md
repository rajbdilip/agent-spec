# PAY-118 · Technical Checks

**Process IBM MQ return notices without duplicate investigations**  
[Case index](README.md) · LAB 2.0.0 · 11 / 14

### T2 · technical acceptance

Use [T1](Technical-Context.md) for all environment, interface and data definitions and [B1](Business-Checks.md) for shared fixture values. Keep credentials and customer data out of all artifacts.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| TV1 / R1 R2 | Race M1 and M2 with identical bodies. Repeat with M2 at 1251 and force both winner orders | Each run has one linked case for winner. Only differing bodies yield one CONFLICT for loser | Orphan, overwrite or duplicate | Capture claim barriers, key plan and primary join in `race.csv` |
| TV2 / R1 R4 | Kill worker after inbox insert, after case insert before commit, then after database commit before MQ commit separately. Restart | Before redelivery counts 1,0,0,0 twice then 1,1,1,0. All finish 0,1,1,0 | Premature get commit or partial pair | Compare resolved broker state and primary snapshots in `crash.json` |
| TV3 / R2 R4 | Force two rollbacks then lose successful database commit reply on third delivery | Fourth delivery skips storage. Counts 0,1,1,1 with EXHAUSTED and one matching OPEN case | Second case or marking original failed | Join decoded review to committed register and trace in `ambiguous.json` |
| TV4 / R3 R4 | For malformed M1 block review puts, inspect pause, restore and resume | Alert and counts 1,0,0,0 while paused. Then 0,0,0,1 with INVALID and backout count one | Discard or busy loop | Assert gate, get count and exact restored bytes in `blocked.json` |
| TV5 / R3 R4 | Lose MQ commit reply on INVALID move. Force committed and rolled-back outcomes separately | Pause with alert. Counts 0,0,0,1 or 1,0,0,0 respectively. Reconcile and resume to 0,0,0,1 | Replacement put before resolution | Inspect both queues and transaction outcome in `move.json` |
| TV6 / R1 R3 | Send M1–M8 with duplicate field, extra field, invalid UTF-8, 1.0, USD, 2000001, 1 and 2000000 respectively. Last two have distinct references RT7007 and RT7008 | Counts 0,2,2,6 with six INVALID and two exact amounts | Coercion, byte loss or raw operational payload | Verify decoded bytes, exact fields, register and log scan in `wire.json` |
| TV7 / R2 R4 | Lose MQ commit reply after saving M1. Force commit and rollback separately. Reconcile and resume | At pause counts 0,1,1,0 or 1,1,1,0. Both finish 0,1,1,0 | Compensating delete or duplicate case | Compare gate and broker outcome to case history in `ack.json` |

**Control that must fail** · In an isolated TV2 consumer commit the MQ get before the inbox insert and kill the worker just after that insert. Rollback leaves zero input messages and no case. TV2 must reject the missing input before restart.

**Final gate** · Rerun against the exact integrated candidate and preserve every attempt. A missing fixture is BLOCKED. No selected tests is NOT RUN.

---

Guided walkthrough only · [Readiness](outputs/Readiness.md)
