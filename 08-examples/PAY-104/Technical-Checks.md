# PAY-104 · Technical Checks

**Schedule a one-off SGD remittance**  
[Case index](README.md) · LAB 2.0.0 · 11 / 14

### T2 · technical acceptance

Use [T1](Technical-Context.md) for all environment, interface and data definitions and [B1](Business-Checks.md) for shared fixture values. Keep credentials and customer data out of all artifacts.

Use the same fixture with a controlled database clock. Reset between variants.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| TV1 / R1 R2 | POST 0, 1, 1000000, 1000001 and 1.5 cents | 422, 201, 201, 422, 400 | Early funds check or hold | Compare status vector and zero holds in `amounts.json` |
| TV2 / R2 | Race 10 identical POSTs with one key and proof. Replay after midnight, then vary amount | One 201, ten 200, one 409 | Second proof consumption | Count IDs, creation audits and consumed approvals in `dedup.json` |
| TV3 / R3 | C2 reads and cancels C1’s schedule before cutoff | Both 404, still scheduled | Owner disclosure or cancel audit | Compare bodies to unknown ID and inspect audit in `ownership.json` |
| TV4 / R4 R5 | Race two workers at 09:00, inject failure before first commit, tick again after 15 s | Zero new transfers, outbox rows or submitted audits immediately after rollback. After the next tick one transfer, one outbox row and one submitted audit | Partial writes on fault | Join committed rows by origin in `atomicity.json` |
| TV5 / R4 | Separately disable A1, set funds to 12499, block screening, exhaust limit and disable B1. Tick at 09:00 and 09:00:15 | Each case ends declined once | Any transfer or outbox insertion | Compare five admission decisions and row counts in `denials.json` |
| TV6 / R4 | Fail admission at 09:59:45 then restore at 10:00 | Scheduled after fault, then missed | Late or next-day admission | Inspect status sequence and zero committed transfers in `expiry.json` |
| TV7 / R2 R3 | In the Web component use keyboard entry, deny detail with 403 then complete an earlier successful read after logout | Accessible access error, no stale details after logout | Cached schedule or session leak | Assert component accessibility tree and session emissions in `session.json` |
| TV8 / R1 R2 R5 | Exercise all four old/new server and browser combinations | “Now” works in all four. Only both new expose “Later” and complete BV5 | Schedule request against legacy server | Check browser actions and server traces by build in `compatibility.json` |

**Control that must fail** · Add an orphan transfer with a distinct ID but the same schedule origin to an isolated observation fixture, keeping a single schedule status and submission audit. TV4 must reject the second committed transfer.

**Final gate** · Rerun against the exact integrated candidate and preserve every attempt. A missing fixture is BLOCKED. No selected tests is NOT RUN.

---

Guided walkthrough only · [Readiness](outputs/Readiness.md)
