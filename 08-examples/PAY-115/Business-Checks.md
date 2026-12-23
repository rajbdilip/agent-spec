# PAY-115 · Business Checks

**Rename or remove a saved beneficiary on iOS**  
[Case index](README.md) · LAB 2.0.0 · 10 / 14

### B1 · feature acceptance

**Business objective** · In the two-Rent exercise each confirmed, eligible edit must affect exactly one selected record. Require zero writes on cancellation, zero removals of a scheduled beneficiary, zero replays on timeout and zero old management actions after a session change.

**Observer scope** · Account manager with current rights on the selected account. [F1](Feature-Spec.md) governs the business meaning. Use the named synthetic fixture in [T1](Technical-Context.md) if a precondition is defined there. Start each case from clean state unless its own sequence specifies otherwise.

Use these fixtures for both suites. Start each variant with a blank screen, empty sinks and no requests or mutations. Manager U1 opens A. Its initial GET body is

```json
{"account":"A","canManage":true,"items":[{"id":"B7","nickname":"Rent","bank":"L01","last4":"0012","revision":4},{"id":"B8","nickname":"Rent","bank":"L02","last4":"6210","revision":9}]}
```

IDs match `B[1-9][0-9]*`, banks `L[0-9]{2}` in full. B8 alone backs active schedule S2. U1 also manages empty C. U2 may view A with canManage false. U3 gets 404. Writes without management rights get 403. The server applies each operation after 20 ms and responds immediately unless overridden. For unspecified renames use B7 and Studio 2. Unless varied, DELETE targets B7. Start with zero payment changes. Drain scheduled callbacks between actions unless racing.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| BV1 / R1 R5 | Open A as U2 then C as U1 | Rent L01 •0012 then Rent L02 •6210, followed by empty message on C | Edit actions or stale rows | Compare both screens and accessibility trees in `read-only.json` |
| BV2 / R1 R2 R4 | U1 renames first Rent to `  Studio 2  ` | Name saved, then Studio 2 and Rent. Server revisions 5 and 9 | Change to bank, ending or B8 | Join displayed order to server snapshot in `rename.json` |
| BV3 / R2 | Edit B7. Try spaces only, Rent, two words with a double space, a slash and 25 As, then valid A and cancel | Save disabled five times, four validation errors, enabled once, original list on cancel | Any write | Record button, error and transport history in `validation.json` |
| BV4 / R1 R3 R4 | Cancel removal of B7, then reopen and confirm | Sheet reads Rent L01 •0012. Two rows after cancel, Beneficiary removed and B8 alone after confirmation | More than one DELETE or change to S2 | Compare sheet, final records and schedule snapshot in `remove.json` |
| BV5 / R3 | Confirm removal of B8 | Used by a scheduled payment, both rows and S2 intact | Payment change or success banner | Compare screen and server journal in `scheduled.json` |
| BV6 / R4 | Open B7 removal sheet. Another device renames B7 to Home at revision 5. Confirm removal. Return B8 then B7 on refresh. Open the B7 sheet again manually and cancel it | List changed. Review again, then B8 first, Home second and no active sheet until reselected. Fresh choice binds B7 at revision 5 | Removal or renewed attempt | Check banner, order, fresh sheet identity and one refused DELETE in `conflict.json` |
| BV7 / R5 | Open A as U1 at largest text size on 320-point portrait, traverse B7 and its removal sheet with VoiceOver | Nickname, bank and ending readable in order, Rename, Remove, confirmation and Cancel reachable | Truncation or unlabeled action | Inspect scroll bounds and VoiceOver traversal in `voiceover.txt` |

**Negative observation** · A delayed result from a prior account must not alter the active list. Keep the observer working for the full relevant window before concluding a side effect was absent.

---

Next · [Technical Checks](Technical-Checks.md)
