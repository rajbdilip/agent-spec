# PAY-103 · Work Units

**Filter payment history by debit or credit**  
[Case index](README.md) · LAB 2.0.0 · 09 / 14

### Decomposition D1 · S

This change involves a small behaviour change or extraction with a regression boundary. Dependencies govern sequencing. Concurrent analysis is possible only for independent inputs. Edits sharing files, a schema, test namespace or deployment state must be serialised. Work on isolated components can start against frozen contracts. A test involving a later component is staged as a fixture now and repeated after integration.

| ID | Lead or stream | Delivery target | Depends on |
|---|---|---|---|
| WU-01 | Service Engineer | Bind a single optional direction | Entry |
| WU-02 | Service Engineer | Read the scoped count and ordered rows together | WU-01 |
| WU-03 | Service Engineer | Reconcile booking effects and inspect query plans | WU-02 |

**Scope inherited by each unit** · [Technical context T1](Technical-Context.md), [Feature Spec F1](Feature-Spec.md) and [patterns](../../04-agent-spec/Patterns.md). The history team owns payment-history@lab-v1. The existing GET ignores direction and the MariaDB adapter counts and pages separately. Change api/history.yaml, the HTTP, search and MariaDB paths named in the plan, and the corresponding history tests. Keep the existing tenant and account index, access policy and booking writes untouched.

**Exit rule** · Exercise only. During an authorised run, show the unit’s named observable change and record each listed assertion in the [business](Business-Checks.md) and [technical](Technical-Checks.md) checklists. Keep expected baseline failures separate. An isolated result never closes an outstanding integration check. Store run, base, head, dependency digests, selected checks and redacted proof at the checkpoint. Revalidate them on restart.


### WU-01 · Bind a single optional direction

**Owner and prerequisites** · Service Engineer. Entry. Rules R1, R2, R3.

**Input and boundary** · Use ACTIVITY-SEARCH@2 and HTTP@1 in api/history.yaml and the history adapter/in/http/ and application/search/ packages, with their tests.

**Work and exit** · Publish the optional enum and pass it into search. Preserve the raw decoded value count until validation. Check identity, account, paging and then direction, with no entry read on rejection.

**Proof** · BV5, TV1, TV4. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if the HTTP binder loses repeated parameters. Resume with a request capture proving that two identical CREDIT values remain visible.

### WU-02 · Read the scoped count and ordered rows together

**Owner and prerequisites** · Service Engineer. WU-01. Rules R1, R2, R3, R4.

**Input and boundary** · Use ACTIVITY-SEARCH@2, JAVA-CLEAN@1 and SQL-CHANGE@1 for reads in application/search/ and adapter/out/mariadb/ plus the history tests.

**Work and exit** · Pass one typed predicate to count and list within a read-only repeatable-read snapshot. Bind tenant and account in both queries, page only the list, retain the entry ID tie-break and fail the whole response if either query fails.

**Proof** · BV1, BV2, BV3, BV4, TV2, TV3, TV5. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop on nullable or noncanonical directions or separate transaction contexts. Resume after the owner confirms the stored values and a shared snapshot can be observed.

### WU-03 · Reconcile booking effects and inspect query plans

**Owner and prerequisites** · Service Engineer. WU-02. Rules R1, R2, R3, R4.

**Input and boundary** · Use the seven entries in ACTIVITY-SEARCH@2 with SQL-CHANGE@1 and HTTP@1 under src/test/java/bank/history/. Keep migrations and indexes fixed.

**Work and exit** · Add the E08 refresh and foreign-tenant volume cases. Compare filtered and default responses, real engine plans, balance movement and outbox origins against independent fixture records.

**Proof** · BV1, BV3, BV6, TV6. Retain the named artifacts under each case ID in [the evidence register](Expected-Evidence.md). Record local versus joined status separately.

**Stop and checkpoint** · Stop if a plan needs a new index or the E08 origin cannot be isolated. Resume with the four plans and fixture-only deltas available for review.

### Combined exit

After the last dependency, run every B1 and T2 row on one candidate or named version tuple and record independent QA. The individual assertions above define the minimum local focus. The final run supersedes none of the preserved failures. Use the [checkpoint form](../../05-work-decomposition/Checkpoint.md).

---

Next · [Business Checks](Business-Checks.md)
