# PAY-108 · Feature Spec

**Partition transaction history without losing global uniqueness**  
[Case index](README.md) · LAB 2.0.0 · 05 / 14

### F1 · Service-owner route · agreed for the exercise

**Owner** · Statements Product and database owner. The BA maintains F1. [Intent](Business-Intent.md), [source extracts](Knowledge-Base.md), [owner decisions](Clarifications.md) are its versioned inputs. Each R ID is local to PAY-108.

**Current situation** · The unpartitioned history serves lookup and paginated statements during growth.

**Need** · We need to partition the growing history store while continuing to serve statements. Existing customers must see exactly the same transactions, even if they open page two after the switch.

**Scope and exclusions** · Existing history table, sole append path, account statements and lookup. No retention change, ledger adjustment or destructive retirement.

**Actors and access** · Account holder or authorised reader and the migration operator. Rights, data constraints and failure decisions follow the applicable rules below.

### Target journey and transitions

Customers page through statements, then open an authorised detail. New history keeps arriving during migration. Old and new readers must agree. The operator can switch back without losing a committed append.

**State and outcome summary** · Existing reader → concurrent append and copy → compare → switch reads or revert.

### Requirements and decision rules

**R1** Preserve every posted transaction exactly, including signed integer cents, currency, owner, reference and microsecond timestamp. Corrections remain separate entries. No migration step may post money, replay a business event or update a historical amount.

**R2** Preserve global uniqueness of transaction ID and uniqueness of reference within a tenant across all months. An exact replay succeeds with the same ID. Reusing either key for different content gives the existing 409 `TRANSACTION_CONFLICT`. The same reference in another tenant with a different ID remains valid.

**R3** History detail and account statements must show identical results before and after cutover. Customers can only read their own account in their tenant. Boundaries use Singapore local dates, inclusive start and exclusive end. Order by posting instant descending, then ID descending. Use both values in the continuation cursor. A transaction at 2027-01-01 00:00 Singapore time belongs to January's statement even though stored in December UTC.

**R4** Continue serving committed history and accepting new appends throughout backfill. A failed copy cannot create a partial customer-visible record. A failed append can be retried using its original keys. Reads must return to the original table without restoring a stale snapshot.

### Acceptance and protected behaviour

Zero missing, extra, changed or duplicate records at one snapshot, including signed totals per tenant, currency and month. Reads and new appends continue.

Preserve signed amounts, global keys, entitlements and previously issued cursors.

**Harm to prevent** · A January statement loses one midnight transaction or includes it twice. A replay posts another event.

| Case / rule | Situation and action | Expected outcome | Prohibited result |
|---|---|---|---|
| BV1 / R1 R3 | Request December and January local statements separately | December contains 41 totalling 500. January contains 43 then 42 totalling −100 | Omission or overlap at midnight |
| BV2 / R3 | Read January with page size 1 before cutover. Continue after switching readers | First 43 then 42, end of list | Duplicate or missing tied row |
| BV3 / R2 | Replay 41 exactly, then reuse its reference with ID 44 in February, then use 44 and same reference in T2 | Original ID returned, 409, then success | New T1 transaction |
| BV4 / R3 | As A2 owner and then T2 caller request 41 by ID and reference | Four existing 404 responses | Amount or account disclosure |
| BV5 / R1 R4 | Append ID 44 for +10 during backfill. Switch readers then revert | Every post-commit read totals 410 cents across both months | Second business event or ledger effect from copying |

[Business checklist B1](Business-Checks.md) is part of this feature revision. It supplies the full seed, observation methods and evidence. Keep the R and BV identifiers intact.

**Decision boundary** · Preserve every existing outcome outside this scope. No other permission, fee, processing deadline or jurisdiction is implied. Technical constraints and dependencies are supplied separately by the TFO. No unresolved material business question remains in this synthetic revision. Statements Product and database owner owns changes. An independent reviewer records the decision against this exact revision.

---

Guided walkthrough only · [Feature Review](outputs/Feature-Review.md)
