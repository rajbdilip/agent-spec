# Revalidate a change or resume interrupted work

A decision applies to a particular subject. Compare what the owner reviewed with what the next person is about to use. Preserve the original decision and results, including failures. When a binding changes, identify what can still be trusted before resuming the affected work.

## Bind the subject

Record the intent, feature and Agent Spec revisions, plan and test decisions, parent and child identities, unit and prerequisites, repository base, effective instructions, skills, contracts, fixtures, selectors and harness. For active work add the assignment, writer, branch, current diff or head, target, merge candidate, build and environment. Include release switch state and dependency versions where they can affect the outcome.

A document's title or a permanently green job name cannot identify a subject. Compare immutable identities and their actual content. If a material input is inaccessible, hold its dependants and say which comparison is missing.

## Decide what changes

| Trigger | Decision to reopen | What to preserve and what to repeat |
| --- | --- | --- |
| Business owner changes a limit, timing rule or interpretation | BA revises the feature, affected R and BV text and examples. Confirm owner agreement and independent feature review. | Preserve old wording. Trace through local decisions, TV rows, work units, dependent consumers and rollout. Review the complete new Agent Spec revision. |
| Base, AGENTS.md, pattern or required procedure moves | Engineer checks the applicable scopes, path permissions, design and test assumptions. TFO confirms the revised plan. | Record the diff and any new conflict. Reproduce or characterize at the new base. Reassess dependent checks and combined evidence. |
| Service contract or shared case digest changes | Contract owner and affected consumers agree compatibility. Reopen business authority if meaning changed. | Update parent and child pins, repeat producer and consumer checks, applicable mixed versions and the joined journey. |
| Fixture, observer, selector or test expectation changes | Independent QA checks the reason, coverage and sensitivity of the revised test plan. | Retain the first failure. Validate the positive fixture and negative control, then repeat the affected assertions under the approved binding. |
| New implementation head or changed merge target | Confirm scope, changed files and the exact target combination. Reopen technical approval if the planned boundary changed. | Mark evidence from the prior candidate STALE for the new one. Obtain the required checks for the current candidate. A new head alone need not change the feature. |
| Assignment expires or remote action has an unknown outcome | Runtime authority checks rights, owner, remaining budget and remote state. | Pause dependent actions. Preserve the checkpoint, verify branch and PR state through authorised reads and resume only within a current grant. |
| Editorial correction with unchanged meaning | Document owner records the exact difference and why scope and assertions remain identical. | Record the new revision. Require the reviewer to confirm applicability of prior decisions. Never relabel old evidence as a fresh run. |

A revised controlling input requires a new Agent Spec binding and a complete [readiness decision](Readiness.md). Distinguish a plan change from ordinary implementation progress. A code repair that stays inside the reviewed plan still needs fresh candidate evidence. A single changed consumer can invalidate the [combined delivery](Multi-Repo.md) even when every other child's commit is unchanged.

## Worked change · the cancellation cutoff

Feature revision 4, R3 permits a customer to cancel a pending schedule strictly before 09:00 Singapore time. BV3 checks an allowed attempt at 08:59:59 and a refusal at 09:00. TV4 exercises the decision while the worker competes for the same schedule.

The owner requests “allow cancellation through 09:00”. A proposed edit replaces the strict comparison with an inclusive one. Hold that change. The phrase could include exactly one instant or the entire minute. The worker may already have claimed the schedule. Ask the owner to decide both the interval and the ordering.

Suppose revision 5 instead approves cancellation strictly before 09:01:00 by the bank clock, evaluated under the schedule lock. The worker may claim only from 09:01:00. An earlier tap that acquires the lock at the cutoff loses.

| Impact | Revised obligation |
| --- | --- |
| R3 and BV3 | Preserve the original rule ID with its history. Allow 09:00:59 and refuse 09:01:00 and 09:01:01. Update the displayed deadline. |
| TV4 | Stall a request before lock acquisition across 09:01:00, race the worker and assert exactly one permitted outcome with no execution of a cancelled schedule. |
| WU-01 and WU-02 | Reopen the server decision and client display, including any mixed-version behaviour. Recheck their joined exercise. |
| Unchanged ownership rule | Record why the actor and account permissions still stand. Run the required denial regression on the new candidate. |

The signed decision at revision 4 remains meaningful history. It cannot authorise revision 5. The TFO must also check any deadline that the new worker start would compress.

## Restart from a checkpoint

1. Identify the last trustworthy state, including completed assertions, unresolved effects, dirty paths, last known remote outcome and remaining budget. Do not assume a missing response means failure.
2. Verify current authority, writer exclusivity, source pins, prerequisite exits, workspace and target. Preserve unfamiliar changes and refer conflicts to the owner.
3. Reconcile the side effect that might have happened. After an interrupted push, compare the remote branch head and existing PR with the intended commit. Reuse the matching PR. If the head differs, stop and investigate. Never overwrite someone else's work.
4. Invalidate dependent evidence, rerun the necessary controls and record the next safe step. A pending payment needs a status or reconciliation decision before any repeat. A test fixture with uncertain cleanup needs isolation or reset.
5. Resume only the authorised unfinished work. If authority or observability cannot be restored, return the checkpoint and the smallest blocking decision.

## Change record to retain

| Subject before and after | Reason and owner | IDs and dependencies affected | Decision and reruns | Safe restart |
| --- | --- | --- | --- | --- |
| [revisions, pins and candidates] | [fact or clarification, owner and date] | [R, BV, TV, WU, child and release impact] | [withdrawn, reconfirmed or pending, new proof needed] | [checkpoint, authority, open risk and next action] |

Link the prior and replacement records. Review the current [evidence](../06-verification/Evidence.md) independently before requesting a human decision.
