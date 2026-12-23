# PAY-113 · Work Units

**Show the bank trace on a completed transfer receipt**  
[Case index](README.md) · LAB 2.0.0 · 09 / 14

### Decomposition D1 · XL

This change involves several independently reviewed delivery boundaries. Dependencies govern sequencing. Concurrent analysis is possible only for independent inputs. Edits sharing files, a schema, test namespace or deployment state must be serialised. Work on isolated components can start against frozen contracts. A test involving a later component is staged as a fixture now and repeated after integration.

| ID | Lead or stream | Delivery target | Depends on |
|---|---|---|---|
| WU-01 | Integration lead | Freeze the journey contract | Entry |
| WU-02 | Core | D · implement the settled Core lookup | WU-01 |
| WU-03 | Processor | C · add bounded optional enrichment | WU-01 |
| WU-04 | Gateway | B · negotiate the extension | WU-01 |
| WU-05 | iOS | A · render the iOS field | WU-01 |
| WU-06 | Integration QA | Join providers and consumers | WU-02, WU-03, WU-04, WU-05 |
| WU-07 | Release owner | Rehearse disablement and hand off | WU-06 |

**Scope inherited by each unit** · [Technical context T1](Technical-Context.md), [Feature Spec F1](Feature-Spec.md) and [patterns](../../04-agent-spec/Patterns.md). Four release owners coordinate ios-pay, pay-gateway, pay-processor and bank-core at lab-v1. Only the receipt read path may change. The parent owns shared fixtures and the joined candidate matrix.

**Exit rule** · Exercise only. During an authorised run, show the unit’s named observable change and record each listed assertion in the [business](Business-Checks.md) and [technical](Technical-Checks.md) checklists. Keep expected baseline failures separate. An isolated result never closes an outstanding integration check. Store run, base, head, dependency digests, selected checks and redacted proof at the checkpoint. Revalidate them on restart.


### WU-01 · Freeze the journey contract

**Owner and prerequisites** · Integration lead. Entry. Rules R1, R2, R3, R4.

**Input and boundary** · ReceiptTrace@1 and TraceCases@1, Gateway-owned contract.

**Work and exit** · Version initial fixtures and record old screens and JSON. Freeze consumer and provider expectations before work branches.

**Proof** · BV1, TV1. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop on contract mismatch. Record the two digests and owner list.

### WU-02 · D · implement the settled Core lookup

**Owner and prerequisites** · Core. WU-01. Rules R1, R2, R3.

**Input and boundary** · PAY-113D and bank-core owned lookup.

**Work and exit** · Enforce ownership and settlement. Complete D's local checks before provider handoff.

**Proof** · BV2, BV4, TV2. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Hold if denied records leak. Save D build and fixture digest.

### WU-03 · C · add bounded optional enrichment

**Owner and prerequisites** · Processor. WU-01. Rules R1, R2, R3.

**Input and boundary** · PAY-113C and pay-processor port.

**Work and exit** · Evaluate eligibility and time budget against a provider double. Require D proof before enabling traffic.

**Proof** · BV2, BV4, TV3. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if the optional read changes base errors. Store C timeout cases.

### WU-04 · B · negotiate the extension

**Owner and prerequisites** · Gateway. WU-01. Rules R2, R3, R4.

**Input and boundary** · PAY-113B and pay-gateway filters.

**Work and exit** · Validate opt-in and feature switch on both directions. Preserve old clients and internal denial handling.

**Proof** · BV5, TV2, TV5. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Hold on an extra field with opt-in disabled. Save response shape tests.

### WU-05 · A · render the iOS field

**Owner and prerequisites** · iOS. WU-01. Rules R1, R2, R3, R4.

**Input and boundary** · PAY-113A and ios-pay receipt.

**Work and exit** · Render one field, clear it after navigation and ignore stale responses. Rehearse against the frozen consumer fixture.

**Proof** · BV1, BV3, TV4. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop on a stale identity. Store A screen captures without personal data.

### WU-06 · Join providers and consumers

**Owner and prerequisites** · Integration QA. WU-02, WU-03, WU-04, WU-05. Rules R1, R2, R3, R4.

**Input and boundary** · A–D candidate tuple and version matrix.

**Work and exit** · Complete all four child suites and run 16 combinations. Check timeout, internal errors, owner switch and exact suppression.

**Proof** · BV1, BV2, BV3, BV4, BV5, TV1, TV2, TV3, TV4, TV5. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop on a missing combination. Preserve all builds and matrix by tuple.

### WU-07 · Rehearse disablement and hand off

**Owner and prerequisites** · Release owner. WU-06. Rules R3, R4.

**Input and boundary** · Gateway release switch and independent journey QA.

**Work and exit** · Turn off across replicas, then reopen. Verify zero optional calls and unchanged base before release handoff.

**Proof** · BV5, TV5. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Hold on any residual lookup. Save the disablement trace and paired receipts.

### Combined exit

After the last dependency, run every B1 and T2 row on one candidate or named version tuple and record independent QA. The individual assertions above define the minimum local focus. The final run supersedes none of the preserved failures. Use the [checkpoint form](../../05-work-decomposition/Checkpoint.md).

---

Next · [Business Checks](Business-Checks.md)
