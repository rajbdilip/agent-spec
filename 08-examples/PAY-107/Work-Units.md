# PAY-107 · Work Units

**Connect domestic transfers to a new clearing network**  
[Case index](README.md) · LAB 2.0.0 · 09 / 14

### Decomposition D1 · L

This change involves separate failure modes and integration decisions. Dependencies govern sequencing. Concurrent analysis is possible only for independent inputs. Edits sharing files, a schema, test namespace or deployment state must be serialised. Work on isolated components can start against frozen contracts. A test involving a later component is staged as a fixture now and repeated after integration.

| ID | Lead or stream | Delivery target | Depends on |
|---|---|---|---|
| WU-01 | Service Engineer | Pin both sides of the RIVER contract | Entry |
| WU-02 | Service Engineer | Make intake durable before acknowledgement | WU-01 |
| WU-03 | Service Engineer | Claim and send the one allowed credit | WU-02 |
| WU-04 | Service Engineer | Resolve ambiguity without resubmission | WU-03 |
| WU-05 | Service Engineer | Deliver one logical terminal result | WU-04 |
| WU-06 | Service Engineer | Reconcile network, bridge and desk evidence | WU-05 |

**Scope inherited by each unit** · [Technical context T1](Technical-Context.md), [Feature Spec F1](Feature-Spec.md) and [patterns](../../04-agent-spec/Patterns.md). clearing-adapters@lab-v1 already supplies an IBM MQ inbox, outbox, restricted cases and TLS support for another rail. Scope the new work to bank/clearing/river, test resources under river, the owned migration tree and disabled deploy/openshift/river bindings. Preserve bridge deduplication, other adapters and credential policy.

**Exit rule** · Exercise only. During an authorised run, show the unit’s named observable change and record each listed assertion in the [business](Business-Checks.md) and [technical](Technical-Checks.md) checklists. Keep expected baseline failures separate. An isolated result never closes an outstanding integration check. Store run, base, head, dependency digests, selected checks and redacted proof at the checkpoint. Revalidate them on restart.


### WU-01 · Pin both sides of the RIVER contract

**Owner and prerequisites** · Service Engineer. Entry. Rules R1, R2, R3, R4.

**Input and boundary** · RiverNetwork@1, PaymentBridge@3 and HTTP@1 in src/test/resources/river/.

**Work and exit** · Record the existing rail baseline. Add independent wire fixtures for exact amounts, leading zeros, provisional decisions, mismatches and final replies with a controlled clock.

**Proof** · BV1, BV2, BV5, TV1. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if the simulator cannot count raw submissions independently. Retain the fixture digest and unsupported rail failure.

### WU-02 · Make intake durable before acknowledgement

**Owner and prerequisites** · Service Engineer. WU-01. Rules R1, R3, R4.

**Input and boundary** · PaymentBridge@3, MQ-BOUNDARY@1 and SQL-CHANGE@1 in the RIVER adapter and owned migration tree.

**Work and exit** · Validate typed fields, commit inbox and READY dispatch together, preserve the first request and quarantine invalid or conflicting bodies. Exercise storage failure and backout.

**Proof** · BV4, TV2, TV6, TV7. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Hold if a get can commit before storage or a collision can replace the first tuple. Save the primary join and dead-letter trace.

### WU-03 · Claim and send the one allowed credit

**Owner and prerequisites** · Service Engineer. WU-02. Rules R1, R2, R3, R4.

**Input and boundary** · RiverNetwork@1, JAVA-CLEAN@1 and HTTP@1 in the RIVER worker and disabled OpenShift bindings.

**Work and exit** · Commit the UNCERTAIN claim before the external call. Preserve exact strings, enforce mutual authentication, disable retries and redirects and ignore responses at the two-second deadline.

**Proof** · BV1, BV4, TV1, TV2, TV3, TV4, TV7. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop on an implicit retry or a missing trust boundary. Save actual request counts and the redacted attempt timeline.

### WU-04 · Resolve ambiguity without resubmission

**Owner and prerequisites** · Service Engineer. WU-03. Rules R1, R2, R3.

**Input and boundary** · RiverNetwork@1, HTTP@1 and SQL-CHANGE@1 in RIVER inquiry and review handling.

**Work and exit** · Persist each lookup slot before use. After restart skip superseded slots. Handle late or inconclusive replies, reject mismatches immediately and leave one unresolved case after exhaustion.

**Proof** · BV3, BV5, TV3, TV4, TV7. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Hold if a stale response can settle a payment or reopen a claimed slot. Preserve the slot ledger and case history.

### WU-05 · Deliver one logical terminal result

**Owner and prerequisites** · Service Engineer. WU-04. Rules R1, R2, R3, R4.

**Input and boundary** · PaymentBridge@3, SQL-CHANGE@1 and MQ-BOUNDARY@1 in the RIVER result adapter.

**Work and exit** · Commit the terminal transition and unique outbox result together. Reuse the same event ID on relay replay and verify the bridge applies one financial outcome.

**Proof** · BV1, BV2, TV4, TV5. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if the bridge lacks event deduplication or if terminal state and event can split. Save event identities and applied counts.

### WU-06 · Reconcile network, bridge and desk evidence

**Owner and prerequisites** · Service Engineer. WU-05. Rules R1, R2, R3, R4.

**Input and boundary** · RiverNetwork@1, PaymentBridge@3 and MQ-BOUNDARY@1 in protected integration and the existing rail regression suite.

**Work and exit** · Challenge the timeout path with an automatic retry, compare held and released amounts against the request journal, and exercise the cutover stop conditions with the adapter disabled by default.

**Proof** · BV1, BV2, BV3, BV4, BV5, TV1, TV2, TV3, TV4, TV5, TV6, TV7. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Hold on any unexplained submission, missing case or repeated bridge effect. Preserve the sanitized reconciliation digest for the candidate.

### Combined exit

After the last dependency, run every B1 and T2 row on one candidate or named version tuple and record independent QA. The individual assertions above define the minimum local focus. The final run supersedes none of the preserved failures. Use the [checkpoint form](../../05-work-decomposition/Checkpoint.md).

---

Next · [Business Checks](Business-Checks.md)
