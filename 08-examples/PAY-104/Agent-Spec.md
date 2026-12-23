# PAY-104 · Agent Spec

**Schedule a one-off SGD remittance**  
[Case index](README.md) · LAB 2.0.0 · 08 / 14

### A1 · single assignment entry point · L

Revision `r2`. **LAB exercise**. Sign-offs are simulated. No actual repository or banking access is granted. This new feature is high risk because late cancellation and duplicate execution can move money. Retail Remittances owns the rules, the Transfers lead owns delivery and independent Payments QA owns acceptance.

Use synthetic `transfers@lab-v1` and `retail-web@lab-v1`. The complete relevant decisions from `SchedulePolicy@3` follow below. Apply [Lab rules](../../06-verification/Delivery.md) and [Patterns](../../04-agent-spec/Patterns.md). Cover authenticated browser scheduling, status, cancellation and handoff to existing domestic transfers. Exclude edits, recurrence, FX, notifications and changes to immediate payments or settlement.

**Goal** · An eligible schedule produces one accepted transfer, a successful cancellation produces zero and an expired job never runs late.

**Authoritative behaviour** · [Feature Spec F1](Feature-Spec.md) and [business checks B1](Business-Checks.md) in this case, fixed to kit 2.0.0. Resolve the named rule, fixture and authority versions before editing. This file and its named annexes comprise A1. Underlying exercise references retain their original identifiers. An inaccessible required source is a hold.

**Scope** · transfers@lab-v1 and retail-web@lab-v1 have only immediate transfers. Share the server-owned contract across two PRs. Protect the instant flow, final settlement and authentication controls.

**Harm to prevent** · Execution of a cancelled or expired instruction or payment to an altered beneficiary.

### Technical plan

Two PRs share one frozen `api/transfers.yaml` digest. Both use `HTTP@1`. The Transfers team adds scheduling to the immediate-only `transfers` service in `server/src/main/java/lab/transfers/schedule/`, `server/src/main/resources/db/migration/` and matching test paths using `JAVA-CLEAN@1` (java-spring-clean-architecture) and `SQL-CHANGE@1`. The Web team generates its client from that contract and adds date, detail and tests under `src/app/transfers/` in `retail-web` using `ANGULAR@1`. Keep “Now” selected by default. Show “Later” only when the existing capability list includes `schedule-v1`. Legacy servers omit it and legacy clients ignore it.

POST `/v1/remittance-schedules` with authenticated tenant/customer session, existing step-up proof and UUID `Idempotency-Key`. Require `transfer.schedule` for all routes. Example JSON for owner C1 on May 1 is `{"accountId":"A1","payeeId":"B1","payeeRevision":4,"amountMinor":12500,"date":"2027-05-02"}`. Require exactly these fields, existing opaque account and payee IDs, positive integer revision, integer cents and strict ISO local date. Owner is the tenant/customer pair. Return 201 with `id` (UUID), `date`, `amountMinor`, `payeeLabel`, `status` (initially SCHEDULED) and nullable `transferId`. GET by ID and POST to `/{id}/cancel` with empty body return 200 and this shape. A GET after cutoff preserves `SCHEDULED` until processing. Hide cancellation at cutoff using server time. Cancelled status is `CANCELLED`. On 409 LOCKED refresh detail. For an uncertain creation result retain its original key and payload in the current session for explicit retry. A cancellation timeout triggers only a status read. Discard late responses after logout.

Return only `code` on errors. Use 401 `UNAUTHENTICATED` for absent session, 403 `FORBIDDEN` for missing privilege or invalid approval, 400 `INVALID_REQUEST` for malformed fields, 404 `NOT_FOUND` for unknown or unowned resources, 422 `INELIGIBLE` for business ineligibility, 409 `LOCKED` for a first cancellation of locked or completed work (an authorised repeat of a committed cancellation still returns 200 CANCELLED), 409 `KEY_REUSED` for changed key payload and 503 `UNAVAILABLE` on technical failure. Authenticate and check current permission and source ownership before replay lookup. Missing source ownership and any other-owner resource give 404. A repeat creation with matching fields skips fresh eligibility and proof consumption. The stored mandate remains subject to the due-time recheck. A matching replay returns 200 with current state without consuming a second proof. For a new request validate and consume approval inside the creation transaction. Serialize by owner and key using the existing transactional request registry.

Add `remittance_schedule` with the response and request fields, owner, key, UTC due time, unique owner/key and index on status, due time and ID. Preserve records and keys for the lab. Use the fixture’s InnoDB primary at READ COMMITTED. Every 15 seconds each replica runs up to 50 one-row transactions. Select the earliest due unlocked schedule, ordering ties by ID, using a single-row locking read with skip-locked selection. Exclude already attempted IDs for that tick. In the two-worker fault test hold the first worker at the fault until the other has skipped the locked row and ended its tick. Sample database time after locking for all decisions. Persist the approved mandate reference and lock schedule before transfer resources. Existing in-process transfer admission atomically records a unique origin `schedule/{id}`, transfer and outbox under the same transaction as `SUBMITTED`. It accepts a stored mandate and returns a definitive denial with zero transfer writes on business failure. Roll back technical errors and retry next tick. Record one existing audit entry per committed transition.

**Two PR scopes** · [Transfers](Transfers.md) · [Web](Web.md)

### Work assignments and acceptance trace

Read [the work units and dependencies](Work-Units.md). Keep these steps within the confirmed owner and path boundaries. The TFO coordinates the integrated result.

| Rule | Business cases | Technical cases | Units carrying rule |
|---|---|---|---|
| R1 | BV1, BV2, BV8, BV9 | TV1, TV8 | WU-01, WU-02, WU-04, WU-08, WU-09, WU-10 |
| R2 | BV2, BV6, BV8, BV9, BV10 | TV1, TV2, TV7, TV8 | WU-01, WU-02, WU-03, WU-04, WU-05, WU-08, WU-09, WU-10 |
| R3 | BV3, BV6, BV10 | TV3, TV7 | WU-03, WU-04, WU-05, WU-08, WU-09, WU-10 |
| R4 | BV4, BV5, BV7 | TV4, TV5, TV6 | WU-06, WU-07, WU-08, WU-09, WU-10 |
| R5 | BV4, BV5, BV7, BV9 | TV4, TV8 | WU-01, WU-06, WU-07, WU-08, WU-09, WU-10 |

[Business verification B1](Business-Checks.md) · [technical verification T2](Technical-Checks.md) · [expected artifacts](Expected-Evidence.md). Check the exact expected outputs and forbidden effects in the linked rows.

### Execution limits and proof

Characterize “Now” and existing atomic admission first. Add clock-controlled MariaDB integration tests, an approval fixture and browser cases for all row IDs. Demonstrate failure against the immediate-only baseline, then run all rows and the immediate-transfer suite. Independent QA supplies calendar expectations and moves the cutoff comparison by one second in an isolated negative control. BV3 must detect it. Bind TV1–TV6 to the server PR and TV7 to Web. Require matching contract digests, then run TV8 and BV journeys on both builds. Both PRs need one redacted report indexed by both commits, row digests and build IDs. Exclude proofs, account identifiers and payee details. Stop if admission cannot share the transaction or approval cannot bind the date.

**Independent challenge** · Add an orphan transfer with a distinct ID but the same schedule origin to an isolated observation fixture, keeping a single schedule status and submission audit. TV4 must reject the second committed transfer.

**Action ceiling** · PLAN ONLY for this lab. Before live use the Engineer must bind the repository instructions, operation registry, exact plan and controlled action grant under [the delivery rules](../../06-verification/Delivery.md). A separately authorised fork, commit, push, draft PR or bounded CI repair never grants merge or deployment. Recheck base, assignment and candidate at each checkpoint.

### Rollout, rollback and handoff

Deploy migration and server first, then Web. Rehearse recovery before advertising the capability to lab users. Any duplicate origin or oldest due age over 120 seconds closes creation. Stop dispatch on duplicates and reconcile origins against transfers before resuming. Keep reads and timely cancellation open. Roll back only the web creation option. Retain detail pages, server routes, rows and workers until schedules terminate. An extended outage can still miss the window. Operations reviews missed cases and independent QA and Retail Remittances decide release.

**Definition of done** · Every affected unit has its exit evidence. The exact final candidate passes every B1 and T2 row, applicable build and scan checks, independent QA and protected integration. No unexplained skip, stale approval or unowned residual harm. Write a review summary with current evidence links and a disposition for each remaining risk. An authorised human decides whether to merge.

---

Next · [Work Units](Work-Units.md)
