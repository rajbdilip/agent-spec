# Verify intake before business analysis

**Question for review** · Can a business analyst investigate a coherent request with a legitimate decision owner, bounded scope and identifiable harm?

Review the original alongside the proposed intent. Treat a previous review as evidence about its own revision. Recheck the current revision even when the earlier result was positive.

## Read in this order

1. **Identity and authority** · Locate the primary request, revision, author, owner and affected actor or service. Record the supporting phrase or clause. Distinguish a person reporting an incident from the role authorised to decide the outcome.
2. **Meaning and boundary** · Describe the current problem, desired result, product or process, exclusions and protected behaviour. Give two plausible readings if they lead to different outcomes.
3. **Evidence** · List sources inspected and missing. Compare applicability by market, product, date and role. Mark contradictory evidence separately from an absent source. Do not assume that the newest accessible page controls.
4. **Challenge** · Construct the most harmful credible counterexample. Test the given example, failure recovery, dependency and measure against it. For money or access, ask who could lose funds or see someone else's information. For an upgrade, identify which behaviour must remain equivalent.
5. **Disposition** · Classify each gap and name its owner, the exact extract or answer needed and the decision that must wait. Check urgency and any deadline against its stated authority.

## Classify without overblocking

| Class | When to use it | Effect |
| --- | --- | --- |
| **STOP ANALYSIS** | Unusable primary request, missing decision authority, unclear actor or objective, unbounded scope, no identifiable risk, or competing goals without an accountable arbiter | **HOLD**. Preserve supported facts and ask the smallest question that could restore a legitimate investigation. |
| **BA TO RESOLVE** | The goal is clear but a threshold, example, market detail, policy interpretation, evidence source or measure remains open | Analysis can proceed. Keep affected rules and acceptance decisions blocked until resolved. |
| **ENGINEERING** | An implementation choice such as locking, query shape or framework wiring can be made without changing business meaning | Route to engineering. If the choice changes who is paid or what is disclosed, reopen the business question. |

Return advisory **READY FOR BA** only when the minimum facts in the [standard](Standard.md) are present and there is no STOP ANALYSIS finding. Include outstanding findings even then. **HOLD** does not erase usable evidence. No intake outcome confers feature approval or execution authority.

## Copyable review record

**Subject** · [Intent ID and revision, review date, reviewer role and scope]

**Evidence** · [Primary and supporting sources checked with clauses, inaccessible extracts and reported observations]

**Verdict and reason** · [READY FOR BA or HOLD, identifying the owner, actor, outcome, boundary and harm or the missing element]

| Finding | Class | Evidence | Counterexample | Owner | Question and source needed | Decision blocked |
| --- | --- | --- | --- | --- | --- | --- |
| I1 | [Class] | [Clause or gap] | [Concrete failure] | [Role] | [Choice and consequence] | [Specific decision] |

**Next step** · [Highest-harm question first, remaining unknowns, responsible role and prior findings resolved or still open]

**Authority** · This advisory review grants no feature approval or execution rights.

## Worked review · One sentence, two revisions

All records below are fictional. A reviewer receives INT-RETRY r1 with S1, a support note whose entire request is “Add retries after timeout.” It gives no product or decision authority. A retry might recover a receipt or submit money twice.

**r1 verdict · HOLD**. Finding I1 is STOP ANALYSIS. Ask the reporting team to identify the affected service, deciding role and intended effect. A reporter can locate that authority without becoming the approver.

At r2, S2 is a dated statement from the domestic remittance owner covering immediate retail SGD transfers. A payer who loses confirmation should recover the original receipt while remaining able to make a deliberate second transfer. A duplicate debit is unacceptable. The retry policy and operations examples remain unavailable.

| Finding | Class | Evidence | Counterexample | Owner | Question and source needed | Decision blocked |
| --- | --- | --- | --- | --- | --- | --- |
| I2 | BA TO RESOLVE | S2 distinguishes retry and new payment. Identity policy missing. | Two intentional SGD 125.00 transfers to B7 look alike. | Remittance owner | Which facts identify a retry across devices? Retrieve the applicable retry clause. | When an attempt is a new submission |
| I3 | ENGINEERING | S1 suggests a retry mechanism. | Two workers could act on one request. | Service engineer | Which existing delivery guarantee covers concurrent attempts? Inspect the service contract. | Technical design only |

**r2 verdict · READY FOR BA**. S2 resolves I1. Keep I2 and I3 open. The BA may examine the policy and operations examples. No rule about retention, automated resubmission or a storage mechanism has been agreed.

On any correction, preserve finding IDs and record the supporting change. Recheck the full affected intent against the original and flag stale downstream assumptions. Use the [intake review procedure](../07-skills/business-intent-verification-skill/SKILL.md) for an assisted review.
