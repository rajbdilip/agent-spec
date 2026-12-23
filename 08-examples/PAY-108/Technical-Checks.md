# PAY-108 · Technical Checks

**Partition transaction history without losing global uniqueness**  
[Case index](README.md) · LAB 2.0.0 · 11 / 14

### T2 · technical acceptance

Use [T1](Technical-Context.md) for all environment, interface and data definitions and [B1](Business-Checks.md) for shared fixture values. Keep credentials and customer data out of all artifacts.

Use a separate scale fixture for TV1, TV2 and TV6. Seed T1/A1 with 100,000 SGD entries per UTC month of 2026. Number IDs 1 through 1,200,000 in month order. Use decimal ID as reference, one-second spacing from month start and +100 cents per row. Late ID 10 retains its seed values, extra ID 1200001 follows the default new-entry rule.

| ID / rule | Given and action | Required result | Forbidden effect | Check and evidence |
| --- | --- | --- | --- | --- |
| TV1 / R1 R4 | Crash midway through batch 101, restart and complete | Checkpoint 200000 before restart, then 1200000 rows per table, total 120000000 cents | Partial batch or migration event | Inspect checkpoint, bidirectional differences and event spy in `resume.json` |
| TV2 / R1 R4 | Omit ID 10 from seed. Append it after batch 2 and append 1200001 after H | All three tables contain 1200001 exact rows | Gap below checkpoint or above H | Compare consistent snapshots and both late keys in `overlap.csv` |
| TV3 / R2 | Race two writes for ID 44 with different references and UTC months | One success, one 409 and one matching triple | Same ID in two partitions | Count rows by ID across partitions in `uniqueness.xml` |
| TV4 / R4 | Fail monthly insertion for fresh ID 44 after registry insertion. Retry after recovery | 503, zero rows for 44 in all stores, then one triple | Partial commit or duplicate event | Inspect committed counts and event IDs in `fault.json` |
| TV5 / R1 R4 | Alter copied amounts by +1 and −1 in isolated validation fixture | Equal totals but two mismatches, switch blocked | Approval from totals alone | Inspect field comparison and gate outcome in `drift.json` |
| TV6 / R3 | Inspect plans for the January 2027 local statement and detail lookup for ID 1. For this row only append ID 1200011 at 2026-12-31 16:00 UTC and ID 1200012 at 2027-01-01 00:00 UTC | Statement contains exactly 1200012 then 1200011. Only December 2026 and January 2027 partitions for statement, January 2026 for detail fact lookup | Full partition scan | Compare plan partition sets in `pruning.json` |

**Control that must fail** · Introduce +1 and −1 cent drift on distinct copied rows in the isolated snapshot. TV5 must find both mismatches and refuse the switch.

**Final gate** · Rerun against the exact integrated candidate and preserve every attempt. A missing fixture is BLOCKED. No selected tests is NOT RUN.

---

Guided walkthrough only · [Readiness](outputs/Readiness.md)
