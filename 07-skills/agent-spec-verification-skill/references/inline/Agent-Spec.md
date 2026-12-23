# LABEL-8 · Agent Spec

**LAB excerpt A1 · PLAN ONLY.** Source [LABEL-8 F1](Feature-Spec.md). This fragment shows the parseable subset of sections 17–20. No application, authorisation or test results are supplied.

## 17. Work units

| Unit and owner | Depends on and inputs | Rules, permitted paths and procedure | Deliverable and invariant | Checks and evidence destination |
| --- | --- | --- | --- | --- |
| WU-01 · List engineer | Entry · F1 and synthetic S4, C4 | R1 R2 · Update the status mapping and tests in history/labels | Project scheduled and completed without changing the amount | TV1 TV2 · projection/ |
| WU-02 · UI engineer | WU-01 · Completed mapping and same fixtures | R1 R2 · Bind both surfaces in history/list | Screen and speech use the same three fields | BV1 BV2 · render/ |

| Unit | Exit criterion | Stop condition | Checkpoint and restart check |
| --- | --- | --- | --- |
| WU-01 | Both projections match fixture snapshots | Source status is missing | Save base and mapping results. Recheck fixture revisions. |
| WU-02 | Both rendered trees match F1 | Mapping changed or reader unavailable | Save candidate and render results. Rerun both units on candidate drift. |

## 18. Inherited business verification

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| BV1 / R1 | Open the list with scheduled S4 for SGD 12.00 | S4, SGD 12.00, Scheduled on screen and in speech | Sent on either surface | QA captures both trees in S4-render.txt |
| BV2 / R2 | Open the list with completed C4 for SGD 12.00 | C4, SGD 12.00, Sent on screen and in speech | Scheduled on either surface | QA captures both trees in C4-render.txt |

## 19. Technical verification

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| TV1 / R1 | Map scheduled S4, SGD 12.00 | Label Scheduled, reference S4, amount 12.00 | Input change or Sent | Compare projection and source snapshots in S4-map.txt |
| TV2 / R2 | Map completed C4, SGD 12.00 | Label Sent, reference C4, amount 12.00 | Input change or Scheduled | Compare projection and source snapshots in C4-map.txt |

## 20. Execution

| Check IDs | Suite and selector or specified addition | Environment and owner | Expected selection and assertions |
| --- | --- | --- | --- |
| TV1 TV2 | Add history/labels projection tests for S4 and C4 | Isolated unit harness, list engineer | Two runs, zero skips, exact snapshots |
| BV1 BV2 | Add history/list visible and spoken checks for S4 and C4 | English simulator, QA | Two runs, zero skips, exact text and order in both trees |
