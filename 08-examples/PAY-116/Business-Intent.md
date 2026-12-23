# PAY-116 · Business Intent

**Confirm an Android payment and recover a lost result**  
[Case index](README.md) · LAB 2.0.0 · 01 / 14

### Request I1 · Retail transfers product owner

> I want customers paying from Android to know what happened if the app closes just after they confirm. A customer buying from Orchid Books sees SGD 125.05 plus a SGD 0.25 fee. If the connection drops after the bank accepts the payment, I want them to return to that result without paying twice.

**Observed problem** · A mobile confirmation can be interrupted after the bank receives an instruction.

**People and service** · Payer reviewing one authorised payment on Android.

**Boundary** · Replace the screen-only handling of confirmation in the English Android domestic SGD flow. Reuse immutable reviews, the existing approval broker and protected local storage. Exclude review creation, cross-device coordination, authentication changes, cancellations, server changes and accounting entries.

**Success signal** · For each admitted T1/U1/A/Q70 attempt require exactly one SGD 125.30 total debit instruction including fee and one confirmation POST, even after rotation or process death. For the pre-dispatch crash require zero admissions and no new confirmation until the bank reports expiry.

**Outcome to prevent** · A customer seeing Confirm again after a lost reply could start a second payment. Marking an accepted but processing transfer as completed could also cause the merchant to release goods prematurely.

Product route. Discover remaining policy details before specifying the solution. No implementation decision is implied.

---

Guided walkthrough only · [Intent Review](outputs/Intent-Review.md)
