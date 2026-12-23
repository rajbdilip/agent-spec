# PAY-104 · Sample PR

**Schedule a one-off SGD remittance**  
[Case index](../README.md) · LAB 2.0.0 · 14 / 14

### Draft PR · Schedule a one-off SGD remittance

**Summary** · Introduce the schedule capability on server first. Confirm that Worker and Cancel use the same clock, failed attempts do not leak an instruction and old browsers remain usable.

**Change boundary** · transfers@lab-v1 and retail-web@lab-v1 have only immediate transfers. Share the server-owned contract across two PRs. Protect the instant flow, final settlement and authentication controls.

**Business decision** · An eligible schedule produces one accepted transfer, a successful cancellation produces zero and an expired job never runs late.

**Evidence requested** · Attach [E1](../Expected-Evidence.md) with current results for 10 business and 8 technical cases, before/after reproduction, independent control and protected integration. Include reviewed base, head and candidate tuple. A screenshot or passing summary alone cannot establish this.

**Review challenge** · TV6 reports success after a 09:59:45 failure by processing at 10:00. This is a late transfer. Expect MISSED and zero admissions.

**Release and recovery** · Deploy migration and server first, then Web. Rehearse recovery before advertising the capability to lab users. Any duplicate origin or oldest due age over 120 seconds closes creation. Stop dispatch on duplicates and reconcile origins against transfers before resuming. Keep reads and timely cancellation open. Roll back only the web creation option. Retain detail pages, server routes, rows and workers until schedules terminate. An extended outage can still miss the window. Operations reviews missed cases and independent QA and Retail Remittances decide release.

**Status** · Illustrative draft only. HOLD pending actual evidence, reconciliation of any discrepancy and a human review decision. No branch, pull request or application run exists for this example.

---

[Return to the library](../../README.md)
