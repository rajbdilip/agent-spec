# PAY-113 · Business Checks

**Show the bank trace on a completed transfer receipt**  
[Case index](README.md) · LAB 2.0.0 · 10 / 14

### B1 · feature acceptance

**Business objective** · Exactly one correct reference for the eligible owner on supported versions. Zero wrong-owner disclosures and zero broken legacy receipts across 16 version combinations.

**Observer scope** · Authenticated sender viewing an English iOS receipt. [F1](Feature-Spec.md) governs the business meaning. Use the named synthetic fixture in [T1](Technical-Context.md) if a precondition is defined there. Start each case from clean state unless its own sequence specifies otherwise.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| BV1 / R1 | Open default receipt twice | Each shows SGD 25.00, P700 and one Bank reference FT0000000700 | Duplicate row or lost zeroes | Compare accessibility tree to Core seed per open, `journey-success.json` |
| BV2 / R2 | Separately set Processor status PENDING or FAILED, rail GIRO or currency USD | Original detail only, zero D calls | Trace or blank row | Assert visible fields and Core ingress count, `eligibility.json` |
| BV3 / R2 | U8 opens P700, then P800 | Existing 404 screen then only U8's trace, one D call total | U7 data at either step | Compare ordered screen snapshots and request counts, `owners.json` |
| BV4 / R3 | Independently remove D row, set UNSETTLED, corrupt last digit to X, delay D to 120 ms | Four original receipts with no warning | Trace or failed receipt | Assert four screen trees after all callbacks, `fallback.json` |
| BV5 / R3, R4 | Open P700, switch B off everywhere, reopen, then fail base read | One trace, then none, then existing 503 error | Prior row on reopen or error | Assert ordered render history, `disable.json` |

**Negative observation** · Preserve legacy clients, verify a late result is discarded and test switch-off. Keep the observer working for the full relevant window before concluding a side effect was absent.

---

Next · [Technical Checks](Technical-Checks.md)
