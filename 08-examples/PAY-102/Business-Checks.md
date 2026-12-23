# PAY-102 · Business Checks

**Prevent duplicate payment instructions on simultaneous retry**  
[Case index](README.md) · LAB 2.0.0 · 10 / 14

### B1 · feature acceptance

**Business objective** · The journal records exactly one instruction for the original amount on a successful same-request replay. In the SGD 125.00 fixture, one key yields one instruction for SGD 125.00 and two deliberate keys yield two totalling SGD 250.00.

**Observer scope** · Authenticated payer with current source and beneficiary rights. [F1](Feature-Spec.md) governs the business meaning. Use the named synthetic fixture in [T1](Technical-Context.md) if a precondition is defined there. Start each case from clean state unless its own sequence specifies otherwise.

Start each row empty. A owns S1, may pay B7 and B8, is eligible and has sufficient capacity for two instructions. Staff observer uses a separate operations read model after drain. K and amount use the worked fixture unless changed.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
|---|---|---|---|---|
| BV1 / R1 | Lose the first response after commit. A retries K on another device. | Retry shows ACCEPTED with the committed reference. Staff sees one instruction for SGD 125.00. | Second instruction or a settled claim. | Compare staff export to receipt in `lost-response.json`. |
| BV2 / R2 | Submit successfully, then submit 12501 cents on K. | Refusal KEY_REUSED. Staff still sees the original SGD 125.00. | New instruction, mutation or leaked original details. | Compare before and after staff totals and error in `conflict.json`. |
| BV3 / R3 | Submit the original amount on K and K2. | Two distinct receipts, two instructions totalling SGD 250.00. | Deduplication by amount. | Independent journal count and sum in `two-keys.csv`. |
| BV4 / R4 | Service loses primary access before commit, rolls back and recovers. Retry K once. | First reply RETRY_SAME_KEY, zero admissions before retry, one afterwards. | Success during outage or a request for a new key. | Timeline with staff counts in `outage.json`. |
| BV5 / R1 R3 R5 | Accept K, mark transfer settled in fixture, replay K at both 31 days and 366 days then revoke A's transfer permission only and repeat. | Original ACCEPTED receipt on both dates then FORBIDDEN. Still one transfer. | New payment or disclosure after revocation. | Compare receipt, denied body and journal in `retained.json`. |

**Negative observation** · Independently count every admission. A repeated response is insufficient proof. Keep the observer working for the full relevant window before concluding a side effect was absent.

---

Next · [Technical Checks](Technical-Checks.md)
