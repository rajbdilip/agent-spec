# PAY-108 · Business Intent

**Partition transaction history without losing global uniqueness**  
[Case index](README.md) · LAB 2.0.0 · 01 / 14

### Request I1 · Statements Product and database owner

> We need to partition the growing history store while continuing to serve statements. Existing customers must see exactly the same transactions, even if they open page two after the switch.

**Observed problem** · The unpartitioned history serves lookup and paginated statements during growth.

**People and service** · Account holder or authorised reader and the migration operator.

**Boundary** · Existing history table, sole append path, account statements and lookup. No retention change, ledger adjustment or destructive retirement.

**Success signal** · Zero missing, extra, changed or duplicate records at one snapshot, including signed totals per tenant, currency and month. Reads and new appends continue.

**Outcome to prevent** · A January statement loses one midnight transaction or includes it twice. A replay posts another event.

Service-owner route. Discover remaining policy details before specifying the solution. No implementation decision is implied.

---

Guided walkthrough only · [Intent Review](outputs/Intent-Review.md)
