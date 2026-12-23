# Decide whether an Agent Spec is ready

The reviewer answers one question. Can a fresh implementer deliver this revision within the stated boundaries and produce evidence that would expose a convincing failure? Assess the document and available prerequisites. Actual candidate results belong in [evidence review](../06-verification/Evidence.md).

Use the [verification procedure](../07-skills/agent-spec-verification-skill/SKILL.md) in a separate, read-only context. Default to LIVE. Use LAB only for an explicitly requested exercise and label decisions simulated. A check embedded in authoring can return ADVISORY PASS or HOLD. The author cannot award independent readiness.

## Reconstruct the problem first

1. Freeze the exact subject and the source set. Read the effective business clauses, actual base, instructions, plan, test decisions and operation bindings. Record inaccessible material. An unversioned pointer cannot settle a conflict.
2. Before trusting the proposed checklist, reconstruct the actors, permissions, state transitions, clocks and forbidden effects. Work one successful example, a denial, an interrupted action and a preserved outcome where applicable. Recompute amounts, ordering, thresholds and counts.
3. Follow each source through R, BV, TV and WU identifiers to an observer, retained artifact and reviewer. Reverse the trace to find changes with no approved business or technical basis. Explain legitimate inherited coverage.
4. Challenge the [unit graph](../05-work-decomposition/Standard.md). Look for a missing predecessor, circular exit, overlapping writer or integration claim that relies on a double. Rehearse one interrupted checkpoint and one changed dependency.
5. Ask whether a bad implementation could pass every proposed test. If so, name the missing observation and the smallest correction. Retain findings for each revision. Keep review independent of drafting.

## Eight gates

Give each gate PASS or HOLD with a specific section or verified source and its consequence. A missing material fact holds the gate even if all other requirements are complete. The section numbers refer to the [full template](Agent-Spec.md). A shorter document can provide equivalent evidence.

| Gate | What establishes PASS | Example reason to HOLD |
| --- | --- | --- |
| G1 Authority · 1–4 | Exact feature and repository bindings, owner decisions, independent FEATURE READY, plan and QA decisions, accessible effective instructions | The owner agreed to a different feature revision. |
| G2 Business · 2–5, 18 | Actor, eligibility, outcome, timing, preserved behaviour, exclusions and exceptions decide the worked cases consistently. | A deadline omits the equality case and the controlling clock. |
| G3 Engineering · 4–17 | Observed baseline, paths, architecture, contract and failure decisions, applicable procedures and an ordered, feasible unit graph | The proposed local transaction spans two uncoordinated stores. |
| G4 Business proof · 18 | Original BV examples use exact data, actions, expected outcomes, forbidden effects and credible business observers. | One displayed receipt is the only proposed proof of one payment. |
| G5 Technical proof · 17–20 | Critical invariants map to TV probes, independent observations, a sensitive control and reachable unit checks. | The test counts only transfers already linked to a receipt and misses orphans. |
| G6 Execution · 16–17, 20, 22 | Reproducible setup, reset, permitted operations or test additions, protected integration, stop conditions and restart checks | A required race depends on a barrier that the harness cannot provide. |
| G7 Evidence · 18–21, 24–25 | Candidate identity, expected observations, producer, trusted retention, redaction, failure treatment and independent reviewer are defined. | A writer's green summary is the only artifact. |
| G8 Delivery · 5, 16–17, 22–25 | Combined candidate, compatible order, release thresholds, fallback, reconciliation, accountable owners and human decision | The only recovery plan deletes recorded payments or assumes installed clients can be recalled. |

A missing runtime grant leaves action at PLAN ONLY. It does not hold an otherwise complete technical plan. Missing reviewed plan or test decisions do hold LIVE readiness. A LAB fixture may supply logical operations with precise stimuli and observers. LIVE needs reachable project bindings or an approved path for introducing the specified tests.

## Worked challenge · the invisible second payment

Suppose R1 limits a retry to one admitted SGD 125.00 payment. BV1 compares two receipt references. TV1 counts records joined to the receipt table. An implementation could create a second unlinked transfer and still satisfy both assertions.

| Finding | Consequence | Minimum repair | Owner and recheck |
| --- | --- | --- | --- |
| F1 · blocking · sections 18–19 | G4 and G5 HOLD. The payer can face two admissions totalling SGD 250.00 despite matching receipts. | Keep the receipt check. Compare an independent admission journal with all committed transfers in the isolated scope and test for unlinked rows. Seed one extra orphan in a disposable control and require detection. | BA and QA confirm the business observation. Engineer and QA bind the probe. Recheck R1, BV1, TV1 and the affected unit. |

Treat this as a design counterexample. It makes no claim about an executed test. If the new probe cannot be bound to a real environment, G6 remains on HOLD. If remedying BV1 changes the approved business check, return that row to its owner and [revalidate](Revalidation.md).

## Return the decision in this order

1. **Mode, verdict and action** · AGENT READY (LAB), AGENT READY (LIVE) or HOLD. Give action separately, normally PLAN ONLY. State that no implementation or execution took place.
2. **Subject and basis** · Exact revision, inspected sources, approvals, unavailable inputs, assumptions and ignored conflicting instructions.
3. **Gate ledger** · Eight individual decisions with location and consequence. A single HOLD blocks readiness. Never average gate results.
4. **Trace** · For every rule record the controlling clause, BV, TV, units, observer, artifact and gap. Include a plausible faulty change and the assertion that would catch it.
5. **Findings** · Give each a stable F ID, severity, location, concrete conflict, consequence, smallest repair, role and affected IDs. Separate optional wording advice.
6. **Next handoff** · Identify the highest-impact unanswered decision, owner, invalidated decisions and required rechecks. Review the complete replacement revision after correction.

A positive decision covers this exact subject. It leaves implementation rights, approval of observed evidence, merge and release with their respective authorities.

Embedded authors can record ADVISORY PASS for complete content awaiting independent sign-off. Missing substantive decisions always block affected content. Pending approval still blocks an independent positive readiness decision until verified.
