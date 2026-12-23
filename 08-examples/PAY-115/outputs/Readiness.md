# PAY-115 · Readiness

**Rename or remove a saved beneficiary on iOS**  
[Case index](../README.md) · LAB 2.0.0 · 12 / 14

### Expected independent assessment · LAB exercise

This is the supplied answer key for A1 after clarification. Reviewers should reach their own conclusions from the source records and repository context. No live approvals, runtime proofs or permission grants are represented.

| Gate | What the reviewer must verify |
|---|---|
| G1 · authority | Match I2, K1, F1, T1, D1 and A1. Owner is Retail payments product owner. |
| G2 · business | The manager opens A and distinguishes the two Rent entries by bank and ending. Rename validates the draft before Save. Remove shows a separate confirmation. The service checks rights, revision and any schedule dependency. A confirmed change reloads the list. A stale selection requires a new choice and a lost reply keeps an unconfirmed notice beside the latest read. A viewer can inspect the list without seeing management actions. |
| G3 · engineering | The iOS team owns ios-address-book@lab-v1. Its read-only list uses row position, which cannot identify a record through refresh. Limit changes to the List, Editor and Network paths under App/Beneficiaries/ and the two beneficiary test targets. Reuse the session and background cover. Keep service authorization, schedules and payment history outside the client patch. |
| G4 · business proof | In the two-Rent exercise each confirmed, eligible edit must affect exactly one selected record. Require zero writes on cancellation, zero removals of a scheduled beneficiary, zero replays on timeout and zero old management actions after a session change. |
| G5 · technical challenge | In an isolated client build omit the displayed revision tag on DELETE. The server double must return 428 with no removal. TV2 must reject the captured request and BV4 must detect that B7 remains saved. |
| G6 · execution | 4 unit records in D1. Check deterministic reset, recovery and the actual selected tests under T1. |
| G7 · evidence | Confirm E1 binds each case to trusted observations on the same candidate. **Hypothetical failure to catch during delivery** · The final list in TV3 correctly shows Studio 2 at revision 5, but the state history includes Name saved at 3 seconds. Block the PR. The deadline expired at 2 seconds. The refresh must preserve the unconfirmed warning. |
| G8 · delivery | Read A1 rollback prior to review. Review how the confirmation sheet binds the masked record to its revision, how a late write is ignored and how a viewer loses manager actions. Ask mobile QA to inspect the large-text and VoiceOver journey and the service owner to confirm that disabling management preserves read-only access on installed builds. |

| Rule | Business cases | Technical cases | Units carrying rule |
|---|---|---|---|
| R1 | BV1, BV2, BV4 | TV1, TV4, TV5 | WU-01, WU-02, WU-03, WU-04 |
| R2 | BV2, BV3 | TV1, TV6 | WU-02, WU-03, WU-04 |
| R3 | BV4, BV5 | TV2 | WU-02, WU-03, WU-04 |
| R4 | BV2, BV4, BV6 | TV1, TV2, TV3 | WU-02, WU-03, WU-04 |
| R5 | BV1, BV7 | TV4, TV5, TV6 | WU-01, WU-02, WU-04 |

**Expected verdict** · AGENT READY in the printed LAB, PLAN ONLY. Hold live execution until every exercise binding is replaced, independently checked and authorised. Withhold readiness on any unresolved case or a stale dependency. This is an expected verdict for the rehearsal, not a score from a model run.

---

Next · [Expected Evidence](../Expected-Evidence.md)
