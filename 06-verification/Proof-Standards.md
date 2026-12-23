# Verification contracts by risk

The author defines the expected assertion and a reliable independent observation before execution. The Engineer binds repository operations. QA adds independent challenges. Use [the checklist](Verification.md) and [the candidate record](Evidence.md) together. Counts below are synthetic examples. They are specific to each cited exercise.

| Proof type | Minimum falsifiable condition | How to challenge a false success | Preserve |
|---|---|---|---|
| Business correctness | Actual actor, starting state, action, exact result and forbidden outcome by a stated point | Show the correct status while retaining the wrong amount | Independent business record and rendered response |
| Negative path | Invalid or forbidden action fails in the required order without effects | Try another tenant with a genuine resource reference | Response comparison, storage and outbound counts |
| Boundary | Observe immediately below, exactly at and above the threshold in stated units | Use a second clock, a fractional amount, or an earlier proof timestamp | Authoritative clock and decision trace |
| Concurrency | A prescribed order or invariant holds across overlapping operations | Pause after both checks and release two attempts together | Barrier, both results, committed join and orphan scan |
| Resilience | Distinguish refusal, accepted and uncertain results across interruption | Drop acknowledgement after the durable commit, then restart | Before and after observations and stable operation identity |
| Data integrity | Key sets, record contents and balances match at one watermark | Remove one entry and add another of the same amount | Row differences and totals by account, currency and date |
| Security | Current principal has the precise resource entitlement | Revoke permission after loading a list and replay with a cached reference | Denial, absence of leaked values and canary scan |
| Integration | Agreed version combinations yield the same required outcome | Pair a new consumer with an old provider and suppress an optional field | Exact build tuple and every tested matrix cell |
| Performance | Match the workload and bound correctness, errors and latency together | Optimise by skipping sparse requests or starving writes | Seed, traffic, resource limits, raw distribution and result IDs |
| Regression | The agreed invariant is stable outside the requested delta | Compare a different endpoint that shares the altered mapper | Baseline and candidate with the minimal allowed diff |
| Architecture | Change stays within approved boundaries | Introduce a forbidden dependency into an isolated test fixture | Dependency report and the failing control |
| Operational recovery | An authorised operator can contain harm without erasing evidence | Simulate disablement during a committed but unacknowledged change | Recovery timeline and reconciliation state |

## Three detailed applications

### Money movement · PAY-117

Validate a single posting and a separately authorised reversal with an independently calculated set of signed movements. Confirm journal identity and both account histories. A final global sum of zero can hide a transfer to the wrong account. Try substituting another account while preserving the debit and credit totals. The check must fail. See [the full ledger data](../08-examples/PAY-117/Business-Checks.md) and [technical probes](../08-examples/PAY-117/Technical-Checks.md).

### Channel state · PAY-116

Interrupt the device after the bank has accepted the reviewed instruction. Restore under the same identity and separately under a different identity. Check the number and kind of network requests and the visible outcome, including the intermediate unknown state. A replayed POST is a failure even if a downstream guard prevents a second transfer. See [the recovery contract](../08-examples/PAY-116/Agent-Spec.md).

### Integration · PAY-118

Induce a loss after database commit before the queue acknowledgment. Count investigation records using the return reference while observing each physical delivery independently. A successful-looking empty queue cannot distinguish committed work from a discarded notice. Challenge a conflict and compare the reason, restricted review record and original case. See [the delivery controls](../08-examples/PAY-118/Technical-Checks.md).

## Judge the observer

1. Freeze the business facts and expected results before showing the reviewer generated tests. Use separate fixture ownership for high-risk effects.
2. Confirm the observer detects a known positive, then a controlled failure where the screen still looks correct. An error setting up the faulty fixture does not count as detection.
3. Compare expected, selected, executed, skipped and failed check counts. Inspect the contents of each result. Do not infer coverage from process exit alone.
4. Treat an unavailable environment as BLOCKED, a selection of zero as NOT RUN, a different candidate as STALE and an observed violation as FAIL. Log every reason even if one already blocks review. Repetition must retain prior failures.
5. Require the final protected integration outcome on the actual combination. Check any untested window, operational dependency and omitted proof. Visible checks guide the author. Independent QA can vary identities, clocks and faults without letting the author edit the oracle.
