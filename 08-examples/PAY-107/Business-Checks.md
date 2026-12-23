# PAY-107 · Business Checks

**Connect domestic transfers to a new clearing network**  
[Case index](README.md) · LAB 2.0.0 · 10 / 14

### B1 · feature acceptance

**Business objective** · For P7001, observe at most one submission and one applied terminal result. All unresolved examples retain the single hold and reach one review case by the end of their scheduled checks.

**Observer scope** · Domestic processor, clearing adapter and reconciliation operator. [F1](Feature-Spec.md) governs the business meaning. Use the named synthetic fixture in [T1](Technical-Context.md) if a precondition is defined there. Start each case from clean state unless its own sequence specifies otherwise.

Reset to the example payment in Processing, one existing hold, empty adapter tables and no network calls. Use virtual time with T on a worker tick and an available bridge unless varied.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| BV1 / R1 R2 | Send example, return 202 ACCEPTED, then 200 SETTLED at +30 | Processing with hold until lookup, then completed for SGD 125.50 | Early settlement | QA compares timed bridge state and hold history in `settlement.json` |
| BV2 / R2 R4 | Return matching 200 REJECTED on submission | One failed payment and one bridge hold release | Lookup, settlement or adapter ledger write | Reconcile result event, bridge ledger and simulator counters in `decline.json` |
| BV3 / R2 R3 | Lose POST response. Return 404 twice and ACCEPTED at +600. Advance to +900 | Processing, hold intact, one REVIEW case | Resubmission or terminal event | Inspect case, event count and network journal in `unknown.json` |
| BV4 / R1 R4 | Deliver same instruction three times then change amount by one cent under same ID | Original amount submitted once, one CONFLICT case | Replacement or second debit | Compare immutable inbox entry and simulator totals in `conflict.json` |
| BV5 / R2 R3 | Return SETTLED with a different reference, amount or currency in separate runs | Three immediate review outcomes, each still processing | Applying another payment's result | QA compares cases and zero result records in `mismatch.json` |

**Negative observation** · An uncertain send cannot justify a second credit or an invented rejection. Keep the observer working for the full relevant window before concluding a side effect was absent.

---

Next · [Technical Checks](Technical-Checks.md)
