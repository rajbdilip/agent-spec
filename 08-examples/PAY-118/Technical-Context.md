# PAY-118 · Technical Context

**Process IBM MQ return notices without duplicate investigations**  
[Case index](README.md) · LAB 2.0.0 · 07 / 14

### T1 · engineering facts and limits

Revision `r1` · Consumer defect · High risk. Two cases for a returned payment could prompt two refunds. Returns Operations owns the outcome, the Investigations team owns delivery and independent Messaging QA owns acceptance.

**LAB exercise**. Simulated sign-offs only, no actual access. Synthetic `return-intake@lab-v1`, `ReturnAdvice@3` and `QueueHandling@5` apply as printed below with [Lab rules](../../06-verification/Delivery.md) and [Patterns](../../04-agent-spec/Patterns.md). One trusted switch feed and one investigation desk. No refund, posting, reply message, producer change, automatic quarantine replay or repair of historic cases.

**Baseline and scope** · return-intake@lab-v1 commits the MQ get before saving a case and remembers only transport IDs in memory. Limit edits to bank/returns/intake production and test code, V19__return_inbox.sql and disabled deploy/openshift/returns/ settings. Preserve the queue definitions, service identity, case closure workflow and refund system.

**Size** · L because this is separate failure modes and integration decisions. Risk is assessed separately from size.

### Architecture, interfaces, data and failure handling

Apply `JAVA-CLEAN@1` (java-spring-clean-architecture), `SQL-CHANGE@1` and `MQ-BOUNDARY@1`. The Spring Boot worker deduplicates by IBM MQ message ID in memory and commits its get before saving the case. Extend only `src/main/java/bank/returns/intake/`, `src/test/java/bank/returns/intake/`, `src/main/resources/db/migration/V19__return_inbox.sql` after V18 and disabled worker settings in `deploy/openshift/returns/`. Keep credentials, queue definitions and the desk workflow unchanged.

**ReturnAdvice@3** uses persistent non-expiring messages up to 4096 bytes on local `RET.IN.V3`. The existing producer ACL permits only the switch. Require MQSTR, CCSID 1208 and strict UTF-8 JSON without conversion. Require exactly four distinct non-null fields as in the fixture. Match return and payment references against `RT[0-9]{4,12}` and `P[0-9]{3,12}` respectively. Preserve leading zeros. Accept literal SGD and integer tokens from 1 through 2000000 cents. Compare typed values, ignoring field order and whitespace. Message and correlation IDs are transport evidence only.

**QueueHandling@5** uses native MQI on one Linux queue manager. Each worker owns a connection. Take one message per syncpoint using MQGET. Use two local transactions without XA. Follow this order.

1. For MQMD BackoutCount at least three bypass parsing and database access and quarantine as EXHAUSTED. Otherwise quarantine invalid input as INVALID.
2. On the MariaDB primary at InnoDB READ COMMITTED insert the typed tuple in `return_inbox` under binary primary key returnId. Insert one existing desk case in state OPEN for the same tuple and source SWITCH, linked by a unique non-null inbox case ID. Allocate the case ID locally before the insert. Commit both writes together. Retain the inbox for the lab lifetime. Staff closure changes only case status.
3. On that return key collision roll back the database transaction and read the committed winner on the primary in a fresh transaction. Equal facts complete without writing. Quarantine changed facts as CONFLICT. Missing winner, unrelated constraint, lock wait beyond one second, uncertain commit or storage failure require aborting any active database work and backing out MQ. Never compensate a possible commit. Alert on unexpected constraints.
4. For a durable case or confirmed duplicate commit the MQ get. For quarantine put one persistent non-expiring UTF-8 JSON message on restricted local `RET.REVIEW.V3` under the same MQ syncpoint as the get, then commit MQ. Capacity is 8192 bytes per review. Include only `reason`, `msgIdHex`, `correlIdHex` (both uppercase), integer `backoutCount` and `bodyBase64` with the unchanged input bytes encoded using padded standard Base64. Alert on nonempty review.
5. A failed review put requires backout, alert and pause of all workers via the existing intake gate. On uncertain MQ commit or backout discard the connection, alert and pause. Resolve the unit of work at the manager and reconcile input, review and register before operator restart. Never issue a replacement put on an uncertain outcome. An uncommitted get becomes eligible for redelivery after rollback. Count each backout against that physical message, including a failed review move.

### Harness and delivery boundary

Extend the existing integration suite with a two-worker barrier, separate commit faults and a restricted review decoder. Show BV2 exposes the base duplicate. Run all rows against isolated MQ and MariaDB plus dependency and case closure regressions. QA must catch a get committed before the first write in TV2. For every review verify all five fields, payload equality and persistence inside the protected harness. Export only counts, verdicts, opaque fixture labels and evidence digests. Stop on an unobservable commit, shared legacy consumer, unavailable gate or queue manager mismatch.

**Test context** · [Business fixtures](Business-Checks.md) apply alongside [technical fixtures](Technical-Checks.md). [Shared operations](../../06-verification/Delivery.md) bind the named checks to the lab. Do not infer access to a real application.

---

Next · [Agent Spec](Agent-Spec.md)
