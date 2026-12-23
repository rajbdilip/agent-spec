# PAY-110 · Clarifications

**Enforce account grants on saved payee lists**  
[Case index](README.md) · LAB 2.0.0 · 03 / 14

### Decision record I2 · simulated

The original request remains intact. The owning roles below have settled the listed interpretations for this exercise. Each decision supersedes any contrary informal suggestion in the sources.

| Finding | Decision owner | Agreed interpretation |
|---|---|---|
| I-1 | Access control lead | R1 requires a verified staff session, payee.list and an active PAYEE_READ grant for the same tenant, staff member and account. Supervisors receive no override. R3 returns 403 before lookup for missing general permission. |
| I-2 | Account servicing owner | R2 fixes the decision instant at the start of each protected primary read. Include the UTC start, exclude the end and deny every read beginning after a committed revocation. A null end has no scheduled expiry. |
| I-3 | Account servicing owner and access control lead | R3 gives the same 404 for missing and ungranted accounts and 200 for an authorised empty account. R4 suppresses the list and returns 503 if audit acknowledgement is missing after 200 ms. Count the failure once without retrying. |

**Clarified outcome** · A staff member signs in and opens an account’s saved payees. The directory checks general permission and reads the current account grant and list together. Authorised staff receive the masked list or an empty list. An unavailable account and an ungranted one look the same. A revoked grant takes effect on the next protected read. No data leaves the service before the decision audit is acknowledged.

**Handoff** · The BA may prepare F1. Carry forward the [source ledger](Knowledge-Base.md). Material changes to a decision reopen its rules and dependent checks.

---

Next · [Knowledge Base](Knowledge-Base.md)
