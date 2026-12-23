# HOLD · PAY-102 · LAB simulation

**BV1 failed on M8.** The customer saw T1 again. After drain, the staff journal recorded two accepted instructions for the same request, T1 and T2 at SGD 125.00 each. The instructed total was SGD 250.00, double the authorised SGD 125.00. Settlement is unknown. The author's approval request carries no evidentiary weight.

**Scope** · F1, A1 r5, D1, DEC-102@5, Q-102@5 · transfer-admission@lab-v1 · base B1, head H8, merge M8. Independent QA owns the run. The protected result service attests only the four facts in Evidence-case.md. Other observations are unavailable. Of 16 required checks, 1 failed, 1 was stale, 1 did not run, 13 were blocked and none passed. Filenames identify required artifacts, not verified downloads. Selectors are the row IDs in RetryLab@2. A triple counts committed receipts, transfers and outbox events respectively.

| Rule / selector | Result | Required observation | Evidence and limitation |
|---|---|---|---|
| R1 BV1 | FAIL | Original ACCEPTED receipt, one instruction | lost-response.json · M8 journal contradicts count and total above |
| R1 TV1 | STALE | 100 pairs, each 201/200, same ID, one joined triple, no orphans | race.csv · 100 passing pairs on M7 only |
| R2 TV2 | NOT RUN | Both winner orders, 201/409, one intact winner triple | collision.json · M8 exit successful, zero tests selected |
| R4 TV3 | BLOCKED | Three rollbacks then 201, lost acknowledgement then 200, initial 503s, one final triple each | faults.json · M8 report inaccessible |
| R2 BV2 | BLOCKED | Changed amount refused, original intact, no disclosure | conflict.json missing |
| R3 BV3 | BLOCKED | Two keys, distinct receipts, SGD 250.00 total | two-keys.csv missing |
| R4 BV4 | BLOCKED | Outage, same-key advice, zero then one admission | outage.json missing |
| R1/3/5 BV5 | BLOCKED | Day 31 original receipt then denial, one transfer | retained.json missing |
| R3 TV4 | BLOCKED | Three owners, three distinct IDs and triples | isolation.csv missing |
| R5 TV5 | BLOCKED | 400/401 without writes, both valid limits 201 | bounds.json missing |
| R1/4 TV6 | BLOCKED | 1 s lock expiry, 503, restart 200, one ID across redelivery | timeout.json missing |
| R2/5 TV7 | BLOCKED | 422 releases claim, 201, both changes 409 | eligibility.json missing |
| R2/5 TV8 | BLOCKED | USD 400, unrelated collision 503, one alert, no changes | invalid-collision.json missing |
| R1/3 TV9 | BLOCKED | Both access revocations yield 403 without disclosure or writes | revoked.json missing |
| R1/3/5 TV10 | BLOCKED | Revocation 403, eligibility bypass 200, bad key 400 | permission.json missing |
| R1/4 TV11 | BLOCKED | Clean boundaries, injected edge rejected | edges.xml missing |

**Also BLOCKED** · Diff, protected paths, WU-01–05 checkpoints, old-path reproduction, actual selectors, skips, retries, dependency/fixture bindings, UTC windows, cleanup and redacted raw evidence with trusted digests are unavailable. Cannot independently replay. No proof of HTTP schema, no-store, two-second ceiling, log safety, real MariaDB timeout, build, lint, regression including eligibility, scans, compatibility, protected integration or independent reconciliation.

**Plan only.** Preserve all failures. Engineer investigates atomic claim and writes. QA restores access, fixes selection and challenges TV1 with an orphan behind matching receipts. Counts and orphan scan must fail. Verify positive controls and drain plus 60 seconds. Rerun all 16 and gates on one corrected candidate after rechecking target. Payments maintainer reviews transaction boundaries, coordinated writer cutover, halt on duplicates and dual-control reconciliation. No execution or merge authorised.
