# PAY-101 · Business Intent

**Show a network-accepted payment as processing**  
[Case index](README.md) · LAB 2.0.0 · 01 / 14

### Request I1 · Retail payments product owner

> A payer saw Completed as soon as the network acknowledged their transfer. Please show that money is still on the way. P12 for SGD 25.00 has an acknowledgement and no settlement.

**Observed problem** · The bank reports completion on receipt of a network acknowledgement, before settlement.

**People and service** · Payer reads a transfer in their own tenant.

**Boundary** · One detail screen's underlying read response. Keep list, search, exports, settlement and existing error handling stable.

**Success signal** · Zero false completions across the full state table. A committed settlement is reflected on the next detail read.

**Outcome to prevent** · A payer assumes the recipient has the funds and releases goods.

Product route. Discover remaining policy details before specifying the solution. No implementation decision is implied.

---

Guided walkthrough only · [Intent Review](outputs/Intent-Review.md)
