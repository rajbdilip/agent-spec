# PAY-113 · Sample PR

**Show the bank trace on a completed transfer receipt**  
[Case index](../README.md) · LAB 2.0.0 · 14 / 14

### Draft PR · Show the bank trace on a completed transfer receipt

**Summary** · One optional reference spans four PRs. Review the tuple, session isolation, strict timeout cut and switch-off path. A separately green child cannot establish journey compatibility.

**Change boundary** · Four release owners coordinate ios-pay, pay-gateway, pay-processor and bank-core at lab-v1. Only the receipt read path may change. The parent owns shared fixtures and the joined candidate matrix.

**Business decision** · Exactly one correct reference for the eligible owner on supported versions. Zero wrong-owner disclosures and zero broken legacy receipts across 16 version combinations.

**Evidence requested** · Attach [E1](../Expected-Evidence.md) with current results for 5 business and 5 technical cases, before/after reproduction, independent control and protected integration. Include reviewed base, head and candidate tuple. A screenshot or passing summary alone cannot establish this.

**Review challenge** · TV1 shows fifteen passing combinations. The missing old-Core combination can still break the base response, so joined proof is incomplete.

**Release and recovery** · Require D with C consumer checks, C with B, then B disabled with A. Release A after disabled-path smoke. Test the full matrix before enabling one lab cohort. Require 100 of 100 eligible probes correct and 100 of 100 denied or ineligible probes clean. One disclosure, base regression or financial write blocks promotion. Disable B across replicas, drain in-flight calls and verify zero D calls on ten new opens. Revert B, C, D as needed. No data repair is expected. Existing screens may retain a value until closed. Escalate any exposure for investigation. Independent QA and product owner review the joined results before a human release decision.

**Status** · Illustrative draft only. HOLD pending actual evidence, reconciliation of any discrepancy and a human review decision. No branch, pull request or application run exists for this example.

---

[Return to the library](../../README.md)
