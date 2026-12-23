# PAY-105 · Sample PR

**Validate an SGD beneficiary before saving**  
[Case index](../README.md) · LAB 2.0.0 · 14 / 14

### Draft PR · Validate an SGD beneficiary before saving

**Summary** · Review the comparison-only contract and the distinction between a negative directory decision and an unavailable call. Privacy review should inspect equal public responses and assess the residual timing difference. The API maintainer should verify the shared counter order and that saving still requires its existing controls.

**Change boundary** · In beneficiaries-api@lab-v1 the Beneficiaries API team owns api/beneficiaries.yaml, src/main/java/bank/beneficiaries/validation/ and matching src/test/ packages. Existing authentication, shared quota, directory and restricted audit facilities support the new route. Preserve save and read behaviour, the directory protocol, persistence and all publisher configuration.

**Business decision** · Both valid name variants must match, all four non-match classes must return indistinguishable public responses, and no validation may create a payee or payment.

**Evidence requested** · Attach [E1](../Expected-Evidence.md) with current results for 5 business and 6 technical cases, before/after reproduction, independent control and protected integration. Include reviewed base, head and candidate tuple. A screenshot or passing summary alone cannot establish this.

**Review challenge** · BV3 might report four HTTP 200 responses while the ABSENT body includes an extra reason field. Expected four identical bodies containing only result, observed one distinguishable response. Block the PR because a customer can infer which account was missing.

**Release and recovery** · Publish the lab contract, enable only the test client and compare aggregate outcomes. Disable the route immediately on one disclosure or incorrect MATCH, or when 503s exceed 2% over five minutes with at least 100 calls. Revert the image and let minute buckets expire. Existing saves remain unchanged. Directory latency can still reveal timing differences. Privacy review and independent QA must assess that residual risk before Payee Product authorises wider use.

**Status** · Illustrative draft only. HOLD pending actual evidence, reconciliation of any discrepancy and a human review decision. No branch, pull request or application run exists for this example.

---

[Return to the library](../../README.md)
