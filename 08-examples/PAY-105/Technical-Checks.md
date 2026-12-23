# PAY-105 · Technical Checks

**Validate an SGD beneficiary before saving**  
[Case index](README.md) · LAB 2.0.0 · 11 / 14

### T2 · technical acceptance

Use [T1](Technical-Context.md) for all environment, interface and data definitions and [B1](Business-Checks.md) for shared fixture values. Keep credentials and customer data out of all artifacts.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| TV1 / R1 R4 | Omit session then strip permission | 401 then 403, zero quota increments | Directory call | Assert filter outcome, counter delta and client count in `auth.xml` |
| TV2 / R2 | Test 1, 70 and 71 letters, spaces alone, tab, non-ASCII letter, numeric account, 9 and 11 digits, L03, duplicate and extra fields | First two reach comparison, remaining ten give 400 | Coercion, trimming account or parsing duplicate fields | Verify client count 2 and ordered codes in `syntax.xml` |
| TV3 / R3 | Inject exact reply at 349 ms, at 350 ms, unknown value, empty response and transport 404 | 200 MATCH then four 503s | Retries or late success | Assert virtual deadlines and five total calls in `deadline.json` |
| TV4 / R4 | Freeze the quota clock at 12:00:58.250 UTC. Finish the malformed attempt first. Release 24 valid calls across two pods. Advance to 12:01 for one more. In a separate reset seed 19 consumed attempts, fail the directory on 20 and try 21 | One 400, nineteen 200, five 429 with retry value 2, then 200. Second trial gives 503 then 429, one new dispatch | Over 20 directory calls in the first trial or any dispatch on 21 in the second | Compare store increments, headers and client dispatch count in `quota.json` |
| TV5 / R4 R5 | Saturate T1/C1. Try T2/C1 and T1/C2 with independent active fixtures, then disconnect quota store | Two matches then 503, exactly two new comparisons | Shared tenant bucket or bypass on outage | Check scoped counters and dispatch totals in `isolation.json` |
| TV6 / R5 | Use unique canary name and digits for a mismatch and timeout | Two redacted audits, both responses no-store | Raw or normalised canary in log, trace, metric, audit or URL | Scan captured sinks and retain only counts in `redaction.json` |

**Control that must fail** · In the isolated mapping send ABSENT as a 404 while leaving DIFFERENT, CLOSED and INELIGIBLE as 200. BV3 must detect the differing status and body across four cases even if ordinary positive and wrong-name tests pass.

**Final gate** · Rerun against the exact integrated candidate and preserve every attempt. A missing fixture is BLOCKED. No selected tests is NOT RUN.

---

Guided walkthrough only · [Readiness](outputs/Readiness.md)
