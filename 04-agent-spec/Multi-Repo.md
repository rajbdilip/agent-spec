# One business outcome across several repositories

Use a parent Agent Spec when separate owners can change, approve or release their components independently. The parent names one integration owner and binds the common outcome, contracts and combined proof. Each independently assigned change gets a child with one base, one writer boundary, scoped decisions and local checks. A dependency that stays unchanged needs a verified compatibility binding, usually without a new child.

## Make the decision during technical refinement

The BA establishes who needs the change and which outcomes must hold. The Engineer traces one real call from the actor to the authoritative record and back. The TFO decides where new behaviour is needed, which repository owns it and who can verify the result. Record the split in sections 3–5 of the [full template](Agent-Spec.md).

If one repository, one build and one review can cover the change, use ordinary [work units](../05-work-decomposition/Standard.md). Separate teams may still need a common contract. A new child alone gives another agent no editing rights.

## Parent and child obligations

| Parent owns once | Child must bind locally |
| --- | --- |
| Frozen feature, rules, shared business checks and scope exclusions | Parent revision, inherited R and BV IDs, exact applicable clauses and excluded decisions |
| Interface owner, schema, examples, error semantics, compatibility window and case digest | Consumed or produced version, pinned base, permitted paths, pattern and local exception |
| Dependency graph, single writers for shared files, integration owner and delivery order | Local units, upstream inputs, entry gates, verification operations, checkpoints and stop conditions |
| Combined candidate manifest, mixed-version tests, business journey and independent QA | Candidate and build identities, local proof, contract evidence and residual limits |
| Activation, suppression, rollback order, data handling and release decision | Component-specific fallback and the effect of a prior or newer peer |

Always qualify a local ID by its owner. For example, `Parent r1 / TV1` can mean a compatibility matrix while `Child A r1 / TV1` means a header assertion. Keep a map of which parent rule each local assertion protects. A child can own supporting checks without taking over the parent’s acceptance decision.

## Worked allocation · optional bank reference

In this synthetic exercise, an owner viewing a completed eligible receipt sees a bank reference when available. Legacy clients see the existing receipt. A missing or late reference leaves the base receipt usable. Only the core system knows the authoritative trace. The product owner approves the visible rule. The engineering lead allocates the following changes.

| Child | Scoped change | Local proof and stop condition |
| --- | --- | --- |
| A · iOS | Request the optional field and show one accessible row for the current session and receipt | Force a prior session's success after logout. Stop if any old value is rendered or announced. |
| B · Gateway | Own the approved contract and fixture files, negotiate opt-in, suppress by default and host the journey suite | Prove an older client receives the exact base object. Stop if switch-off still forwards opt-in. |
| C · Processor | Verify current ownership and eligibility before the bounded core lookup | Accept a usable trace at 119 ms, drop it at 120 ms. Stop on a second lookup or wrong payment. |
| D · Core | Read the owned settled trace without changing bookings | Compare access refusals and missing records. Stop on data disclosure or a booking delta. |

**Poor split** · “All four agents should update the contract, make their tests green and open PRs.”

**Workable split** · “B owns the contract and shared cases. At WU-01 freeze the schema and fixture digests with all consumers. Assign A–D disjoint production and local test paths. Each owner checks its boundary against that exact fixture. The integration owner collects the builds and runs the joined journey on the pinned set.”

Child implementations can proceed in parallel against the frozen contract when their writers do not overlap. Release order may still be serial. Do not make C depend on a final B integration result that itself needs C. Separate the upstream fixture decision from the downstream combined proof.

## Identify the candidate that actually ran

Record the ordered set A, B, C, D. For each slot record repository, base, proposed head, tested merge candidate, build digest and child evidence reference. Add parent and child revisions, shared contract and data digests, actual routing, flag state, harness revision, environment, run ID and reviewer. A result lacking one participant's identity cannot establish the combined decision.

Use the shared [evidence record](../06-verification/Evidence.md) for each local check and for every parent assertion. Identify which releases the harness actually reached. A local double can prove optional decoding while the real gateway might strip the field.

### Compatibility exercise

Let 0 mean the approved prior build and 1 the proposed build in A–D order. Prior B and C ignore the optional request. Prior D returns unavailable. Only A1 opts in. Test all 16 combinations with the switch on where supported, using one eligible owned receipt with a valid settled trace.

| Combinations | Count | Expected result per open |
| --- | --- | --- |
| 1111 | 1 | One D lookup, one correct reference, unchanged base fields |
| 1110 | 1 | One D lookup, original receipt only |
| At least one of A, B or C is 0 | 14 | Zero D lookups, original receipt only |

Separately disable B with all new builds. Require zero D calls on subsequent opens. Exercise a denied sender, missing trace, deadline equality, delayed result after sign-out and unavailable base receipt. Verify each state externally. Save both successes and failures with their exact combinations. The matrix can be reduced only when the release owner documents why excluded combinations cannot occur and how that restriction is enforced.

## Release and revalidation

Deploy D, then C, then B disabled, then A after disabled-path verification. Enable one controlled cohort only after the combined proof. Require 100 of 100 eligible probes correct and 100 of 100 denied or ineligible probes free of disclosure. One disclosure, financial write or base regression stops expansion. Disable B on every replica, drain existing requests and prove ten fresh opens produce zero D calls. Revert B, C and D as needed. Existing mobile screens may still show a previously rendered value. The privacy owner assesses any exposure.

If C changes after the matrix, preserve the original run, replace the C identity and [revalidate](Revalidation.md) the new set before any positive handoff. Reconfirm unchanged child results against their exact inputs. Never combine unrelated local passes to claim that the new journey was observed. A human remains responsible for the release decision.
