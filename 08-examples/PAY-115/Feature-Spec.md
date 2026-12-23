# PAY-115 · Feature Spec

**Rename or remove a saved beneficiary on iOS**  
[Case index](README.md) · LAB 2.0.0 · 05 / 14

### F1 · Product route · agreed for the exercise

**Owner** · Retail payments product owner. The BA maintains F1. [Intent](Business-Intent.md), [source extracts](Knowledge-Base.md), [owner decisions](Clarifications.md) are its versioned inputs. Each R ID is local to PAY-115.

**Current situation** · A customer needs to distinguish and manage similarly named saved beneficiaries.

**Need** · I want customers to tidy their saved beneficiaries from the iOS app. A customer with two entries called Rent should be able to rename the one ending 0012 to Studio 2 or remove it when they move. Today they have to leave the app to do either.

**Scope and exclusions** · Extend the read-only English iOS account list with nickname editing and confirmed removal for managers. Keep adding a destination, changing its bank details, scheduling, transfers, service contracts and other channels outside this change.

**Actors and access** · Account manager with current rights on the selected account. Rights, data constraints and failure decisions follow the applicable rules below.

### Target journey and transitions

The manager opens A and distinguishes the two Rent entries by bank and ending. Rename validates the draft before Save. Remove shows a separate confirmation. The service checks rights, revision and any schedule dependency. A confirmed change reloads the list. A stale selection requires a new choice and a lost reply keeps an unconfirmed notice beside the latest read. A viewer can inspect the list without seeing management actions.

**State and outcome summary** · Open list → select by identity → rename or remove → refresh on uncertainty.

### Requirements and decision rules

**R1** Fetch the selected account's saved beneficiaries on every open. Preserve server order. Show nickname, bank and • followed by four ending digits on each row. Keep duplicate nicknames separate. Only a manager may see Rename and Remove. Show “No saved beneficiaries” for an empty list.

**R2** Rename only the selected record. Trim outer ASCII spaces. Accept 1–24 ASCII letters, digits or spaces with single internal spaces. Compare case sensitively. Disable Save for invalid or unchanged names. Show “Use 1 to 24 letters or digits with single spaces” for invalid input. Allow duplicate names. Cancel discards the draft.

**R3** Remove requires a second, explicit “Remove beneficiary” action on a sheet showing the selected nickname, bank and masked ending. Cancel leaves the list unchanged. A beneficiary linked to an active schedule stays saved. Explain “Used by a scheduled payment”. Never cancel payments or rewrite historical records.

**R4** Allow one pending change per screen. Show “Name saved” or “Beneficiary removed” only on confirmed success. Reload the list before enabling another change. If someone else changed the record, show “List changed. Review again” and require a fresh choice. On uncertain outcome show “Change unconfirmed. Check the list”. Never replay a change automatically. A refreshed list describes current state only.

**R5** Clear old content on exit, access loss or identity change. No prior account data may reappear. Keep drafts and rows in memory only. Preserve the full masked description and both permitted actions for VoiceOver and large text.

### Acceptance and protected behaviour

In the two-Rent exercise each confirmed, eligible edit must affect exactly one selected record. Require zero writes on cancellation, zero removals of a scheduled beneficiary, zero replays on timeout and zero old management actions after a session change.

A delayed result from a prior account must not alter the active list.

**Harm to prevent** · Removing the other Rent because its row moved would leave the customer with the wrong destination. Replaying a stale action could also erase a change made from another device.

| Case / rule | Situation and action | Expected outcome | Prohibited result |
|---|---|---|---|
| BV1 / R1 R5 | Open A as U2 then C as U1 | Rent L01 •0012 then Rent L02 •6210, followed by empty message on C | Edit actions or stale rows |
| BV2 / R1 R2 R4 | U1 renames first Rent to `  Studio 2  ` | Name saved, then Studio 2 and Rent. Server revisions 5 and 9 | Change to bank, ending or B8 |
| BV3 / R2 | Edit B7. Try spaces only, Rent, two words with a double space, a slash and 25 As, then valid A and cancel | Save disabled five times, four validation errors, enabled once, original list on cancel | Any write |
| BV4 / R1 R3 R4 | Cancel removal of B7, then reopen and confirm | Sheet reads Rent L01 •0012. Two rows after cancel, Beneficiary removed and B8 alone after confirmation | More than one DELETE or change to S2 |
| BV5 / R3 | Confirm removal of B8 | Used by a scheduled payment, both rows and S2 intact | Payment change or success banner |
| BV6 / R4 | Open B7 removal sheet. Another device renames B7 to Home at revision 5. Confirm removal. Return B8 then B7 on refresh. Open the B7 sheet again manually and cancel it | List changed. Review again, then B8 first, Home second and no active sheet until reselected. Fresh choice binds B7 at revision 5 | Removal or renewed attempt |
| BV7 / R5 | Open A as U1 at largest text size on 320-point portrait, traverse B7 and its removal sheet with VoiceOver | Nickname, bank and ending readable in order, Rename, Remove, confirmation and Cancel reachable | Truncation or unlabeled action |

[Business checklist B1](Business-Checks.md) is part of this feature revision. It supplies the full seed, observation methods and evidence. Keep the R and BV identifiers intact.

**Decision boundary** · Preserve every existing outcome outside this scope. No other permission, fee, processing deadline or jurisdiction is implied. Technical constraints and dependencies are supplied separately by the TFO. No unresolved material business question remains in this synthetic revision. Retail payments product owner owns changes. An independent reviewer records the decision against this exact revision.

---

Guided walkthrough only · [Feature Review](outputs/Feature-Review.md)
