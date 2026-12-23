# PAY-112 · Business Checks

**Move the receipt service to the approved Spring Boot 3.x baseline**  
[Case index](README.md) · LAB 2.0.0 · 10 / 14

### B1 · feature acceptance

**Business objective** · All expected receipts and authorisations match the baseline. One durable receipt per issuance. Both absolute and relative latency bounds hold.

**Observer scope** · Operations, authorised receipt owner and event consumer. [F1](Feature-Spec.md) governs the business meaning. Use the named synthetic fixture in [T1](Technical-Context.md) if a precondition is defined there. Start each case from clean state unless its own sequence specifies otherwise.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| BV1 / R2 | U1 reads preloaded RC7 on old and new images. | Both return the exact 200 response for SGD 125.00. | Amount conversion, extra field or changed cache directive. | QA compares responses and headers in `receipt-parity.json`. |
| BV2 / R2 | Read RC7 as U2 in A, U1 in B and anonymously. Read missing RC8 as U1 in A. | 404, 404, 401, 404 with prescribed codes. | Owner, amount or existence disclosure. | Compare error projections and 404 equality in `visibility.json`. |
| BV3 / R3 | Publish E7 twice 10 seconds apart with both images serving. U1 reads after each delivery. | Same RC7 visible within five seconds of each publish. Exactly one receipt. | Duplicate receipt, posting or notification. | QA matches API results to committed counts in `duplicate-receipt.json`. |
| BV4 / R2 R4 | With RC7 present, interrupt database access for 10 seconds. Call the pod directly during the fault and again after recovery. | 503 UNAVAILABLE during outage, exact original 200 within 15 seconds of restoration. | False 404 or receipt rewrite. | Compare fault timeline, bodies and committed row in `continuity.json`. |
| BV5 / R1 | After the mixed-version rehearsal, operations inspects every active replica. | Every image digest matches the approved candidate inventory for 3.4.901-lab.2. | Baseline replica still serving. | Compare replica inventory to the reviewed image record in `rollout-inventory.json`. |

**Negative observation** · No entitlement drift, duplicate receipt or loss of service health. Keep the observer working for the full relevant window before concluding a side effect was absent.

---

Next · [Technical Checks](Technical-Checks.md)
