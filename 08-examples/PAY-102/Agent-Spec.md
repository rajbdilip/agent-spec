# PAY-102 · Agent Spec

**Prevent duplicate payment instructions on simultaneous retry**  
[Case index](README.md) · LAB 2.0.0 · 08 / 14

### A1 · single assignment entry point · L

**r6 · Complex defect · High risk · LAB exercise.** Two application replicas can both accept the same instruction. A duplicate payment may leave the bank before a support agent can intervene. Goal for this change is exactly one durable admission per authorised request identity. Settlement already in progress is out of scope.

| Authority | Pinned exercise record | Decision |
|---|---|---|
| Product owner and remittance BA | I2 and F1 (domestic remittances), Retry policy §4@7 | R1–R5 and BV1–BV5 confirmed at r6 |
| Payments Engineer and Technical Feature Owner | transfer-admission@lab-v1, API@8 POST, storage@5, plan DEC-102@6 | One repo, transaction and rollback below approved for exercise |
| Independent payments QA | RetryLab@2, test plan Q-102@6 | Both sets of checks and adverse schedule approved for exercise |

The r6 source decisions are binding in A1 for currency validation, isolation, storage exceptions, access and additional probes. These bindings are synthetic. All operative facts are below, in [lab rules](../../06-verification/Delivery.md) and [patterns](../../04-agent-spec/Patterns.md). No live access or approved production action. No remaining material business question. QA owns independent observation, the payments maintainer owns review. Exclude UI changes, outbound consumer redesign, reversing old duplicates and changes to authentication, limits or CI.

**Goal** · The journal records exactly one instruction for the original amount on a successful same-request replay. In the SGD 125.00 fixture, one key yields one instruction for SGD 125.00 and two deliberate keys yield two totalling SGD 250.00.

**Authoritative behaviour** · [Feature Spec F1](Feature-Spec.md) and [business checks B1](Business-Checks.md) in this case, fixed to kit 2.0.0. Resolve the named rule, fixture and authority versions before editing. This file and its named annexes comprise A1. Underlying exercise references retain their original identifiers. An inaccessible required source is a hold.

**Scope** · transfer-admission@lab-v1 pre-checks outside the write transaction. The receipt is saved too late to protect the transfer. Restrict changes to admission and tests, with no schema or relay change.

**Harm to prevent** · Two transfers leave behind a single apparently correct receipt, or a legitimate second transfer is suppressed.

### Technical plan

**Observed in the fixture.** The pre-check reads the receipt before admission, outside the write transaction. On two replicas both reads can miss. The existing receipt table already enforces the correct unique identity, but today's code creates the transfer and its outbox before attempting to save that receipt in a separate transaction. Catching a late duplicate cannot undo the second transfer. An in-memory lock fails across replicas.

**Bindings.** Use `JAVA-CLEAN@1`, `HTTP@1` and `SQL-CHANGE@1`. Change only `src/main/java/lab/admission/` and `src/test/java/lab/admission/`. The existing transaction port and MariaDB adapter support one local transaction on the same primary. No schema change, remote reservation, direct MQ call or account debit. Existing outbox relay delivers at least once with consumer deduplication by event ID. This change proves one logical event at admission, without promising single physical delivery.

**API@8.** POST `/v1/transfers` with authenticated session and case-sensitive `Idempotency-Key` value consisting of a canonical lowercase hyphenated UUID v4. Use K = `00000000-0000-4000-8000-000000000101`, K2 ends 102. Exact request `{"source":"S1","beneficiary":"B7","currency":"SGD","amountMinor":12500}`. Strict four fields, currency literal SGD, opaque uppercase alphanumeric IDs, integer 1 through 1000000 cents inclusive. Reject extra fields. Field order and whitespace have no significance. Compare the four typed values directly. Tenant and payer come only from the principal.

| Condition in precedence order | Reply within two seconds in the lab |
|---|---|
| Missing authentication or transfer permission | 401 AUTH_REQUIRED or 403 FORBIDDEN |
| Missing or invalid key, invalid shape or out-of-range value | 400 INVALID_REQUEST |
| Source ownership or beneficiary access denied | 403 FORBIDDEN even on replay |
| Same identity, committed equal tuple | 200 with original immutable receipt |
| Same identity, committed unequal tuple | 409 KEY_REUSED |
| New instruction fails existing eligibility | 422 INELIGIBLE, release claim |
| New eligible admission committed | 201 with receipt |
| Timeout, unavailable primary or uncertain commit | 503 RETRY_SAME_KEY. Never automatically use a new key |

Success is exactly `{"transferId":"<assigned UUID>","status":"ACCEPTED"}`. Error is only `{"code":"KEY_REUSED"}` or the listed code. No cache, raw key, payer ID or request body in logs. Preserve the existing redacted trace ID.

**Storage@5.** Use MariaDB InnoDB READ COMMITTED. The lab has no archiver or expiry job. Lookup, cleanup and settlement paths must contain no age predicate, expiry or deletion of a live instruction binding. Lock in order of receipt claim, transfer insert and outbox insert. Claim the unique non-null binary-comparison tuple `(tenant,payer,key)` in `receipt` before any side effect. Insert the typed payload and allocated transfer UUID in the same transaction as `transfer(id,amountMinor,source,beneficiary,currency)` and `outbox(eventId,transferId,type)`. The receipt stores the original acceptance status. Event ID equals transfer ID, type `TransferAccepted`. New admission eligibility is local and read-only. On failed eligibility or any write failure roll back all three records. Receipt claim has a one-second lock budget. Return 201 only after commit. On the specific claim conflict roll back and read the committed winner on the primary in a fresh transaction. Compare fields, return 200 or 409. Return 503 RETRY_SAME_KEY on ambiguity, lock deadline, unexpected storage error or unrelated uniqueness conflict after rolling back any active transaction. For an unrelated conflict alert operations with the redacted trace ID. Never translate an unrelated unique violation into success. No automatic re-admission after an uncertain commit.

### Work assignments and acceptance trace

Read [the work units and dependencies](Work-Units.md). Keep these steps within the confirmed owner and path boundaries. The TFO coordinates the integrated result.

| Rule | Business cases | Technical cases | Units carrying rule |
|---|---|---|---|
| R1 | BV1, BV5 | TV1, TV5, TV6, TV9, TV10, TV11 | WU-01, WU-02, WU-03, WU-04, WU-05 |
| R2 | BV2 | TV2, TV7, TV8 | WU-02, WU-04, WU-05 |
| R3 | BV3, BV5 | TV4, TV9, TV10 | WU-02, WU-03, WU-04, WU-05 |
| R4 | BV4 | TV3, TV6, TV11 | WU-03, WU-04, WU-05 |
| R5 | BV5 | TV5, TV7, TV8, TV9, TV10 | WU-02, WU-03, WU-04, WU-05 |

[Business verification B1](Business-Checks.md) · [technical verification T2](Technical-Checks.md) · [expected artifacts](Expected-Evidence.md). Check the exact expected outputs and forbidden effects in the linked rows.

### Execution limits and proof

RetryLab@2 provides a two-replica barrier, primary fixture reset, lock configuration probe and controllable clock, dependency test suite with isolated class graph fixture, eligibility spy, fault points including a forced UUID collision, access fixtures, redacted alert capture, operator export, broker spy and an approved test suite selector. Add one integration test per TV ID and journey per BV ID under the allowed test tree. Bind each ID to its namesake suite case. For every HTTP exchange validate the exact schema, literals and status in API@8, no-store headers, no forbidden log canaries and the two-second ceiling. Record elapsed time, schema diff and canary counts in the row artifact. Run the existing eligibility domain suite and require zero failures or skipped cases. Verify real MariaDB waits separately using the configured one-second limit with a held winner, a server timeout before release and a 503 before two seconds. The simulated clock alone is insufficient. Run TV1 on the old path with both pre-checks completed before release and preserve the duplicate count. Implement the atomic change. Run every row and [the shared gates](../../06-verification/Delivery.md). For BV5 independently inspect all receipt lookup, retention, cleanup and settlement paths and the approved job inventory. Retain the no-expiry rule review with retained.json. A pair of late replay samples alone is insufficient. Require independent QA to seed an orphan transfer in an isolated copy. The TV1 observer must fail even with matching receipts. Failure to trip means HOLD.

PR digest must show worst per-race counts, mismatched references, totals, elapsed bounds, redacted before/after proof and current head. Never turn sample expectations into reported results. Stop on missing transaction participation, production access, unexplained baseline, stale contract or any unobservable writer. Execution authority remains plan only in this example.

**Independent challenge** · Insert a second, orphaned transfer in an isolated post-state without changing the receipt. TV1 must reject the counts and orphan scan.

**Action ceiling** · PLAN ONLY for this lab. Before live use the Engineer must bind the repository instructions, operation registry, exact plan and controlled action grant under [the delivery rules](../../06-verification/Delivery.md). A separately authorised fork, commit, push, draft PR or bounded CI repair never grants merge or deployment. Recheck base, assignment and candidate at each checkpoint.

### Rollout, rollback and handoff

Operations pauses new admissions using the existing admission gate, drains old writers, checks for historic duplicate identities and switches all writers together. Never mix unfixed and fixed writers. On any duplicate, orphan or receipt mismatch, halt new writes immediately, preserve records and reconcile with the clearing journal under dual human control. Investigate if more than 1% of requests return 503 in a rolling five minutes with at least 100 requests. Revert only behind the closed gate. No automatic deletion, replay or reversal. Reviewers inspect the transaction boundary, QA control and reconciliation plan. Physical relay retries remain a downstream responsibility.

**Definition of done** · Every affected unit has its exit evidence. The exact final candidate passes every B1 and T2 row, applicable build and scan checks, independent QA and protected integration. No unexplained skip, stale approval or unowned residual harm. Write a review summary with current evidence links and a disposition for each remaining risk. An authorised human decides whether to merge.

---

Next · [Work Units](Work-Units.md)
