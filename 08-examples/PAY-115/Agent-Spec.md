# PAY-115 · Agent Spec

**Rename or remove a saved beneficiary on iOS**  
[Case index](README.md) · LAB 2.0.0 · 08 / 14

### A1 · single assignment entry point · M

Revision `r1`. High-risk client enhancement. Two saved beneficiaries can have the same nickname. A stale selection can remove the wrong destination. The retail payments product owner decides permitted changes, the iOS lead owns implementation and independent mobile QA owns acceptance.

**LAB exercise**. Simulated sign-offs only. No actual repository, device or account access. Use independent `ios-address-book@lab-v1`, [Lab rules](../../06-verification/Delivery.md) and [Patterns](../../04-agent-spec/Patterns.md). The applicable terms of `PayeeCare@3` and `SavedRecipients@2` appear below. Extend the English saved-beneficiaries screen. Exclude adding beneficiaries, changing bank details, initiating payments, editing schedules and server changes.

**Goal** · In the two-Rent exercise each confirmed, eligible edit must affect exactly one selected record. Require zero writes on cancellation, zero removals of a scheduled beneficiary, zero replays on timeout and zero old management actions after a session change.

**Authoritative behaviour** · [Feature Spec F1](Feature-Spec.md) and [business checks B1](Business-Checks.md) in this case, fixed to kit 2.0.0. Resolve the named rule, fixture and authority versions before editing. This file and its named annexes comprise A1. Underlying exercise references retain their original identifiers. An inaccessible required source is a hold.

**Scope** · The iOS team owns ios-address-book@lab-v1. Its read-only list uses row position, which cannot identify a record through refresh. Limit changes to the List, Editor and Network paths under App/Beneficiaries/ and the two beneficiary test targets. Reuse the session and background cover. Keep service authorization, schedules and payment history outside the client patch.

**Harm to prevent** · Removing the other Rent because its row moved would leave the customer with the wrong destination. Replaying a stale action could also erase a change made from another device.

### Technical plan

Use `IOS@1` and `HTTP@1`. The read-only SwiftUI list currently keys selection by row position. The iOS team owns `App/Beneficiaries/{List,Editor,Network}/`, `AppTests/Beneficiaries/` and `AppUITests/Beneficiaries/`. Map responses at the network boundary. Use the existing authenticated no-store session and background cover. Disable automatic retries, redirects and credential replay on writes. Set a two-second deadline per request.

`SavedRecipients@2` defines GET `/v2/accounts/{account}/beneficiaries`. Require 200, matching account, boolean canManage and a complete array of distinct IDs with valid nicknames, bank codes, four ASCII digits and positive integer revisions as illustrated in the shared verification fixture. Invalid data, read timeout or other read failure clears rows and offers “Unable to load” with Retry for GET only. Any 401 clears and routes to sign-in. Any 403 or 404 clears and shows “Beneficiaries unavailable”.

Bind selection to account, record ID and revision. Append `/{id}` to the collection path. Send PATCH with only the trimmed nickname as JSON, e.g. `{"nickname":"Studio 2"}`, or bodyless DELETE. Both use the strong `If-Match` tag of the displayed revision. The server rechecks rights and revision atomically. A missing tag fails with 428 before any write. A 204 confirms one committed revision increment or removal. A 412 means stale revision with no change. Clear the list and refresh once on either 204 or 412. DELETE 409 means scheduled use, no change, dismiss sheet and retain list. Except for access errors, other write results including timeout follow R4 uncertainty with one GET. Preserve the R4 notice through refresh unless access is lost. Never infer success from a read.

Serialize user actions and completions on the UI actor. Disable edits during a write or refresh. Expire each request on completion, timeout or cancellation. Ignore late data and errors unless the session generation, account, screen instance and request still match. Purge state on exit and identity change. Suppress names, identifiers and endings in diagnostics and app storage.

### Work assignments and acceptance trace

Read [the work units and dependencies](Work-Units.md). Keep these steps within the confirmed owner and path boundaries. The TFO coordinates the integrated result.

| Rule | Business cases | Technical cases | Units carrying rule |
|---|---|---|---|
| R1 | BV1, BV2, BV4 | TV1, TV4, TV5 | WU-01, WU-02, WU-03, WU-04 |
| R2 | BV2, BV3 | TV1, TV6 | WU-02, WU-03, WU-04 |
| R3 | BV4, BV5 | TV2 | WU-02, WU-03, WU-04 |
| R4 | BV2, BV4, BV6 | TV1, TV2, TV3 | WU-02, WU-03, WU-04 |
| R5 | BV1, BV7 | TV4, TV5, TV6 | WU-01, WU-02, WU-04 |

[Business verification B1](Business-Checks.md) · [technical verification T2](Technical-Checks.md) · [expected artifacts](Expected-Evidence.md). Check the exact expected outputs and forbidden effects in the linked rows.

### Execution limits and proof

Bind rows to existing XCTest and XCUITest targets. Characterize viewer access and expose the missing BV2 action first. Add a versioned server double, delayed completions and an independent server journal. Remove the revision check from the client request in a control build. The contract stub rejects a missing tag and TV2 must fail. Repeat BV4–BV6 against the protected test service. Supply QA with build, device and fixture versions, redacted row digests and schedule deltas. Stop for missing preconditions, an unobservable write or stale data.

**Independent challenge** · In an isolated client build omit the displayed revision tag on DELETE. The server double must return 428 with no removal. TV2 must reject the captured request and BV4 must detect that B7 remains saved.

**Action ceiling** · PLAN ONLY for this lab. Before live use the Engineer must bind the repository instructions, operation registry, exact plan and controlled action grant under [the delivery rules](../../06-verification/Delivery.md). A separately authorised fork, commit, push, draft PR or bounded CI repair never grants merge or deployment. Recheck base, assignment and candidate at each checkpoint.

### Rollout, rollback and handoff

Enable the existing management capability for ten lab managers after QA reviews VoiceOver and denial traces. One wrong deletion, data leak or replay disables management at the service and pauses distribution. Verify read-only lists and denied writes on installed builds. Reconcile affected revisions with the service owner. Never recreate a removed beneficiary automatically. A client leak requires a corrected build even after writes stop. The product owner decides whether to reopen management.

**Definition of done** · Every affected unit has its exit evidence. The exact final candidate passes every B1 and T2 row, applicable build and scan checks, independent QA and protected integration. No unexplained skip, stale approval or unowned residual harm. Write a review summary with current evidence links and a disposition for each remaining risk. An authorised human decides whether to merge.

---

Next · [Work Units](Work-Units.md)
