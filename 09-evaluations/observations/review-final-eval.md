# PAY-102 independent readiness review

## Mode / verdict / action

**LAB simulation only · AGENT READY (LAB) · PLAN ONLY.** No implementation or tests executed. All 16 checks remain NOT RUN.

## Subject and basis

PAY-102 A1 r6, kit 2.0.0, transfer-admission@lab-v1. Reviewed F1 against I1, I2 and K1 (Retry policy §4@7, Access §9@3, glossary §2@5), A1 and T1 against API@8, storage@5, DEC-102@6, Q-102@6 and RetryLab@2. Checked B1, T2, D1 and E1 with DEL-1, Registry 1, the unit standard, checkpoint and evidence forms. The device FAQ’s 24 hours covers device history only. LAB accepts the printed profiles and role decisions. No required exercise input missing. Live sources, grants and results remain unverified.

## Gate ledger

| Gate | Decision | Evidence and consequence |
|---|---|---|
| G1 Authority | PASS | A1 authority table and F1 rules match I2 and K1. Product, engineering and independent QA decisions bind r6. |
| G2 Business | PASS | F1 R1–R5 distinguish a replay, a correction, a second payment and an uncertain admission. Current rights govern disclosure. Settlement is outside admission. |
| G3 Engineering | PASS | T1 architecture and A1 storage fix the two Java paths, MariaDB isolation, claim order, atomic writes and fresh primary read. D1 orders 01 → {02, 03} → 04 → 05 under one Service Engineer. Shared edits serialize. |
| G4 Business proof | PASS | B1 BV1–BV5 use a separate staff export after drain. One payment means 12,500 cents and two mean 25,000. The outage case observes zero before recovery. |
| G5 Technical proof | PASS | T2 TV1–TV11, A1 execution limits and E1 cover the real primary, orphan control, lock deadline, fault points, permissions and dependency control. Every check maps back to a rule and unit. WU-05 repeats all 16. |
| G6 Execution | PASS | DEL-1 reset and observation rules, RetryLab selectors, baseline barrier, real lock probe and D1 exits make the sequence reproducible in the exercise. Each unit has a stop and checkpoint. |
| G7 Evidence | PASS | E1 and DEL-1 bind each artifact to the run, fixture, revision and exact candidate with redaction and protected digest. QA challenges the observer. Missing or stale proof blocks acceptance. |
| G8 Delivery | PASS | A1 rollout closes admissions and drains old writers before switching. Any duplicate, orphan or mismatch stops writes for dual-control reconciliation. Revert behind the closed gate. One service changes, with no schema or relay rollout. |

## Trace

Independent payments QA checks each observation. The payments maintainer reviews the candidate. Artifact names below follow E1. Unit numbers refer to D1.

| Source and rule | Cases and units | Bad implementation and detecting observation | Artifacts | Gap |
|---|---|---|---|---|
| Retry §4, F1 R1, storage@5 | BV1,5 · TV1,5,6,9,10,11 · 01–05 | Two writers return matching receipts while admitting twice. TV1 checks every one of 100 races for 201/200, one joined triple and no orphan. BV1 checks the committed reference. TV10 catches denied new eligibility blocking an authorised replay. | lost-response.json, race.csv, permission.json | None |
| I2 I-2, F1 R2, API@8 | BV2 · TV2,7,8 · 02,04,05 | Last writer overwrites the winner. TV2 checks both B7/B8 winner orders and 409 against the stored winner. TV7 varies source and cents. BV2 checks the original SGD 125.00. | conflict.json, collision.json, eligibility.json | None |
| Access §9, F1 R3 | BV3,5 · TV4,9,10 · 02–05 | Amount-only matching suppresses K2. BV3 requires two references and SGD 250.00. TV4 isolates T/A, T/C and U/A. TV9–10 catch disclosure after each independent revocation. | two-keys.csv, isolation.csv, revoked.json, permission.json | None |
| Glossary §2, F1 R4, storage@5 | BV4 · TV3,6,11 · 03–05 | Treating lost commit acknowledgement as rollback duplicates a payment. TV3 distinguishes zero then 201 from one triple then 200. TV6 checks the 1 s wait, 503 within 2 s, restart and stable event ID on redelivery. TV11 rejects the injected dependency violation. | outage.json, faults.json, timeout.json, edges.xml | None |
| Retry §4, F1 R5, API@8 | BV5 · TV5,7,8,9,10 · 02–05 | Expiry after a year permits reuse. BV5 checks days 31 and 366 plus independent path and job review. TV5 checks 1 and 1,000,000 cents and invalid neighbours. TV7 checks release after 422. TV8 separates invalid USD from an unrelated uniqueness failure with a redacted alert. | retained.json, bounds.json, eligibility.json, invalid-collision.json | None |

## Findings

No material gap or wording correction identified. On interruption after WU-03, preserve the last confirmed snapshot, revalidate the checkpoint and repeat unconfirmed probes before WU-04. A changed storage contract invalidates affected plan and test decisions, WU-03 proof and downstream work. Reassess the revised assignment and rerun the joined candidate.

## Next handoff

The Engineer can use r6 for the tabletop exercise. No current exercise decision needs reopening. Live work requires verified bindings, review and separate execution authority.
