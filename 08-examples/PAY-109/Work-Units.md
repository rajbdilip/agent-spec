# PAY-109 · Work Units

**Extract transfer amount validation without changing decisions**  
[Case index](README.md) · LAB 2.0.0 · 09 / 14

### Decomposition D1 · S

This change involves a small behaviour change or extraction with a regression boundary. Dependencies govern sequencing. Concurrent analysis is possible only for independent inputs. Edits sharing files, a schema, test namespace or deployment state must be serialised. Work on isolated components can start against frozen contracts. A test involving a later component is staged as a fixture now and repeated after integration.

| ID | Lead or stream | Delivery target | Depends on |
|---|---|---|---|
| WU-01 | Service Engineer | Freeze both channel contracts before extraction | Entry |
| WU-02 | Service Engineer | Extract exact amount decisions and move preview | WU-01 |
| WU-03 | Service Engineer | Switch assisted service and prove parity | WU-02 |

**Scope inherited by each unit** · [Technical context T1](Technical-Context.md), [Feature Spec F1](Feature-Spec.md) and [patterns](../../04-agent-spec/Patterns.md). At transfer-checks@lab-v1 the transfers team owns application/preview/ and application/adviser/ below src/main/java/bank/transfers/. Both currently check amounts inline. Put the common decision in domain/amount/ under that root and tests in src/test/java/bank/transfers/. Keep binding, access checks, audits, public mappings and transfer submission outside the shared rule.

**Exit rule** · Exercise only. During an authorised run, show the unit’s named observable change and record each listed assertion in the [business](Business-Checks.md) and [technical](Technical-Checks.md) checklists. Keep expected baseline failures separate. An isolated result never closes an outstanding integration check. Store run, base, head, dependency digests, selected checks and redacted proof at the checkpoint. Revalidate them on restart.


### WU-01 · Freeze both channel contracts before extraction

**Owner and prerequisites** · Service Engineer. Entry. Rules R1, R2, R3, R4.

**Input and boundary** · Use AMOUNT-CHECKS@7 §§2 and 4 and HTTP@1 in src/test/java/bank/transfers/ and the existing HTTP harness.

**Work and exit** · Cross both routes with five currency forms and 18 amount forms. Record all 180 baseline status and canonical body pairs. Compare each with a separately maintained rule table and capture authentication, binding and side-effect controls.

**Proof** · BV1, BV2, BV3, BV4, BV5, TV1, TV3. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if even one baseline decision conflicts with the independent table. Resume only after the product owner resolves the discrepancy and QA freezes a complete, attributable corpus.

### WU-02 · Extract exact amount decisions and move preview

**Owner and prerequisites** · Service Engineer. WU-01. Rules R1, R2, R3, R4.

**Input and boundary** · Apply JAVA-CLEAN@1 to domain/amount/ and application/preview/ under the transfers root with AMOUNT-CHECKS@7 §2. Keep HTTP@1 mapping at the retail edge.

**Work and exit** · Implement a pure nullable-string rule with ordered failures and exact integer minor units. Switch retail preview first. Check the length boundary and compare against the unchanged adviser path and frozen corpus.

**Proof** · BV1, BV2, BV3, BV4, TV1, TV2, TV3. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop on a changed retail status, key or reason. Resume with the original retail envelope restored and the length-18 and length-19 pair distinguished.

### WU-03 · Switch assisted service and prove parity

**Owner and prerequisites** · Service Engineer. WU-02. Rules R1, R2, R3, R4.

**Input and boundary** · Use AMOUNT-CHECKS@7 §4, JAVA-CLEAN@1 and HTTP@1 in application/adviser/ and the transfers tests. Inspect both call sites.

**Work and exit** · Replace the remaining duplicate with the shared rule. Keep adviser error translation separate. Replay both channels, exercise 100 concurrent validations and verify two injected failures remain 500. Inspect dependencies and audit and database deltas.

**Proof** · BV1, BV2, BV3, BV4, BV5, TV1, TV2, TV3, TV4, TV5. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop on a second validator, shared mutable scale or successful exception fallback. Resume with one rule, both callers and the complete per-case comparison ready for QA.

### Combined exit

After the last dependency, run every B1 and T2 row on one candidate or named version tuple and record independent QA. The individual assertions above define the minimum local focus. The final run supersedes none of the preserved failures. Use the [checkpoint form](../../05-work-decomposition/Checkpoint.md).

---

Next · [Business Checks](Business-Checks.md)
