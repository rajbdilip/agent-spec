# PAY-112 · Technical Checks

**Move the receipt service to the approved Spring Boot 3.x baseline**  
[Case index](README.md) · LAB 2.0.0 · 11 / 14

### T2 · technical acceptance

Use [T1](Technical-Context.md) for all environment, interface and data definitions and [B1](Business-Checks.md) for shared fixture values. Keep credentials and customer data out of all artifacts.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| TV1 / R1 | Clean-build both revisions with the same mirror and compare models, lockfiles, SBOMs and packaged libraries. | All Boot versions match their respective pins. Candidate passes existing provenance and security gates. | Graph change beyond [T1](Technical-Context.md), stale runtime jar or new waiver. | Check coordinate sets, versions and catalogue digests in `platform-diff.json`. |
| TV2 / R3 | Reject the first E7 database commit, restore writes at second 2 and observe redelivery. Separately keep storage unavailable through all three attempts and inspect at 20 seconds. | Zero rows at second 2. By second 10 one inbox row, one receipt and one acknowledgement after commit in the first run. In the second require zero rows, one quarantine item, halt and reconcile. | Lost message, quarantine in the first run or automatic replay after exhaustion. | Join transaction and broker observations in `commit-failure.json`. |
| TV3 / R3 | Stop the old consumer after E7 commit before acknowledgement. Route redelivery to the candidate. Repeat in reverse from clean state. | Each direction ends with one inbox row, one receipt and zero pending messages by second 15 after interruption. | Duplicate work, lost receipt or schema incompatibility. | Compare both broker drains and database keys in `mixed-version.json`. |
| TV4 / R4 | Cold-start one candidate pod. Once ready, disconnect MariaDB for 20 seconds then restore. Probe once per second. | Ready 200 by 60 seconds, readiness 503 within 10 seconds of loss, back to 200 within 15 seconds of restoration. | Liveness failure after initial readiness or restart. | Record probe sequence and restart count in `probe-window.csv`. |
| TV5 / R2 R4 | For each image on the same single-pod limits, warm up 60 seconds then issue 20 RC7 reads per second for 300 seconds. | 6000 correct responses each. Candidate p95 at most 250 ms and at most 110% of baseline p95. | Dropped requests, errors or restarts. | Compare client elapsed times using sorted sample 5700, one-based, in `latency.json`. |
| TV6 / R3 | Publish E7 without amountMinor. Advance the broker clock 20 seconds. | Three attempts and one quarantined message with event ID E7. | Inbox row, receipt, posting or notification. | Compare broker counters and committed row counts in `invalid-event.json`. |

**Control that must fail** · Substitute a stale Boot library in a disposable inventory after dependency resolution. TV1 must reject a graph that disagrees with the packaged runtime.

**Final gate** · Rerun against the exact integrated candidate and preserve every attempt. A missing fixture is BLOCKED. No selected tests is NOT RUN.

---

Guided walkthrough only · [Readiness](outputs/Readiness.md)
