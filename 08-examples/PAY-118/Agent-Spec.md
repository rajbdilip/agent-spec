# PAY-118 · Agent Spec

**Process IBM MQ return notices without duplicate investigations**  
[Case index](README.md) · LAB 2.0.0 · 08 / 14

### A1 · single assignment entry point · L

Revision `r1` · Consumer defect · High risk. Two cases for a returned payment could prompt two refunds. Returns Operations owns the outcome, the Investigations team owns delivery and independent Messaging QA owns acceptance.

**LAB exercise**. Simulated sign-offs only, no actual access. Synthetic `return-intake@lab-v1`, `ReturnAdvice@3` and `QueueHandling@5` apply as printed below with [Lab rules](../../06-verification/Delivery.md) and [Patterns](../../04-agent-spec/Patterns.md). One trusted switch feed and one investigation desk. No refund, posting, reply message, producer change, automatic quarantine replay or repair of historic cases.

**Goal** · One case per distinct valid return reference after normal processing. Every exhausted or rejected delivery remains traceable to one review message. No duplicate case, missing notice or automatic refund in the recovery trials.

**Authoritative behaviour** · [Feature Spec F1](Feature-Spec.md) and [business checks B1](Business-Checks.md) in this case, fixed to kit 2.0.0. Resolve the named rule, fixture and authority versions before editing. This file and its named annexes comprise A1. Underlying exercise references retain their original identifiers. An inaccessible required source is a hold.

**Scope** · return-intake@lab-v1 commits the MQ get before saving a case and remembers only transport IDs in memory. Limit edits to bank/returns/intake production and test code, V19__return_inbox.sql and disabled deploy/openshift/returns/ settings. Preserve the queue definitions, service identity, case closure workflow and refund system.

**Harm to prevent** · A duplicate investigation could lead two agents to refund the same return. A notice acknowledged too early could disappear before anyone sees a case.

### Technical plan

Apply `JAVA-CLEAN@1` (java-spring-clean-architecture), `SQL-CHANGE@1` and `MQ-BOUNDARY@1`. The Spring Boot worker deduplicates by IBM MQ message ID in memory and commits its get before saving the case. Extend only `src/main/java/bank/returns/intake/`, `src/test/java/bank/returns/intake/`, `src/main/resources/db/migration/V19__return_inbox.sql` after V18 and disabled worker settings in `deploy/openshift/returns/`. Keep credentials, queue definitions and the desk workflow unchanged.

**ReturnAdvice@3** uses persistent non-expiring messages up to 4096 bytes on local `RET.IN.V3`. The existing producer ACL permits only the switch. Require MQSTR, CCSID 1208 and strict UTF-8 JSON without conversion. Require exactly four distinct non-null fields as in the fixture. Match return and payment references against `RT[0-9]{4,12}` and `P[0-9]{3,12}` respectively. Preserve leading zeros. Accept literal SGD and integer tokens from 1 through 2000000 cents. Compare typed values, ignoring field order and whitespace. Message and correlation IDs are transport evidence only.

**QueueHandling@5** uses native MQI on one Linux queue manager. Each worker owns a connection. Take one message per syncpoint using MQGET. Use two local transactions without XA. Follow this order.

1. For MQMD BackoutCount at least three bypass parsing and database access and quarantine as EXHAUSTED. Otherwise quarantine invalid input as INVALID.
2. On the MariaDB primary at InnoDB READ COMMITTED insert the typed tuple in `return_inbox` under binary primary key returnId. Insert one existing desk case in state OPEN for the same tuple and source SWITCH, linked by a unique non-null inbox case ID. Allocate the case ID locally before the insert. Commit both writes together. Retain the inbox for the lab lifetime. Staff closure changes only case status.
3. On that return key collision roll back the database transaction and read the committed winner on the primary in a fresh transaction. Equal facts complete without writing. Quarantine changed facts as CONFLICT. Missing winner, unrelated constraint, lock wait beyond one second, uncertain commit or storage failure require aborting any active database work and backing out MQ. Never compensate a possible commit. Alert on unexpected constraints.
4. For a durable case or confirmed duplicate commit the MQ get. For quarantine put one persistent non-expiring UTF-8 JSON message on restricted local `RET.REVIEW.V3` under the same MQ syncpoint as the get, then commit MQ. Capacity is 8192 bytes per review. Include only `reason`, `msgIdHex`, `correlIdHex` (both uppercase), integer `backoutCount` and `bodyBase64` with the unchanged input bytes encoded using padded standard Base64. Alert on nonempty review.
5. A failed review put requires backout, alert and pause of all workers via the existing intake gate. On uncertain MQ commit or backout discard the connection, alert and pause. Resolve the unit of work at the manager and reconcile input, review and register before operator restart. Never issue a replacement put on an uncertain outcome. An uncommitted get becomes eligible for redelivery after rollback. Count each backout against that physical message, including a failed review move.

### Work assignments and acceptance trace

Read [the work units and dependencies](Work-Units.md). Keep these steps within the confirmed owner and path boundaries. The TFO coordinates the integrated result.

| Rule | Business cases | Technical cases | Units carrying rule |
|---|---|---|---|
| R1 | BV1, BV4 | TV1, TV2, TV6 | WU-01, WU-02, WU-03, WU-04, WU-05, WU-06 |
| R2 | BV2, BV3 | TV1, TV3, TV7 | WU-01, WU-02, WU-03, WU-04, WU-05, WU-06 |
| R3 | BV3, BV4 | TV4, TV5, TV6 | WU-02, WU-03, WU-04, WU-05, WU-06 |
| R4 | BV5 | TV2, TV3, TV4, TV5, TV7 | WU-01, WU-03, WU-04, WU-05, WU-06 |

[Business verification B1](Business-Checks.md) · [technical verification T2](Technical-Checks.md) · [expected artifacts](Expected-Evidence.md). Check the exact expected outputs and forbidden effects in the linked rows.

### Execution limits and proof

Extend the existing integration suite with a two-worker barrier, separate commit faults and a restricted review decoder. Show BV2 exposes the base duplicate. Run all rows against isolated MQ and MariaDB plus dependency and case closure regressions. QA must catch a get committed before the first write in TV2. For every review verify all five fields, payload equality and persistence inside the protected harness. Export only counts, verdicts, opaque fixture labels and evidence digests. Stop on an unobservable commit, shared legacy consumer, unavailable gate or queue manager mismatch.

**Independent challenge** · In an isolated TV2 consumer commit the MQ get before the inbox insert and kill the worker just after that insert. Rollback leaves zero input messages and no case. TV2 must reject the missing input before restart.

**Action ceiling** · PLAN ONLY for this lab. Before live use the Engineer must bind the repository instructions, operation registry, exact plan and controlled action grant under [the delivery rules](../../06-verification/Delivery.md). A separately authorised fork, commit, push, draft PR or bounded CI repair never grants merge or deployment. Recheck base, assignment and candidate at each checkpoint.

### Rollout, rollback and handoff

Pause the old workers and drain their in-flight work. Use a fresh feed boundary verified by the switch and desk with no overlap with historical returns. Install V19 and enable the new workers together. One duplicate, missing notice or unexplained mismatch stops intake. Keep the inbox, queues and cases intact. Resolve in-flight work, reconcile references and review every EXHAUSTED before deciding recovery. Revert only behind the closed gate. The legacy worker cannot safely consume replays. Operations and independent QA approve resumption. An outage can delay investigations while notices await review.

**Definition of done** · Every affected unit has its exit evidence. The exact final candidate passes every B1 and T2 row, applicable build and scan checks, independent QA and protected integration. No unexplained skip, stale approval or unowned residual harm. Write a review summary with current evidence links and a disposition for each remaining risk. An authorised human decides whether to merge.

---

Next · [Work Units](Work-Units.md)
