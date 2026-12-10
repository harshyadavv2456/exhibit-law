# NeuroTrom — hourly live-first tax-law audit

**Checked:** 27 November 2026, 07:38 IST (02:08 UTC)  
**Priority:** current official releases first; historical backfill secondary.

## Discovery since the last successful source checkpoint

**Newly published in-scope tax-law instruments verified: 0.**

- The official eGazette recent-extraordinary listing now shows 26-Nov Gazette IDs 278175 (Home Affairs) and 278176 (Law and Justice); neither is tax-law material based on the listed ministry/subject. Latest visible Ministry of Finance records remain 25-Nov IDs **278173** (“Notification no 08 by 2026”) and **278172** (corrigenda to Notification 5/2026). These were already discovered and staged in earlier addenda; they are not new discoveries in this interval. Listing metadata is not binary identity validation.
- The official Income Tax Department latest-news listing still surfaces Notification 141/2026 (dated 4-Nov; posted 6-Nov) and Notification 139/2026 (dated 30-Oct; posted 3-Nov). No newer dated statutory release was surfaced.
- CBIC Tax Information Portal latest dated update still surfaces Notification 10/2026-Central Tax (Rate), dated 28-Oct-2026. No newer dated tax notification/circular was surfaced.
- GST Council's latest surfaced recommendations remain the 57th Meeting material dated 8-Oct-2026; recommendations are nonbinding until implemented.
- No new signed substantive tax judgment/order was verified in this interval.

Official listings checked:
- eGazette: https://egazette.gov.in/
- Income Tax Department latest news: https://www.incometax.gov.in/iec/foportal/latest-news
- CBIC Tax Information Portal: https://taxinformation.cbic.gov.in/

## Live repository state

- Current main SHA at audit: **aca250d74edbd804c2c1d5d95b5f1d3aff1a1c72**.
- Queue blob SHA: **b9a1c4519618373d9d3a99e660603f16ebf1cdde** (3,988,111 bytes).
- Manifest blob SHA: **5a430f0357cffd7fc773a3e4df1f08ffd103b866** (5,310,878 bytes).
- Source registry blob SHA: **7b164880eb5a55d87ef77d8dd49fad4a789867f4**.
- Last full parsed queue snapshot: **1,038 documents / 1,038 unique IDs / 0 duplicates**, stored timestamp 2026-11-23T11:39:52Z.
- Last full parsed manifest snapshot: **2,716 records / 2,714 unique IDs / 2 duplicate records; 2,715 downloaded-status and 1 pending**. Declared bytes: **1,819,847,426** across downloaded records; **1,819,348,738** deduplicated by document ID.
- These counts/bytes are the last parsed snapshot, not newly recomputed totals. Large queue/manifest content returned empty through the GitHub Contents reader, so no authoritative queue/manifest mutation or fresh LFS audit was possible.

## Actions / ingestion

Latest Actions run returned by the live run list: [#1022](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45885538574), scheduled event, run attempt 3. Attempt 2 failed before runner allocation (runner_id=0, steps=[]). I re-ran the failed job through the authorized GitHub Actions API. Attempt 3 also failed immediately before runner allocation: job ID **140269422794**, runner_id=0, steps=[]. The run logs returned no usable job output, so the exact platform startup cause remains unknown. No collector execution occurred.

- Newly verified PDF binaries: **0**
- Actual LFS payload bytes added: **0**
- Collector document attempts / document failures: **0 / 0** so far
- Queue IDs / manifest records safely added: **0 / 0**
- Exact startup cause of the previous attempt: not exposed in returned Actions metadata/logs.

The workflow YAML was re-fetched. It still declares hourly cron `21 * * * *` UTC, discovery before ingestion, strict TLS, and the existing authoritative LFS pipeline.

## Priority records and historical work

Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain marked downloaded in the last parsed manifest and were not requeued. Existing pointer text/OID/size checks were previously recorded; underlying payloads were not freshly re-downloaded/re-hashed this run.

Historical catalogue families reconciled this run: **0**. Highest-value gaps remain:
- Income-tax Act 1961 and Rules 1962 / S.O. 969(E), full amendment and corrigendum chain
- Annual Finance Acts, Bills and memoranda (especially 2009–2014)
- Income-tax Act 2025 / Rules 2026 commencement and transition
- Post-2017 GST Acts, amendments, CBIC rules/notifications/circulars
- Treaties and protocols; annual forms, schemas and validation rules
- Substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions
- Duplicate manifest IDs, unmanifested PDFs and archive-wide LFS payload reconciliation

Coverage remains incomplete. No new archive success is claimed.
