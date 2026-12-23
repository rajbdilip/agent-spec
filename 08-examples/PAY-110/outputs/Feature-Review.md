# PAY-110 · Feature Review

**Enforce account grants on saved payee lists**  
[Case index](../README.md) · LAB 2.0.0 · 06 / 14

### Worked peer review of F1

**Prior wording, rejected** · Cache the staff member’s allowed accounts for the duration of the session.

**Counterexample** · QA opens X as S1, commits a revocation from a separate connection and refreshes without signing out. A cached allowed-account list would still display PX.

**Correction applied** · R2 and R3 require a fresh protected read for each request. BV5 expects 200 before revocation and 404 after its commit in the same session.

| Check | Disposition and basis |
|---|---|
| F1 · sources | I1, I2 and K1 reconciled for the exercise. The controlling role is Account servicing owner. |
| F2 · actor and scope | Staff member with current general and account grants. Remediate the staff payee list read, its database predicate and decision audit. The current query scopes by tenant and account only. Keep grant administration, role definitions, identity issuance, payee changes and earlier incident investigation separate. |
| F3 · rules | Verify account access → record the decision → release permitted data or fail closed. |
| F4 · adverse journey | No data release on dependency failure, even after an earlier allowed read. |
| F5 · proof | Zero payees disclosed across all denied cases, exactly one masked result for S1 on X and zero for S1 on Z. The first protected read after committed revocation must deny access in the same session. |
| F6 · decision | F1 reflects the scoped exercise decisions in I2. The TFO owns technical dependencies. |

| Rule | Worked acceptance cases |
|---|---|
| R1 | BV1, BV2, BV3 |
| R2 | BV4, BV5 |
| R3 | BV1, BV2, BV5 |
| R4 | BV6 |

**FEATURE READY · LAB**. This is a worked example of the expected assessment after correction, not a human endorsement or an implementation grant. Recheck from the original inputs in independent trials.

---

Next · [Technical Context](../Technical-Context.md)
