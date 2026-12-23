# PAY-113 · Technical Checks

**Show the bank trace on a completed transfer receipt**  
[Case index](README.md) · LAB 2.0.0 · 11 / 14

### T2 · technical acceptance

Use [T1](Technical-Context.md) for all environment, interface and data definitions and [B1](Business-Checks.md) for shared fixture values. Keep credentials and customer data out of all artifacts.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| TV1 / R1, R4 | Run all 16 old/new combinations in ABCD order, switch on where supported | Only 1111 enriches. Only 1110 and 1111 call D once each | Other field changes or calls | Compare wire key sets, screen trees and spans by version, `matrix.json` |
| TV2 / R2 | Spoof U7 header as U8 for P700, then omit session | 404 then 401, one C call total, zero D | Data body or identity override | Assert status, payload length and ingress counts, `access.json` |
| TV3 / R3 | Return D at 119, 120, 121 ms separately, drain clock to 2 s | Enrich only first, C waits 119, 120, 120 ms | Retry, second render or second response | Compare monotonic spans and UI emissions, `boundary.json` |
| TV4 / R2, R4 | Interleave 20 requests per owner for own payment, complete D in reverse order | 40 correct pairings, zero ledger, payment or outbox deltas | Trace in logs, caches or telemetry | Join by opaque test nonce, inspect DB snapshots and sink scans, `isolation.json` |
| TV5 / R3, R4 | All new, switch off, then on with D returning 503 and separately 403 | All exact base 200, D counts 0 then 1 per enabled trial | Stored response or error escalation | Assert normalized JSON and no-store on every hop, `resilience.json` |

**Control that must fail** · Replay a successful response belonging to the prior sender after changing sessions. BV3 and TV4 must detect disclosure or mispairing.

**Final gate** · Rerun against the exact integrated candidate and preserve every attempt. A missing fixture is BLOCKED. No selected tests is NOT RUN.

---

Guided walkthrough only · [Readiness](outputs/Readiness.md)
