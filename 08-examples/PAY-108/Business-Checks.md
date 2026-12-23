# PAY-108 · Business Checks

**Partition transaction history without losing global uniqueness**  
[Case index](README.md) · LAB 2.0.0 · 10 / 14

### B1 · feature acceptance

**Business objective** · Zero missing, extra, changed or duplicate records at one snapshot, including signed totals per tenant, currency and month. Reads and new appends continue.

**Observer scope** · Account holder or authorised reader and the migration operator. [F1](Feature-Spec.md) governs the business meaning. Use the named synthetic fixture in [T1](Technical-Context.md) if a precondition is defined there. Start each case from clean state unless its own sequence specifies otherwise.

Set the clock to 2027-02-28. Confirm March and April are complete future partitions, the tail is empty and no capacity alert fires before testing. Retain that initial partition snapshot. Use T1's authorised account A1 and an unauthorised A2. Three SGD entries on A1 have IDs 41, 42 and 43, distinct references and amounts +500, −200 and +100 cents. Entry 41 is at 2026-12-31 15:59:59.999999 UTC. The others share 16:00:00 UTC. Compare the original reader and candidate against the same committed data. Unless varied, new entries are T1/A1, +10 SGD cents on 2027-01-02 UTC with decimal ID as reference. Each new append emits one existing history event, exact replays emit none.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| BV1 / R1 R3 | Request December and January local statements separately | December contains 41 totalling 500. January contains 43 then 42 totalling −100 | Omission or overlap at midnight | QA compares IDs and signed sums in `calendar.csv` |
| BV2 / R3 | Read January with page size 1 before cutover. Continue after switching readers | First 43 then 42, end of list | Duplicate or missing tied row | Compare ordered pages and next cursor presence in `cursor.json` |
| BV3 / R2 | Replay 41 exactly, then reuse its reference with ID 44 in February, then use 44 and same reference in T2 | Original ID returned, 409, then success | New T1 transaction | Compare public outcomes and tenant counts in `references.json` |
| BV4 / R3 | As A2 owner and then T2 caller request 41 by ID and reference | Four existing 404 responses | Amount or account disclosure | Compare with missing-detail response in `isolation.json` |
| BV5 / R1 R4 | Append ID 44 for +10 during backfill. Switch readers then revert | Every post-commit read totals 410 cents across both months | Second business event or ledger effect from copying | Reconcile statement sums, event delta 1 and ledger delta 0 in `revert.json` |

**Negative observation** · Preserve signed amounts, global keys, entitlements and previously issued cursors. Keep the observer working for the full relevant window before concluding a side effect was absent.

---

Next · [Technical Checks](Technical-Checks.md)
