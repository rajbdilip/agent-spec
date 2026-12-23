# PAY-104 · Technical Context

**Schedule a one-off SGD remittance**  
[Case index](README.md) · LAB 2.0.0 · 07 / 14

### T1 · engineering facts and limits

Revision `r2`. **LAB exercise**. Sign-offs are simulated. No actual repository or banking access is granted. This new feature is high risk because late cancellation and duplicate execution can move money. Retail Remittances owns the rules, the Transfers lead owns delivery and independent Payments QA owns acceptance.

Use synthetic `transfers@lab-v1` and `retail-web@lab-v1`. The complete relevant decisions from `SchedulePolicy@3` follow below. Apply [Lab rules](../../06-verification/Delivery.md) and [Patterns](../../04-agent-spec/Patterns.md). Cover authenticated browser scheduling, status, cancellation and handoff to existing domestic transfers. Exclude edits, recurrence, FX, notifications and changes to immediate payments or settlement.

**Baseline and scope** · transfers@lab-v1 and retail-web@lab-v1 have only immediate transfers. Share the server-owned contract across two PRs. Protect the instant flow, final settlement and authentication controls.

**Size** · L because this is separate failure modes and integration decisions. Risk is assessed separately from size.

### Architecture, interfaces, data and failure handling

Two PRs share one frozen `api/transfers.yaml` digest. Both use `HTTP@1`. The Transfers team adds scheduling to the immediate-only `transfers` service in `server/src/main/java/lab/transfers/schedule/`, `server/src/main/resources/db/migration/` and matching test paths using `JAVA-CLEAN@1` (java-spring-clean-architecture) and `SQL-CHANGE@1`. The Web team generates its client from that contract and adds date, detail and tests under `src/app/transfers/` in `retail-web` using `ANGULAR@1`. Keep “Now” selected by default. Show “Later” only when the existing capability list includes `schedule-v1`. Legacy servers omit it and legacy clients ignore it.

POST `/v1/remittance-schedules` with authenticated tenant/customer session, existing step-up proof and UUID `Idempotency-Key`. Require `transfer.schedule` for all routes. Example JSON for owner C1 on May 1 is `{"accountId":"A1","payeeId":"B1","payeeRevision":4,"amountMinor":12500,"date":"2027-05-02"}`. Require exactly these fields, existing opaque account and payee IDs, positive integer revision, integer cents and strict ISO local date. Owner is the tenant/customer pair. Return 201 with `id` (UUID), `date`, `amountMinor`, `payeeLabel`, `status` (initially SCHEDULED) and nullable `transferId`. GET by ID and POST to `/{id}/cancel` with empty body return 200 and this shape. A GET after cutoff preserves `SCHEDULED` until processing. Hide cancellation at cutoff using server time. Cancelled status is `CANCELLED`. On 409 LOCKED refresh detail. For an uncertain creation result retain its original key and payload in the current session for explicit retry. A cancellation timeout triggers only a status read. Discard late responses after logout.

Return only `code` on errors. Use 401 `UNAUTHENTICATED` for absent session, 403 `FORBIDDEN` for missing privilege or invalid approval, 400 `INVALID_REQUEST` for malformed fields, 404 `NOT_FOUND` for unknown or unowned resources, 422 `INELIGIBLE` for business ineligibility, 409 `LOCKED` for a first cancellation of locked or completed work (an authorised repeat of a committed cancellation still returns 200 CANCELLED), 409 `KEY_REUSED` for changed key payload and 503 `UNAVAILABLE` on technical failure. Authenticate and check current permission and source ownership before replay lookup. Missing source ownership and any other-owner resource give 404. A repeat creation with matching fields skips fresh eligibility and proof consumption. The stored mandate remains subject to the due-time recheck. A matching replay returns 200 with current state without consuming a second proof. For a new request validate and consume approval inside the creation transaction. Serialize by owner and key using the existing transactional request registry.

Add `remittance_schedule` with the response and request fields, owner, key, UTC due time, unique owner/key and index on status, due time and ID. Preserve records and keys for the lab. Use the fixture’s InnoDB primary at READ COMMITTED. Every 15 seconds each replica runs up to 50 one-row transactions. Select the earliest due unlocked schedule, ordering ties by ID, using a single-row locking read with skip-locked selection. Exclude already attempted IDs for that tick. In the two-worker fault test hold the first worker at the fault until the other has skipped the locked row and ended its tick. Sample database time after locking for all decisions. Persist the approved mandate reference and lock schedule before transfer resources. Existing in-process transfer admission atomically records a unique origin `schedule/{id}`, transfer and outbox under the same transaction as `SUBMITTED`. It accepts a stored mandate and returns a definitive denial with zero transfer writes on business failure. Roll back technical errors and retry next tick. Record one existing audit entry per committed transition.

### Harness and delivery boundary

Characterize “Now” and existing atomic admission first. Add clock-controlled MariaDB integration tests, an approval fixture and browser cases for all row IDs. Demonstrate failure against the immediate-only baseline, then run all rows and the immediate-transfer suite. Independent QA supplies calendar expectations and moves the cutoff comparison by one second in an isolated negative control. BV3 must detect it. Bind TV1–TV6 to the server PR and TV7 to Web. Require matching contract digests, then run TV8 and BV journeys on both builds. Both PRs need one redacted report indexed by both commits, row digests and build IDs. Exclude proofs, account identifiers and payee details. Stop if admission cannot share the transaction or approval cannot bind the date.

**Test context** · [Business fixtures](Business-Checks.md) apply alongside [technical fixtures](Technical-Checks.md). [Shared operations](../../06-verification/Delivery.md) bind the named checks to the lab. Do not infer access to a real application.

---

Next · [Agent Spec](Agent-Spec.md)
