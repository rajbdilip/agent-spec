# PAY-117 · Business Intent

**Post and reverse a transfer in the core banking ledger**  
[Case index](README.md) · LAB 2.0.0 · 01 / 14

### Request I1 · Deposit Operations lead

> I need our transfer desk to move money between two accounts without separately adjusting each balance. If we send SGD 125.00 from A1 to B1 in error, the correction desk needs a way to put the money back. Both customers should be able to follow what happened on their statements.

**Observed problem** · The ledger needs to preserve original entries across corrections and business days.

**People and service** · Transfer desk for original postings and separately authorised correction desk.

**Boundary** · One bank’s SGD deposit book currently supports individual adjustments. Add internal transfers and full error corrections. Keep external settlement, historical repair, fees, interest and approval workflows outside the change.

**Success signal** · Every approved, funded transfer moves the exact amount once. For T41 and its successful correction, four signed entries across two accounts reconcile to zero net movement on each account with the opening holds intact.

**Outcome to prevent** · A credit without its matching debit, a second refund, an erased statement entry or a debit against held money would misstate a customer's position.

Product route. Discover remaining policy details before specifying the solution. No implementation decision is implied.

---

Guided walkthrough only · [Intent Review](outputs/Intent-Review.md)
