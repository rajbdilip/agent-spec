# PAY-115 · Work Units

**Rename or remove a saved beneficiary on iOS**  
[Case index](README.md) · LAB 2.0.0 · 09 / 14

### Decomposition D1 · M

This change involves a bounded component change with interacting cases. Dependencies govern sequencing. Concurrent analysis is possible only for independent inputs. Edits sharing files, a schema, test namespace or deployment state must be serialised. Work on isolated components can start against frozen contracts. A test involving a later component is staged as a fixture now and repeated after integration.

| ID | Lead or stream | Delivery target | Depends on |
|---|---|---|---|
| WU-01 | iOS Engineer | Load one account and bind stable selections | Entry |
| WU-02 | iOS Engineer | Serialize conditional changes and resolve uncertainty | WU-01 |
| WU-03 | iOS Engineer | Deliver nickname editing and explicit removal | WU-01, WU-02 |
| WU-04 | Channel QA | Prove accessible management and state isolation | WU-03 |

**Scope inherited by each unit** · [Technical context T1](Technical-Context.md), [Feature Spec F1](Feature-Spec.md) and [patterns](../../04-agent-spec/Patterns.md). The iOS team owns ios-address-book@lab-v1. Its read-only list uses row position, which cannot identify a record through refresh. Limit changes to the List, Editor and Network paths under App/Beneficiaries/ and the two beneficiary test targets. Reuse the session and background cover. Keep service authorization, schedules and payment history outside the client patch.

**Exit rule** · Exercise only. During an authorised run, show the unit’s named observable change and record each listed assertion in the [business](Business-Checks.md) and [technical](Technical-Checks.md) checklists. Keep expected baseline failures separate. An isolated result never closes an outstanding integration check. Store run, base, head, dependency digests, selected checks and redacted proof at the checkpoint. Revalidate them on restart.


### WU-01 · Load one account and bind stable selections

**Owner and prerequisites** · iOS Engineer. Entry. Rules R1, R5.

**Input and boundary** · Apply SavedRecipients@2 with IOS@1 and HTTP@1 to Network and List under App/Beneficiaries/ and their tests.

**Work and exit** · Decode the whole list before rendering, preserve order and key each selection by its account, record ID and revision. Invalidate pending callbacks at account, session or screen changes and hide all manager actions for viewers.

**Proof** · BV1, TV4, TV5. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if account identity or management rights are missing from the service contract. Resume with the matching A and C fixtures and U2's read-only trace.

### WU-02 · Serialize conditional changes and resolve uncertainty

**Owner and prerequisites** · iOS Engineer. WU-01. Rules R1, R2, R3, R4, R5.

**Input and boundary** · Use SavedRecipients@2 §5, IOS@1 and HTTP@1 in App/Beneficiaries/Network/ and List/ plus AppTests/Beneficiaries/.

**Work and exit** · Issue only a nickname patch or bodyless deletion against the reviewed revision. Permit a single outstanding mutation. Keep acknowledgement, stale selection, access loss and uncertainty distinct and invalidate expired callbacks before reloading.

**Proof** · TV1, TV2, TV3, TV4. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop on silent credential retries or absent revision support. Resume after wire capture shows a single attempt and the service rejects missing tags.

### WU-03 · Deliver nickname editing and explicit removal

**Owner and prerequisites** · iOS Engineer. WU-01, WU-02. Rules R1, R2, R3, R4.

**Input and boundary** · Use PayeeCare@3 and IOS@1 in App/Beneficiaries/Editor/ and List/ with the beneficiary UI tests.

**Work and exit** · Validate the trimmed draft and preserve case. Show the selected details again before removal. Map the schedule refusal and stale revision to distinct messages and require fresh selection after a conflict.

**Proof** · BV2, BV3, BV4, BV5, BV6, TV1, TV2. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if the sheet can lose its original selection or a schedule refusal changes S2. Resume with B7 and B8 distinguishable through cancellation, refusal and refresh.

### WU-04 · Prove accessible management and state isolation

**Owner and prerequisites** · Channel QA. WU-03. Rules R1, R2, R3, R4, R5.

**Input and boundary** · Use PayeeCare@3, SavedRecipients@2 and IOS@1 under AppTests/Beneficiaries/ and AppUITests/Beneficiaries/ with the protected service fixture.

**Work and exit** · Compare accessible reading order, account switches, a cold offline reopen and delayed replies against independently observed writes and schedule records. Keep sink captures free of raw customer data.

**Proof** · BV1, BV4, BV5, BV6, BV7, TV3, TV4, TV6. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop on a stale manager action, unobservable write or inaccessible button. Resume with corrected traces for both session changes and a full VoiceOver traversal.

### Combined exit

After the last dependency, run every B1 and T2 row on one candidate or named version tuple and record independent QA. The individual assertions above define the minimum local focus. The final run supersedes none of the preserved failures. Use the [checkpoint form](../../05-work-decomposition/Checkpoint.md).

---

Next · [Business Checks](Business-Checks.md)
