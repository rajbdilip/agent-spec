# PAY-111 · Knowledge Base

**Reduce transaction search latency on high-volume accounts**  
[Case index](README.md) · LAB 2.0.0 · 04 / 14

### K1 · authorised exercise extracts

These fictional excerpts are complete for the decisions they support. A source can describe a historical mistake or a rejected option. Reconcile it against [I2](Clarifications.md) before drafting. An incident or screenshot is never sufficient to override policy.

| Pin and clause | Available evidence | Authority and application |
|---|---|---|
| StatementSearch@6 §3, Reconciliation pages | Use the authorised tenant and account only. Include the start midnight and exclude the end midnight in UTC. Sort by descending booking time and numeric transaction ID. The continuation starts strictly after the last result. A timeout is unavailable. | The product owner defines R1, R2 and R3. These result rules also apply during a performance trial. |
| SearchCapacity@2 §5, Paired trials | Compare three matched pairs under 100 scheduled reads and 20 bookings per second. Each search class must meet the percentile limits independently. Preserve all writes and constrain both online index creation and steady-state booking delays. | The database owner and independent performance QA govern R4. The technical checklist T2 fixes the workload and numeric thresholds. |
| HistoryDashboard@1 §2, Legacy indicator | Use the combined p95 across completed search requests to mark a run healthy. Exclude timeouts and show booking delays on a separate dashboard. | The indicator can hide a failed class or missing requests. R3 preserves timeout semantics. R4 requires scheduled samples, per-class thresholds and reconciled bookings in every trial. |

**Controlled use** · Scope is local to PAY-111. The exercise owner is Reconciliation product owner. Business rules below rely on I1, I2 and K1 as a set. For any live use retrieve actual page or file versions and confirm the relevant clauses and access.

---

Next · [Feature Spec](Feature-Spec.md)
