# PAY-112 · Business Intent

**Move the receipt service to the approved Spring Boot 3.x baseline**  
[Case index](README.md) · LAB 2.0.0 · 01 / 14

### Request I1 · Payments operations and platform owners

> Move the receipt service to the approved Spring Boot baseline without changing who can read receipts. A receipt event may be delivered while the rollout is still in progress.

**Observed problem** · The current receipt runtime is outside the target exercise baseline.

**People and service** · Operations, authorised receipt owner and event consumer.

**Boundary** · Technical-only update to the receipt service build and compatibility tests. JDK, broker, application logic and database remain fixed.

**Success signal** · All expected receipts and authorisations match the baseline. One durable receipt per issuance. Both absolute and relative latency bounds hold.

**Outcome to prevent** · A runtime change silently accepts an unauthorised read or loses an issuance after acknowledging it.

Service-owner route. Discover remaining policy details before specifying the solution. No implementation decision is implied.

---

Guided walkthrough only · [Intent Review](outputs/Intent-Review.md)
