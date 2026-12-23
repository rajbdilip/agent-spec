# PAY-104 · Business Intent

**Schedule a one-off SGD remittance**  
[Case index](README.md) · LAB 2.0.0 · 01 / 14

### Request I1 · Retail Remittances

> I want customers to schedule a one-off transfer ahead of payday and cancel it before we send it. For example, enter SGD 125.00 on May 1 for May 2.

**Observed problem** · The browser supports immediate transfers only.

**People and service** · Single-signature retail customer using an active account and saved payee.

**Boundary** · Authenticated web, domestic SGD and active saved payees. Existing immediate flow stays intact. No recurrence, editing, FX or settlement changes.

**Success signal** · An eligible schedule produces one accepted transfer, a successful cancellation produces zero and an expired job never runs late.

**Outcome to prevent** · Execution of a cancelled or expired instruction or payment to an altered beneficiary.

Product route. Discover remaining policy details before specifying the solution. No implementation decision is implied.

---

Guided walkthrough only · [Intent Review](outputs/Intent-Review.md)
