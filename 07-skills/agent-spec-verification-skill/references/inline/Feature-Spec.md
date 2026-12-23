# LABEL-8 · Feature Spec

**LAB excerpt F1 · PLAN ONLY.** This fragment shows the fields read by the [optional checks](../../../Verification-scripts.md). It omits decisions a reviewer would need to establish readiness.

## 8. Business rules

**R1** For a scheduled transfer in the English history list, display and announce Scheduled. Retain its reference and amount.

**R2** For a completed transfer, keep the reference, amount and Sent label on both surfaces.

## Business verification

Use the signed-in owner's synthetic records. Reset the list before each observation. Observe the first complete render.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| BV1 / R1 | Open the list with scheduled S4 for SGD 12.00 | S4, SGD 12.00, Scheduled on screen and in speech | Sent on either surface | QA captures both trees in S4-render.txt |
| BV2 / R2 | Open the list with completed C4 for SGD 12.00 | C4, SGD 12.00, Sent on screen and in speech | Scheduled on either surface | QA captures both trees in C4-render.txt |
