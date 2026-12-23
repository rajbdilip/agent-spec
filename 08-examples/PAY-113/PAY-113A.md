# PAY-113A · Display the bank reference in the iOS receipt

## 1. Decision record

Revision `r1`. Client enhancement with high privacy risk from stale responses after a session change. The mobile payments product owner owns copy and eligibility, the iOS lead owns implementation and an independent mobile QA engineer accepts the UI and privacy evidence.

**LAB exercise**. Simulated sign-offs only. No actual access to code, devices or accounts. Baseline `ios-pay@lab-v1`. The applicable terms of `ReceiptSupport@1`, `ReceiptTrace@1` and `TraceCases@1` appear below. [Parent PAY-113 r1](Agent-Spec.md) owns the joined release with [Gateway B](PAY-113B.md), [Processor C](PAY-113C.md) and [Core D](PAY-113D.md). Follow [Lab rules](../../06-verification/Delivery.md) and [Patterns](../../04-agent-spec/Patterns.md). Scope ends at the English iOS detail screen. Leave other channels, exported receipts, payment submission and local storage unchanged.

## 2. Business contract

**R1** When the signed-in sender opens a completed FAST payment in SGD with a valid bank trace, retain the payment ID and amount. Directly below the amount show one row labelled “Bank reference” with the full returned value. It is read-only. Provide no copy or share action.

**R2** Omit the entire row for any other rail, currency or state or for an absent, null, malformed or non-string trace. No message, placeholder or reserved space. Preserve a usable original receipt on an older server or when the feature is suppressed.

**R3** Never show the previous receipt during navigation, logout, account switch, error or retry. An unowned or mismatched receipt must reveal no data. A new open always fetches again. A late result from a prior open cannot replace the current screen.

**R4** Make the row equally readable with VoiceOver and the largest accessibility text size. Do not persist the value, include it in analytics, logs or exports, or make another network call to obtain it.

## 3. Engineer plan

Apply `IOS@1` and `HTTP@1`. The existing `Payments/Receipt/Network/` fetches receipt JSON, `Payments/Receipt/Detail/` renders a fixed set of rows and `Payments/Receipt/Session/` receives invalidation events. Extend this feature only. Reuse the authenticated, non-caching session. Add a single `Receipt-Detail: bank-trace-v1` to each `GET /v1/payments/P700/receipt`, with the selected payment substituted. Keep the existing 2 s timeout, explicit user retry and no automatic retries. Do not send any sender ID.

**ReceiptTrace@1.** A valid 200 base for sender U7 is the following object with `bankTrace` removed. The enriched form is shown in full.

```json
{"paymentId":"P700","status":"COMPLETED","rail":"FAST","currency":"SGD","amountMinor":2500,"bankTrace":"FT0000000700"}
```

Require an exact selected ID and valid existing base fields. Decode the optional value independently. Accept only a whole string of uppercase FT and ten ASCII digits. Do not trim, coerce, localize or truncate. Check the three exact eligibility values above locally. An otherwise valid base survives a bad optional value. Existing 401 returns to sign-in, 403 or 404 shows “Receipt unavailable”, 503 or timeout shows “Unable to load receipt” with Retry. Malformed base or wrong ID follows the 404 display without data. Retain existing no-store transport and privacy masking when backgrounded.

Clear the model synchronously on selection, logout or session change. Cancel superseded work and accept completion only for the latest open generation, matching payment and session. Apply this to success and error, even when another login opens the same ID. A displayed receipt is a snapshot until closed or refreshed. The row wraps without ellipsis. Expose one accessibility element in reading order after amount with the exact label and unmodified string value.

**TraceCases@1.** Inject a fresh session, empty screen, empty sinks and zero request counts for each trial. The second sender U8 owns P800, SGD 31.00 with FT0000000800. Both otherwise match the sample. The lab response stub returns 200 after 30 ms with no-store unless a row overrides it. U8 requesting P700 receives empty 404. Gateway B may suppress enrichment for any open.

## 4. Business verification

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| BV1 / R1 | U7 opens P700, closes and opens again | Each open shows P700, SGD 25.00, then one Bank reference FT0000000700 | Duplicate, missing zeroes or action button | Assert visible row order and values on both trees, `detail.json` |
| BV2 / R2 | Return base only, then independently inject null, number 700, empty string, lowercase prefix, trailing space or non-ASCII digit | Seven original receipts without extra spacing | Warning, placeholder or failed decode of base | Compare each row list and bounds to the approved baseline, `optional.json` |
| BV3 / R2 | Send full sample with one variant at a time, PENDING, FAILED, GIRO or USD | All four display only base data | Trace in visual or accessibility tree | Assert zero label and value matches, `filter.json` |
| BV4 / R3 | Open U7 receipt, log out, sign in U8, open P700 then P800 | Blank data on logout, Receipt unavailable, then U8 value alone | U7 value in any later frame | Observe model emissions and rendered screens from logout, `switch.json` |
| BV5 / R1, R4 | View sample at largest accessibility size on 320-point portrait viewport and scroll with VoiceOver | Entire value readable, one labelled element after amount | Clipping, overlap or second announcement element | Record frame containment and accessibility traversal, `accessibility.json` |

## 5. Technical verification

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| TV1 / R1, R2, R4 | Open twice with B returning enriched then base | Two GETs, one canonical header each, final model has no trace | Identity header, third request or cached fallback | Assert transport journal and final model, `negotiation.json` |
| TV2 / R3 | Start P700 at 0 ms, invalidate session at 5, open U8 P800 at 10, force first success at 100 despite cancellation | Only P800 completes visibly at 40 ms. Repeat with late 503 | Old success or error reaching current screen | Compare ordered state emissions through 2 s, `late.json` |
| TV3 / R3 | Reopen same P700 at 5 ms, receive base at 35, first enriched response at 80 | Only one loaded state, no trace | Selection by ID alone | Assert generation and model history, `generation.json` |
| TV4 / R3 | Inject 401, 403, 404, 503, no response for 2 s, wrong 200 ID and missing amount separately | Sign-in once, unavailable four times, retry screen twice | Data under errors or automatic retry | Assert seven routes and seven requests, `failures.json` |
| TV5 / R4 | Open, background, close, cold-launch and attempt offline reopen | Masked background, no retained detail, offline error | Trace in storage, logs, metrics, crash breadcrumbs or export | Scan test sinks and compare export to base, `sinks.json` |

## 6. Execution and evidence

Bind every row to the receipt XCTest and XCUITest targets under `PaymentsTests/Receipt/` and `PaymentsUITests/Receipt/`. Reuse session stubs and navigation tests. Add a cancellation-resistant transport double, state recorder and independently authored accessibility expectations. Characterize base rendering, then demonstrate BV1 fails before editing. Verify TV2 detects deliberately accepted stale callbacks. Match B's frozen fixture digests, replay against both B builds and run the complete receipt regression set. Hand QA a PR evidence digest with app build, simulator, fixture hashes, redacted trees and counts. Stop for a changed fixture, real network access, privacy leak or a negative control that stays green.

## 7. Rollout and handoff

Require B's disabled-path and mixed-version checks before distributing the candidate to lab testers. With the switch off expect ten of ten base-only opens, then ten of ten correct enabled opens. One stale value, crash or role violation blocks expansion. Disable B, verify ten fresh base receipts and pause app distribution. Existing installations cannot be recalled. A client defect may need a replacement build. No stored data needs reversal. Mobile QA and the product owner review accessibility and session isolation before joining the parent release.


## 8. Parent binding and local work

This is WU-05 of the [joined plan D1](Work-Units.md) under [A1](Agent-Spec.md). Use the local R, BV and TV identifiers in this file prefixed with PAY-113A in the evidence store. Their numbers have local meaning. Parent IDs refer separately to [F1](Feature-Spec.md) and the joined journey. Start only against the frozen WU-01 contract. The local owner runs all local checks above and supplies the build digest, scope, cases and recovery state. A missing proof, mismatched digest or failed invariant stops handoff. Preserve the original evidence and recheck the base before resuming. Parent WU-06 requires all four scoped results plus the independent matrix. No execution grant.
