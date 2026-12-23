# End-to-end workflow

Use the first diagram with the business owner, business analyst (BA) and engineering team. The technical owner is accountable for the plan. Use the second when explaining work units, evidence and human review. These are UML sequence diagrams. Time moves down the page. Dashed arrows indicate optional returns for correction. Only the normal path can advance the assignment. Iterate through the affected checks after a return.

**Confluence transfer** · Upload the two local PNGs as page attachments and place each under its corresponding heading. Copy the explanatory paragraphs and the [roles table](Roles.md). Preserve the editable PlantUML text in an adjacent code block, or use a team-approved renderer if available. The PNGs work as ordinary images without a diagram macro. Keep the specification revision beside each diagram. Never send internal details to a public rendering service. [Atlassian image guidance](https://support.atlassian.com/confluence-cloud/docs/display-files-and-images/) · [PlantUML notation](https://plantuml.com/en/sequence-diagram).

## 01 · From business intent to an agent-ready change

A product decision stays with its owner. The Engineer can return a gap without rewriting business policy.

![From business intent to an agent-ready change](Flow-01.png)

[Open full image](Flow-01.png)

### Editable sequence 01

```plantuml
@startuml
hide footbox
autonumber
participant "Business owner" as p0
participant "BA" as p1
participant "Review / QA" as p2
participant "Engineer / tech owner" as p3
participant "Delivery agent" as p4
p0 -> p1: Intent or existing BRD
p1 -> p2: Check outcome and scope
p2 --> p0: Missing owner or contradictory goal
== 01   READY FOR BA ==
p1 -> p2: Feature, rules and cases
p2 --> p1: Conflicting rule or example
p1 --> p0: Request policy decision
p0 -> p1: Record decision by ID
p2 -> p3: Reviewed feature revision
== 02   FEATURE READY ==
p3 --> p1: Return any newly exposed business decision
p3 -> p2: Plan, units and evidence
p2 --> p3: Gap or stale dependency
== 03   AGENT READY ==
p3 -> p4: Bounded assignment
@enduml
```

## 02 · From one work unit to a merge decision

One unit may close locally. Independent review requires evidence for the complete candidate.

![From one work unit to a merge decision](Flow-02.png)

[Open full image](Flow-02.png)

### Editable sequence 02

```plantuml
@startuml
hide footbox
autonumber
participant "Engineer / tech owner" as p0
participant "Delivery agent" as p1
participant "Protected CI" as p2
participant "Independent QA" as p3
participant "Human reviewer" as p4
p0 -> p1: Scope and action limits
p1 --> p0: Missing input or drift
== 01   WORK UNITS ==
p1 -> p0: Unit proof and checkpoint
p0 -> p1: Next eligible unit
p1 -> p2: Authorised draft PR
p2 --> p1: Bounded repair or stop
== 02   INTEGRATE ==
p2 -> p3: Trusted run artifacts
p0 -> p3: Frozen rules, units and independent challenge cases
p3 --> p0: Failure, stale proof or a missing observation
p3 -> p4: Evidence and residual risk
== 03   REVIEW READY ==
p4 -> p0: Request changes or authorise merge under repository policy
@enduml
```

## Decision points

**When a policy decision changes** the BA revises F1 and records the new authority. The technical owner identifies affected units and descendants. QA repeats the required observations against the new candidate. An old technical workaround cannot silently become policy.

**When a unit fails** preserve the baseline and failed observation, stop its dependants and leave unrelated units eligible only within their own authority. A repair that expands scope returns to engineering review.

**When integration succeeds** the candidate still needs independent evidence review. A prior proof from a different component build is stale. Human reviewers decide merge. Deployment and reconciliation require their own authorised owners.

[Detailed walk-through](../08-examples/PAY-104/README.md) · [Checkpoint recovery](../05-work-decomposition/Checkpoint.md) · [Skill selection](../07-skills/README.md)
