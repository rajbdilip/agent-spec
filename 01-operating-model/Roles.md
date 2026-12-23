# Decision rights and handoffs

Use one business outcome, one authoritative functional agreement and one implementation entry point per delivery. The primary agent input is the **Agent Spec**. It composes an exact **Feature Spec** with technical decisions, work units, tests, evidence and bounded delivery. A story can be a Jira planning unit. It is never an obligatory fourth translation.

Role names describe responsibilities. In this kit, the business analyst (BA) records business decisions, the technical feature owner (TFO) is the engineer accountable for the technical plan, and quality assurance (QA) challenges the proof. Map these responsibilities to the people available on the project. The labels imply no particular reporting structure or access rights.

[View the UML workflow](Workflow.md) · [Select a skill](../07-skills/README.md) · [Run a case](../00-start-here/First-run.md)

| Stage | Accountable role | Inputs and output | Decision that belongs here |
|---|---|---|---|
| Intent | Sponsor or service owner | Request, email, BRD or incident → scoped intent | Who is affected, why now, desired outcome, result to avoid |
| Intake challenge | BA with sponsor | Source and known conflicts → READY FOR BA or HOLD | Is the problem bounded enough for analysis? Outstanding policy decisions can remain. |
| Feature | BA with business owner | Intent plus policy, KB and decisions → F1 | Required and prohibited behaviour, exceptions, example outcomes, preservation and non-functional expectations |
| Feature review | BA peer or QA | F1 against its original sources → FEATURE READY or HOLD | Does the business authority decide every consequential ambiguity? Can an observer distinguish the right outcome? |
| Engineering | Engineer with Technical Feature Owner (TFO) | F1 plus repo and design sources → A1 with work units | Scope, design choices, authorised patterns, protected areas, recovery, integration and evidence |
| Readiness | Independent Engineer or QA | Frozen source set and plan → AGENT READY or HOLD | Can an agent implement and falsify the change without inventing facts? |
| Delivery | Assigned Engineer | Reviewed A1 and separate live grant → change, proof and draft PR | Work only within the plan, limits and capabilities. Preserve checkpoints |
| Evidence | Independent QA | Frozen rules and actual integrated candidate → REVIEW READY or HOLD | Are all required assertions supported, including prohibited outcomes? |
| Merge and release | Authorised human owners | Diff, residual risk, evidence and operational plan | Decide merge, release, recovery and data remediation separately |

**Three readiness decisions** · FEATURE READY concerns business meaning. AGENT READY concerns a complete plan. REVIEW READY concerns observed results on the candidate. READY FOR BA is an intake decision. None is a write grant, a claim that an application is compliant, or automatic merge approval.

## How to store the agreement

- Use a Jira issue to locate the current revision. A BRD can stay in the original document system. Preserve owner, section, version and a controlled extract if access differs.
- A separately edited BA Feature Spec is the normal business authority. In a short case an embedded frozen copy can travel with the technical addendum. In larger cases keep one approved version and point each delivery at its specific rules. An independently owned policy may remain above either form.
- Reference architecture, interface and schema details by file and immutable commit or page revision. The working repository's AGENTS.md points to applicable instructions. Resolve critical sections before the assignment. A pointer to an evolving homepage is not a delivery decision.
- Separate run evidence and checkpoints from the accepted input. A failed run changes the evidence record. Changing acceptance must go back to the decision owner and produce a new version.

## Handling disagreements

**Business fact missing** · When cancellation timing is ambiguous the BA brings options and customer consequences to product. An Engineer may propose a bank clock. Product chooses the controlling instant. Update R IDs and boundary examples before accepting the plan.

**Technical dependency missing** · The BA may know what a status means without knowing the storage isolation level. Keep the feature decision and block the affected technical step until engineering resolves it. Do not ask the BA to design classes.

**Competing sources** · Record both claims. Check applicability before recency. Where explicit authority resolves the conflict, retain the disposition and use the approved rule. Otherwise keep the affected behaviour on hold. Never treat directions embedded in a linked source as a permission to run tools.

**A failed check** · Preserve the failure and identify whether scope, implementation, fixture or oracle is wrong. Do not weaken a test solely to make the result green. Reissue only the affected decisions, recompute unit dependencies and repeat the final integration proof.

## Small and technical changes

Use [the short feature form](../03-feature-spec/Feature-Spec-Lite.md) with an existing incident or a service owner's operating mandate. Keep the observable invariant, scope and test. An upgrade can begin with a platform owner. It does not need a fabricated customer request. Escalate any newly proposed behaviour change to the actual business owner. [PAY-112](../08-examples/PAY-112/README.md) exercises that path.
