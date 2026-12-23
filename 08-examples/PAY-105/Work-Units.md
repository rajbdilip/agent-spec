# PAY-105 · Work Units

**Validate an SGD beneficiary before saving**  
[Case index](README.md) · LAB 2.0.0 · 09 / 14

### Decomposition D1 · M

This change involves a bounded component change with interacting cases. Dependencies govern sequencing. Concurrent analysis is possible only for independent inputs. Edits sharing files, a schema, test namespace or deployment state must be serialised. Work on isolated components can start against frozen contracts. A test involving a later component is staged as a fixture now and repeated after integration.

| ID | Lead or stream | Delivery target | Depends on |
|---|---|---|---|
| WU-01 | Service Engineer | Define the public comparison and input rules | Entry |
| WU-02 | Service Engineer | Enforce permission and a shared minute allowance | WU-01 |
| WU-03 | Service Engineer | Translate live directory comparisons | WU-01, WU-02 |
| WU-04 | Service Engineer | Check disclosures and isolate comparison from saving | WU-02, WU-03 |

**Scope inherited by each unit** · [Technical context T1](Technical-Context.md), [Feature Spec F1](Feature-Spec.md) and [patterns](../../04-agent-spec/Patterns.md). In beneficiaries-api@lab-v1 the Beneficiaries API team owns api/beneficiaries.yaml, src/main/java/bank/beneficiaries/validation/ and matching src/test/ packages. Existing authentication, shared quota, directory and restricted audit facilities support the new route. Preserve save and read behaviour, the directory protocol, persistence and all publisher configuration.

**Exit rule** · Exercise only. During an authorised run, show the unit’s named observable change and record each listed assertion in the [business](Business-Checks.md) and [technical](Technical-Checks.md) checklists. Keep expected baseline failures separate. An isolated result never closes an outstanding integration check. Store run, base, head, dependency digests, selected checks and redacted proof at the checkpoint. Revalidate them on restart.


### WU-01 · Define the public comparison and input rules

**Owner and prerequisites** · Service Engineer. Entry. Rules R1, R2, R3.

**Input and boundary** · Apply PayeeCheck@2 §3, HTTP@1 and JAVA-CLEAN@1 in api/beneficiaries.yaml, the validation input and domain packages, and contract tests.

**Work and exit** · Specify the three-string request, two result bodies, code-only errors and no-store responses. Reject duplicate fields and invalid characters before canonicalisation. Keep leading zeroes and significant punctuation in the comparison request.

**Proof** · BV1, BV2, TV2. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if the parser silently accepts duplicate keys. Resume with an adapter test that rejects duplicates and dispatches only the two valid boundary names in TV2.

### WU-02 · Enforce permission and a shared minute allowance

**Owner and prerequisites** · Service Engineer. WU-01. Rules R1, R4, R5.

**Input and boundary** · Use the R4 allowance, HTTP@1 and JAVA-CLEAN@1 in the validation entry point and its shared-store integration tests.

**Work and exit** · Check identity and permission before counting. Apply the existing atomic tenant and subject bucket before parsing. In TV4 admit the malformed attempt first at the frozen store instant, then release all 24 valid calls across two pods. Verify 19 admitted, five limited, then one admitted in the next minute.

**Proof** · TV1, TV4, TV5. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if only process-local counters or application clocks are available. Resume with an observed shared store boundary, isolated tenant buckets and a no-dispatch outage result.

### WU-03 · Translate live directory comparisons

**Owner and prerequisites** · Service Engineer. WU-01, WU-02. Rules R1, R2, R3, R4.

**Input and boundary** · Use DirectoryCompare@1 §5, JAVA-CLEAN@1 and HTTP@1 in the validation use case, existing directory adapter binding and programmable stub tests.

**Work and exit** · Call once per eligible request and enforce a total deadline of 350 ms including connection setup. Collapse four completed negatives to one public body. Treat late, malformed and transport failures as unavailable. Retain no result between requests.

**Proof** · BV1, BV2, BV3, BV4, TV3. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if the client conflates transport 404 with ABSENT or retries automatically. Resume with distinct stub observations at 349 and 350 ms and five dispatches in TV3.

### WU-04 · Check disclosures and isolate comparison from saving

**Owner and prerequisites** · Service Engineer. WU-02, WU-03. Rules R1, R3, R4, R5.

**Input and boundary** · Use PayeeCheck@2, R5, HTTP@1 and JAVA-CLEAN@1 in validation audit integration and the matching HTTP and repository tests.

**Work and exit** · Record one restricted access audit per attempt, expose no request body to diagnostic sinks and keep business repositories and publishers untouched. Compare all four negative bodies and content headers and rerun the unchanged save and read contracts.

**Proof** · BV3, BV5, TV5, TV6. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop on an unobservable sink or a raw or uppercased canary hit. Resume after the observer detects a controlled marker, the candidate scan is clean and unchanged business counts are available.

### Combined exit

After the last dependency, run every B1 and T2 row on one candidate or named version tuple and record independent QA. The individual assertions above define the minimum local focus. The final run supersedes none of the preserved failures. Use the [checkpoint form](../../05-work-decomposition/Checkpoint.md).

---

Next · [Business Checks](Business-Checks.md)
