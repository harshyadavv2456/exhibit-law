# NeuroTrom Tax-Law Collector Status — 2026-10-27T03:35:34Z

**Authenticated contributor:** harsh070104yadav-oss (confirmed write access).

**Live main:** a5b9abc39c2fa5b5cb0de52dd93c545edc13be56 (from recent Actions).

**Archive scale (from LATEST.md Run 17 / prior checkpoints):** ≈2682 manifest records; ≈2671 PDF records; ≈2670 downloaded. Declared PDF-path bytes ≈1,798,647,267; downloaded ≈1,797,825,399. Queue ≈162 candidates. Manifest blob f6cc95ed0187b8f0fd938292fb9f02d707e29756.

**Workflow:** `.github/workflows/ingest-official-pdfs.yml` has `schedule: - cron: '21 * * * *'` (hourly at minute 21 UTC) plus workflow_dispatch and path-filtered push. Concurrency group `official-pdf-ingestion`. Recurring automation remains enabled.

**Recent Actions:** Runs #428–#433 (including the dispatch just issued) completed with conclusion failure in seconds; job logs return HTTP 404 BlobNotFound. No visible steps; downloader attempts/failures attributable to these runs: 0/0. Root cause not exposed by available tools (possible runner assignment, billing, or platform transient). Do not claim successful ingestion from these runs.

**Key unresolved official sources (not claimed archived):**
- Finance Act, 2025 (Act No. 7 of 2025, Gazette CG-DL-E-29032025-262125, assent 2025-03-29): official URL https://egazette.gov.in/WriteReadData/2025/262125.pdf. Prior retrieval used insecure TLS; strict-TLS recheck pending. Direct open/curl fails on issuer certificate. Not marked archived.
- Historical consolidated Income-tax Act 1961 as amended by Finance Act 2025: indexed URL returns 404; deferred.
- Commencement notification https://egazette.gov.in/WriteReadData/2025/266213.pdf (Notification No. 16/2025-Central Tax / S.O. 4206(E), 2025-09-17, appoints 2025-10-01 for certain sections): binary not obtained.
- M/S Mepco Industries Ltd v CIT (C.A. 8694/2012, Diary 35422/2012, 2026-10-07, 2026 INSC 1090): SCI viewer and candidate API PDF inaccessible; third-party copies exist but are not official archive sources. Not archived.
- ITAT Practice Note 2026-09-30 (uploaded 2026-10-07, ≈1.2 MB): page timed out; no attachment recovered.

**Distinction maintained:** enacted Acts ≠ introduced Bills ≠ explanatory highlights/summaries ≠ commencement notifications ≠ court listing/viewer pages ≠ third-party copies. Only items with actual %PDF- bytes, verified final/source URL, repo path, byte count and SHA-256 (plus LFS pointer match) are treated as archived.

**Next:** Continue discovery-first for new releases; process eligible queue items under strict TLS when runners succeed; historical backfill of Acts, Rules, Finance Acts, treaties, circulars, and substantive judgments remains incomplete. System stays enabled for hourly updates.

Coverage remains incomplete.
