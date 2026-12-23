# PAY-118 · Business Intent

**Process IBM MQ return notices without duplicate investigations**  
[Case index](README.md) · LAB 2.0.0 · 01 / 14

### Request I1 · Returns Operations lead

> I keep seeing two investigations for the same returned payment after our switch retries a notice. I want the desk to see only one case for a return of SGD 12.50, even after a restart. The team also needs to find notices we could not process.

**Observed problem** · A redelivered return can be mistaken for another investigation.

**People and service** · Trusted return feed, investigation handler and restricted review operator.

**Boundary** · The existing switch feed creates desk cases for SGD returns and loses its duplicate history across restarts. Change intake and restricted review handling only. Exclude historic repairs, switch changes, customer notifications and refunds.

**Success signal** · One case per distinct valid return reference after normal processing. Every exhausted or rejected delivery remains traceable to one review message. No duplicate case, missing notice or automatic refund in the recovery trials.

**Outcome to prevent** · A duplicate investigation could lead two agents to refund the same return. A notice acknowledged too early could disappear before anyone sees a case.

Product route. Discover remaining policy details before specifying the solution. No implementation decision is implied.

---

Guided walkthrough only · [Intent Review](outputs/Intent-Review.md)
