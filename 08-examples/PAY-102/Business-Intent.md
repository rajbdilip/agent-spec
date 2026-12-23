# PAY-102 · Business Intent

**Prevent duplicate payment instructions on simultaneous retry**  
[Case index](README.md) · LAB 2.0.0 · 01 / 14

### Request I1 · Remittance product owner

> When Send times out, our customers sometimes retry from a different device. I want one SGD 125.00 transfer to B7 to produce just one instruction. Another intentional payment of SGD 125.00 must still be possible.

**Observed problem** · A second writer can admit a payment behind an apparently matching receipt.

**People and service** · Authenticated payer with current source and beneficiary rights.

**Boundary** · Immediate authenticated domestic SGD remittances. Exclude settlement redesign, reversing historic duplicates and UI changes.

**Success signal** · The journal records exactly one instruction for the original amount on a successful same-request replay. In the SGD 125.00 fixture, one key yields one instruction for SGD 125.00 and two deliberate keys yield two totalling SGD 250.00.

**Outcome to prevent** · Two transfers leave behind a single apparently correct receipt, or a legitimate second transfer is suppressed.

Product route. Discover remaining policy details before specifying the solution. No implementation decision is implied.

---

Guided walkthrough only · [Intent Review](outputs/Intent-Review.md)
