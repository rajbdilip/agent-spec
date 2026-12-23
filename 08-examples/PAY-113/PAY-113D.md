# PAY-113D · Read the settled bank trace from Core

## 1. Decision record

Revision `r1`. New private read endpoint. High confidentiality risk because settlement records contain information beyond the sender's receipt. The settlement product owner authorizes the disclosure rule, the Core lead owns its implementation and independent Core QA verifies access and data minimization.

**LAB exercise**. Simulated sign-offs only. No actual access to repositories, bank systems or data. Synthetic baseline `bank-core@lab-v1`. Applicable `ReceiptSupport@1`, `ReceiptTrace@1` and `TraceCases@1` decisions are inline. [Parent PAY-113 r1](Agent-Spec.md) joins this work to [Processor C](PAY-113C.md), [Gateway B](PAY-113B.md) and [Mobile A](PAY-113A.md). Apply [Lab rules](../../06-verification/Delivery.md) and [Patterns](../../04-agent-spec/Patterns.md). No public exposure, new column, settlement update, trace generation, backfill or accounting entry.

## 2. Business contract

**R1** Only the trusted payment Processor acting for the original authenticated sender may retrieve a reference. A service credential alone, a recipient identity, a customer-supplied identity header or knowledge of the payment ID grants no access.

**R2** Release the existing bank trace only for the exact payment when Core's committed record is SETTLED, FAST and SGD. Send the full value unchanged, including all zeroes. Do not infer settlement from a Processor status or generate a substitute.

**R3** For a valid service and sender, make absent, unowned, unsettled, ineligible and invalid-trace cases indistinguishable by response status, body and cache policy. Processor can continue to show the base receipt. A storage failure is an explicit service failure.

**R4** A receipt lookup must have no financial side effects. Each open observes a fresh committed snapshot. The response carries only the payment ID and bank reference. Keep personal and settlement data out of logs, metrics and caches.

## 3. Engineer plan

Apply `JAVA-CLEAN@1` and `HTTP@1`. Extend Spring Boot's existing private settlement module `src/main/java/lab/core/settlement/`, private contract `api/internal-settlement.yaml` and existing internal service route policy `deploy/openshift/core-internal.yaml`. The previous version returns 404 for this route. Reuse the private listener, service authentication and delegated-subject validation. Restrict this path to Processor. No public route or privilege expansion for the DB account.

**ReceiptTrace@1.** One internal `GET /internal/v1/payments/P700/bank-trace` per eligible Processor lookup. The path takes the payment ID. No body, sender parameter or opt-in header is needed. Reject missing or untrusted service identity, missing or invalid delegated sender, or delegation issued to another service with empty 403 before querying. Ignore any caller identity headers. Use `Cache-Control: no-store` for every response.

The existing MariaDB `settlement_record` has unique binary payment key `payment_id`, binary `sender_id`, `rail`, `currency`, `state` and nullable `bank_trace` stored as VARCHAR(32). Reuse the primary key. Perform one parameterized, read-only, non-locking consistent read scoped by exact ID and delegated sender. Read only payment ID, state, rail, currency and trace. Compare eligibility and trace exactly, with no case folding or trimming by application or database. Validate the whole string as uppercase FT followed by ten ASCII digits. A single committed row is the decision snapshot. Do not poll, lock a posting or reuse results between requests.

A qualifying row returns exactly 200 JSON `{"paymentId":"P700","bankTrace":"FT0000000700"}`. All R3 exclusions give empty 404. Query errors or expiry of the 80 ms storage deadline give empty 503. Cancel a timed-out query, never retry and release the connection. This leaves 40 ms of Processor's 120 ms allowance for the rest of the call. Suppress late completions. Log only route template, status, opaque correlation ID and timing. Report aggregate counts of returned, absent, denied and unavailable.

**TraceCases@1.** Seed exactly two committed rows and matching completed Processor receipts. U7 owns P700, SGD 25.00 with FT0000000700. U8 owns P800, SGD 31.00 with FT0000000800. Both are FAST, SETTLED and SGD. The amounts belong to the receipts and are never projected from Core. Default to authenticated Processor delegated U7 requesting P700. Start spies at zero and use 10 ms total response time for healthy calls. Variants modify only the stated fixture before reading.

## 4. Business verification

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| BV1 / R1, R2 | Processor reads P700 for U7 and P800 for U8 | Two exact 200 objects with matching IDs and original traces | Sender, amount, other bank fields or swapped value | Compare to independent seed projection and exact key set, `core-projection.json` |
| BV2 / R1, R3 | Read P700 for U8, P800 for U7 and missing P900 for U7 | Three identical empty 404 envelopes with no-store | Evidence of another sender's record in response | Compare status, body length and cache policy, `conceal.json` |
| BV3 / R2, R3 | Independently set P700 state UNSETTLED, rail GIRO or currency USD | Three empty 404s. C retains base receipt in each replay | Trace or inferred settlement | Assert private wire outcome and C consumer fixture, `core-eligibility.json` |
| BV4 / R2, R3 | Replace trace separately with null, empty, lower-case prefix, nine digits, eleven digits, final space, newline or Unicode digit | Eight empty 404s | Trimming, normalization or generated reference | Compare recorded bodies and absence counter delta, `bad-values.json` |
| BV5 / R3, R4 | Start UNSETTLED. Hold a SETTLED update uncommitted for first read, commit then reopen | First 404, second 200 exact sample | Dirty read, waiting on writer or stale miss | Compare separate reader and writer transaction timelines, `visibility.json` |

## 5. Technical verification

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| TV1 / R1 | Omit service, use Gateway service, omit delegation, expire it, bind it to another service separately | Five empty 403s and five denied outcomes | Query or sensitive error body | Verify filter outcomes and zero DB statements, `identity.json` |
| TV2 / R1, R3 | U8 sends spoofed U7 header for P700, then U7 requests lowercase p700 | Two empty 404s, each binds actual sender and exact selected ID | Ownership bypass or case folding | Inspect redacted parameter assertions and result counts, `binding.json` |
| TV3 / R3 | Inject DB failure, then independently complete storage at 79, 80 and 81 ms | Empty 503, exact 200, empty 503, empty 503. Four attempts, pool back to baseline | Late body, retry or SQL detail | Compare controlled timer, connection gauge and completion journal, `deadline.json` |
| TV4 / R2, R4 | Run 20 parallel requests per owner for their own payment | 40 correct responses, 40 scoped reads via unique key | Locking query, payment, ledger, settlement or outbox write | Inspect query plan, SQL recorder and before/after DB snapshots, `reads.json` |
| TV5 / R1, R4 | Inspect public route table, call private path twice successfully | Zero public mappings, two no-store 200s, two returned outcomes | Cache insert, raw ID, trace or delegation in operational sinks | Compare route manifest, cache spy and sink scans, `privacy.json` |

## 6. Execution and evidence

Bind rows under `src/test/java/lab/core/settlement/`. Reuse private-listener and MariaDB integration suites. Add committed and uncommitted fixtures on separate connections, a controlled deadline double and a C consumer replay. Show BV1 fails on legacy 404. Ensure BV2 detects a deliberately omitted sender predicate. Run the full suite against the frozen B contract digests and verify the old C makes no calls. Submit sanitized observations, query plan and evidence digest to the parent. Stop on route exposure, missing identity enforcement, schema mismatch or inconclusive isolation.

## 7. Rollout and handoff

Deploy D first after C contract review. With C still old, require zero new calls from ten receipt opens. Run ten authorized and ten unowned private probes in isolation. One unexpected disclosure, wrong pairing or write blocks progression. If C is active, suppress enrichment at B, drain and verify zero Core traffic on ten fresh opens before removing the route or reverting D. Preserve evidence and escalate any exposure. No data repair is planned. A delayed settlement can leave a receipt temporarily without a trace. Independent QA and the settlement owner approve release to C.


## 8. Parent binding and local work

This is WU-02 of the [joined plan D1](Work-Units.md) under [A1](Agent-Spec.md). Use the local R, BV and TV identifiers in this file prefixed with PAY-113D in the evidence store. Their numbers have local meaning. Parent IDs refer separately to [F1](Feature-Spec.md) and the joined journey. Start only against the frozen WU-01 contract. The local owner runs all local checks above and supplies the build digest, scope, cases and recovery state. A missing proof, mismatched digest or failed invariant stops handoff. Preserve the original evidence and recheck the base before resuming. Parent WU-06 requires all four scoped results plus the independent matrix. No execution grant.
