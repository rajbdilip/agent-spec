# PAY-109 · Business Checks

**Extract transfer amount validation without changing decisions**  
[Case index](README.md) · LAB 2.0.0 · 10 / 14

### B1 · feature acceptance

**Business objective** · All 180 channel and input combinations must preserve their baseline status and payload and agree with the independent decision table. Six repeated successful checks must create zero payment, ledger or outbox rows.

**Observer scope** · Customer using preview and authorised adviser using the staff check. [F1](Feature-Spec.md) governs the business meaning. Use the named synthetic fixture in [T1](Technical-Context.md) if a precondition is defined there. Start each case from clean state unless its own sequence specifies otherwise.

Run each case through both channel contracts with the correct actor unless specified.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| BV1 / R1 R3 | Preview SGD `0001.2`, `0.01` and JPY `1`. | Both channels accept with 120, 1 and 1 minor units respectively. | Extra factor of 100 for yen. | QA compares the six outputs to hand calculations in `minor-units.csv`. |
| BV2 / R2 | Check SGD `10000.00`, `10000.01`, JPY `1000000`, `1000001`. | In each pair accept 1000000 minor units then reject with RANGE. | Partial approval or rounding. | Compare status and payload fields in `ceilings.json`. |
| BV3 / R2 R3 | Check SGD `0.000`, JPY `1.0`, SGD `0.00`. | PRECISION, PRECISION, RANGE in order. | Stripping trailing zeroes. | QA maps both envelopes back to the decision table in `precision.json`. |
| BV4 / R2 R3 | Check unsupported USD with `-1`, both fields absent, then SGD with null amount. | CURRENCY, CURRENCY, FORMAT. | Second reason or channel divergence. | Compare the first error per response in `first-failure.csv`. |
| BV5 / R1 R4 | Submit SGD `1` three times per channel. | Six approvals and six access audits. | Any new payment, ledger or outbox rows. | Match the response count to audit and database deltas in `side-effects.json`. |

**Negative observation** · Preserve channel-specific error precedence and audits under concurrent mixed currencies. Keep the observer working for the full relevant window before concluding a side effect was absent.

---

Next · [Technical Checks](Technical-Checks.md)
