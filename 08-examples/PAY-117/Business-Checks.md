# PAY-117 · Business Checks

**Post and reverse a transfer in the core banking ledger**  
[Case index](README.md) · LAB 2.0.0 · 10 / 14

### B1 · feature acceptance

**Business objective** · Every approved, funded transfer moves the exact amount once. For T41 and its successful correction, four signed entries across two accounts reconcile to zero net movement on each account with the opening holds intact.

**Observer scope** · Transfer desk for original postings and separately authorised correction desk. [F1](Feature-Spec.md) governs the business meaning. Use the named synthetic fixture in [T1](Technical-Context.md) if a precondition is defined there. Start each case from clean state unless its own sequence specifies otherwise.

For both suites reset to open day D1 (1 December 2026), active SGD accounts A1, B1, C1 with booked/held cents 20000/5000, 3000/0, 0/0. Start with no transfer decisions, journals, legs or alerts. Use `POST(T41,A1,B1,12500,SGD)` and `REVERSE(X51,T41,ERROR)` with valid desk grants for each stated variant unless revoked. D2 is the next open day. For TV3 reversal trials post T41 before taking the starting snapshot. Counts mean decisions, journals, legs across the whole book. Reset between independent trials.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| BV1 / R1 R2 | Post T41 | A1 available 2500, booked 7500. B1 available and booked 15500. D1 statements show −12500 and +12500 | Hold change or C1 entry | Match both statement exports and availability to opening book in `posting.csv` |
| BV2 / R1 R3 | Post, close D1, reverse on D2, replay T41 | Opening balances restored. D2 debit B1 and credit A1 reference T41. Replay returns POSTED T41. Counts 2,2,4 | D1 rewrite or repost | Compare sealed D1 export, D2 statements and receipts in `days.json` |
| BV3 / R2 R4 | Post 15000 and 15001 separately. For 15001 release the hold after refusal and retry | First succeeds with zero available. Second gives INSUFFICIENT twice and counts 1,0,0 | Spending held funds or changing a decision | Inspect desk responses and balances in `available.json` |
| BV4 / R2 R3 R4 | Post, place B1 hold 3001, reverse, release hold, retry X51 then use X52 | Two INSUFFICIENT replies, then REVERSED X52. Counts 3,2,4 | Partial credit or retrospective X51 success | Reconcile desk history against signed entries in `shortfall.csv` |
| BV5 / R3 R4 | Reverse before posting, post T41, retry X51, then reverse with X52 and X53 | NO_POST, POSTED, NO_POST, REVERSED, ALREADY_REVERSED. Counts 4,2,4 | Third journal | Join decision history to original and correction in `sequence.json` |

**Negative observation** · Reconcile both accounts by day. Never overwrite a prior-day posting. Keep the observer working for the full relevant window before concluding a side effect was absent.

---

Next · [Technical Checks](Technical-Checks.md)
