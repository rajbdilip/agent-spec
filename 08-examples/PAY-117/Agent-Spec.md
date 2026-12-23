# PAY-117 · Agent Spec

**Post and reverse a transfer in the core banking ledger**  
[Case index](README.md) · LAB 2.0.0 · 08 / 14

### A1 · single assignment entry point · L

Revision `r1` · New accounting flow · High risk. A balanced journal can still debit the wrong depositor. Deposit Operations owns the rules, Core Accounting Engineering owns implementation and independent Ledger QA verifies the books.

**LAB exercise**. Simulated sign-offs only. No actual access. Synthetic `deposit-core@lab-v1`, `DepositBook@4` and `Corrections@2` apply as printed below with [Lab rules](../../06-verification/Delivery.md) and [Patterns](../../04-agent-spec/Patterns.md). One bank, one SGD deposit book, internal transfers and full error corrections only. Exclude customer authentication, approval workflow, interest, fees, overdrafts, FX, external settlement and repair of historical entries.

**Goal** · Every approved, funded transfer moves the exact amount once. For T41 and its successful correction, four signed entries across two accounts reconcile to zero net movement on each account with the opening holds intact.

**Authoritative behaviour** · [Feature Spec F1](Feature-Spec.md) and [business checks B1](Business-Checks.md) in this case, fixed to kit 2.0.0. Resolve the named rule, fixture and authority versions before editing. This file and its named annexes comprise A1. Underlying exercise references retain their original identifiers. An inaccessible required source is a hold.

**Scope** · deposit-core@lab-v1 has a single-account adjustment port and a shared book-day gate. Two calls could land on different dates. Limit work to src/main/java/bank/core/book/, its tests and V41__transfer_book.sql. Keep grants, the hold writer, day close and the legacy adjustment port intact.

**Harm to prevent** · A credit without its matching debit, a second refund, an erased statement entry or a debit against held money would misstate a customer's position.

### Technical plan

Apply `JAVA-CLEAN@1` (java-spring-clean-architecture) and `SQL-CHANGE@1`. Spring Boot already provides a trusted local command port, grant verifier, day gate, accounts with held amounts and a statement reader. The legacy adjustment port books one account per call. Leave it untouched. Extend only `src/main/java/bank/core/book/`, `src/test/java/bank/core/book/` and `src/main/resources/db/migration/V41__transfer_book.sql` after V40.

**DepositBook@4** accepts POST with transfer reference, sender, recipient, integer cents and SGD, or REVERSE with correction reference, original transfer reference and ERROR in that order. Reject extra fields. References match T or X by kind followed by 1–12 ASCII digits. Account IDs match `[A-Z][0-9]{1,8}`. Reject missing desk authority with DENIED, invalid shape, amount or equal accounts with INVALID, then missing or mismatched instruction grants with DENIED. No writes or prior result disclosure on either code.

**Corrections@2** uses one local MariaDB InnoDB READ COMMITTED transaction. Add a decision table keyed by binary reference with typed command and outcome, a journal keyed by successful reference with book date and unique nullable original journal foreign key, and legs keyed by journal and side DR or CR with account and positive BIGINT cents. Enforce foreign keys, valid sides and positive amounts. Index statement reads by account and journal. For each committed journal expose the signed leg and date per account, plus original reference for a reversal.

1. Claim the decision by insert. On that key collision roll back and read the committed decision from the primary in a fresh transaction. Compare every typed argument. Return the saved outcome or CONFLICT.
2. Take the existing shared day lock through commit. Day close needs the exclusive lock. For reversal lock the original POST journal if committed and check its reversal link by indexed current read. Missing original gives NO_POST at that read, existing reversal gives ALREADY_REVERSED.
3. Lock both accounts individually in binary ID order, as do hold writers. Missing, inactive or non-SGD account gives INELIGIBLE before checking available funds. Shortfall gives INSUFFICIENT. Commit refusals as decisions only.
4. With checked integer arithmetic insert the journal, append exactly two equal opposite legs, update both booked balances and finish the decision. Return POSTED or REVERSED with journal reference only after commit. Other replies carry only the code.

Roll back active work on storage errors, overflow, a one-second lock timeout or unavailable day. Return RETRY_SAME_REF for these or an unknown commit, never retry internally. Alert on any unexpected constraint or arithmetic error. No remote effect inside the transaction.

### Work assignments and acceptance trace

Read [the work units and dependencies](Work-Units.md). Keep these steps within the confirmed owner and path boundaries. The TFO coordinates the integrated result.

| Rule | Business cases | Technical cases | Units carrying rule |
|---|---|---|---|
| R1 | BV1, BV2 | TV1, TV3, TV4, TV5, TV6 | WU-01, WU-02, WU-03, WU-04, WU-05, WU-06 |
| R2 | BV1, BV3, BV4 | TV2, TV5 | WU-01, WU-02, WU-04, WU-05, WU-06 |
| R3 | BV2, BV4, BV5 | TV2, TV3, TV4, TV6 | WU-01, WU-02, WU-03, WU-04, WU-05, WU-06 |
| R4 | BV3, BV4, BV5 | TV1, TV3, TV6 | WU-01, WU-02, WU-03, WU-04, WU-05, WU-06 |

[Business verification B1](Business-Checks.md) · [technical verification T2](Technical-Checks.md) · [expected artifacts](Expected-Evidence.md). Check the exact expected outputs and forbidden effects in the linked rows.

### Execution limits and proof

Extend the approved ledger integration suite with paired sessions, day barriers and lost-reply injection. Show BV1 fails on the unsupported command. Run all rows, dependency and legacy adjustment checks. QA independently rebuilds every account as opening plus credits less debits and verifies each ordered pair against the approved instruction. Swapping both accounts on balanced legs must fail TV1. Attach redacted counts, balance differences, indexed plans and evidence digests. Hold on an uncoordinated hold writer, missing day lock or any unexplained cent.

**Independent challenge** · In an isolated copy of the TV1 journal swap the accounts on the 12500 debit and credit while keeping the amounts equal. TV1 must fail the ordered account comparison even though the total debits and credits still agree.

**Action ceiling** · PLAN ONLY for this lab. Before live use the Engineer must bind the repository instructions, operation registry, exact plan and controlled action grant under [the delivery rules](../../06-verification/Delivery.md). A separately authorised fork, commit, push, draft PR or bounded CI repair never grants merge or deployment. Recheck base, assignment and candidate at each checkpoint.

### Rollout, rollback and handoff

Install additive tables with intake disabled. Reconcile opening balances, enable one internal desk and compare each initial journal with both statements. One mismatch, duplicate correction or negative available balance closes intake. Drain active transactions, resolve uncertain references on the primary and retain all records. Revert writers only behind the gate while keeping the statement reader compatible. Never edit booked history. A shortfall can leave a correction outstanding. Deposit Operations and independent QA must reconcile every such case before reopening.

**Definition of done** · Every affected unit has its exit evidence. The exact final candidate passes every B1 and T2 row, applicable build and scan checks, independent QA and protected integration. No unexplained skip, stale approval or unowned residual harm. Write a review summary with current evidence links and a disposition for each remaining risk. An authorised human decides whether to merge.

---

Next · [Work Units](Work-Units.md)
