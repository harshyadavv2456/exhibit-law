# Hourly live-first tax-law collector report — 30 November 2026, 06:37 IST / 01:07 UTC

## Run outcome

- New distinct official tax-law releases confirmed as published since the previous successful source check (05:39 IST): **0**.
- Newly verified official publication records surfaced by this run but already staged in earlier metadata: **1 corroborated item**, CBDT Notification No. 154/2026, S.O. 6394(E), dated 26-Nov-2026; this was not counted as a new candidate or requeued.
- New verified PDF binaries: **0**.
- Actual new Git LFS payload bytes: **0**.
- New manifest records confirmed: **0**.
- Historical catalogue families reconciled: **0**.

## Official source checks

1. Income Tax Department official direct document page for Notification 154/2026 confirms date, identifier, ONGC Energy Centre Trust scientific-research approval under sections 45(4)(b) and 45(3)(a)(i), Rules 32–33, effective Tax Years 2026-27 through 2030-31: https://www.incometaxindia.gov.in/documents/d/guest/notification-no-154-2026-pdf
2. Income Tax Department official PDF/page for Notification 153/2026 (S.O. 6385(E)), dated 25-Nov, confirms the Income-tax (Removal of Difficulties) Order and its 1% wholesale / 3% other tolerance range for AY 2026-27: https://www.incometaxindia.gov.in/documents/d/guest/notification-no-153-2026-pdf
3. Official GST Council What's New/archive lists the 57th Council press release and its FAQ PDF, alongside the 57th meeting materials. The meeting recommendations/FAQ are Council recommendations and explanatory guidance, not themselves enacted statutory amendments: https://gstcouncil.gov.in/what-s-new
4. Supreme Court latest judgments page still lists the GST/central-excise appeal, C.A. 14942/2026, uploaded 28-Nov; this candidate is already staged in metadata and was not duplicated: https://www.sci.gov.in/
5. CBIC Tax Information Portal's indexed latest updates continue to show the 28-Oct 2026 Central Tax (Rate) notifications. Search/open returned no newer dated GST notification for 29–30 Nov in this check: https://taxinformation.cbic.gov.in/

No newly dated CBDT/CBIC/GST Council/Supreme Court tax publication for 30-Nov was confirmed in this check. This is a discovery result, not a claim that every official catalogue was exhaustively reconciled.

## Live repository state

- Main commit/tree SHA at run start and final pre-report: `e4213d70a09294eaae4a129cd5d38831cc1f91f4`.
- Recursive tree: **4,602 entries**, not truncated.
- Queue blob SHA: `b9a1c4519618373d9d3a99e660603f16ebf1cdde`, **3,988,111 bytes**.
- Manifest blob SHA: `5a430f0357cffd7fc773a3e4df1f08ffd103b866`, **5,310,878 bytes**.
- Source registry blob SHA: `7b164880eb5a55d87ef77d8dd49fad4a789867f4`, **3,558,710 bytes**.
- Authorized connector returned empty content for the large queue/manifest/source-registry bodies. Current exact record counts and queue membership therefore remain unverified. Last reconciled snapshots remain queue **1,038**; manifest **2,716 records / 2,714 unique / 2 duplicate IDs / 1,820,669,294 declared bytes**. These are stale snapshots, not a fresh count or LFS payload audit.
- Tree contains **2,726 PDF paths**, of which **2,459 are pointer-sized**, and **2,439 PDF paths under documents/official**. Pointer-sized Git blobs do not prove LFS payload availability or actual stored media bytes.

## Actions retry and blocker

- Retried failed job for [Actions run #1034](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46300553681), job 141548795284.
- GitHub accepted the retry; new job 141567105979 was queued, then completed with failure. Job steps returned empty.
- Job-log retrieval failed with Azure BlobNotFound (HTTP 404; timestamp 2026-11-30T01:09:00Z). No runner execution, source probe, PDF download, or collector attempt is evidenced.
- The hourly cron remains configured in the authoritative workflow at minute 21 UTC. It was not changed or disabled.
- eGazette runner TLS failure remains the previously documented blocker; strict TLS was not weakened. No new runner-side host success/failure was recorded.

## Historical gaps still active

Original/as-enacted Income-tax Act 1961 and Rules 1962 with amendment/commencement chain; year-wise Finance Acts/Bills/memoranda; Income-tax Act 2025 and Rules 2026 versions, forms and validation/schema changes; GST/CBIC post-2017 legislation, notifications, circulars and corrigenda; treaties/protocols; substantive searchable SC/HC/ITAT/CESTAT/GSTAT decisions; and manifest-to-LFS payload reconciliation. No subject/year catalogue is marked complete.

## Final status

- No canonical queue or manifest write was made because the full authoritative bodies could not be parsed; no candidate was inserted without duplicate reconciliation.
- No PDF was claimed archived.
- Latest confirmed main before this report: `e4213d70a09294eaae4a129cd5d38831cc1f91f4`.
