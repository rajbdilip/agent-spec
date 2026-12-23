# PAY-106 · Build a daily payment limit service from scratch

Product route · XL · 8 work units · 6 business and 7 technical checks. All records are synthetic, including decisions and expected proof. The documents illustrate one assignment. I1 is the request, I2 the decisions, K1 the sources, F1 the feature, A1 the delivery input, D1 the unit plan, B1 and T2 the two test sets and E1 the proof index. Any r-number is the underlying exercise source revision. No live access or test results.

**Risk to investigate** · Two concurrent payments both consume the same allowance, or an uncertain instruction releases capacity too early.

Start at [Agent Spec](Agent-Spec.md) for a delivery rehearsal. For the BA walkthrough start at the original request. Check the [dependency map](Work-Units.md) before selecting a unit.

**Service workstreams** · [Foundation](Foundation.md) · [Policy](Policy.md) · [Reservations](Reservations.md) · [Operations](Operations.md)

## Specification and inputs

| Stage | Material |
|---|---|
| Intake | [Business Intent](Business-Intent.md) · [Clarifications](Clarifications.md) · [Knowledge Base](Knowledge-Base.md) |
| Business agreement | [Feature Spec](Feature-Spec.md) · [Business Checks](Business-Checks.md) |
| Engineering | [Technical Context](Technical-Context.md) · [Agent Spec](Agent-Spec.md) · [Work Units](Work-Units.md) |
| Verification plan | [Technical Checks](Technical-Checks.md) · [Expected Evidence](Expected-Evidence.md) |

## Worked outputs

Open these after making your own assessment. The reviews show example decisions. The sample PR illustrates a handoff with evidence still outstanding.

| Step | Example output |
|---|---|
| 02 | [Intent review](outputs/Intent-Review.md) |
| 06 | [Feature review](outputs/Feature-Review.md) |
| 12 | [Readiness assessment](outputs/Readiness.md) |
| 14 | [Sample pull request](outputs/Sample-PR.md) |

[All scenarios](../README.md) · [Shared exercise rules](../../06-verification/Delivery.md)
