# PAY-102 · Technical Checks

**Prevent duplicate payment instructions on simultaneous retry**  
[Case index](README.md) · LAB 2.0.0 · 11 / 14

### T2 · technical acceptance

Use [T1](Technical-Context.md) for all environment, interface and data definitions and [B1](Business-Checks.md) for shared fixture values. Keep credentials and customer data out of all artifacts.

Use two fresh service instances on a real isolated MariaDB fixture. Pause relay and inspect primary from an independent committed session. Record deltas for receipt, transfer and outbox in that order. Zero means zero in all three. Reset between subcases.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
|---|---|---|---|---|
| TV1 / R1 | Synchronise two replicas after access checks, before claim. Release both with K, reverse field order on one. Repeat 100 times, alternating first arrival, no induced delay. | Every pair yields one 201 and one 200 with the same ID within 2 s each. Deltas 1,1,1 each run and exactly one joined TransferAccepted event with eventId and transferId equal to the returned ID. | Any unmatched transfer, second logical event, 503 or mixed receipt. | Barrier log plus primary join and orphan scan for each run in `race.csv`. |
| TV2 / R2 | Race B7 against B8 with K. Run both winner orders by holding the first claim until the rival enters. | 201 winner and 409 loser. Stored tuple equals winner. Counts 1,1,1. | Winner overwritten or loser content in event. | Correlate receipt and committed transfer with accepted request in `collision.json`. |
| TV3 / R4 | Inject failure after claim, after transfer insert, after event insert before commit, then separately a lost commit acknowledgement after commit. Retry once after recovery. | First three have zero before retry and 201 after. Last has 1,1,1 before retry and 200 after. Initial observed errors are 503. All end 1,1,1. | A visible partial triple or a duplicate. | Fault marker, committed snapshots and reply timeline in `faults.json`. |
| TV4 / R3 | Use K with T/A, T/C and U/A. Give each independent valid S1 and B7 fixtures. | Three 201 responses, three distinct IDs, totals 3,3,3. | Any reference shared across owners. | Tenant-scoped join in `isolation.csv`. |
| TV5 / R1 R5 | Missing key, zero cents, 1000001 cents, unknown field and no session separately. Then test 1 and 1000000 cents with valid independent keys and eligible capacity. | Invalid cases 400 except 401 for missing session, all zero. Each valid boundary 201 and 1,1,1. For each fresh run compare the exact stored receipt tuple and transfer against the input including 1 or 1000000 cents. Staff totals are SGD 0.01 and 10000.00 respectively. | Raw key, request or payer in logs, writes on invalid inputs. | Response matrix, counts and canary scan in `bounds.json`. |
| TV6 / R1 R4 | Hold a winning claim past the rival's 1 s lock budget. Confirm the waiter has expired at 1100 ms on the fixture clock, then commit winner, restart rival, replay. Resume relay and simulate one redelivery. | 1 s configured lock limit, measured 1000 ms wait in the deterministic clock test, rival 503 within 2 s, replay 200. One persisted event and one distinct event ID across two observed deliveries. | Fresh admission on restart or a new ID for redelivery. | Lock budget and clock trace, primary read and broker spy in `timeout.json`. |
| TV7 / R2 R5 | Deny eligibility, restore and accept on K, then independently vary source to authorised S2 and amount to 12501. | First 422 with zero, then 201, both changed requests 409. Final 1,1,1. | Stale claim after refusal, raw key or personal data in logs. | State snapshots and approved log probe in `eligibility.json`. |
| TV8 / R2 R5 | After accepting K change only currency to USD. Separately inject a pre-existing transfer ID collision at the transfer insert on a fresh request. | 400 INVALID_REQUEST with original intact for USD. For collision 503 RETRY_SAME_KEY, zero deltas, one redacted alert, no receipt claim persists. | Replay success or 409 for either, leaked details or a new outbox record. | Snapshot comparison and alert capture in `invalid-collision.json`. |
| TV9 / R1 R3 R5 | Accept K then remove only B7 access, keeping transfer permission. Repeat with only S1 access revoked in a separate run. Replay the unchanged request. Separately start from zero and attempt fresh K with each of source ownership, beneficiary access and transfer permission denied in turn. | Each denied replay and each fresh denial gives 403 with only code FORBIDDEN. Replay totals stay 1,1,1. All three fresh attempts have zero deltas, including after drain. | Original ID, payload or second event. | Inspect denied bodies and primary counts in `revoked.json`. |
| TV10 / R1 R3 R5 | Accept on K, then replay after revoking transfer permission only. Independently replay with all rights preserved but new-admission eligibility now denied. Also submit fresh with key BAD. | Respective 403 FORBIDDEN, 200 original immutable receipt and 400 INVALID_REQUEST. No changes to accepted rows. Zero deltas for BAD. | Disclose on denial, recheck eligibility on replay or create a claim for BAD. | Access, eligibility invocation counter and payload comparison in `permission.json`. |
| TV11 / R1 R4 | Run JAVA-CLEAN@1 dependency assertions on changed production packages and an isolated synthetic bad edge. | Zero domain imports of Spring, HTTP, persistence or adapters. No application imports of concrete adapters. The injected domain-to-adapter edge fails the rule. | A cycle, suppressed rule or missed synthetic violation. | Independent dependency report and control in `edges.xml`. |

**Control that must fail** · Insert a second, orphaned transfer in an isolated post-state without changing the receipt. TV1 must reject the counts and orphan scan.

**Final gate** · Rerun against the exact integrated candidate and preserve every attempt. A missing fixture is BLOCKED. No selected tests is NOT RUN.

---

Guided walkthrough only · [Readiness](outputs/Readiness.md)
