# PAY-115 · Technical Checks

**Rename or remove a saved beneficiary on iOS**  
[Case index](README.md) · LAB 2.0.0 · 11 / 14

### T2 · technical acceptance

Use [T1](Technical-Context.md) for all environment, interface and data definitions and [B1](Business-Checks.md) for shared fixture values. Keep credentials and customer data out of all artifacts.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| TV1 / R1 R2 R4 | Tap Save twice in one turn for 24 As padded with spaces. Separately rename B7 to rent | Each run sends one PATCH to B7 with only nickname, trimmed, `If-Match: "4"`, two GETs and one commit to revision 5 | Duplicate write or case folding | Compare captured JSON keys, header and revision in `patch.json` |
| TV2 / R3 R4 | Double-confirm B7 removal. Independently revoke management on opening the sheet and return 403 on confirm | One bodyless DELETE to B7 with tag "4" each run. One removal then independently none, unavailable screen on denial | Schedule calls, rows after denial or second DELETE | Check transport and state sequences in `delete.json` |
| TV3 / R4 | Hold committed PATCH response until 3 s, then separately drop request before delivery | At 2 s both unconfirmed, one fresh GET each, revisions 5 and 4 respectively | Success notice or replay even after late completion | Assert server revisions, requests and timed state trace in `uncertain.json` |
| TV4 / R1 R5 | Open A, switch to C at 5 ms. Force late A success or 401 at 100 ms. Repeat both switching instead to U2 on A | C empty or U2 read-only from 25 ms, four trials | Old manager data, actions or sign-in redirect | Compare session navigation and state history in `switch.json` |
| TV5 / R1 R5 | Inject wrong account, duplicate ID, numeric last4, 2 s timeout, 401 and U3's 404 separately | Four empty Retry states, one sign-in, one unavailable. Retry first case with valid data loads two rows | Partial decode or automatic retry | Assert six state traces and seven GETs in `reads.json` |
| TV6 / R2 R5 | Type Studio 2, background, return, close, kill and reopen A offline | Covered background, empty error screen on reopen | Draft, nickname, ID or ending in logs, analytics, crash history, disk cache or restoration | Compare app sink captures and reopened state in `privacy.json` |

**Control that must fail** · In an isolated client build omit the displayed revision tag on DELETE. The server double must return 428 with no removal. TV2 must reject the captured request and BV4 must detect that B7 remains saved.

**Final gate** · Rerun against the exact integrated candidate and preserve every attempt. A missing fixture is BLOCKED. No selected tests is NOT RUN.

---

Guided walkthrough only · [Readiness](outputs/Readiness.md)
