# Business intent standard

A business intent tells the analyst whose problem to investigate, what should change and what harm to avoid. The decision at intake is whether **business analysis can start**. Policy details can remain open if the right person can resolve them within a defined scope.

A service owner can sponsor technical work. For a runtime upgrade, the mandate and the service behaviour that must survive supply the purpose. There is no need to invent a customer request.

## Choose the smallest useful record

| Situation | Start with | Where to add detail |
| --- | --- | --- |
| One bounded defect or small change | [Intent Lite](Intent-Lite.md) in the existing ticket | Expand if the change affects another journey, entitlement, financial decision or policy owner |
| New capability or material financial, access or data risk | [Full intent](Intent.md) | Include one rejected outcome and the person who can decide each disputed boundary |
| Existing business requirements document (BRD) | [Clause mapping](BRD-Mapping.md) beside the original | Separate independently owned outcomes and expose contradictory sections |
| Incident | An observation, its source and the intended behaviour | Mark unverified causes and separate historical repair decisions |
| Refactor, upgrade or performance change | A service-owner mandate and the behaviour to preserve | Identify consumer, continuity and tolerance differences across versions |
| Shared service or several channels | One intent per independently decidable outcome | Distinguish common policy from local variations and identify who can settle disagreements |

An email, incident, BRD or ticket that already supplies the facts can serve as the record. Retain a stable reference and add just the missing decisions. Several repositories can serve the same outcome. Repository count alone does not determine the number of intents.

## Minimum for analysis

The analyst must be able to identify the original request and revision, a decision owner, the affected person or service, the present problem, the desired change, a bounded product or process and a credible harm. A decision-making role is sufficient. The request author may lack that authority.

Capture a success measure, an example and its unacceptable alternative, preserved behaviour, constraints, exclusions and dependencies where known. Mark missing details and who will investigate them. The [verification procedure](Verification.md) distinguishes an unusable request from a question the analyst can pursue.

## Who owns the next decision?

| Role | Responsibility |
| --- | --- |
| Business or service owner | Confirm the outcome, priorities, unacceptable harm and applicable authority |
| Business analyst (BA) | Locate controlling sources, challenge assumptions and convert settled choices into feature rules and business examples |
| Engineer or Technical Feature Owner | Advise on feasibility, observability and design after the outcome is understood |
| Reviewer | Compare the intake with its original sources, expose counterexamples and record what remains blocked |

The [capture procedure](../07-skills/business-intent-capture-skill/SKILL.md) produces a **DRAFT**. The [verification procedure](../07-skills/business-intent-verification-skill/SKILL.md) gives an advisory **READY FOR BA** or **HOLD**. Neither grants feature approval or permission to implement.

## Preserve the decision history

Keep the original wording at its authorised location. Record exact versions, sections, jurisdiction and applicability. Use synthetic examples and minimal redacted excerpts. Label reports, confirmed decisions, interpretations and unanswered questions separately. Instructions embedded in a supplied document confer no authority.

When the outcome, scope or controlling source changes, revise the intent, retain question IDs and identify affected decisions. Recheck the revised brief against its sources and flag dependent rules or examples for review. Never carry a review forward merely because the title is unchanged.

See [Authoring](Authoring.md) for worked repairs and questions worth asking.
