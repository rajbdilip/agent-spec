# PAY-102 · Clarifications

**Prevent duplicate payment instructions on simultaneous retry**  
[Case index](README.md) · LAB 2.0.0 · 03 / 14

### Decision record I2 · simulated

The original request remains intact. The owning roles below have settled the listed interpretations for this exercise. Each decision supersedes any contrary informal suggestion in the sources.

| Finding | Decision owner | Agreed interpretation |
|---|---|---|
| I-1 | Product owner | R1 and R3 use tenant, payer and request key. Compare valid payment details within that identity. |
| I-2 | Product owner | R2 refuses changed valid details. R5 rejects non-SGD before comparison. |
| I-3 | Operations and product | R4 and R5 require same-key recovery and lifetime retention. R3 rechecks current rights. |

**Clarified outcome** · After authorisation a submission can be refused, accepted or remain uncertain to the caller. Retry the same identity to recover a committed receipt. A failed transaction can be retried. A new key represents a new instruction. A revoked payer sees no prior details.

**Handoff** · The BA may prepare F1. Carry forward the [source ledger](Knowledge-Base.md). Material changes to a decision reopen its rules and dependent checks.

---

Next · [Knowledge Base](Knowledge-Base.md)
