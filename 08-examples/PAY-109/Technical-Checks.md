# PAY-109 · Technical Checks

**Extract transfer amount validation without changing decisions**  
[Case index](README.md) · LAB 2.0.0 · 11 / 14

### T2 · technical acceptance

Use [T1](Technical-Context.md) for all environment, interface and data definitions and [B1](Business-Checks.md) for shared fixture values. Keep credentials and customer data out of all artifacts.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| TV1 / R1 R2 R3 R4 | Replay the corpus in [T1](Technical-Context.md) on baseline and candidate. | All 180 status/body pairs unchanged and consistent with the independent rule table. | Dropped case or additional response key. | Compare canonical JSON and HTTP status per case in `parity.json`. |
| TV2 / R2 R3 | Supply SGD strings with 17 then 18 zeroes followed by 1. | Length 18 yields 100. Length 19 yields FORMAT. | Acceptance of the overlength value. | Assert domain results and boundary branch in `length.xml`. |
| TV3 / R4 | Send amount as JSON number 1, then try the other actor on each route and call anonymously. | Per route 400, 403 and 401. | Domain invocation. | Verify call counts and exact error envelopes in `binding-auth.xml`. |
| TV4 / R1 R2 | Alternate 50 SGD and 50 JPY checks of `1.0` concurrently across both routes, 25 per combination. | 50 successes of 100 and 50 PRECISION failures. | Cross-request scale leakage. | Compare by synthetic request ordinal in `parallel.json`. |
| TV5 / R1 R4 | Run architecture checks and inject an application exception on each path. | One shared rule with both callers, no forbidden imports and two 500 INTERNAL_ERROR responses. | Duplicate validator or success fallback. | Review call sites and exception assertions in `rule-boundary.txt`. |

**Control that must fail** · Move range validation ahead of precision in an isolated copy. BV3 must reject the new RANGE response for SGD 0.000 on each path. An HTTP-only comparison would miss the changed reason in both channels.

**Final gate** · Rerun against the exact integrated candidate and preserve every attempt. A missing fixture is BLOCKED. No selected tests is NOT RUN.

---

Guided walkthrough only · [Readiness](outputs/Readiness.md)
