# Seven procedures, two everyday drafting paths

Keep the full folder tree available in a read-only context. Refer to the precise SKILL.md by path and supply the listed inputs. Native skill discovery is optional. Where a client copies only a skill folder, also supply the referenced templates and reviewed procedures. Use normal file reads or an approved knowledge connector. There is no custom runner or network dependency for the supplied examples.

| Order | Procedure | User and decision |
|---|---|---|
| Optional | [business-intent-capture-skill](business-intent-capture-skill/SKILL.md) | Sponsor or BA converts unstructured input into a draft. Does not sign for business |
| 1 | [business-intent-verification-skill](business-intent-verification-skill/SKILL.md) | BA checks if investigation can begin. Gaps classified by who must decide them |
| 2 | [feature-spec-generation-skill](feature-spec-generation-skill/SKILL.md) | BA uses intent and approved KB to produce a single Feature Spec with business checks |
| 3 | [feature-spec-verification-skill](feature-spec-verification-skill/SKILL.md) | Independent peer or QA challenges behaviour against actual sources before technical handoff |
| 4 | [agent-spec-generation-skill](agent-spec-generation-skill/SKILL.md) | Engineer or TFO combines frozen behaviour, technical decisions and work decomposition |
| 5 | [agent-spec-verification-skill](agent-spec-verification-skill/SKILL.md) | Independent Engineer or QA tests the plan, dependencies and required observers |
| After delivery | [delivery-evidence-review-skill](delivery-evidence-review-skill/SKILL.md) | QA assesses candidate-specific observations and reports a human review decision |

## Optional local checks

The [four verification scripts](Verification-scripts.md) supplement intake, feature, agent plan and evidence review. They are independent of the client. Use a trusted checkout only where local execution is allowed. Explain findings against the source. If the files, environment or format do not support the check, continue with the manual procedure and disclose the limitation. Each check is advisory. The same independent decisions apply either way.

## Composition

**BA session** · Start at 2. It uses 1 on the supplied intent and 3 on the draft. In a client without skill invocation, explicitly read the indicated instructions in sequence in the same author context. Apply the checks, keep a change record and make at most one supported correction pass before handing gaps to a person. An existing full BRD can be submitted directly.

**Engineering session** · Start at 4. It rechecks the reviewed feature revision through 3, drafts the plan and applies 5 as an advisory challenge. Use the relevant language and domain profiles only when they apply to the chosen paths. Keep repository guidance distinct from the business facts.

**Independent decisions** · The intake decision remains READY FOR BA or HOLD. Embedded feature and agent checks are advisory. They can return HOLD or ADVISORY PASS. A generator cannot award itself FEATURE READY or AGENT READY. Where the workflow requires independent review, open the verifier on the current revision plus original authorities and reviewed decisions. Do not supply the author's desired verdict or private test answers. A fresh session reduces conversational influence but does not create access separation.

**Existing work** · Start at 1, 3 or 5 to review an existing document. There is no need to regenerate a valid document to get a verdict. A validator can identify missing controls without altering the source. Use the QA procedure only once there is actual implementation evidence.

## Where the kit stops

These procedures prepare and challenge specifications and review evidence. Actual execution belongs to the authorised delivery environment. It controls local edits, build and integration checks, any draft PR and the limits on follow-up. Keep independent assessment separate and leave merge decisions with the authorised human reviewer.

Metadata follows the [Agent Skills file convention](https://agentskills.io/specification). These are portable instructions. Review exact versions and confirm access in each approved client before use. Never assume metadata bypasses tool limits.
