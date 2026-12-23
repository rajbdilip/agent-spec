# PAY-111 · Intent Review

**Reduce transaction search latency on high-volume accounts**  
[Case index](../README.md) · LAB 2.0.0 · 02 / 14

**READY FOR BA · analysis only**. I1 identifies the sponsor, actor and intended change. A fast first page could hide skipped entries with the same timestamp, an unrelated tenant’s bookings or a deployment that stalls new payments. The following questions require a decision before FEATURE READY.

| Finding | Question for analysis | Consequence of guessing | Owner |
|---|---|---|---|
| I-1 | What order should a continuation use when many bookings share a timestamp? | A timestamp-only boundary skips the rest of a tied group. An offset can repeat earlier results after a newer booking arrives. | Reconciliation product owner |
| I-2 | What traffic and statistic determine whether the search is fast enough? | A pooled percentile can hide slow sparse-account requests. Timing only completed requests can also hide a backlog. | History service lead and performance QA |
| I-3 | How much booking disruption is acceptable during deployment and normal operation? | An index may improve reads while blocking writes during creation or increasing each booking’s cost afterwards. | Database owner |

**Disposition** · BA TO RESOLVE. Start with I-1. Recover the applicable source revision and take any disputed wording back to Reconciliation product owner. If this authority or product scope cannot be confirmed, HOLD. The decisions in the next record are additional inputs to this exercise.

---

Next · [Clarifications](../Clarifications.md)
