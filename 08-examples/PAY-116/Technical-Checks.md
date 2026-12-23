# PAY-116 · Technical Checks

**Confirm an Android payment and recover a lost result**  
[Case index](README.md) · LAB 2.0.0 · 11 / 14

### T2 · technical acceptance

Use [T1](Technical-Context.md) for all environment, interface and data definitions and [B1](Business-Checks.md) for shared fixture values. Keep credentials and customer data out of all artifacts.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| TV1 / R1 | Separately inject wrong review, wrong account, fractional cents, missing fee, fee 501, USD or unmasked ending | Seven load errors and no Confirm | Challenge or POST | Compare decoded view states and broker counts in `decode.json` |
| TV2 / R2 R3 | Tap Confirm twice in one UI turn, rotate at 5 and 15 ms after tap | One approval, durable Q70 before one empty POST with bound proof, Payment processing and one admission | Duplicate effect or unbound approval | Order broker, storage and service events in `rotation.json` |
| TV3 / R2 R4 | Fail reservation before commit. Separately kill immediately after reservation before send, restart at 100 ms and check at server second 61 | First cannot confirm safely with empty slot. Second reads READY then EXPIRED, slot clears | POST in either trial | Inspect process barriers, reopened store and journal in `durability.json` |
| TV4 / R3 R4 | After admission inject wrong review, changed fee, 503 or a valid reply exactly at 3 s. Then check with GET 503 | Four unknown outcomes still unresolved, four retained slots across trials | Success, new approval or replay | Compare response times, slot and one POST per trial in `uncertain.json` |
| TV5 / R4 R5 | After lost reply sign out, open A as U2, then return as U1 | U2 sees Birch Cafe with SGD 7.25 total. Only U1 recovers processing | U1 detail or recovery operation under U2 | Join principal-scoped requests to state history in `ownership.json` |
| TV6 / R2 R5 | Switch to U2 and open A at 5 ms after tap, then separately at 15 ms. Force cancelled callbacks | U2 shows Birch Cafe only. U1 dispatch counts 0 then 1, U1 slot preserved in second run | Old approval dispatched after switch or late result shown | Compare timed broker, transport and model traces in `stale.json` |
| TV7 / R4 R5 | Inject POST 401, 403 and 404 independently before admission, then inspect saved UI, diagnostics and storage | One sign-in, two access messages, no details, only protected Q70 retained each time | Proof or payment data in any sink, or admission | Inspect cleared trees, sink scans and scoped store in `denied.json` |
| TV8 / R2 R3 R4 | Fail approval, fail entry slot read, then separately fail slot clearance after admission and reopen | Approval failed, Cannot confirm safely, then processing twice with Q70 cleared on reopen. POST counts 0, 0, 1 | POST without durable storage or repeat on reopen | Compare broker, reopened slot and transport journal in `local-failures.json` |

**Control that must fail** · In an isolated build make a recovered READY response clear the protected reference and display Confirm. BV4 must detect the enabled action immediately after the first check. TV3 must detect loss of the reservation before bank expiry even when the customer never taps Confirm again.

**Final gate** · Rerun against the exact integrated candidate and preserve every attempt. A missing fixture is BLOCKED. No selected tests is NOT RUN.

---

Guided walkthrough only · [Readiness](outputs/Readiness.md)
