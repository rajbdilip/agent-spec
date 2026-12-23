# PAY-101 · Technical Checks

**Show a network-accepted payment as processing**  
[Case index](README.md) · LAB 2.0.0 · 11 / 14

### T2 · technical acceptance

Use [T1](Technical-Context.md) for all environment, interface and data definitions and [B1](Business-Checks.md) for shared fixture values. Keep credentials and customer data out of all artifacts.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| TV1 / R1 R2 | Supply the five known states, `FUTURE` and null directly to the detail projection. | Seven exact matches to R2. | Exception or implicit success. | Parameterised equality assertion in `mapping.xml`. |
| TV2 / R1 R4 | Replay the authorised P12 HTTP request on baseline and candidate. | Only `/status` changes in JSON. Both give 200 and no-store. | Field type or schema changes. | Compare parsed payloads, headers and contract diff in `response-diff.json`. |
| TV3 / R3 | Call P12 without credentials and as A1 stripped of payment.read. | Respectively 401 and 403 with the specified codes. | Any payment reads. | Assert response shape and query count in `access.xml`. |
| TV4 / R2 R4 | Pause the fixture before settlement commit. Read P12 once, commit and read again. | PROCESSING followed by COMPLETED. | Dirty read, second lookup within one request or application write. | Inspect transaction barriers and statement counts in `commit-order.json`. |
| TV5 / R2 R4 | Inject a repository timeout on the authorised lookup. | One 503 PAYMENT_UNAVAILABLE. | Status body, payment write or publish. | Assert the error and adapter invocation counts in `read-failure.xml`. |

**Control that must fail** · Restore the old NET_ACCEPTED mapping on a disposable copy. BV1 and TV1 must both fail, even though the response remains HTTP 200.

**Final gate** · Rerun against the exact integrated candidate and preserve every attempt. A missing fixture is BLOCKED. No selected tests is NOT RUN.

---

Guided walkthrough only · [Readiness](outputs/Readiness.md)
