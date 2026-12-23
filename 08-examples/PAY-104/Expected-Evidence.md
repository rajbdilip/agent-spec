# PAY-104 · Expected Evidence

**Schedule a one-off SGD remittance**  
[Case index](README.md) · LAB 2.0.0 · 13 / 14

### E1 · expected evidence register

**No test results are claimed.** One entry per expected observation. Use the full assertions in [B1](Business-Checks.md) and [T2](Technical-Checks.md) to compare raw output. Record actual results in [a separate evidence record](../../06-verification/Evidence.md). There are 10 business and 8 technical cases. Initial execution state for every row is NOT RUN.

| Check / rule | Unit focus | Required proof and observer |
|---|---|---|
| BV1 / R1 | WU-02, WU-04, WU-09, WU-10 | Compare API dates and schedule count 2 in `dates.json` |
| BV2 / R1 R2 | WU-04, WU-08, WU-09, WU-10 | Capture rendered text, zero admissions and unchanged account snapshot in `confirmation.txt` |
| BV3 / R3 | WU-05, WU-08, WU-09, WU-10 | Check detail and origin counts after tick in `cutoff.json` |
| BV4 / R4 R5 | WU-06, WU-08, WU-09, WU-10 | Compare detail text and zero origins in `revision.txt` |
| BV5 / R4 R5 | WU-07, WU-08, WU-09, WU-10 | Require one origin in the independent journal through expiry and compare tracker identity and page text in `tracker.txt` |
| BV6 / R2 R3 | WU-04, WU-05, WU-08, WU-09, WU-10 | Compare replies, denial bodies and staff schedule count in `replay.json` |
| BV7 / R4 R5 | WU-06, WU-08, WU-09, WU-10 | Staff check one journal record only for early restoration, zero in other trials and compare view states in `missed.json` |
| BV8 / R1 R2 | WU-02, WU-04, WU-09, WU-10 | Count schedules, totals and zero ledger changes in `amounts.json` |
| BV9 / R1 R2 R5 | WU-01, WU-08, WU-09, WU-10 | Compare redacted responses excluding generated IDs and staff admissions in `now.json` |
| BV10 / R2 R3 | WU-04, WU-05, WU-08, WU-09, WU-10 | Compare staff records with wire operations and refreshed state in `identity.json` |
| TV1 / R1 R2 | WU-02, WU-04, WU-10 | Compare status vector and zero holds in `amounts.json` |
| TV2 / R2 | WU-03, WU-04, WU-10 | Count IDs, creation audits and consumed approvals in `dedup.json` |
| TV3 / R3 | WU-05, WU-10 | Compare bodies to unknown ID and inspect audit in `ownership.json` |
| TV4 / R4 R5 | WU-07, WU-09, WU-10 | Join committed rows by origin in `atomicity.json` |
| TV5 / R4 | WU-06, WU-10 | Compare five admission decisions and row counts in `denials.json` |
| TV6 / R4 | WU-06, WU-08, WU-09, WU-10 | Inspect status sequence and zero committed transfers in `expiry.json` |
| TV7 / R2 R3 | WU-08, WU-09, WU-10 | Assert component accessibility tree and session emissions in `session.json` |
| TV8 / R1 R2 R5 | WU-01, WU-09, WU-10 | Check browser actions and server traces by build in `compatibility.json` |

**Provenance** · Bind each artifact to PAY-104 A1, F1, D1, exact candidate, run ID, fixture version, UTC window, producer and protected digest. Retain the failed control and the clean rerun separately. Preserve allowlisted fields only.

**Control** · Add an orphan transfer with a distinct ID but the same schedule origin to an isolated observation fixture, keeping a single schedule status and submission audit. TV4 must reject the second committed transfer.

**Independent check** · Compare the observed facts against each row and include a negative control. Keep assessment clues outside the implementing agent’s inputs.

---

Guided walkthrough only · [Sample PR](outputs/Sample-PR.md)
