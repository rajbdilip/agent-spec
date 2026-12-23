# PAY-111 · Business Intent

**Reduce transaction search latency on high-volume accounts**  
[Case index](README.md) · LAB 2.0.0 · 01 / 14

### Request I1 · Reconciliation product owner

> I want reconcilers to find a month’s transactions quickly even when the ledger is busy. Opening the first 50 entries on a lightly used account such as C can stall while the system searches a much larger account’s activity. I need predictable page times without losing bookings or statement entries.

**Observed problem** · Long history searches delay reconciliation for customers with heavy activity.

**People and service** · Reconciler authorised for the account and service operator monitoring writes.

**Boundary** · Improve the history service’s scoped MariaDB search and add one online index. Keep the current API, cursor codec, authorisation, date and page limits and booking implementation. Exclude new hardware, result caches, archives and partitioning.

**Success signal** · Each candidate trial must achieve p95 at most 150 ms and p99 at most 300 ms per search class, with C p95 at most 75% of its paired baseline. Require all 60,000 correct reads and 12,000 unique bookings per trial.

**Outcome to prevent** · A fast first page could hide skipped entries with the same timestamp, an unrelated tenant’s bookings or a deployment that stalls new payments.

Service-owner route. Discover remaining policy details before specifying the solution. No implementation decision is implied.

---

Guided walkthrough only · [Intent Review](outputs/Intent-Review.md)
