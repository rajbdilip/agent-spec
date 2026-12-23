# PAY-110 · Intent Review

**Enforce account grants on saved payee lists**  
[Case index](../README.md) · LAB 2.0.0 · 02 / 14

**READY FOR BA · analysis only**. I1 identifies the sponsor, actor and intended change. A supervisor without an account grant could export a supplier list or infer that a customer account exists. A response returned before the audit is acknowledged could also leave the disclosure untraceable. The following questions require a decision before FEATURE READY.

| Finding | Question for analysis | Consequence of guessing | Owner |
|---|---|---|---|
| I-1 | Can supervisors or staff with a general permission read every account in the tenant? | Permission to open the directory and entitlement to a specific customer’s payees represent separate decisions. A role override would reopen the reported exposure. | Access control lead |
| I-2 | When does a revoked or expiring grant stop working for an existing session? | A grant cached at login can survive revocation. Comparing only dates could also allow a read at the exact end of a grant. | Account servicing owner |
| I-3 | What may the caller see when the account is inaccessible or the audit does not respond? | An empty list could imply a real customer with no payees. Treating an audit timeout as success would release data before the decision is confirmed. | Account servicing owner and access control lead |

**Disposition** · BA TO RESOLVE. Start with I-1. Recover the applicable source revision and take any disputed wording back to Account servicing owner. If this authority or product scope cannot be confirmed, HOLD. The decisions in the next record are additional inputs to this exercise.

---

Next · [Clarifications](../Clarifications.md)
