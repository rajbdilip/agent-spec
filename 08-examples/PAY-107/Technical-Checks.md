# PAY-107 · Technical Checks

**Connect domestic transfers to a new clearing network**  
[Case index](README.md) · LAB 2.0.0 · 11 / 14

### T2 · technical acceptance

Use [T1](Technical-Context.md) for all environment, interface and data definitions and [B1](Business-Checks.md) for shared fixture values. Keep credentials and customer data out of all artifacts.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| TV1 / R1 | Send 0, 1, 12550, 2000000 and 2000001 cents with distinct IDs | Two INVALID cases and amounts 0.01, 125.50, 20000.00 as strings | Lost leading zeros or rounding | Assert exact parsed requests and account equality in `mapping.xml` |
| TV2 / R1 R3 | Crash after inbox commit before MQ acknowledgement. Redeliver to two replicas | One dispatch row and one POST | Duplicate submission | Compare database keys and request journal in `redelivery.json` |
| TV3 / R3 | Crash after initial claim before POST. Restart at +90. Return 404 throughout | Zero POSTs, GET at +90, +120 and +600, one review | Lost case or automatic replay | Assert slot timestamps and case uniqueness in `claim.json` |
| TV4 / R2 R3 | Deliver SETTLED exactly at two-second deadline, then valid SETTLED at +30 lookup | Initial reply ignored, one final outbox record after lookup | Subsequent polls through +600 | Check virtual call log and commit time in `timeout.json` |
| TV5 / R4 | Crash relay after successful MQ put before marking sent. Replay the same result | Two deliveries with identical event ID, one bridge application | Repeated posting | Compare queue captures and bridge posting count in `outbox.json` |
| TV6 / R1 R4 | Disable inbox storage for five delivery attempts | One dead letter and alert, zero dispatch rows | Network request or silent acknowledgement | Inspect broker backout counts and alert in `storage.json` |
| TV7 / R1 R3 | Send invalid JSON, then valid input with a duplicate account key, then a valid payment against an untrusted simulator certificate | Two INVALID cases. Third instruction remains uncertain through failed lookups then enters review | Cleartext fallback or accepted network request | Inspect quarantine records, TLS failures and zero simulator requests in `transport.json` |

**Control that must fail** · Enable one automatic POST retry in the isolated timeout client for BV3. The simulator must observe two submissions and fail the check even if the bridge still shows one Processing payment and one hold.

**Final gate** · Rerun against the exact integrated candidate and preserve every attempt. A missing fixture is BLOCKED. No selected tests is NOT RUN.

---

Guided walkthrough only · [Readiness](outputs/Readiness.md)
