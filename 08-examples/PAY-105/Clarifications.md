# PAY-105 · Clarifications

**Validate an SGD beneficiary before saving**  
[Case index](README.md) · LAB 2.0.0 · 03 / 14

### Decision record I2 · simulated

The original request remains intact. The owning roles below have settled the listed interpretations for this exercise. Each decision supersedes any contrary informal suggestion in the sources.

| Finding | Decision owner | Agreed interpretation |
|---|---|---|
| I-1 | Payee Product owner | R2 checks the original length and permitted characters first. Trim and collapse ordinary spaces and uppercase in the root locale. Keep punctuation, order and all ten account digits. |
| I-2 | Directory service owner and Payee Product owner | R3 combines DIFFERENT, ABSENT, CLOSED and INELIGIBLE as 200 UNCONFIRMED. A transport failure, including HTTP 404, returns 503 CHECK_UNAVAILABLE. Only EXACT_ACTIVE_SGD yields MATCH. |
| I-3 | Channel abuse control owner | R1 and R4 apply one shared limit of 20 authorised attempts per tenant and customer per UTC clock minute before parsing. Malformed requests and directory failures count. Every eligible repeat gets a fresh comparison. |

**Clarified outcome** · A signed-in customer supplies the bank, account string and name. After permission and quota checks, a valid request goes to the directory once. A match confirms that comparison only. Every completed negative comparison prompts a review of all three details. An outage invites a later check and an exhausted allowance waits for the next UTC minute. Saving a beneficiary remains a separate controlled action.

**Handoff** · The BA may prepare F1. Carry forward the [source ledger](Knowledge-Base.md). Material changes to a decision reopen its rules and dependent checks.

---

Next · [Knowledge Base](Knowledge-Base.md)
