# Divide work by what can be proved

**A work unit is a change or investigation with one accountable owner, clear inputs, an observable exit and a safe stopping point.** It is not automatically a PR, a deployment, a new agent session or an independent production change. One Engineer may complete several units in a single reviewed branch.

[Unit form](Unit.md) · [Recovery record](Checkpoint.md) · [Ten-unit example](../08-examples/PAY-104/Work-Units.md) · [Multi-repo example](../08-examples/PAY-113/Work-Units.md)

## 1. Size the work and assess harm separately

| Proposed size | Starting range | Useful split | Worked case |
|---|---|---|---|
| XS | 1 | Single bounded delta with a failing baseline and regression check | [Status mapping](../08-examples/PAY-101/Work-Units.md) |
| S | 1–3 | Contract, bounded change and preservation | [Search filter](../08-examples/PAY-103/Work-Units.md) |
| M | 3–6 | Several material decisions or interaction tests in one component | [Beneficiary validation](../08-examples/PAY-105/Work-Units.md) |
| L | 5–12 | Multiple failure boundaries, integration and recovery | [Online migration](../08-examples/PAY-108/Work-Units.md) |
| XL | Linked assignments | Multiple owners or independent infrastructure, service and rollout decisions | [New service](../08-examples/PAY-106/README.md) |
| Multiple repos | Parent plus scoped changes | Separate write boundaries, contract versions and joined proof | [Receipt journey](../08-examples/PAY-113/README.md) |

These are pilot defaults. Use the smallest number of units that makes the risk and recovery points visible. An XS access fix can be high risk. Financial, disclosure, migration and irreversible effects warrant an independent test and explicit owner even if the source diff is tiny.

## 2. Construct the graph

1. From the frozen feature enumerate the customer outcomes, harmful counterexamples, touched components and hard decisions. Inherit the exact R and BV IDs and assign new TV and WU identifiers before deciding unit boundaries.
2. Trace the existing call to the final visible or durable effect. Split at ownership changes, a new contract, an independently testable outcome, an expensive experiment, a data transition or a place where interruption could be dangerous. Keep coupled changes in one unit if separating them can violate an invariant. A transaction should not be cut into independently releasable partial writes.
3. Define the smallest realistic proof first. “Build repository layer” is too weak. “Commit receipt, transfer and outbox atomically, with zero persisted rows after an injected failure” can be challenged directly. Specify whether a row is staged, qualified locally or held for integration.
4. Assign each unit one owner, allowed scope and approved pattern. Record dependencies by ID. Move a provider contract ahead of consumers. If a cycle exists, introduce a versioned boundary or join the work under one owner. A new file per class is rarely a meaningful boundary.
5. Verify every ID resolves. Walk from each dependency-free node, removing only satisfied edges. If nodes remain, identify the missing predecessor or cycle. Check for two writers sharing a module, environment, queue, fixture or schema. Serialize those changes even when the graph has no direct edge.
6. Map the rules to assertions and units in both directions. Every BV and TV must have a home. A cross-cutting test may touch several units but runs again on the exact joined candidate. A business requirement with no feasible observer blocks its affected units.
7. Define the aggregate exit. The integrated build, protected tests, independent challenge and evidence map must all refer to the same release candidate. No automatic merge. Store progress separately so the approved assignment stays immutable.

## 3. Select what can start

An input can be an approved interface rather than a finished provider. A mobile team can prepare against an approved stub before Core deploys. That can establish consumer behaviour only. The provider identity and old/new combinations still need independent integration evidence. A preliminary test run may use a controlled double. Do not report its result as a real boundary test.

**Worked schedule** · In PAY-104, WU-01 freezes the API. WU-02 and WU-03 can analyse rules and persistence in parallel. Their changes use one server writer unless isolated ownership is enforced. Creation requires both. Cancellation depends on creation. The worker can be built independently of the web rendering. Check the joined browser/server versions after worker recovery and UI evidence exist. A failure in a shared contract blocks all affected consumer units.

## 4. Progress, outcomes and drift

| State | Required condition | Allowed transition |
|---|---|---|
| Planned | Named requirement, scope, proof and owner | Start when prerequisites, base and action grant are current |
| Active | One writer and a recoverable context | Checkpoint, block, or finish local work |
| Blocked | Missing authority, decision, resource or reproducible observation | Resume only after the owner resolves the cause |
| Locally verified | Unit assertions and proof are complete for the local snapshot | Repeat applicable cases in joined verification |
| Integrated | Required assertions passed on the protected candidate | Independent evidence review |
| Stale | Binding, upstream rule, contract, base or head changed | Recompute impact and repeat affected work |

A failing initial observation is a valid reproduction checkpoint. It is never a passing final test. If an owner changes a rule, stop affected work, preserve observations, update the feature and re-plan affected descendants. A changed target invalidates joined proof until the actual candidate has been retested. A pending result at expiry is handed off. Never infer completion from elapsed time.

## 5. When to split further

If an Engineer cannot name the exit, identify the data owner, reproduce the failure or resume after interruption without guessing, narrow the work or resolve the gap. If several units repeat identical setup and only the final aggregate can ever be observed, combine them and keep the smaller actions as a local checklist. Record the reason without changing feature semantics.
