# PAY-111 · Feature Spec

**Reduce transaction search latency on high-volume accounts**  
[Case index](README.md) · LAB 2.0.0 · 05 / 14

### F1 · Service-owner route · agreed for the exercise

**Owner** · Reconciliation product owner. The BA maintains F1. [Intent](Business-Intent.md), [source extracts](Knowledge-Base.md), [owner decisions](Clarifications.md) are its versioned inputs. Each R ID is local to PAY-111.

**Current situation** · Long history searches delay reconciliation for customers with heavy activity.

**Need** · I want reconcilers to find a month’s transactions quickly even when the ledger is busy. Opening the first 50 entries on a lightly used account such as C can stall while the system searches a much larger account’s activity. I need predictable page times without losing bookings or statement entries.

**Scope and exclusions** · Improve the history service’s scoped MariaDB search and add one online index. Keep the current API, cursor codec, authorisation, date and page limits and booking implementation. Exclude new hardware, result caches, archives and partitioning.

**Actors and access** · Reconciler authorised for the account and service operator monitoring writes. Rights, data constraints and failure decisions follow the applicable rules below.

### Target journey and transitions

An authorised reconciler chooses an account and UTC date range. The history service returns the latest committed entries and a cursor. Continuing the report includes remaining tied entries even when a newer booking arrives. Refreshing starts with that new booking. An empty authorised account returns an empty page, inaccessible and unknown accounts look alike and a timeout is explicit. New bookings must continue throughout the index change and search load.

**State and outcome summary** · Request a UTC interval → page by descending time and ID → refresh for later bookings.

### Requirements and decision rules

**R1** An authorised reconciler sees only committed transactions for the requested tenant and account. Include the start date at UTC midnight and exclude the end date at UTC midnight. Return newest first, breaking time ties by descending numeric transaction ID. Amounts remain exact integer SGD cents.

**R2** Following a cursor continues strictly after the last returned transaction in that order. No gaps or duplicates on unchanged data. A newer booking committed between pages appears on a fresh first page. It must not move the continuation boundary. Never truncate results to meet a latency goal.

**R3** A caller without account access gets the same response as for an unknown account. A database timeout is a service failure, never an empty statement.

**R4** At the agreed traffic mix every search class must meet its latency target, including sparse accounts. Protect booking throughput and integrity while installing and using the index. [Technical checks T2](Technical-Checks.md) set the acceptance thresholds.

### Acceptance and protected behaviour

Each candidate trial must achieve p95 at most 150 ms and p99 at most 300 ms per search class, with C p95 at most 75% of its paired baseline. Require all 60,000 correct reads and 12,000 unique bookings per trial.

Compare correctness and latency per search class and measure booking delay concurrently.

**Harm to prevent** · A fast first page could hide skipped entries with the same timestamp, an unrelated tenant’s bookings or a deployment that stalls new payments.

| Case / rule | Situation and action | Expected outcome | Prohibited result |
|---|---|---|---|
| BV1 / R1 | U searches H for November with limit 3. | IDs 2592000, 2591999, 2591998 at 23:59:50 UTC on November 30. Cents 100, 199, 198. | Decoy or reordered tie. |
| BV2 / R1 R2 | Walk November 1 on H with limit 37 until the cursor is null. | Exactly 86400 IDs from 86400 down to 1. | November 2 row, gap or repeat. |
| BV3 / R2 | After BV1's first page commit H ID 10000000 at November 30 23:59:59 UTC for 250 cents. Continue, then refresh. | Continuation starts at 2591997. Fresh page starts at 10000000. | Repeated boundary row or stale first page. |
| BV4 / R3 | U searches E, D and missing Z, then H during a database timeout. | Empty items with null cursor, 404, 404, 503 respectively. | Inaccessible data or false empty success. |
| BV5 / R1 R4 | During each candidate trial, U requests the sparse account C. | Each of 6000 results starts with ID 9025920 and contains 50 rows. At least 5700 arrive within 150 ms. | Empty fallback or reduced page size. |

[Business checklist B1](Business-Checks.md) is part of this feature revision. It supplies the full seed, observation methods and evidence. Keep the R and BV identifiers intact.

**Decision boundary** · Preserve every existing outcome outside this scope. No other permission, fee, processing deadline or jurisdiction is implied. Technical constraints and dependencies are supplied separately by the TFO. No unresolved material business question remains in this synthetic revision. Reconciliation product owner owns changes. An independent reviewer records the decision against this exact revision.

---

Guided walkthrough only · [Feature Review](outputs/Feature-Review.md)
