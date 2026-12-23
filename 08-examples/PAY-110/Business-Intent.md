# PAY-110 · Business Intent

**Enforce account grants on saved payee lists**  
[Case index](README.md) · LAB 2.0.0 · 01 / 14

### Request I1 · Account servicing owner

> I need to stop staff from seeing saved payees on accounts they do not service. S1 is assigned to account X, yet the current directory also shows Y’s suppliers. I want staff to see just the lists their assignments allow and auditors to be able to review the decision.

**Observed problem** · General list access alone may expose another account's saved payees.

**People and service** · Staff member with current general and account grants.

**Boundary** · Remediate the staff payee list read, its database predicate and decision audit. The current query scopes by tenant and account only. Keep grant administration, role definitions, identity issuance, payee changes and earlier incident investigation separate.

**Success signal** · Zero payees disclosed across all denied cases, exactly one masked result for S1 on X and zero for S1 on Z. The first protected read after committed revocation must deny access in the same session.

**Outcome to prevent** · A supervisor without an account grant could export a supplier list or infer that a customer account exists. A response returned before the audit is acknowledged could also leave the disclosure untraceable.

Product route. Discover remaining policy details before specifying the solution. No implementation decision is implied.

---

Guided walkthrough only · [Intent Review](outputs/Intent-Review.md)
