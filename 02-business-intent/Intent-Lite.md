# Intent Lite

Use these lines directly in a ticket for one bounded change. Keep a link to the original request. If the scope expands or several policies compete, carry the same ID into the [full form](Intent.md).

## Copy into the request

**[ID] · [Revision] · DRAFT** · [Decision owner, affected actor or service, source and precise locator]

**Problem** · [What happens today, under which trigger? Say whether observed or reported.]

**Outcome and measure** · [What should change and who can tell? Give the target if supplied.]

**Boundary** · [Affected product or step, preserved behaviour, exclusions and critical dependency.]

**Example and harm** · [One synthetic starting state and action, the wanted outcome and a result the owner would reject.]

**Open decision** · [Q ID, alternatives, consequence, owner and source to check. Repeat only as needed.]

**Handoff** · [Review status, evidence inspected or missing, next owner and blocked decision.]

## Worked ticket · Synthetic PAY-101

**INT-101 · r1 · DRAFT** · Retail payments product owner. An entitled payer opens payment detail. Source S1 is the exercise support report at revision 1, incident example P12.

**Problem** · Support reports that detail showed Completed immediately after network acknowledgement. No settlement had been recorded. The report establishes the complaint. Reproduction is outstanding.

**Outcome and measure** · A payer should see that the payment is still processing. Operations wants zero false completions across the approved detail state examples. Compare the displayed status with the settlement record.

**Boundary** · Change payment detail only. Preserve the amount, access restrictions, search, exports and settlement behaviour. The interpretation of network status depends on the payment display policy.

**Example and harm** · The payer opens P12 for SGD 25.00 while settlement is outstanding. Showing Processing meets the request. Calling it Completed could prompt a seller to release goods.

**Open decision** · Q1 asks the product owner whether elapsed time can ever turn an acknowledgement into proof of settlement. A long delay could otherwise cause a false completion. Retrieve PAYMENT-DISPLAY@4 §2 before defining that rule.

**Handoff** · Advisory **READY FOR BA** on S1. The affected journey, owner, intended change and harm are clear. The payments BA must check the outstanding policy clause before agreeing the elapsed-time example. No feature approval or execution authority.

Apply the same [intake checks](Verification.md) to the short form. A small edit can still carry a material risk.
