# PAY-106 · Business Checks

**Build a daily payment limit service from scratch**  
[Case index](README.md) · LAB 2.0.0 · 10 / 14

### B1 · feature acceptance

**Business objective** · No payment above remaining capacity is authorised. A confirmed reservation counts once even after repeated requests.

**Observer scope** · Owner with fresh approval for cap changes, payment orchestrator for reservations. [F1](Feature-Spec.md) governs the business meaning. Use the named synthetic fixture in [T1](Technical-Context.md) if a precondition is defined there. Start each case from clean state unless its own sequence specifies otherwise.

Reset to empty storage for each case. Start T1/C1 at the worked time with valid credentials. Use separate payment IDs unless replaying.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| BV1 / R1 R2 | Read defaults then perform the worked change and reservation | Default remaining 100000 then exact sample snapshot | Immediate increase | QA compares both GET bodies in `snapshot.json` |
| BV2 / R2 | Request 150000 at 08:00, replace by 140000 at 09:00, read at 20:59:59 then 21:00 | 100000 then 140000, revision 2, pending cleared at activation | Early activation | Compare timed GETs in `cooling.json` |
| BV3 / R2 R3 | Reserve 60000. Request 150000, set 100000, then set zero. Separately reserve 60000, request 150000 and directly decrease to zero. Read again at the former activation time | Both cases keep effective cap zero, pending cancelled, used 60000, remaining zero, next cent denied | Revoked reservation | Inspect policy snapshots and P1 state in `freeze.json` |
| BV4 / R1 R3 | Reserve 60000 and 40000 for two account payments, then 1 | Two reservations and one denial, remaining zero | Separate allowance per account | Reconcile responses with GET in `pool.json` |
| BV5 / R3 R4 | Reserve P1 for 60000 at 23:59. Next day reserve P2 for 30000, replay P1, then release P1 | Replay shows prior day, today's usage remains 30000 | Credit to new day | Check dated decisions and daily sums in `midnight.json` |
| BV6 / R4 R5 | Lose reservation reply after commit and retry P1, then confirm twice | Simulator submits once after retry, usage 60000, state CONFIRMED | Submission during uncertainty | Compare simulator dispatch clock and state in `uncertainty.json` |

**Negative observation** · A five-minute-old proof must not move the twelve-hour waiting period earlier. Preserve prior-day decisions. Keep the observer working for the full relevant window before concluding a side effect was absent.

---

Next · [Technical Checks](Technical-Checks.md)
