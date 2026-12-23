# PAY-105 · Business Intent

**Validate an SGD beneficiary before saving**  
[Case index](README.md) · LAB 2.0.0 · 01 / 14

### Request I1 · Payee Product owner

> I want customers to check a beneficiary’s details before saving a new SGD payee. If I enter L01, account 0000123456 and the name Jo Tan, I need to know whether those details match so I can correct a mistake before payment.

**Observed problem** · The channel needs to compare intended beneficiary details before saving a payee.

**People and service** · Authenticated retail customer authorised to validate a payee.

**Boundary** · The current retail service reads and saves payees. Add a comparison endpoint for domestic SGD accounts at L01 and L02 with a consumer contract. Existing save, approval and transfer journeys stay unchanged.

**Success signal** · Both valid name variants must match, all four non-match classes must return indistinguishable public responses, and no validation may create a payee or payment.

**Outcome to prevent** · An attacker could learn whether an account exists by comparing wrong-name and missing-account responses. A stale match could also mislead a customer after an account closes.

Product route. Discover remaining policy details before specifying the solution. No implementation decision is implied.

---

Guided walkthrough only · [Intent Review](outputs/Intent-Review.md)
