# PAY-112 · Clarifications

**Move the receipt service to the approved Spring Boot 3.x baseline**  
[Case index](README.md) · LAB 2.0.0 · 03 / 14

### Decision record I2 · simulated

The original request remains intact. The owning roles below have settled the listed interpretations for this exercise. Each decision supersedes any contrary informal suggestion in the sources.

| Finding | Decision owner | Agreed interpretation |
|---|---|---|
| I-1 | Platform owner | R1 permits only the synthetic approved candidate in the fixture. |
| I-2 | Receipt owner | R3 requires one durable receipt across both versions. |
| I-3 | Operations | R2 R4 also preserve error semantics and timing thresholds. |

**Clarified outcome** · Operations prepares a bounded runtime change. An eligible owner retrieves the same receipt. A denied caller learns nothing. Consumers may overlap during replacement and a service failure must be visible to routing.

**Handoff** · The BA may prepare F1. Carry forward the [source ledger](Knowledge-Base.md). Material changes to a decision reopen its rules and dependent checks.

---

Next · [Knowledge Base](Knowledge-Base.md)
