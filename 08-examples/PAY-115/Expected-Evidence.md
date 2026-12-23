# PAY-115 · Expected Evidence

**Rename or remove a saved beneficiary on iOS**  
[Case index](README.md) · LAB 2.0.0 · 13 / 14

### E1 · expected evidence register

**No test results are claimed.** One entry per expected observation. Use the full assertions in [B1](Business-Checks.md) and [T2](Technical-Checks.md) to compare raw output. Record actual results in [a separate evidence record](../../06-verification/Evidence.md). There are 7 business and 6 technical cases. Initial execution state for every row is NOT RUN.

| Check / rule | Unit focus | Required proof and observer |
|---|---|---|
| BV1 / R1 R5 | WU-01, WU-04 | Compare both screens and accessibility trees in `read-only.json` |
| BV2 / R1 R2 R4 | WU-03 | Join displayed order to server snapshot in `rename.json` |
| BV3 / R2 | WU-03 | Record button, error and transport history in `validation.json` |
| BV4 / R1 R3 R4 | WU-03, WU-04 | Compare sheet, final records and schedule snapshot in `remove.json` |
| BV5 / R3 | WU-03, WU-04 | Compare screen and server journal in `scheduled.json` |
| BV6 / R4 | WU-03, WU-04 | Check banner, order, fresh sheet identity and one refused DELETE in `conflict.json` |
| BV7 / R5 | WU-04 | Inspect scroll bounds and VoiceOver traversal in `voiceover.txt` |
| TV1 / R1 R2 R4 | WU-02, WU-03 | Compare captured JSON keys, header and revision in `patch.json` |
| TV2 / R3 R4 | WU-02, WU-03 | Check transport and state sequences in `delete.json` |
| TV3 / R4 | WU-02, WU-04 | Assert server revisions, requests and timed state trace in `uncertain.json` |
| TV4 / R1 R5 | WU-01, WU-02, WU-04 | Compare session navigation and state history in `switch.json` |
| TV5 / R1 R5 | WU-01 | Assert six state traces and seven GETs in `reads.json` |
| TV6 / R2 R5 | WU-04 | Compare app sink captures and reopened state in `privacy.json` |

**Provenance** · Bind each artifact to PAY-115 A1, F1, D1, exact candidate, run ID, fixture version, UTC window, producer and protected digest. Retain the failed control and the clean rerun separately. Preserve allowlisted fields only.

**Control** · In an isolated client build omit the displayed revision tag on DELETE. The server double must return 428 with no removal. TV2 must reject the captured request and BV4 must detect that B7 remains saved.

**Independent check** · Compare the observed facts against each row and include a negative control. Keep assessment clues outside the implementing agent’s inputs.

---

Guided walkthrough only · [Sample PR](outputs/Sample-PR.md)
