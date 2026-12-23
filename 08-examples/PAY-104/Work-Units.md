# PAY-104 · Work Units

**Schedule a one-off SGD remittance**  
[Case index](README.md) · LAB 2.0.0 · 09 / 14

### Decomposition D1 · L

This change involves separate failure modes and integration decisions. Dependencies govern sequencing. Concurrent analysis is possible only for independent inputs. Edits sharing files, a schema, test namespace or deployment state must be serialised. Work on isolated components can start against frozen contracts. A test involving a later component is staged as a fixture now and repeated after integration.

| ID | Lead or stream | Delivery target | Depends on |
|---|---|---|---|
| WU-01 | Transfers | Freeze contract and characterise Now | Entry |
| WU-02 | Transfers | Define valid dates, amounts and payee snapshot | WU-01 |
| WU-03 | Transfers | Persist a schedule and its mandate | WU-01 |
| WU-04 | Transfers | Create and replay one instruction | WU-02, WU-03 |
| WU-05 | Transfers | Read and cancel under lock | WU-04 |
| WU-06 | Transfers | Claim due work and recheck eligibility | WU-02, WU-03 |
| WU-07 | Transfers | Prove crash-safe handoff | WU-06 |
| WU-08 | Web | Deliver the web journey | WU-04, WU-05 |
| WU-09 | Joined QA | Prove the joint release | WU-07, WU-08 |
| WU-10 | Joined QA | Assemble independent release evidence | WU-09 |

**Scope inherited by each unit** · [Technical context T1](Technical-Context.md), [Feature Spec F1](Feature-Spec.md) and [patterns](../../04-agent-spec/Patterns.md). transfers@lab-v1 and retail-web@lab-v1 have only immediate transfers. Share the server-owned contract across two PRs. Protect the instant flow, final settlement and authentication controls.

**Exit rule** · Exercise only. During an authorised run, show the unit’s named observable change and record each listed assertion in the [business](Business-Checks.md) and [technical](Technical-Checks.md) checklists. Keep expected baseline failures separate. An isolated result never closes an outstanding integration check. Store run, base, head, dependency digests, selected checks and redacted proof at the checkpoint. Revalidate them on restart.


### WU-01 · Freeze contract and characterise Now

**Owner and prerequisites** · Transfers. Entry. Rules R1, R2, R5.

**Input and boundary** · HTTP@1. Existing transfer API and browser compatibility tests.

**Work and exit** · Pin capabilities and shared API digest. Record the legacy Now path and old client responses.

**Proof** · TV8, BV9. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if old clients reject additive fields. Save the old-old matrix cell.

### WU-02 · Define valid dates, amounts and payee snapshot

**Owner and prerequisites** · Transfers. WU-01. Rules R1, R2.

**Input and boundary** · JAVA-CLEAN@1 schedule domain.

**Work and exit** · Cover Singapore midnight, inclusive day 30 and amount units. Preserve the approved payee version.

**Proof** · BV1, TV1, BV8. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Hold on an unpinned clock. Save the date boundary corpus.

### WU-03 · Persist a schedule and its mandate

**Owner and prerequisites** · Transfers. WU-01. Rules R2, R3.

**Input and boundary** · SQL-CHANGE@1 schedule migration and request registry.

**Work and exit** · Keep one schedule per owner and key with an index supporting due work. Test contention using a persistence fixture before HTTP integration.

**Proof** · TV2. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Block a schema allowing two identities. Save the schema snapshot and race records.

### WU-04 · Create and replay one instruction

**Owner and prerequisites** · Transfers. WU-02, WU-03. Rules R1, R2, R3.

**Input and boundary** · Transfers service creation endpoint and approval port.

**Work and exit** · Persist the accepted mandate and return the original schedule on matching retries. Do not reserve funds.

**Proof** · BV1, BV2, TV1, TV2, BV6, BV8, BV10. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop on a second mandate consumption. Save request and response snapshots.

### WU-05 · Read and cancel under lock

**Owner and prerequisites** · Transfers. WU-04. Rules R2, R3.

**Input and boundary** · Transfers schedule read and cancel endpoints.

**Work and exit** · Resolve rights, repeat cancellation and cutoff under the authoritative clock.

**Proof** · BV3, TV3, BV6, BV10. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Hold if cancellation succeeds at 09:00. Retain the lock timeline.

### WU-06 · Claim due work and recheck eligibility

**Owner and prerequisites** · Transfers. WU-02, WU-03. Rules R4, R5.

**Input and boundary** · Schedule worker and existing admission port.

**Work and exit** · Evaluate once per locked row with the pinned payee and current limits. Distinguish outages from denials and expiry.

**Proof** · BV4, TV5, TV6, BV7. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Hold on a late retry. Save the 09:59:45 and 10:00 observations.

### WU-07 · Prove crash-safe handoff

**Owner and prerequisites** · Transfers. WU-06. Rules R4, R5.

**Input and boundary** · Worker and transfer transaction boundary.

**Work and exit** · Use the schedule origin to protect acceptance. Join status, outbox and audit at commit.

**Proof** · BV5, TV4. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if any orphan remains. Save the writer timeline and event counts.

### WU-08 · Deliver the web journey

**Owner and prerequisites** · Web. WU-04, WU-05. Rules R1, R2, R3, R4, R5.

**Input and boundary** · ANGULAR@1 transfers page and reviewed API client.

**Work and exit** · Expose Later only with capability. Handle cutoff, ambiguous response and logout. Render the submitted tracker link, decline and missed messages using a stub first and both joined builds again.

**Proof** · BV2, BV3, TV7, BV4, BV5, TV6, BV6, BV7, BV9, BV10. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop on stale session data. Keep browser capture and API digest.

### WU-09 · Prove the joint release

**Owner and prerequisites** · Joined QA. WU-07, WU-08. Rules R1, R2, R3, R4, R5.

**Input and boundary** · Both PR candidates against the same contract.

**Work and exit** · Run the joined journey and all browser/server versions. Prove normal, denied, late and interrupted paths.

**Proof** · BV1, BV2, BV3, BV4, BV5, TV4, TV6, TV7, TV8, BV6, BV7, BV8, BV9, BV10. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop on mixed contract digests. Retain the candidate pair and compatibility matrix.

### WU-10 · Assemble independent release evidence

**Owner and prerequisites** · Joined QA. WU-09. Rules R1, R2, R3, R4, R5.

**Input and boundary** · Protected regression, admission observer and both PRs.

**Work and exit** · Reconcile every row with the actual candidate pair, document cutoff and pause owner, and attach results.

**Proof** · BV1, BV2, BV3, BV4, BV5, TV1, TV2, TV3, TV4, TV5, TV6, TV7, TV8, BV6, BV7, BV8, BV9, BV10. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Do not proceed with an untested combination. Record the two heads and latest protected run.

### Combined exit

After the last dependency, run every B1 and T2 row on one candidate or named version tuple and record independent QA. The individual assertions above define the minimum local focus. The final run supersedes none of the preserved failures. Use the [checkpoint form](../../05-work-decomposition/Checkpoint.md).

---

Next · [Business Checks](Business-Checks.md)
