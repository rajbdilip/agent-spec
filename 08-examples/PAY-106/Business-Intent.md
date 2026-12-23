# PAY-106 · Business Intent

**Build a daily payment limit service from scratch**  
[Case index](README.md) · LAB 2.0.0 · 01 / 14

### Request I1 · Retail Risk

> Customers need a daily cap shared across their domestic accounts. A customer who has spent SGD 600 against SGD 1,000 should have only SGD 400 available. We also need protection when someone raises a cap.

**Observed problem** · New customers have no pooled policy or reservation service in this exercise.

**People and service** · Owner with fresh approval for cap changes, payment orchestrator for reservations.

**Boundary** · Newly enrolled retail SGD customers within tenant, with no migration. The service owns limits and decisions. Payment execution, UI and actual routing remain outside.

**Success signal** · No payment above remaining capacity is authorised. A confirmed reservation counts once even after repeated requests.

**Outcome to prevent** · Two concurrent payments both consume the same allowance, or an uncertain instruction releases capacity too early.

Product route. Discover remaining policy details before specifying the solution. No implementation decision is implied.

---

Guided walkthrough only · [Intent Review](outputs/Intent-Review.md)
