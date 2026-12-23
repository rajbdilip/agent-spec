# PAY-104 · Readiness

**Schedule a one-off SGD remittance**  
[Case index](../README.md) · LAB 2.0.0 · 12 / 14

### Expected independent assessment · LAB exercise

This is the supplied answer key for A1 after clarification. Reviewers should reach their own conclusions from the source records and repository context. No live approvals, runtime proofs or permission grants are represented.

| Gate | What the reviewer must verify |
|---|---|
| G1 · authority | Match I2, K1, F1, T1, D1 and A1. Owner is Retail Remittances. |
| G2 · business | Customer chooses Later or retains Now. A valid schedule creates an identity without moving money. Before cutoff the owner can cancel. During the execution window eligibility determines submission or decline. An unsubmitted schedule at expiry becomes missed. Submitted links to the ordinary tracker. |
| G3 · engineering | transfers@lab-v1 and retail-web@lab-v1 have only immediate transfers. Share the server-owned contract across two PRs. Protect the instant flow, final settlement and authentication controls. |
| G4 · business proof | An eligible schedule produces one accepted transfer, a successful cancellation produces zero and an expired job never runs late. |
| G5 · technical challenge | Add an orphan transfer with a distinct ID but the same schedule origin to an isolated observation fixture, keeping a single schedule status and submission audit. TV4 must reject the second committed transfer. |
| G6 · execution | 10 unit records in D1. Check deterministic reset, recovery and the actual selected tests under T1. |
| G7 · evidence | Confirm E1 binds each case to trusted observations on the same candidate. **Hypothetical failure to catch during delivery** · TV6 reports success after a 09:59:45 failure by processing at 10:00. This is a late transfer. Expect MISSED and zero admissions. |
| G8 · delivery | Read A1 rollback prior to review. Introduce the schedule capability on server first. Confirm that Worker and Cancel use the same clock, failed attempts do not leak an instruction and old browsers remain usable. |

| Rule | Business cases | Technical cases | Units carrying rule |
|---|---|---|---|
| R1 | BV1, BV2, BV8, BV9 | TV1, TV8 | WU-01, WU-02, WU-04, WU-08, WU-09, WU-10 |
| R2 | BV2, BV6, BV8, BV9, BV10 | TV1, TV2, TV7, TV8 | WU-01, WU-02, WU-03, WU-04, WU-05, WU-08, WU-09, WU-10 |
| R3 | BV3, BV6, BV10 | TV3, TV7 | WU-03, WU-04, WU-05, WU-08, WU-09, WU-10 |
| R4 | BV4, BV5, BV7 | TV4, TV5, TV6 | WU-06, WU-07, WU-08, WU-09, WU-10 |
| R5 | BV4, BV5, BV7, BV9 | TV4, TV8 | WU-01, WU-06, WU-07, WU-08, WU-09, WU-10 |

**Expected verdict** · AGENT READY in the printed LAB, PLAN ONLY. Hold live execution until every exercise binding is replaced, independently checked and authorised. Withhold readiness on any unresolved case or a stale dependency. This is an expected verdict for the rehearsal, not a score from a model run.

---

Next · [Expected Evidence](../Expected-Evidence.md)
