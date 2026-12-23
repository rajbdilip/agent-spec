# PAY-110 · Feature Spec

**Enforce account grants on saved payee lists**  
[Case index](README.md) · LAB 2.0.0 · 05 / 14

### F1 · Product route · agreed for the exercise

**Owner** · Account servicing owner. The BA maintains F1. [Intent](Business-Intent.md), [source extracts](Knowledge-Base.md), [owner decisions](Clarifications.md) are its versioned inputs. Each R ID is local to PAY-110.

**Current situation** · General list access alone may expose another account's saved payees.

**Need** · I need to stop staff from seeing saved payees on accounts they do not service. S1 is assigned to account X, yet the current directory also shows Y’s suppliers. I want staff to see just the lists their assignments allow and auditors to be able to review the decision.

**Scope and exclusions** · Remediate the staff payee list read, its database predicate and decision audit. The current query scopes by tenant and account only. Keep grant administration, role definitions, identity issuance, payee changes and earlier incident investigation separate.

**Actors and access** · Staff member with current general and account grants. Rights, data constraints and failure decisions follow the applicable rules below.

### Target journey and transitions

A staff member signs in and opens an account’s saved payees. The directory checks general permission and reads the current account grant and list together. Authorised staff receive the masked list or an empty list. An unavailable account and an ungranted one look the same. A revoked grant takes effect on the next protected read. No data leaves the service before the decision audit is acknowledged.

**State and outcome summary** · Verify account access → record the decision → release permitted data or fail closed.

### Requirements and decision rules

**R1** Reading payees requires a verified staff session, `payee.list` permission and an active `PAYEE_READ` grant for that same tenant, staff member and account. The general permission alone is insufficient. A supervisor has no implicit override. Derive staff and tenant only from the verified session.

**R2** A grant starts at its inclusive UTC start time. It ends at its exclusive end time or on committed revocation, whichever comes first. A null end means no scheduled expiry. Evaluate once per request at the start of the protected database read. A request starting that read after revocation commits must be denied even with the same session.

**R3** Unauthenticated callers receive 401. Missing general permission yields 403 before account lookup. An absent account and one without an active grant return the same 404. An authorised empty list is a successful result. A technical failure yields 503 without payee data. Never reuse earlier results during an outage.

**R4** Record the decision before releasing data. Keep customer details, session material, raw account identifiers and raw staff identifiers out of logs, metrics, traces and evidence. The listing operation must never alter payees or grants.

At `2026-12-01T00:00:00Z` (T), tenant A has accounts X, Y and Z. X has payee PX labelled “Supplier •12”, Y has PY and Z is empty. Tenant B also has X, with PB. All identifiers are synthetic aliases. S1 in A has the general permission and PAYEE_READ grants on A/X and A/Z from T through the instant before T+1h. S2 in A is a supervisor with general permission and no grants. S3 in A has a grant on A/X but lacks general permission. S4 in B has both rights for B/X. S3 and S4 grants start at T with no end. No other grants exist.

### Acceptance and protected behaviour

Zero payees disclosed across all denied cases, exactly one masked result for S1 on X and zero for S1 on Z. The first protected read after committed revocation must deny access in the same session.

No data release on dependency failure, even after an earlier allowed read.

**Harm to prevent** · A supervisor without an account grant could export a supplier list or infer that a customer account exists. A response returned before the audit is acknowledged could also leave the disclosure untraceable.

| Case / rule | Situation and action | Expected outcome | Prohibited result |
|---|---|---|---|
| BV1 / R1 R3 | At T, S1 opens X and Z. | One masked payee PX for X and an empty list for Z, both 200. | PY, PB or false denial. |
| BV2 / R1 R3 | S1 opens Y and missing W. S2 opens X. | Three identical 404 ACCOUNT_NOT_FOUND bodies. | List, count or supervisor override. |
| BV3 / R1 | S4 opens X, then S1 opens X. | Only PB, then only PX. | Result shared between tenants. |
| BV4 / R2 | S1 opens X at T−1 ms, T, T+1h−1 ms and T+1h. | 404, 200, 200, 404. | Grace beyond expiry. |
| BV5 / R2 R3 | S1 opens X, the fixture revokes the X grant and commits, then S1 refreshes in the same session. | 200 followed by 404. | Reused result after revocation. |
| BV6 / R4 | S1 reads X and Y. An authorised auditor checks the two decisions. | One ALLOW then one DENY, attributable through opaque references. | Labels or session details in either record. |

[Business checklist B1](Business-Checks.md) is part of this feature revision. It supplies the full seed, observation methods and evidence. Keep the R and BV identifiers intact.

**Decision boundary** · Preserve every existing outcome outside this scope. No other permission, fee, processing deadline or jurisdiction is implied. Technical constraints and dependencies are supplied separately by the TFO. No unresolved material business question remains in this synthetic revision. Account servicing owner owns changes. An independent reviewer records the decision against this exact revision.

---

Guided walkthrough only · [Feature Review](outputs/Feature-Review.md)
