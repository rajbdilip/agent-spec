# PAY-115 · Sample PR

**Rename or remove a saved beneficiary on iOS**  
[Case index](../README.md) · LAB 2.0.0 · 14 / 14

### Draft PR · Rename or remove a saved beneficiary on iOS

**Summary** · Review how the confirmation sheet binds the masked record to its revision, how a late write is ignored and how a viewer loses manager actions. Ask mobile QA to inspect the large-text and VoiceOver journey and the service owner to confirm that disabling management preserves read-only access on installed builds.

**Change boundary** · The iOS team owns ios-address-book@lab-v1. Its read-only list uses row position, which cannot identify a record through refresh. Limit changes to the List, Editor and Network paths under App/Beneficiaries/ and the two beneficiary test targets. Reuse the session and background cover. Keep service authorization, schedules and payment history outside the client patch.

**Business decision** · In the two-Rent exercise each confirmed, eligible edit must affect exactly one selected record. Require zero writes on cancellation, zero removals of a scheduled beneficiary, zero replays on timeout and zero old management actions after a session change.

**Evidence requested** · Attach [E1](../Expected-Evidence.md) with current results for 7 business and 6 technical cases, before/after reproduction, independent control and protected integration. Include reviewed base, head and candidate tuple. A screenshot or passing summary alone cannot establish this.

**Review challenge** · The final list in TV3 correctly shows Studio 2 at revision 5, but the state history includes Name saved at 3 seconds. Block the PR. The deadline expired at 2 seconds. The refresh must preserve the unconfirmed warning.

**Release and recovery** · Enable the existing management capability for ten lab managers after QA reviews VoiceOver and denial traces. One wrong deletion, data leak or replay disables management at the service and pauses distribution. Verify read-only lists and denied writes on installed builds. Reconcile affected revisions with the service owner. Never recreate a removed beneficiary automatically. A client leak requires a corrected build even after writes stop. The product owner decides whether to reopen management.

**Status** · Illustrative draft only. HOLD pending actual evidence, reconciliation of any discrepancy and a human review decision. No branch, pull request or application run exists for this example.

---

[Return to the library](../../README.md)
