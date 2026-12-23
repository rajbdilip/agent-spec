# Map a BRD to business intent

Keep the business requirements document (BRD) as the source of record. A clause map lets the analyst locate the relevant decisions, see omissions and challenge contradictions without retyping the document.

## Build the map

1. Identify the exact revision, owner, approval scope, applicable products and markets, effective dates, annexes and accessible location. A cover-page approval applies only to the scope it actually covers.
2. Read the objective, current state, examples, exceptions and referenced policies together. A restrictive footnote may change an apparently universal requirement. Record any unavailable annex and the decision it prevents.
3. Group clauses by the outcome and the authority that can decide it. Keep a shared policy reference once. Separate independently owned outcomes when each could be accepted or deferred without the other.
4. Preserve whether a statement is an observation, a mandate, a proposal or an unresolved choice. Identify which clauses are outside this change and why. Keep suggested designs available to engineering.
5. Compare the map back to the original. Every material clause needs a destination or an explicit reason for exclusion. Every stated obligation needs a supporting clause or a recorded owner decision.

Use stable locators such as section and table row with the exact version. Page numbers alone become unreliable after reformatting. Where copies are restricted, store only an authorised locator, the minimum safe paraphrase and the role able to verify it.

## Reusable clause map

| Source ID and exact locator | Source meaning and status | Intent field or exclusion | Applicable owner and scope | Question or decision affected |
| --- | --- | --- | --- | --- |
| [Document, revision, section, row] | [Short extract or labelled paraphrase] | [Outcome, measure, boundary, constraint or reason excluded] | [Decision role, product, market] | [Stable Q ID, dependency or resolution] |

## Worked mapping · A disputed cut-off

The following extract is fictional. A scheduled-payments owner provides BRD SCH-7 revision 3 for retail SGD transfers in Singapore. Only the main text and Appendix A are available. The analyst records these clauses against intent INT-SCH-7 r1.

| Source and clause | Relevant text or labelled summary | Destination | Effect on analysis |
| --- | --- | --- | --- |
| S1 · SCH-7 r3 §1 | Payers need to stop a future transfer before the bank releases it. | Actor and outcome | Scheduled-payments owner decides the cancellation boundary. |
| S2 · §2 table 1 | Retail SGD only. Branch instructions and international payments are excluded. | Scope | Do not apply this request to other channels or products. |
| S3 · §4.2 | Accept requests received before 09:00 Singapore time on execution day. | Timing | Q1 excludes 09:00:00 under this reading. |
| S4 · Appendix A case 8 | A cancellation received at 09:00:00 on execution day succeeds. | Disputed example | Q1 includes that instant under this reading. |
| S5 · §5 | A cancelled payment must never be sent for execution. | Protected outcome | Compare cancellation decisions with the release register. |
| S6 · §6 | The project suggests a mobile countdown. | Engineering or channel proposal | This does not establish which clock decides receipt. |
| S7 · §7 | Follow the release calendar in Operations Annex C. | Missing dependency | Q2 blocks holiday examples until the calendar owner supplies the applicable revision. |

**Q1 for the scheduled-payments owner** · For an unreleased transfer, does an authoritative receipt at exactly 09:00:00 qualify? S3 implies refusal and S4 implies acceptance. Confirm the deciding clock, precision and approved boundary. A countdown on the device cannot resolve this conflict.

**Q2 for the calendar owner** · Which edition and market row of Annex C govern a scheduled date that falls on a non-processing day? The analyst can continue with the ordinary-day journey while holding the affected examples.

**Intake result** · Advisory **READY FOR BA**. S1, S2 and S5 establish the goal, boundary and harm. The analyst records Q1 and Q2 as **BA TO RESOLVE**. Neither reading of Q1 has been selected. An absent outcome owner or incompatible objectives with no authority to resolve them would require **HOLD**.

## Keep the map current

If the owner later clarifies Q1, append the dated decision and authority to the ledger. Preserve both source rows and identify which interpretation was superseded. Revise the intent and flag the affected feature rules and boundary examples. Recheck any changed scope or annex under [Verification](Verification.md). Leave the original BRD intact.
