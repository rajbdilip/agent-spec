# PAY-114 · Business Intent

**Review and approve a corporate payment in Angular**  
[Case index](README.md) · LAB 2.0.0 · 01 / 14

### Request I1 · Corporate Payments Product owner

> I want our corporate checkers to approve a payment from its detail screen. Today C2 can inspect P40 for SGD 1,250.05 but must leave the portal to approve it. I want C2 to see exactly what is being authorised and know whether approval succeeded.

**Observed problem** · A checker must leave the existing payment detail to approve an instruction.

**People and service** · Eligible corporate checker distinct from the maker.

**Boundary** · Extend the English corporate web detail for a single SGD payment. Keep the existing approval service, signing policy and execution flow. Leave batch work, editing and rejection outside this change.

**Success signal** · One approval for each confirmed eligible review in the success trials, zero approvals on refusal or cancellation, and zero repeat submissions after a lost reply.

**Outcome to prevent** · A checker could review SGD 1,250.05 and unknowingly approve SGD 1,251.05 after an amendment, or another organisation could see the first organisation’s beneficiary.

Product route. Discover remaining policy details before specifying the solution. No implementation decision is implied.

---

Guided walkthrough only · [Intent Review](outputs/Intent-Review.md)
