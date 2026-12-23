# PAY-113 · Business Intent

**Show the bank trace on a completed transfer receipt**  
[Case index](README.md) · LAB 2.0.0 · 01 / 14

### Request I1 · Payments product owner

> Support needs customers to quote the correct bank reference from a completed FAST receipt. A customer should still see the ordinary receipt when the reference is unavailable.

**Observed problem** · Customers can see the payment reference but need a separate bank-issued trace for support.

**People and service** · Authenticated sender viewing an English iOS receipt.

**Boundary** · English iOS receipt and the read path through Gateway, Processor and Core. Exclude other channels, exported statements and all payment commands.

**Success signal** · Exactly one correct reference for the eligible owner on supported versions. Zero wrong-owner disclosures and zero broken legacy receipts across 16 version combinations.

**Outcome to prevent** · A stale callback shows one customer's trace to another or a slow optional read breaks access to the original receipt.

Product route. Discover remaining policy details before specifying the solution. No implementation decision is implied.

---

Guided walkthrough only · [Intent Review](outputs/Intent-Review.md)
