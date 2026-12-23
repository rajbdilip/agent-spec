# Author an Agent Spec from a versioned feature

You may draft supported sections against an identifiable revision. Mark unsettled decisions and their dependants HOLD. An independent FEATURE READY result must cover the intended revision before handoff. Route a raw story or BRD through feature generation first.

Start with the question a human reviewer will need to answer. For an account search, “Could the analyst see the right rows and still receive another account's count?” leads to a precise query constraint, a decoy fixture and an independent observation.

Use the [standard](Standard.md) to choose [full](Agent-Spec.md) or [Lite](Agent-Spec-Lite.md). The [generation procedure](../07-skills/agent-spec-generation-skill/SKILL.md) supports drafting. The Engineer owns the proposal and the TFO owns its technical disposition.

## 1. Establish what is known

Read the exact [Feature Spec](../03-feature-spec/Feature-Spec.md) and its owner decisions. Preserve the approved rule and check numbers. Open each controlling reference at the stated version. Confirm that the intended implementer and reviewer can resolve the same material.

The following miniature is an independent LAB example. Its names and observations illustrate drafting. They cannot identify a live repository or prove an actual run.

| Classification | Example for a credit search | What follows |
| --- | --- | --- |
| Approved fact | Search feature revision 2, R1 requires every page to carry the number of matching credits for the accessible account before paging. | Carry R1 and its original BV1 into the plan. |
| Observed baseline | The exercise history adapter reads count and list separately. Only the list currently filters by direction. | Capture a failing BV1 before editing the count. |
| Proposed decision | Apply one bound tenant, account and direction predicate to both reads in a single read-only snapshot. | Ask the TFO to check transaction support and the real query plans. |
| Unresolved | Does a booking that reverses a debit count as a credit? | If the feature does not decide this, send two alternative results to the BA. Hold affected examples. |

An example question for the BA is “E04 reverses debit E02. Should a credit search include E04 and a debit search still include E02?” For the rest of this exercise assume the owner has answered yes in the frozen feature. Record the actual resolution before live work.

## 2. Walk one call and choose the boundary

Trace the caller through access checks, application logic and storage. Identify where errors or delayed results can change what the caller sees. Compare the observed behaviour with the approved decision. Restrict scope to the smallest owner that can make the decision true.

**Weak** · “Use clean architecture. Fix the query and add tests.”

**Specific** · “In the history team's MariaDB read adapter, bind the same tenant, account and direction for count and list. Count before applying offset and limit. Use one read-only repeatable-read transaction on the same connection. Preserve the public envelope, default ordering and existing access checks. Leave booking writers and migrations untouched.”

A local patch that sets total to the returned list size would show two on the first page and one on the next. Reject it even if the first screen looks plausible. Record the reason for the selected design where the implementer can see it.

Resolve root and path-specific instructions at the same base as the code. Pin the applicable [pattern](Patterns.md) and approved skill. In a Spring Boot service a clean architecture procedure can decide dependency direction. The change still has to decide which layer opens the shared snapshot, what happens if the second query fails and how to verify those choices. If the applicable procedure is mandatory but inaccessible, report the missing revision to its owner. If none applies, document the local boundary and tests.

## 3. Turn one rule into falsifiable checks

Seed tenant T1 account A with three credits E04, E03, E01 and two debits E05, E02. The list orders by booking time descending, then ID descending. E04 and E03 tie for newest credit. Put one other credit on T1/B and one on T2/A. The analyst has access only to T1/A. Reset to these seven entries before each check.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| BV1 / R1 | Request CREDIT for A with page size two, pages zero and one, no intervening writes | E04 and E03, then E01. Both totals are three. | Either foreign entry, suppressed reversal or a page-length total | QA compares both envelopes with the independent booking list in `pages.json`. |
| TV1 / R1 | Observe the count and page-zero list with both decoys present | Both bind T1, A and CREDIT. Only list receives limit two and offset zero. | Unscoped count or interpolated user input | Inspect the database statement journal in `binds.json`. |
| TV2 / R1 | Request size twenty. Pause after count. Commit a newer T1/A credit E08 independently, finish and refresh. | First response has three credits. Refresh has four led by E08. | A three-count response containing four rows | Compare two connections, barrier times, ordered IDs and totals in `snapshot.json`. |

The fixture makes several errors distinguishable. Forgetting direction on the scoped count produces five. Dropping account or tenant scope alone from a credit count yields four. Counting just the first page yields two. Ask QA to remove only direction in an isolated control. BV1 must report five against three while the displayed IDs remain correct. If the control passes, the check cannot establish R1.

## 4. Make the test executable

For each row identify the approved suite, exact selector or test to add, permitted test path, actor, preconditions, set-up, observation window, expected selection and reset. For TV2 the existing HTTP harness can send the request. The test also needs a barrier between two reads and an independent committed writer. A stubbed repository can characterize the response shape. It cannot verify a MariaDB snapshot.

A good operation binding names who will supply the two sessions, how to distinguish them and what to retain on failure. Require the count to finish, wait for acknowledgement of the independent commit, then allow the list query. Abort and release both sessions on a missing barrier. A sleep gives no assurance that the write occurred at the critical instant.

For a claim of zero effects, state exactly when counting starts and ends, which records are in scope and how to demonstrate the observer works. A silent event listener is inconclusive until it can detect a known event.

## 5. Order the work and set limits

- **WU-01** can establish the isolated seven-entry baseline and reproduce BV1. Its exit is a trustworthy failing observation. An unavailable database is a blocker.
- **WU-02** can depend on that fixture and deliver the scoped transaction in the allowed adapter and tests. Its exit requires BV1, TV1 and TV2 on the combined candidate.
- Record the owned paths, procedure, checkpoint, stop condition and evidence destination for each [unit](../05-work-decomposition/Unit.md). If another repository must change, return to the [parent decision](Multi-Repo.md).

Explain the release boundary. For this exercise, compare every response in a 20-request paired canary with its booking snapshot. One cross-account discrepancy closes the affected route. Have the service owner verify a safe fallback before restoring traffic. A prior implementation that exposes foreign counts is unsafe to restore unguarded.

## 6. Read the draft as a new implementer

Locate R1 without using chat history. Recover the inputs for BV1, describe the faulty implementation that would evade a superficial check, and explain how TV2 detects it. Repeat with a denied actor, a failed dependency and a preserved outcome. Mark anything you would have to invent. Bind the plan and QA decisions, keep execution grants separate and send the frozen revision for [independent review](Readiness.md).
