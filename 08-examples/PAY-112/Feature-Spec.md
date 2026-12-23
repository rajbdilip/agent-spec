# PAY-112 · Feature Spec

**Move the receipt service to the approved Spring Boot 3.x baseline**  
[Case index](README.md) · LAB 2.0.0 · 05 / 14

### F1 · Service-owner route · agreed for the exercise

**Owner** · Payments operations and platform owners. The BA maintains F1. [Intent](Business-Intent.md), [source extracts](Knowledge-Base.md), [owner decisions](Clarifications.md) are its versioned inputs. Each R ID is local to PAY-112.

**Current situation** · The current receipt runtime is outside the target exercise baseline.

**Need** · Move the receipt service to the approved Spring Boot baseline without changing who can read receipts. A receipt event may be delivered while the rollout is still in progress.

**Scope and exclusions** · Technical-only update to the receipt service build and compatibility tests. JDK, broker, application logic and database remain fixed.

**Actors and access** · Operations, authorised receipt owner and event consumer. Rights, data constraints and failure decisions follow the applicable rules below.

### Target journey and transitions

Operations prepares a bounded runtime change. An eligible owner retrieves the same receipt. A denied caller learns nothing. Consumers may overlap during replacement and a service failure must be visible to routing.

**State and outcome summary** · Pin candidate → serve traffic alongside old version → verify readiness or roll back.

### Requirements and decision rules

**R1** Adopt the single approved platform version in [T1](Technical-Context.md). The prior version is retained only for comparison, mixed-version rehearsal and controlled rollback. Operations needs a verifiable runtime inventory before retiring that version.

**R2** A customer can still retrieve exactly their own receipt, with the same identifier, currency and amount, after the upgrade. Unknown and inaccessible receipts remain indistinguishable. A service fault must never imply a missing payment.

**R3** Each valid issuance must produce exactly one durable receipt through successful admission or controlled recovery, even with mixed replicas. When storage recovers within the retry budget, redelivery must complete without manual correction. After exhaustion halt rollout, quarantine for operator reconciliation and require an explicit replay decision. No ledger postings or customer notifications originate here.

**R4** Preserve the existing failure and recovery behaviour. The service must signal when it cannot safely serve traffic, recover without losing receipts and remain within the performance limits in [T2](Technical-Checks.md).

### Acceptance and protected behaviour

All expected receipts and authorisations match the baseline. One durable receipt per issuance. Both absolute and relative latency bounds hold.

No entitlement drift, duplicate receipt or loss of service health.

**Harm to prevent** · A runtime change silently accepts an unauthorised read or loses an issuance after acknowledging it.

| Case / rule | Situation and action | Expected outcome | Prohibited result |
|---|---|---|---|
| BV1 / R2 | U1 reads preloaded RC7 on old and new images. | Both return the exact 200 response for SGD 125.00. | Amount conversion, extra field or changed cache directive. |
| BV2 / R2 | Read RC7 as U2 in A, U1 in B and anonymously. Read missing RC8 as U1 in A. | 404, 404, 401, 404 with prescribed codes. | Owner, amount or existence disclosure. |
| BV3 / R3 | Publish E7 twice 10 seconds apart with both images serving. U1 reads after each delivery. | Same RC7 visible within five seconds of each publish. Exactly one receipt. | Duplicate receipt, posting or notification. |
| BV4 / R2 R4 | With RC7 present, interrupt database access for 10 seconds. Call the pod directly during the fault and again after recovery. | 503 UNAVAILABLE during outage, exact original 200 within 15 seconds of restoration. | False 404 or receipt rewrite. |
| BV5 / R1 | After the mixed-version rehearsal, operations inspects every active replica. | Every image digest matches the approved candidate inventory for 3.4.901-lab.2. | Baseline replica still serving. |

[Business checklist B1](Business-Checks.md) is part of this feature revision. It supplies the full seed, observation methods and evidence. Keep the R and BV identifiers intact.

**Decision boundary** · Preserve every existing outcome outside this scope. No other permission, fee, processing deadline or jurisdiction is implied. Technical constraints and dependencies are supplied separately by the TFO. No unresolved material business question remains in this synthetic revision. Payments operations and platform owners owns changes. An independent reviewer records the decision against this exact revision.

---

Guided walkthrough only · [Feature Review](outputs/Feature-Review.md)
