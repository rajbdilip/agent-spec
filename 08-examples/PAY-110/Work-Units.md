# PAY-110 · Work Units

**Enforce account grants on saved payee lists**  
[Case index](README.md) · LAB 2.0.0 · 09 / 14

### Decomposition D1 · M

This change involves a bounded component change with interacting cases. Dependencies govern sequencing. Concurrent analysis is possible only for independent inputs. Edits sharing files, a schema, test namespace or deployment state must be serialised. Work on isolated components can start against frozen contracts. A test involving a later component is staged as a fixture now and repeated after integration.

| ID | Lead or stream | Delivery target | Depends on |
|---|---|---|---|
| WU-01 | Service Engineer | Reproduce the exposure and bind trusted identity | Entry |
| WU-02 | Service Engineer | Constrain each list read by current account grant | WU-01 |
| WU-03 | Service Engineer | Gate response release on the decision audit | WU-02 |
| WU-04 | Service Engineer | Challenge denial and disclosure across the complete path | WU-02, WU-03 |

**Scope inherited by each unit** · [Technical context T1](Technical-Context.md), [Feature Spec F1](Feature-Spec.md) and [patterns](../../04-agent-spec/Patterns.md). In payee-directory@lab-v1 the directory team owns src/main/java/bank/directory/payees/ and src/test/java/bank/directory/payees/. The current tenant-and-account query omits the staff grant. Reuse the verified session, MariaDB primary, reference tokenisation and audit sink. Keep identities, role or grant administration, payee tables and audit policy outside the edit.

**Exit rule** · Exercise only. During an authorised run, show the unit’s named observable change and record each listed assertion in the [business](Business-Checks.md) and [technical](Technical-Checks.md) checklists. Keep expected baseline failures separate. An isolated result never closes an outstanding integration check. Store run, base, head, dependency digests, selected checks and redacted proof at the checkpoint. Revalidate them on restart.


### WU-01 · Reproduce the exposure and bind trusted identity

**Owner and prerequisites** · Service Engineer. Entry. Rules R1, R3.

**Input and boundary** · Use PAYEE-ACCESS@5 §2, HTTP@1 and JAVA-CLEAN@1 in the payees entry point and its authentication tests.

**Work and exit** · Freeze the denied-account matrix and capture the existing S1 on Y defect. Bind tenant and staff only from the verified session. Check general permission before any account lookup. Exercise anonymous, missing-permission and spoofed-header requests.

**Proof** · BV2, TV1. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if staff identity can come from request headers. Resume with a verified principal binding and separate counts for pre-query denials and calls reaching the grant query.

### WU-02 · Constrain each list read by current account grant

**Owner and prerequisites** · Service Engineer. WU-01. Rules R1, R2, R3.

**Input and boundary** · Apply SQL-CHANGE@1 and JAVA-CLEAN@1 to the owned MariaDB read adapter and integration tests using PAYEE-ACCESS@5 §2.

**Work and exit** · Anchor a single primary statement on the tenant account, require a matching active read grant by existence and outer join payees by tenant and account. Keep an authorised empty account distinct from absence. Verify statement time, duplicate grants and revocation from another committed session.

**Proof** · BV1, BV2, BV3, BV4, BV5, TV1, TV2. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if the adapter reuses a prior transaction snapshot or routes to a replica. Resume with a primary statement trace, observed commit barrier and exact inclusive and exclusive boundary outcomes.

### WU-03 · Gate response release on the decision audit

**Owner and prerequisites** · Service Engineer. WU-02. Rules R1, R3, R4.

**Input and boundary** · Follow PAYEE-ACCESS@5 §6, HTTP@1 and JAVA-CLEAN@1 in payee response mapping, audit integration and fault tests.

**Work and exit** · Conceal denied and absent accounts with identical 404 responses. Handle query timeout or failure as unavailable. Attempt one opaque decision audit and withhold all prepared data if acknowledgement fails. Verify the counter and no-store headers.

**Proof** · BV2, BV6, TV3, TV4, TV5. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if response bytes are released before acknowledgement or a lost receipt causes a retry. Resume with a transport capture through 201 ms, one attempt and one failure increment.

### WU-04 · Challenge denial and disclosure across the complete path

**Owner and prerequisites** · Service Engineer. WU-02, WU-03. Rules R1, R2, R3, R4.

**Input and boundary** · Use PAYEE-ACCESS@5 §§2 and 6, HTTP@1 and SQL-CHANGE@1 in the existing payee HTTP and MariaDB verification packages.

**Work and exit** · Join trusted identity, grant evaluation and audit observations by synthetic request. Repeat supervisor denial and same-session revocation cases, scan telemetry using markers and compare read-only snapshots. Retain only sanitised counts and opaque evidence.

**Proof** · BV2, BV3, BV5, BV6, TV1, TV4, TV5. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if the missing-staff predicate control passes or a sink cannot be inspected. Resume with a detectable supervisor leak in the control and a complete candidate comparison for security QA.

### Combined exit

After the last dependency, run every B1 and T2 row on one candidate or named version tuple and record independent QA. The individual assertions above define the minimum local focus. The final run supersedes none of the preserved failures. Use the [checkpoint form](../../05-work-decomposition/Checkpoint.md).

---

Next · [Business Checks](Business-Checks.md)
