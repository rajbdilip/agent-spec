# PAY-114 · Technical Checks

**Review and approve a corporate payment in Angular**  
[Case index](README.md) · LAB 2.0.0 · 11 / 14

### T2 · technical acceptance

Use [T1](Technical-Context.md) for all environment, interface and data definitions and [B1](Business-Checks.md) for shared fixture values. Keep credentials and customer data out of all artifacts.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| TV1 / R1 | Force M1 permission true. Separately supply C2 with wrong reference, string cents or missing permission | View only then three load errors | Review action or POST in any case | Compare four component states and journal in `decode.xml` |
| TV2 / R2 R3 | Dispatch two Confirm events in one turn then Escape at 5 ms | At 5 ms dialog locked. One POST with only version 7. One approval observed by 20 ms | Extra write, identity or amount sent | Compare route, JSON key set, state and commit count in `single-submit.json` |
| TV3 / R1 R4 | Revoke authority at review. Independently return POST 403 and 404 | Two cleared screens with identical denial, zero approvals | Stale dialog or beneficiary in either tree | Compare rendered text, actions and ledger in `revoked.json` |
| TV4 / R3 R4 | Independently inject POST 503 before commit, wrong reference on 200, or valid reply exactly at 5 seconds | Three unconfirmed states. On first case check twice with GET 503 then PENDING. Both remain unconfirmed | Repeat POST or accepted late callback | Assert state timeline and one POST per trial in `uncertain.json` |
| TV5 / R5 | Switch to B at 5 ms into A's GET. Force A success then separately error at 100 ms. Separately switch 15 ms into A submission | Birch Parts only from B response onward. No A details or result from switch onward | Cached A frame or announcement | Compare all state emissions, trees and live events in `isolation.json` |
| TV6 / R5 | Review, sign out, navigate back and inspect browser sinks | Empty detail, no active dialog. Sign-in required | Acorn Tools or masked account in storage, telemetry or logs | Scan marked sinks and compare signed-out tree in `privacy.json` |

**Control that must fail** · In an isolated candidate accept callbacks by payment reference alone. TV5 forces organisation A’s late P40 read into B’s P40 screen after Birch Parts appears. A single Acorn Tools frame or stale error must fail the state and accessibility history comparison.

**Final gate** · Rerun against the exact integrated candidate and preserve every attempt. A missing fixture is BLOCKED. No selected tests is NOT RUN.

---

Guided walkthrough only · [Readiness](outputs/Readiness.md)
