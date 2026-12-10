## Status report — 30 October 2026, 17:34 IST (`2026-10-30T12:04Z`)

Authenticated contributor: harsh070104yadav-oss.

### Connectivity (this environment)
- egazette.gov.in: intermittent / previously unresolved (HTTP 000 in prior checks); not re-tested this pass.
- incometaxindia.gov.in: reachable for HTML pages; historical consolidated PDF previously 403.
- sci.gov.in: reachable.
- Treat prior DNS/HTTP issues as transient execution-environment blockers, not source absence. Prior verifications of Finance Act 2025 Gazette and commencement notification remain valid.

### Archive state
- Manifest: ~2696 records (~2695 downloaded), ~1.805 GB declared PDF-path bytes.
- Queue: ~228 pending (historical backfill + cooldowns active).
- Key verified enacted items remain matching archived SHA-256s (Finance Act 2025 Gazette 6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6; commencement notification aa224eb0a469861cbf4817b7d70007d1f05439cfd46944864e0e84752265b8a9).
- Full historical corpus (original/as-enacted IT Act 1961 + all amendments, Rules 1962/2026, circulars, notifications, case laws SC/HC/ITAT/etc., GST/CBIC, DTAAs) incomplete; progressive via queue and hourly workflow.

### Automation
- Hourly schedule active (`21 * * * *` UTC in ingest-official-pdfs.yml).
- Recent Actions runs (#521–526) completing with failure conclusion, often pre-step (BlobNotFound / startup / LFS). Downloader not executing reliably.
- No new PDF bytes retrieved or committed this pass.
- Automation remains enabled indefinitely.

Do not mark any item archived without actual %PDF- bytes, verified final/source URL, repository path, byte count and SHA-256. Distinguish enacted Acts, introduced Bills, explanatory summaries/highlights, commencement notifications, official court listing/viewer pages and third-party copies.
