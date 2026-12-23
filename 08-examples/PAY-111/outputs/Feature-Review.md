# PAY-111 · Feature Review

**Reduce transaction search latency on high-volume accounts**  
[Case index](../README.md) · LAB 2.0.0 · 06 / 14

### Worked peer review of F1

**Prior wording, rejected** · Use the last booking time as an exclusive upper bound on the next page.

**Counterexample** · QA requests three H rows. All ten newest rows share the same second. After ID 2591998 a time-only condition loses IDs 2591997 through 2591991, even if the next page still contains three results.

**Correction applied** · R1 and R2 require the full time and numeric ID pair. BV2 walks all 86,400 daily IDs with no gaps. BV3 requires 2591997 first on continuation despite a newer insertion.

| Check | Disposition and basis |
|---|---|
| F1 · sources | I1, I2 and K1 reconciled for the exercise. The controlling role is Reconciliation product owner. |
| F2 · actor and scope | Reconciler authorised for the account and service operator monitoring writes. Improve the history service’s scoped MariaDB search and add one online index. Keep the current API, cursor codec, authorisation, date and page limits and booking implementation. Exclude new hardware, result caches, archives and partitioning. |
| F3 · rules | Request a UTC interval → page by descending time and ID → refresh for later bookings. |
| F4 · adverse journey | Compare correctness and latency per search class and measure booking delay concurrently. |
| F5 · proof | Each candidate trial must achieve p95 at most 150 ms and p99 at most 300 ms per search class, with C p95 at most 75% of its paired baseline. Require all 60,000 correct reads and 12,000 unique bookings per trial. |
| F6 · decision | F1 reflects the scoped exercise decisions in I2. The TFO owns technical dependencies. |

| Rule | Worked acceptance cases |
|---|---|
| R1 | BV1, BV2, BV5 |
| R2 | BV2, BV3 |
| R3 | BV4 |
| R4 | BV5 |

**FEATURE READY · LAB**. This is a worked example of the expected assessment after correction, not a human endorsement or an implementation grant. Recheck from the original inputs in independent trials.

---

Next · [Technical Context](../Technical-Context.md)
