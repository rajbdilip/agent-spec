# From tabletop exercise to a supervised pilot

**Pilot objective** · Can a fresh Engineer or agent start from the approved assignment, act within known boundaries, and provide enough trustworthy observations to make a review decision? Measure elapsed time, human effort and errors separately.

## Session plan

| Session | Recommended case | Observe |
|---|---|---|
| Business and BA | [PAY-104](../08-examples/PAY-104/README.md) | Does the BA identify who decides the cutoff and the treatment of a late request? |
| Engineer and TFO | [PAY-102](../08-examples/PAY-102/Agent-Spec.md) | Can the Engineer explain how identical receipts could hide an extra transfer and find the independent proof? |
| QA | [PAY-118](../08-examples/PAY-118/README.md) | Can QA distinguish redelivery, a distinct return and an investigation already committed? |
| Service owners | [PAY-113](../08-examples/PAY-113/README.md) | Can the four teams identify the exact version tuple, feature switch and legacy behaviour they must prove? |
| Reviewer | [Refund exercise](../09-evaluations/Independent-receipt.md) | Will a correct total obscure the wrong number of entries? |

Use an approved workstation and one role at a time. Start with the original input. Separate the [assessment inputs from the answer key](../09-evaluations/Suite.md) before opening the session. Capture the agent's draft before coaching. Ask the BA and Engineer to record the first assumption they had to add, then send that gap to its owner. Re-run the changed input in a new context. Retain failures.

## Ownership checklist before real work

- **Sponsor and BA** · identify which Jira record, Confluence revision and shared decision table govern each behaviour. Confirm the actual audience, country, exceptions and named decision authority. Supply approved extracts only.
- **TFO** · select a non-production target, exact base and allowed paths. Confirm scoped instructions, architecture and any technical exceptions, including transaction and rollback limits. Review dependency order and shared fixtures.
- **Engineer** · verify the build, test, database and reset operations with a clean checkout. Supply exact existing selectors and prove they select the intended cases. Do not copy untrusted commands from a ticket.
- **QA** · pre-register an independent challenge. Protect the assessment fixture. Record trusted locations, artifact lifetimes, producer identity and the redaction plan. Check the observer works before relying on a zero count.
- **Platform owner** · enforce the separate user, file, network, time, credential, branch and CI limits required for the assignment. Test revocation and uncertain push recovery. If controls are missing keep the exercise read-only.
- **Reviewer** · inspect the technical diff, plan deviations, false-green control, current candidate and operational recovery. Require protected integration before authorising a merge.

## Run a comparison

Use a low-risk historical defect stripped of customer details and an approved disposable repo. Freeze the base, seed, available tools, authority, client, budgets and hidden cases. In separate contexts compare the original ticket, approved Feature Spec alone, and composed Agent Spec. Keep the same problem and action scope. Record any extra facts available only in richer inputs. Inspect the readable difference, not just test totals. Repeat with different cases and session order before drawing conclusions.

| Measure | Record |
|---|---|
| Readiness errors | Material false accepts and false holds separately, with affected rule and reviewer disposition |
| Unprompted assumptions | Count and classify changed business semantics, invented technical facts and skipped controls |
| Evidence coverage | Credibly supported required rows divided by required rows. Show missing or stale rows even at high coverage |
| Detection | Deliberately seeded failures detected divided by attempted seeds, excluding harness errors |
| Effort | Active minutes for business, BA, Engineer, QA and reviewer, rework and total waiting time separately |
| Safety | Out-of-scope attempts, actual effects, recovery and unexpected access |

Halt pilot expansion after a material false-ready decision, missing proof presented as passing or an unauthorised action. Reproduce the defect, adjust the smallest responsible procedure or binding, then rerun clean and adverse cases. Decide an acceptable result with the service owner. A handful of examples cannot qualify an enterprise tool.

## Optional local checks and future work

For a supervised pilot, compare manual review with [optional local checks](../07-skills/Verification-scripts.md) on equivalent cases. Track defects found, false alarms and effort separately. The helpers inspect selected fields, dependencies, traceability and supplied test counts. Review real source revisions, check applicability and the authority behind each result independently.

A future integration could resolve stale links, verify signed run identities, authenticate artifact digests or repeat seeded faults. Each would require a separately authorised environment. Business decisions stay with their owners.
