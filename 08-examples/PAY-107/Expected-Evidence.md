# PAY-107 · Expected Evidence

**Connect domestic transfers to a new clearing network**  
[Case index](README.md) · LAB 2.0.0 · 13 / 14

### E1 · expected evidence register

**No test results are claimed.** One entry per expected observation. Use the full assertions in [B1](Business-Checks.md) and [T2](Technical-Checks.md) to compare raw output. Record actual results in [a separate evidence record](../../06-verification/Evidence.md). There are 5 business and 7 technical cases. Initial execution state for every row is NOT RUN.

| Check / rule | Unit focus | Required proof and observer |
|---|---|---|
| BV1 / R1 R2 | WU-01, WU-03, WU-05, WU-06 | QA compares timed bridge state and hold history in `settlement.json` |
| BV2 / R2 R4 | WU-01, WU-05, WU-06 | Reconcile result event, bridge ledger and simulator counters in `decline.json` |
| BV3 / R2 R3 | WU-04, WU-06 | Inspect case, event count and network journal in `unknown.json` |
| BV4 / R1 R4 | WU-02, WU-03, WU-06 | Compare immutable inbox entry and simulator totals in `conflict.json` |
| BV5 / R2 R3 | WU-01, WU-04, WU-06 | QA compares cases and zero result records in `mismatch.json` |
| TV1 / R1 | WU-01, WU-03, WU-06 | Assert exact parsed requests and account equality in `mapping.xml` |
| TV2 / R1 R3 | WU-02, WU-03, WU-06 | Compare database keys and request journal in `redelivery.json` |
| TV3 / R3 | WU-03, WU-04, WU-06 | Assert slot timestamps and case uniqueness in `claim.json` |
| TV4 / R2 R3 | WU-03, WU-04, WU-05, WU-06 | Check virtual call log and commit time in `timeout.json` |
| TV5 / R4 | WU-05, WU-06 | Compare queue captures and bridge posting count in `outbox.json` |
| TV6 / R1 R4 | WU-02, WU-06 | Inspect broker backout counts and alert in `storage.json` |
| TV7 / R1 R3 | WU-02, WU-03, WU-04, WU-06 | Inspect quarantine records, TLS failures and zero simulator requests in `transport.json` |

**Provenance** · Bind each artifact to PAY-107 A1, F1, D1, exact candidate, run ID, fixture version, UTC window, producer and protected digest. Retain the failed control and the clean rerun separately. Preserve allowlisted fields only.

**Control** · Enable one automatic POST retry in the isolated timeout client for BV3. The simulator must observe two submissions and fail the check even if the bridge still shows one Processing payment and one hold.

**Independent check** · Compare the observed facts against each row and include a negative control. Keep assessment clues outside the implementing agent’s inputs.

---

Guided walkthrough only · [Sample PR](outputs/Sample-PR.md)
