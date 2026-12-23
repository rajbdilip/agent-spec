# PAY-103 · Business Intent

**Filter payment history by debit or credit**  
[Case index](README.md) · LAB 2.0.0 · 01 / 14

### Request I1 · Cash management product owner

> I need our reconciliation analysts to pull just incoming or outgoing bookings for one account. Today they scan every page and mark the lines by hand. On account A I want the analyst to find the three credits across two pages of size two and know how many to reconcile.

**Observed problem** · Analysts have to inspect both directions to locate a single class of entries.

**People and service** · Cash management analyst entitled to the selected account.

**Boundary** · Extend the existing single-account payment history API and its published query contract. Keep current consumers working when they omit direction. Exclude channel screens, exports, index changes, historical rewrites and new access rights.

**Success signal** · Across the seven-entry exercise, both credit pages must report three matches, the debit search must report two, and all five original A entries must survive an unfiltered read. Permit zero out-of-scope rows or counts.

**Outcome to prevent** · If the count includes E07 for another tenant, an analyst can infer another customer's activity even when the page itself contains only permitted lines.

Product route. Discover remaining policy details before specifying the solution. No implementation decision is implied.

---

Guided walkthrough only · [Intent Review](outputs/Intent-Review.md)
