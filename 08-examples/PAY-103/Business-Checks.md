# PAY-103 · Business Checks

**Filter payment history by debit or credit**  
[Case index](README.md) · LAB 2.0.0 · 10 / 14

### B1 · feature acceptance

**Business objective** · Across the seven-entry exercise, both credit pages must report three matches, the debit search must report two, and all five original A entries must survive an unfiltered read. Permit zero out-of-scope rows or counts.

**Observer scope** · Cash management analyst entitled to the selected account. [F1](Feature-Spec.md) governs the business meaning. Use the named synthetic fixture in [T1](Technical-Context.md) if a precondition is defined there. Start each case from clean state unless its own sequence specifies otherwise.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| BV1 / R1 R3 | U1 searches A for CREDIT, size 2, pages 0 and 1. | E04 then E03, followed by E01. Both totals are 3. | Omission of the reversal, duplicates or foreign entries. | QA compares ordered IDs and totals to the booking table in `credit-pages.json`. |
| BV2 / R1 R3 | U1 searches A for DEBIT with defaults. | E05 then E02, total 2. | Credit or netting of E02. | Compare response to the debit rows in `debit-list.json`. |
| BV3 / R2 | U1 opens A without a filter or paging fields. | E05, E04, E03, E02, E01, total 5, page 0, size 20. | New default selection. | Compare complete baseline and candidate bodies in `legacy-search.json`. |
| BV4 / R3 | Request CREDIT on C and then on A at page 2, size 2. | Both return 200 with empty items. Totals are 0 and 3 respectively. | Error for either empty page. | QA checks both envelopes in `empty-pages.json`. |
| BV5 / R2 R3 | U1 enters `credit` for A and then for B. | 400 INVALID_DIRECTION for A and 404 ACCOUNT_NOT_FOUND for B. | Either response contains items or total. | Compare error fields in `denied-search.json`. |
| BV6 / R4 | U1 requests all credits, then refreshes after the fixture posts a new SGD 10.00 credit E08 on A at 10:07 UTC. | Total changes from 3 to 4. E08 is first on refresh. Only the fixture increases A's balance by SGD 10.00. | Extra booking or work created by search. | QA compares search results, balance delta and outbox origins in `new-booking.json`. |

**Negative observation** · Preserve unfiltered clients and compare every page, including tied entries. Keep the observer working for the full relevant window before concluding a side effect was absent.

---

Next · [Technical Checks](Technical-Checks.md)
