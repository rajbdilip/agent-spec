# PAY-105 · Business Checks

**Validate an SGD beneficiary before saving**  
[Case index](README.md) · LAB 2.0.0 · 10 / 14

### B1 · feature acceptance

**Business objective** · Both valid name variants must match, all four non-match classes must return indistinguishable public responses, and no validation may create a payee or payment.

**Observer scope** · Authenticated retail customer authorised to validate a payee. [F1](Feature-Spec.md) governs the business meaning. Use the named synthetic fixture in [T1](Technical-Context.md) if a precondition is defined there. Start each case from clean state unless its own sequence specifies otherwise.

Reset counters and audit per case. Customer C1 in tenant T1 has permission. The sample account belongs to JO TAN and is active for SGD at L01. All other accounts are absent unless overridden. Use the example request by default.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| BV1 / R1 R2 R3 | Submit the example, then submit “JO TAN” | Two 200 MATCH results | Loss of leading zeros or inferred payment approval | QA compares result fields and captured comparison equality in `match.json` |
| BV2 / R2 R3 | Submit “Tan Jo”, “Jo-Tan” and “Jo'Tan” | Three 200 UNCONFIRMED results | Fuzzy match or corrected name | Compare exact response key sets and values in `punctuation.json` |
| BV3 / R3 | Compare the wrong name, then absent, closed and ineligible fixtures | Four identical 200 UNCONFIRMED bodies | Distinct reason, name or account hint | Compare raw body equality and public content headers in `privacy.json` |
| BV4 / R3 R4 | Match once, close the account, repeat, then disconnect the directory and repeat | MATCH, UNCONFIRMED, 503 CHECK_UNAVAILABLE | Cached match or false mismatch | Compare ordered public outcomes and three client invocations in `freshness.json` |
| BV5 / R1 R5 | Start with empty business tables and run one match and one mismatch | Two access audits, unchanged business state | Saved payee, hold, approval, payment or business event | Compare before and after repository and publisher counts in `effects.json` |

**Negative observation** · Never disclose the directory's stored name. Verify the shared quota at a minute boundary. Keep the observer working for the full relevant window before concluding a side effect was absent.

---

Next · [Technical Checks](Technical-Checks.md)
