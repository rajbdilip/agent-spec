# Review record · Agent Spec Kit 2.0.0

23 December 2026 · scope covers the portable kit. Proposed for a supervised pilot. Scenario policies, signatures, tooling, IDs, run schedules and data are fictional. [Recorded sessions](../09-evaluations/Results.md) describe which decisions were actually exercised.

## Review passes

1. **Coverage.** Checked the inventory against the three stages, five core skills and two supporting skills, work decomposition, verification and handoff. Retained short forms and existing BRD intake. Replaced obligatory story translation with the BA-owned feature agreement. Kept bindings to repository instructions and existing design patterns explicit.
2. **Independent case challenge.** Three separate reviews covered the 18 example folders in groups of six. Reviewers looked for ambiguous expected results, contradictory setup, boundary omissions, unsupported outcomes, incomplete work and evidence. Selected findings and corrections appear below. This was document inspection.
3. **Skill trials and repairs.** Retained both negative and positive runs. The first PAY-102 comparison case and first PAY-104 feature were held. A new review followed each substantial repair. An evidence trial with solution leakage was downgraded and followed by a different exercise. See [observations and limitations](../09-evaluations/Results.md).
4. **Usability and cross-document review.** The independent walkthrough found underspecified LAB prompts, ambiguous ownership of embedded decisions, an incorrect section reference for repository splitting and two implicit replay decisions. The first-run prompts, generation procedures, authorisation examples and business sources were corrected. The G7 rows now explicitly identify hypothetical failures. The two images were viewed and compared with their editable sequences. Page attachment instructions were included without requiring a diagram extension.
5. **Structural review.** Check Markdown references, table consistency, embedded example syntax, header metadata, template numbering, scenario records, rule and check identifiers, work graph order, evidence mapping and archive contents. Repeat these checks on extraction. An identifier match demonstrates structural consistency. It cannot establish that a policy is correct or all failure modes are covered.

## Case-by-case challenge record

Each row links to an actual check or assignment. These are authoring checks and revisions, with no claim that the target software ran.

| Case | What the reviewer should be able to disprove |
|---|---|
| [101 · status](../08-examples/PAY-101/Technical-Checks.md) | A 200 response can have a premature final status. Protect search and the original amount representation. |
| [102 · retry](../08-examples/PAY-102/Technical-Checks.md) | Fresh denials, stored boundary amounts and expiry paths must be challenged separately. The SGD 125 total applies to the worked fixture. |
| [103 · history](../08-examples/PAY-103/Business-Checks.md) | Correct displayed rows can conceal a wrong total or missing isolation. Preserve stable page traversal. |
| [104 · scheduling](../08-examples/PAY-104/Business-Checks.md) | First and repeated cancellations at the cutoff have different outcomes. Explicitly bind the exceptions and test recovery immediately before expiry. |
| [105 · beneficiary](../08-examples/PAY-105/Technical-Checks.md) | Separate malformed input from a directory call. Verify the quota where the twentieth call fails. |
| [106 · new service](../08-examples/PAY-106/Technical-Checks.md) | Approval time governs delayed activation. An immediate decrease must cancel a pending increase. Check competing reservations. |
| [107 · network](../08-examples/PAY-107/Technical-Checks.md) | An unresolved response cannot produce a terminal notification. Count again when a final matching outcome arrives. |
| [108 · migration](../08-examples/PAY-108/Technical-Checks.md) | A date conversion can appear correct on empty data. Use an actual month-boundary sentinel, check uniqueness and reconcile the baseline. |
| [109 · refactor](../08-examples/PAY-109/Technical-Context.md) | Pin the characterisation inputs and preserve both callers. Reuse of a new implementation as its own expected answer would miss regressions. |
| [110 · access](../08-examples/PAY-110/Business-Checks.md) | Evaluate the actual account grant as well as identity. Check for information in rejected responses. |
| [111 · latency](../08-examples/PAY-111/Technical-Checks.md) | Keep the workload, threshold and result-equivalence checks together. Include the cost of index creation and writes. |
| [112 · upgrade](../08-examples/PAY-112/Technical-Checks.md) | A green build misses exhausted retries and failed messages. Check quarantine and use distinct receipt and rule identifiers. |
| [113 · four systems](../08-examples/PAY-113/Agent-Spec.md) | Check delegated authority in Core, denial handling, old and new component combinations and the final joined journey. |
| [114 · Angular](../08-examples/PAY-114/Business-Checks.md) | Confirm the exact payment under review through navigation, late replies and logout. |
| [115 · iOS](../08-examples/PAY-115/Technical-Checks.md) | Reordering the list must preserve beneficiary identity. Also test app interruption and reopening. |
| [116 · Android](../08-examples/PAY-116/Technical-Checks.md) | Check user-specific amount and fee separately. A lost acknowledgement or interrupted session cannot justify another admission. |
| [117 · ledger](../08-examples/PAY-117/Technical-Checks.md) | Reconcile both sides and reversal arithmetic. Challenge closing time and lock contention. |
| [118 · messages](../08-examples/PAY-118/Technical-Checks.md) | Separate redelivery from a different amount under an existing identity. Exercise both possible outcomes after losing the commit reply. |

## Inventory and acceptance criteria

- All [18 case folders](../08-examples/README.md) must each contain the 14 records listed by their own index. PAY-104 adds two scoped workstream views. PAY-106 adds four. PAY-113 adds four child specifications. This gives 281 Markdown files inside the examples folder including its index.
- The main cases contain 79 local rule declarations, 101 business checks, 115 technical checks and 91 work units. IDs are local to a change. Every main rule must appear in both sets of checks and each check must have a unit and evidence mapping. Dependencies must lead to earlier units. Checkpoint requirements include stopping and revalidation.
- The four PAY-113 child specifications each have five business and five technical cases. Keep their namespaces separate from the parent. The combined 256 authored rows include observations at different scopes. They are not 256 passing tests.
- Package only Markdown and the two static workflow images. Embedded diagram notation and structured examples are for reading. No script, binary executable, macro, embedded application, credential or executable attachment belongs in this ZIP.

## What stays open

Reconfirm real business authority, repository scope, exact approved patterns, test commands, QA controls, environment rights and operational tolerances. Have the responsible people independently sign the actual inputs. Run on a disposable target, test candidate identity and protected evidence, then measure false-ready decisions and human effort. Revisit every affected source after a policy, code base, dependency or example change. Follow [the pilot](../11-adoption/Pilot.md).
