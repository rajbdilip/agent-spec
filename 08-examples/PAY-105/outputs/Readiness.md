# PAY-105 · Readiness

**Validate an SGD beneficiary before saving**  
[Case index](../README.md) · LAB 2.0.0 · 12 / 14

### Expected independent assessment · LAB exercise

This is the supplied answer key for A1 after clarification. Reviewers should reach their own conclusions from the source records and repository context. No live approvals, runtime proofs or permission grants are represented.

| Gate | What the reviewer must verify |
|---|---|
| G1 · authority | Match I2, K1, F1, T1, D1 and A1. Owner is Payee Product owner. |
| G2 · business | A signed-in customer supplies the bank, account string and name. After permission and quota checks, a valid request goes to the directory once. A match confirms that comparison only. Every completed negative comparison prompts a review of all three details. An outage invites a later check and an exhausted allowance waits for the next UTC minute. Saving a beneficiary remains a separate controlled action. |
| G3 · engineering | In beneficiaries-api@lab-v1 the Beneficiaries API team owns api/beneficiaries.yaml, src/main/java/bank/beneficiaries/validation/ and matching src/test/ packages. Existing authentication, shared quota, directory and restricted audit facilities support the new route. Preserve save and read behaviour, the directory protocol, persistence and all publisher configuration. |
| G4 · business proof | Both valid name variants must match, all four non-match classes must return indistinguishable public responses, and no validation may create a payee or payment. |
| G5 · technical challenge | In the isolated mapping send ABSENT as a 404 while leaving DIFFERENT, CLOSED and INELIGIBLE as 200. BV3 must detect the differing status and body across four cases even if ordinary positive and wrong-name tests pass. |
| G6 · execution | 4 unit records in D1. Check deterministic reset, recovery and the actual selected tests under T1. |
| G7 · evidence | Confirm E1 binds each case to trusted observations on the same candidate. **Hypothetical failure to catch during delivery** · BV3 might report four HTTP 200 responses while the ABSENT body includes an extra reason field. Expected four identical bodies containing only result, observed one distinguishable response. Block the PR because a customer can infer which account was missing. |
| G8 · delivery | Read A1 rollback prior to review. Review the comparison-only contract and the distinction between a negative directory decision and an unavailable call. Privacy review should inspect equal public responses and assess the residual timing difference. The API maintainer should verify the shared counter order and that saving still requires its existing controls. |

| Rule | Business cases | Technical cases | Units carrying rule |
|---|---|---|---|
| R1 | BV1, BV5 | TV1 | WU-01, WU-02, WU-03, WU-04 |
| R2 | BV1, BV2 | TV2 | WU-01, WU-03 |
| R3 | BV1, BV2, BV3, BV4 | TV3 | WU-01, WU-03, WU-04 |
| R4 | BV4 | TV1, TV4, TV5 | WU-02, WU-03, WU-04 |
| R5 | BV5 | TV5, TV6 | WU-02, WU-04 |

**Expected verdict** · AGENT READY in the printed LAB, PLAN ONLY. Hold live execution until every exercise binding is replaced, independently checked and authorised. Withhold readiness on any unresolved case or a stale dependency. This is an expected verdict for the rehearsal, not a score from a model run.

---

Next · [Expected Evidence](../Expected-Evidence.md)
