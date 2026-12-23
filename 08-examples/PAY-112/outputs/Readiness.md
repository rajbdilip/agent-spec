# PAY-112 · Readiness

**Move the receipt service to the approved Spring Boot 3.x baseline**  
[Case index](../README.md) · LAB 2.0.0 · 12 / 14

### Expected independent assessment · LAB exercise

This is the supplied answer key for A1 after clarification. Reviewers should reach their own conclusions from the source records and repository context. No live approvals, runtime proofs or permission grants are represented.

| Gate | What the reviewer must verify |
|---|---|
| G1 · authority | Match I2, K1, F1, T1, D1 and A1. Owner is Payments operations and platform owners. |
| G2 · business | Operations prepares a bounded runtime change. An eligible owner retrieves the same receipt. A denied caller learns nothing. Consumers may overlap during replacement and a service failure must be visible to routing. |
| G3 · engineering | receipt-service@lab-v1 permits pom.xml, the build lock and compatibility tests only. Keep Java 21 and the platform-approved mirror. All lab version strings are synthetic. |
| G4 · business proof | All expected receipts and authorisations match the baseline. One durable receipt per issuance. Both absolute and relative latency bounds hold. |
| G5 · technical challenge | Substitute a stale Boot library in a disposable inventory after dependency resolution. TV1 must reject a graph that disagrees with the packaged runtime. |
| G6 · execution | 4 unit records in D1. Check deterministic reset, recovery and the actual selected tests under T1. |
| G7 · evidence | Confirm E1 binds each case to trusted observations on the same candidate. **Hypothetical failure to catch during delivery** · TV5 reports a candidate p95 of 240 ms on a 200 ms baseline. It meets 250 ms but exceeds the 220 ms relative bound. |
| G8 · delivery | Read A1 rollback prior to review. Only the approved runtime set should change. Inspect image contents, mixed consumer recovery and latency under matching conditions. Retain a working prior image. |

| Rule | Business cases | Technical cases | Units carrying rule |
|---|---|---|---|
| R1 | BV5 | TV1 | WU-01, WU-04 |
| R2 | BV1, BV2, BV4 | TV5 | WU-02, WU-04 |
| R3 | BV3 | TV2, TV3, TV6 | WU-03 |
| R4 | BV4 | TV4, TV5 | WU-02, WU-04 |

**Expected verdict** · AGENT READY in the printed LAB, PLAN ONLY. Hold live execution until every exercise binding is replaced, independently checked and authorised. Withhold readiness on any unresolved case or a stale dependency. This is an expected verdict for the rehearsal, not a score from a model run.

---

Next · [Expected Evidence](../Expected-Evidence.md)
