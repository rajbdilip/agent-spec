# PAY-104 · HOLD

Independent LAB review of Feature-Spec.md F1 and its incorporated Business-Checks.md B1, version 2.0.0. Sources were Business-Intent.md I1, Clarifications.md I2 and Knowledge-Base.md K1 in the same case. Technical-Context.md T1 was consulted for the C1/A1/B1 sample request only. This review evaluates planned evidence. No tests ran.

| Check | Result and evidence |
|---|---|
| F1 Sources | Partial. I1's one-off, zero-on-cancel and no-late-payment objectives map to R1–R5. K1 SchedulePolicy@3 §§2,4 and I2 I-1–I-3 control. Old browser mock@1 is superseded. R2's replay promise lacks an independent owner decision on access changes. |
| F2 Meaning | Pass. F1 scope, actors and R1–R3 cover immediate-only web today, domestic SGD, own account and payee, owner-only access and Later alongside Now. Recurrence, editing, FX and settlement stay outside I1. |
| F3 Decisions | Partial. The boundaries below are decidable. R2 leaves repeat intent and changed permissions unclear. |
| F4 Journeys | Partial. BV5 reaches the tracker, BV4 rejects altered details and BV3 cancels. Now is preserved in prose. R4 permits technical retries without a customer instruction while the result is pending. |
| F5 Proof | Hold. The five cases below leave important forbidden effects undetectable. |
| F6 Ownership | Accept simulated Product, Operations and Payments risk decisions in I2. Retail Remittances must resolve the gaps below. No human approval inferred. |

## Independent decisions

| Singapore bank time or amount | Expected |
|---|---|
| May 1, 2027 at 23:59 | May 1 reject, May 2 and May 31 accept, June 1 reject |
| Cents 0 / 1 / 2 and 999,999 / 1,000,000 / 1,000,001 | Reject / accept / accept and accept / accept / reject at creation |
| Still scheduled under lock at 08:59:59 / 09:00 / 09:00:01 | Cancel / refuse / refuse |
| Eligible at 08:59:59 / 09:00 / 09:59:59 / 10:00 | Wait / submit / submit if outstanding / mark outstanding missed |

## Rule coverage and minimum repairs by harm

1. **Duplicate or late payment.** R4,R5 → BV4 (zero origins), BV5 (tracker). A second transfer can hide behind one working link. Payments risk and QA should count all origins through repeat ticks and expiry, inject failure through 10:00 and verify Missed, review guidance and zero late transfers. Include insufficient funds and a restricted account.
2. **Unsafe retry or disclosure.** R2 → BV2 (confirmation and account snapshot), R3 → BV3 (detail and origin counts). Product should specify lost confirmation, same request versus new instruction, revoked access and safe pending action. QA should check identity, counts and denied non-owner access.
3. **Invalid acceptance or regression.** R1 → BV1 (dates and count), BV2 (approved detail). BA and QA should add amount boundaries, altered approval, zero transfers at creation and an observed Now baseline.

Reopen R2–R5 and BV2–BV5 for affected decisions. Retain BV1's date proof. Extend R1 coverage. No implementation authority follows.
