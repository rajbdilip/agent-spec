# PAY-115 · Technical Context

**Rename or remove a saved beneficiary on iOS**  
[Case index](README.md) · LAB 2.0.0 · 07 / 14

### T1 · engineering facts and limits

Revision `r1`. High-risk client enhancement. Two saved beneficiaries can have the same nickname. A stale selection can remove the wrong destination. The retail payments product owner decides permitted changes, the iOS lead owns implementation and independent mobile QA owns acceptance.

**LAB exercise**. Simulated sign-offs only. No actual repository, device or account access. Use independent `ios-address-book@lab-v1`, [Lab rules](../../06-verification/Delivery.md) and [Patterns](../../04-agent-spec/Patterns.md). The applicable terms of `PayeeCare@3` and `SavedRecipients@2` appear below. Extend the English saved-beneficiaries screen. Exclude adding beneficiaries, changing bank details, initiating payments, editing schedules and server changes.

**Baseline and scope** · The iOS team owns ios-address-book@lab-v1. Its read-only list uses row position, which cannot identify a record through refresh. Limit changes to the List, Editor and Network paths under App/Beneficiaries/ and the two beneficiary test targets. Reuse the session and background cover. Keep service authorization, schedules and payment history outside the client patch.

**Size** · M because this is a bounded component change with interacting cases. Risk is assessed separately from size.

### Architecture, interfaces, data and failure handling

Use `IOS@1` and `HTTP@1`. The read-only SwiftUI list currently keys selection by row position. The iOS team owns `App/Beneficiaries/{List,Editor,Network}/`, `AppTests/Beneficiaries/` and `AppUITests/Beneficiaries/`. Map responses at the network boundary. Use the existing authenticated no-store session and background cover. Disable automatic retries, redirects and credential replay on writes. Set a two-second deadline per request.

`SavedRecipients@2` defines GET `/v2/accounts/{account}/beneficiaries`. Require 200, matching account, boolean canManage and a complete array of distinct IDs with valid nicknames, bank codes, four ASCII digits and positive integer revisions as illustrated in the shared verification fixture. Invalid data, read timeout or other read failure clears rows and offers “Unable to load” with Retry for GET only. Any 401 clears and routes to sign-in. Any 403 or 404 clears and shows “Beneficiaries unavailable”.

Bind selection to account, record ID and revision. Append `/{id}` to the collection path. Send PATCH with only the trimmed nickname as JSON, e.g. `{"nickname":"Studio 2"}`, or bodyless DELETE. Both use the strong `If-Match` tag of the displayed revision. The server rechecks rights and revision atomically. A missing tag fails with 428 before any write. A 204 confirms one committed revision increment or removal. A 412 means stale revision with no change. Clear the list and refresh once on either 204 or 412. DELETE 409 means scheduled use, no change, dismiss sheet and retain list. Except for access errors, other write results including timeout follow R4 uncertainty with one GET. Preserve the R4 notice through refresh unless access is lost. Never infer success from a read.

Serialize user actions and completions on the UI actor. Disable edits during a write or refresh. Expire each request on completion, timeout or cancellation. Ignore late data and errors unless the session generation, account, screen instance and request still match. Purge state on exit and identity change. Suppress names, identifiers and endings in diagnostics and app storage.

### Harness and delivery boundary

Bind rows to existing XCTest and XCUITest targets. Characterize viewer access and expose the missing BV2 action first. Add a versioned server double, delayed completions and an independent server journal. Remove the revision check from the client request in a control build. The contract stub rejects a missing tag and TV2 must fail. Repeat BV4–BV6 against the protected test service. Supply QA with build, device and fixture versions, redacted row digests and schedule deltas. Stop for missing preconditions, an unobservable write or stale data.

**Test context** · [Business fixtures](Business-Checks.md) apply alongside [technical fixtures](Technical-Checks.md). [Shared operations](../../06-verification/Delivery.md) bind the named checks to the lab. Do not infer access to a real application.

---

Next · [Agent Spec](Agent-Spec.md)
