# PAY-117 · Readiness

**Post and reverse a transfer in the core banking ledger**  
[Case index](../README.md) · LAB 2.0.0 · 12 / 14

### Expected independent assessment · LAB exercise

This is the supplied answer key for A1 after clarification. Reviewers should reach their own conclusions from the source records and repository context. No live approvals, runtime proofs or permission grants are represented.

| Gate | What the reviewer must verify |
|---|---|
| G1 · authority | Match I2, K1, F1, T1, D1 and A1. Owner is Deposit Operations lead. |
| G2 · business | The transfer desk presents an approved instruction. Core checks both accounts and available funds, then returns either a refusal or the posted reference with both statements updated. A lost response sends the desk back to that same reference. For a confirmed error, the correction desk obtains dual approval. Core debits the recipient and credits the original sender on the open day or returns a shortfall to the desk without moving funds. |
| G3 · engineering | deposit-core@lab-v1 has a single-account adjustment port and a shared book-day gate. Two calls could land on different dates. Limit work to src/main/java/bank/core/book/, its tests and V41__transfer_book.sql. Keep grants, the hold writer, day close and the legacy adjustment port intact. |
| G4 · business proof | Every approved, funded transfer moves the exact amount once. For T41 and its successful correction, four signed entries across two accounts reconcile to zero net movement on each account with the opening holds intact. |
| G5 · technical challenge | In an isolated copy of the TV1 journal swap the accounts on the 12500 debit and credit while keeping the amounts equal. TV1 must fail the ordered account comparison even though the total debits and credits still agree. |
| G6 · execution | 6 unit records in D1. Check deterministic reset, recovery and the actual selected tests under T1. |
| G7 · evidence | Confirm E1 binds each case to trusted observations on the same candidate. **Hypothetical failure to catch during delivery** · TV1 reports equal debit and credit totals of 12500, but the credit went to A1 and the debit to B1. The approved direction is DR A1 and CR B1. Block the change even if the trial balance agrees. |
| G8 · delivery | Read A1 rollback prior to review. Review the new transfer and correction transaction boundaries against the existing day and hold locks. The controller must confirm that a refused correction stays refused after funds return and that a later correction posts to the current book day. |

| Rule | Business cases | Technical cases | Units carrying rule |
|---|---|---|---|
| R1 | BV1, BV2 | TV1, TV3, TV4, TV5, TV6 | WU-01, WU-02, WU-03, WU-04, WU-05, WU-06 |
| R2 | BV1, BV3, BV4 | TV2, TV5 | WU-01, WU-02, WU-04, WU-05, WU-06 |
| R3 | BV2, BV4, BV5 | TV2, TV3, TV4, TV6 | WU-01, WU-02, WU-03, WU-04, WU-05, WU-06 |
| R4 | BV3, BV4, BV5 | TV1, TV3, TV6 | WU-01, WU-02, WU-03, WU-04, WU-05, WU-06 |

**Expected verdict** · AGENT READY in the printed LAB, PLAN ONLY. Hold live execution until every exercise binding is replaced, independently checked and authorised. Withhold readiness on any unresolved case or a stale dependency. This is an expected verdict for the rehearsal, not a score from a model run.

---

Next · [Expected Evidence](../Expected-Evidence.md)
