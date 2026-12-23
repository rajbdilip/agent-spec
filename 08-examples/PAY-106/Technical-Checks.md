# PAY-106 · Technical Checks

**Build a daily payment limit service from scratch**  
[Case index](README.md) · LAB 2.0.0 · 11 / 14

### T2 · technical acceptance

Use [T1](Technical-Context.md) for all environment, interface and data definitions and [B1](Business-Checks.md) for shared fixture values. Keep credentials and customer data out of all artifacts.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| TV1 / R3 | Race 20 distinct reservations of 30000 across two pods against a fresh owner | Three reserved, seventeen denied, used 90000 | Overspend or lost decision | Count rows, sum and audits in `race.json` |
| TV2 / R2 R5 | Race distinct changes with revision 0. Replay winner then vary its amount with same key | One winner, one 409, original receipt then 409 | Second policy mutation | Assert revision 1 and single receipt and audit in `revision.xml` |
| TV3 / R3 R4 | Reserve 100000, deny P2 for 1, release first twice, try confirming it. Replay P2 and change its amount | 409 on conflict and amount mismatch, P2 remains denied, usage zero | Extra release audit | Assert three committed decision audits and state sequence in `finality.json` |
| TV4 / R1 R5 | Try customer token on internal route, expired proof, cap 500001, amount zero and fractional amount | 403, 403, 400, 400, 400 | Any decision or receipt | Assert HTTP vector and empty tables in `access.xml` |
| TV5 / R1 R5 | Repeat P1 in T2/C1 and T1/C2. Fail audit insertion on T1/C1 | Two independent successes, then 503 and default T1/C1 | Partial reservation or cross-owner usage | Query committed owner totals in `rollback.json` |
| TV6 / R4 R5 | Bootstrap empty schema twice, reserve P1, disconnect database, restart pods, reconnect after 20 minutes | One migration, readiness fails then recovers, reservation survives and age alert fires | Automatic release or credential leakage | Check migration history, probes, metrics and log scan in `recovery.json` |
| TV7 / R1 R2 R5 | At 08:00 request 500000 with a five-minute-old proof. Read at 19:59:59, then at 20:00 reserve 500000. Repeat the change separately with a proof older by one second | First change succeeds, effective cap 100000 at 19:59:59 then 500000 at 20:00, exact cap reserved, second trial gives 403 | Permitting expired approval or rounding at cap | Compare responses, applied cap and proof ages in `bounds.json` |

**Control that must fail** · Force a lost update by letting 20 attempts read one snapshot without locking. TV1 must reject more than three successful 30000-cent reservations against 100000.

**Final gate** · Rerun against the exact integrated candidate and preserve every attempt. A missing fixture is BLOCKED. No selected tests is NOT RUN.

---

Guided walkthrough only · [Readiness](outputs/Readiness.md)
