# PAY-104 · Independent LAB review · FEATURE READY

Subject is Feature-Spec.md F1, including Business-Checks.md B1, LAB 2.0.0. Other inputs were Business-Intent.md I1, Clarifications.md I2 (I-1 to I-5), Knowledge-Base.md K1 and the sample fixture in Technical-Context.md T1. This assessment concerns business readiness only.

## Six checks

- **F1 Sources pass.** I1’s one-off transfer, cancellation and preserved Now flow map to R1–R5. K1 SchedulePolicy@3 §§2, 4 and 5 support amount, approval, timing and access rules. I-2 overrides Old browser mock@1 even with a paused worker. No unsupported material extension found.
- **F2 Meaning passes.** F1 scope and actors limit Later to authenticated single-signature retail owners, active SGD accounts and active saved domestic payees. I1 excludes editing, recurrence, FX and settlement changes to preserve existing payment behaviour.
- **F3 Decisions pass.** Using Singapore bank time and the table below, both inclusive bounds and the exclusive expiry agree. I-4 distinguishes authorised retry, changed content, fresh approval and loss of access.
- **F4 Journeys pass.** BV5 reaches one accepted transfer, BV4 refuses a changed payee and BV9 preserves Now. BV6 retries uncertain creation with the same key. BV10 refreshes uncertain cancellation. BV7 keeps execution pending until expiry, then shows Missed with no late admission.
- **F5 Proof passes.** B1 supplies independent account snapshots, staff schedule counts and transfer journal records alongside customer views. BV5 checks tracker identity against one origin through expiry. BV7 checks zero entries after restoration.
- **F6 Ownership passes.** I2 records simulated decisions from Product, Operations, Payments risk and Retail Remittances applicable to this F1. No human approval or implementation rights are granted.

| Input | Expected decision |
|---|---|
| Cents 0, 1, 2 / 999999, 1000000, 1000001 | Reject, accept, accept / accept, accept, reject |
| May 1 at 23:59, offsets 0, 1, 2, 29, 30, 31 days | Reject, accept, accept, accept, accept, reject |
| Still scheduled at 08:59:59 / 09:00 / 09:59:59 / 10:00 | Cancellable / execution only / execution only / missed |

**Coverage** (BV numbers) · R1 → 1, 2, 8, 9 · R2 → 2, 6, 8, 9, 10 · R3 → 3, 6, 10 · R4 → 4, 5, 7 · R5 → 4, 5, 7, 9.

## Nonblocking findings by potential harm

1. “Nothing … on a repeat tick” could be misread to suppress R4 retries after a transient fault. Payments risk and BA should clarify that the prohibition covers duplicate admissions. Extend BV7 with restoration before the 09:59:45 tick and one eligible admission.
2. B1 requests a stated time for cancellation, but BV10 omits it. BA and QA can pin the lost reply trial to 08:30 Singapore time.

No IDs invalidated. Both refinements preserve existing decisions.
