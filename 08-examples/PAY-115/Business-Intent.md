# PAY-115 · Business Intent

**Rename or remove a saved beneficiary on iOS**  
[Case index](README.md) · LAB 2.0.0 · 01 / 14

### Request I1 · Retail payments product owner

> I want customers to tidy their saved beneficiaries from the iOS app. A customer with two entries called Rent should be able to rename the one ending 0012 to Studio 2 or remove it when they move. Today they have to leave the app to do either.

**Observed problem** · A customer needs to distinguish and manage similarly named saved beneficiaries.

**People and service** · Account manager with current rights on the selected account.

**Boundary** · Extend the read-only English iOS account list with nickname editing and confirmed removal for managers. Keep adding a destination, changing its bank details, scheduling, transfers, service contracts and other channels outside this change.

**Success signal** · In the two-Rent exercise each confirmed, eligible edit must affect exactly one selected record. Require zero writes on cancellation, zero removals of a scheduled beneficiary, zero replays on timeout and zero old management actions after a session change.

**Outcome to prevent** · Removing the other Rent because its row moved would leave the customer with the wrong destination. Replaying a stale action could also erase a change made from another device.

Product route. Discover remaining policy details before specifying the solution. No implementation decision is implied.

---

Guided walkthrough only · [Intent Review](outputs/Intent-Review.md)
