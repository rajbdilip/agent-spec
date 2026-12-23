# PAY-117 · Technical Context

**Post and reverse a transfer in the core banking ledger**  
[Case index](README.md) · LAB 2.0.0 · 07 / 14

### T1 · engineering facts and limits

Revision `r1` · New accounting flow · High risk. A balanced journal can still debit the wrong depositor. Deposit Operations owns the rules, Core Accounting Engineering owns implementation and independent Ledger QA verifies the books.

**LAB exercise**. Simulated sign-offs only. No actual access. Synthetic `deposit-core@lab-v1`, `DepositBook@4` and `Corrections@2` apply as printed below with [Lab rules](../../06-verification/Delivery.md) and [Patterns](../../04-agent-spec/Patterns.md). One bank, one SGD deposit book, internal transfers and full error corrections only. Exclude customer authentication, approval workflow, interest, fees, overdrafts, FX, external settlement and repair of historical entries.

**Baseline and scope** · deposit-core@lab-v1 has a single-account adjustment port and a shared book-day gate. Two calls could land on different dates. Limit work to src/main/java/bank/core/book/, its tests and V41__transfer_book.sql. Keep grants, the hold writer, day close and the legacy adjustment port intact.

**Size** · L because this is separate failure modes and integration decisions. Risk is assessed separately from size.

### Architecture, interfaces, data and failure handling

Apply `JAVA-CLEAN@1` (java-spring-clean-architecture) and `SQL-CHANGE@1`. Spring Boot already provides a trusted local command port, grant verifier, day gate, accounts with held amounts and a statement reader. The legacy adjustment port books one account per call. Leave it untouched. Extend only `src/main/java/bank/core/book/`, `src/test/java/bank/core/book/` and `src/main/resources/db/migration/V41__transfer_book.sql` after V40.

**DepositBook@4** accepts POST with transfer reference, sender, recipient, integer cents and SGD, or REVERSE with correction reference, original transfer reference and ERROR in that order. Reject extra fields. References match T or X by kind followed by 1–12 ASCII digits. Account IDs match `[A-Z][0-9]{1,8}`. Reject missing desk authority with DENIED, invalid shape, amount or equal accounts with INVALID, then missing or mismatched instruction grants with DENIED. No writes or prior result disclosure on either code.

**Corrections@2** uses one local MariaDB InnoDB READ COMMITTED transaction. Add a decision table keyed by binary reference with typed command and outcome, a journal keyed by successful reference with book date and unique nullable original journal foreign key, and legs keyed by journal and side DR or CR with account and positive BIGINT cents. Enforce foreign keys, valid sides and positive amounts. Index statement reads by account and journal. For each committed journal expose the signed leg and date per account, plus original reference for a reversal.

1. Claim the decision by insert. On that key collision roll back and read the committed decision from the primary in a fresh transaction. Compare every typed argument. Return the saved outcome or CONFLICT.
2. Take the existing shared day lock through commit. Day close needs the exclusive lock. For reversal lock the original POST journal if committed and check its reversal link by indexed current read. Missing original gives NO_POST at that read, existing reversal gives ALREADY_REVERSED.
3. Lock both accounts individually in binary ID order, as do hold writers. Missing, inactive or non-SGD account gives INELIGIBLE before checking available funds. Shortfall gives INSUFFICIENT. Commit refusals as decisions only.
4. With checked integer arithmetic insert the journal, append exactly two equal opposite legs, update both booked balances and finish the decision. Return POSTED or REVERSED with journal reference only after commit. Other replies carry only the code.

Roll back active work on storage errors, overflow, a one-second lock timeout or unavailable day. Return RETRY_SAME_REF for these or an unknown commit, never retry internally. Alert on any unexpected constraint or arithmetic error. No remote effect inside the transaction.

### Harness and delivery boundary

Extend the approved ledger integration suite with paired sessions, day barriers and lost-reply injection. Show BV1 fails on the unsupported command. Run all rows, dependency and legacy adjustment checks. QA independently rebuilds every account as opening plus credits less debits and verifies each ordered pair against the approved instruction. Swapping both accounts on balanced legs must fail TV1. Attach redacted counts, balance differences, indexed plans and evidence digests. Hold on an uncoordinated hold writer, missing day lock or any unexplained cent.

**Test context** · [Business fixtures](Business-Checks.md) apply alongside [technical fixtures](Technical-Checks.md). [Shared operations](../../06-verification/Delivery.md) bind the named checks to the lab. Do not infer access to a real application.

---

Next · [Agent Spec](Agent-Spec.md)
