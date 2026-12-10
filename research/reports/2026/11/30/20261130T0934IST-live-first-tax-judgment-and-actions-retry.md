# Hourly live-first audit — 30 November 2026, 09:34 IST

## Discovery

- New publication confirmed **published after the prior 09:05 IST check**: none.
- Additional high-value official tax judgment surfaced during this audit and requires queue/manifest reconciliation: **CGST and Central Excise v. M/s Indore Treasure Market City Pvt. Ltd.**, Supreme Court, C.A. No. 14942/2026, diary no. 55662/2024, judgment date and upload date 28 November 2026 (official SCI listing shows uploaded 28-11-2026 17:18:17). This is a substantive GST case, not a cause list. Official listing: https://www.sci.gov.in/ ; case detail URL: https://www.sci.gov.in/view-pdf/?diary_no=556622024&from=latest_judgements_order&order_date=2026-11-28&type=j
- The current source sweep also rechecked Income Tax Department, CBIC Tax Information Portal, GST Council, eGazette, ITAT and Supreme Court. The GST Council's visible 57th-meeting release is dated 08-10-2026 and remains nonbinding recommendations pending statutory implementation. CBIC Tax Information Portal surfaced a latest-updates entry dated 28-10-2026. ITAT's newest visible entries are mostly pronouncement/cause lists; these are discovery leads, not judgments.

## Live repository state

Fetched current main file refs:
- `research/download-queue.json`: blob SHA `b9a1c4519618373d9d3a99e660603f16ebf1cdde`; connector returned empty content (0 characters).
- `research/download-manifest.json`: blob SHA `5a430f0357cffd7fc773a3e4df1f08ffd103b866`; connector returned empty content (0 characters).
- Workflow `.github/workflows/ingest-official-pdfs.yml`: blob SHA `0739c35bcdef02cc511fc8e47218dba91e8b0df8`. It declares hourly cron `21 * * * *`, performs official portal and Supreme Court discovery before ingestion, strict TLS, PDF first-page validation, and Git LFS.

The queue/manifest counts cannot be freshly parsed. Prior snapshots (not fresh counts) were queue 1,038; manifest 2,716 records, 2,714 unique; declared bytes 1,820,669,294. Actual LFS payload bytes are not verified by those numbers.

## Media delta

- New verified PDF binaries: **0**
- Actual LFS payload bytes added: **0**
- New manifest records confirmed: **0**
- Historical subject/year catalogue families reconciled: **0**

The Supreme Court case above must not be marked archived or requeued until the live queue and manifest can be fully reconciled. Notification 121/2026 and Notification 3/2026 were not altered.

## Actions retry

The known failed job from run #1034 (run ID 46300553681; job ID 141587030975) was re-run through the authenticated GitHub Actions API. GitHub accepted the rerun request, but the resulting job 141624144787 completed with failure. Log retrieval returned Azure BlobNotFound (HTTP 404), and no step data was available. Runner execution and the underlying failure point are therefore unverified. This is not evidence that the collector executed or downloaded anything.

## Blockers and priorities

- Large queue and manifest contents are empty through the available file connector despite stable blob SHAs; cannot safely determine candidate membership, queue size, manifest count, or LFS payload deltas.
- eGazette runner TLS failures remain a known unresolved host blocker; no TLS verification was weakened.
- Highest-value historical gaps remain original Income-tax Act 1961 and Rules 1962 amendment chains, annual Finance Acts/Bills, the Income-tax Act 2025/Rules 2026 transition, post-2017 GST/CBIC instruments, treaties, signed substantive judgments, and manifest-to-LFS reconciliation.
- Next runner: re-fetch main/queue/manifest; reconcile the SCI GST judgment idempotently; prioritize newly published releases; then ingest only verified official PDFs and continue historical coverage.

No archive-completeness claim is made.
