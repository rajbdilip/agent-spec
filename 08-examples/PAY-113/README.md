# PAY-113 · Show the bank trace on a completed transfer receipt

Product route · XL · 7 work units · 5 business and 5 technical checks. All records are synthetic, including decisions and expected proof. The documents illustrate one assignment. I1 is the request, I2 the decisions, K1 the sources, F1 the feature, A1 the delivery input, D1 the unit plan, B1 and T2 the two test sets and E1 the proof index. Any r-number is the underlying exercise source revision. No live access or test results.

**Risk to investigate** · A stale callback shows one customer's trace to another or a slow optional read breaks access to the original receipt.

Start at [Agent Spec](Agent-Spec.md) for a delivery rehearsal. For the BA walkthrough start at the original request. Check the [dependency map](Work-Units.md) before selecting a unit.

**Scoped delivery specs** · [A iOS](PAY-113A.md) · [B Gateway](PAY-113B.md) · [C Processor](PAY-113C.md) · [D Core](PAY-113D.md)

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
