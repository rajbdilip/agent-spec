# PAY-109 · Business Intent

**Extract transfer amount validation without changing decisions**  
[Case index](README.md) · LAB 2.0.0 · 01 / 14

### Request I1 · Domestic transfers product owner

> I want our advisers and retail customers to get consistent amount decisions as we maintain both channels. Today both screens reject JPY 1.0, but the same check is maintained twice. I want one set of rules that preserves the responses customers and advisers already rely on.

**Observed problem** · Two entry points maintain parallel amount validation, creating a risk of future divergence.

**People and service** · Customer using preview and authorised adviser using the staff check.

**Boundary** · Extract the duplicated amount checks behind retail preview and assisted-service validation into one shared rule. Preserve the two public contracts, currency list and limits. Exclude submission, pricing, FX, eligibility and localisation.

**Success signal** · All 180 channel and input combinations must preserve their baseline status and payload and agree with the independent decision table. Six repeated successful checks must create zero payment, ledger or outbox rows.

**Outcome to prevent** · A permissive decimal conversion could make JPY 1.0 acceptable. A shared error envelope could also cause an adviser client to misread an otherwise correct decision.

Service-owner route. Discover remaining policy details before specifying the solution. No implementation decision is implied.

---

Guided walkthrough only · [Intent Review](outputs/Intent-Review.md)
