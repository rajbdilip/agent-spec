# PAY-117 · Sample PR

**Post and reverse a transfer in the core banking ledger**  
[Case index](../README.md) · LAB 2.0.0 · 14 / 14

### Draft PR · Post and reverse a transfer in the core banking ledger

**Summary** · Review the new transfer and correction transaction boundaries against the existing day and hold locks. The controller must confirm that a refused correction stays refused after funds return and that a later correction posts to the current book day.

**Change boundary** · deposit-core@lab-v1 has a single-account adjustment port and a shared book-day gate. Two calls could land on different dates. Limit work to src/main/java/bank/core/book/, its tests and V41__transfer_book.sql. Keep grants, the hold writer, day close and the legacy adjustment port intact.

**Business decision** · Every approved, funded transfer moves the exact amount once. For T41 and its successful correction, four signed entries across two accounts reconcile to zero net movement on each account with the opening holds intact.

**Evidence requested** · Attach [E1](../Expected-Evidence.md) with current results for 5 business and 6 technical cases, before/after reproduction, independent control and protected integration. Include reviewed base, head and candidate tuple. A screenshot or passing summary alone cannot establish this.

**Review challenge** · TV1 reports equal debit and credit totals of 12500, but the credit went to A1 and the debit to B1. The approved direction is DR A1 and CR B1. Block the change even if the trial balance agrees.

**Release and recovery** · Install additive tables with intake disabled. Reconcile opening balances, enable one internal desk and compare each initial journal with both statements. One mismatch, duplicate correction or negative available balance closes intake. Drain active transactions, resolve uncertain references on the primary and retain all records. Revert writers only behind the gate while keeping the statement reader compatible. Never edit booked history. A shortfall can leave a correction outstanding. Deposit Operations and independent QA must reconcile every such case before reopening.

**Status** · Illustrative draft only. HOLD pending actual evidence, reconciliation of any discrepancy and a human review decision. No branch, pull request or application run exists for this example.

---

[Return to the library](../../README.md)
