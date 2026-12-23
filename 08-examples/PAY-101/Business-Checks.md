# PAY-101 · Business Checks

**Show a network-accepted payment as processing**  
[Case index](README.md) · LAB 2.0.0 · 10 / 14

### B1 · feature acceptance

**Business objective** · Zero false completions across the full state table. A committed settlement is reflected on the next detail read.

**Observer scope** · Payer reads a transfer in their own tenant. [F1](Feature-Spec.md) governs the business meaning. Use the named synthetic fixture in [T1](Technical-Context.md) if a precondition is defined there. Start each case from clean state unless its own sequence specifies otherwise.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| BV1 / R1 | A1 opens P12 immediately and again after advancing the lab clock 24 hours without settlement. | Both responses say PROCESSING for SGD 25.00. | Either response says COMPLETED. | QA compares both detail bodies with R1 in `pending-detail.json`. |
| BV2 / R2 | After acceptance, the fixture settles P12 and commits. A1 refreshes. | The next read says COMPLETED for P12. | Stale PROCESSING response. | Compare the committed fixture state and fresh status in `settled-detail.json`. |
| BV3 / R2 | Reset P12 in turn to CREATED, REJECTED and CANCELLED. A1 opens each. | Respectively PENDING, FAILED and CANCELLED. | Completion for any case. | QA checks the three observed labels against R2 in `other-states.csv`. |
| BV4 / R3 | A1 requests P13 and missing P99. | Both give 404 PAYMENT_NOT_FOUND. | Amount, status or existence clue in either body. | Compare error fields and equality in `hidden-payments.json`. |
| BV5 / R4 | A1 refreshes P12 ten times with zero starting ledger and outbox rows. | Ten identical detail results. Both counts stay zero. | Payment state change. | Reconcile the fixture snapshot and refresh results in `refresh-summary.json`. |

**Negative observation** · Age the acknowledgement by 24 hours. Keep search and access denial intact. Keep the observer working for the full relevant window before concluding a side effect was absent.

---

Next · [Technical Checks](Technical-Checks.md)
