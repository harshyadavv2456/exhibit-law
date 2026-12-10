## Status report — 30 October 2026, 13:04 IST (`2026-10-30T07:34Z`)

Authenticated contributor: harsh070104yadav-oss.

### Fresh binary re-verification (this environment)
- **Finance Act, 2025 (Act No. 7 of 2025)** — enacted Gazette, not Bill or Highlights.
  - Official source: https://egazette.gov.in/WriteReadData/2025/262125.pdf
  - Gazette ID: CG-DL-E-29032025-262125; assent/publication 2025-03-29.
  - Retrieved: 1,280,178 bytes, starts with `%PDF-1.6`, SHA-256 `6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6`.
  - Exact match to archived path `documents/official/income-tax/2025/finance-act-2025-enacted-gazette-6eb45d58a185.pdf`.
  - TLS: required unverified context (unable to get local issuer certificate); source is official eGazette.
- **Commencement notification** (separate from the Act).
  - Official source: https://egazette.gov.in/WriteReadData/2025/266213.pdf
  - Notification No. 16/2025-Central Tax, S.O. 4206(E), Gazette ID CG-DL-E-17092025-266213, dated 2025-09-17; appoints 2025-10-01 for specified sections of Finance Act 2025.
  - Retrieved: 598,480 bytes, `%PDF-1.6`, SHA-256 `aa224eb0a469861cbf4817b7d70007d1f05439cfd46944864e0e84752265b8a9`.
  - Matches archived entry.

### Archive state
- Manifest updated previously; ~2696 records (2695 downloaded), declared PDF-path bytes ~1.805 GB.
- Queue: 227 pending. Many source/item cooldowns active.
- Hourly schedule active: cron `21 * * * *` UTC in `.github/workflows/ingest-official-pdfs.yml`.
- Recent Actions runs (#516–521) completed with conclusion failure; several failed in seconds before visible steps (BlobNotFound / startup / LFS). Downloader did not execute reliably.

### Notes
- eGazette TLS chain incomplete from this environment; use verified official URL + binary checks (bytes, %PDF- signature, SHA-256) only.
- Income Tax Department alternative URLs may return Access Denied (Akamai).
- Automation remains enabled indefinitely. Do not mark any item archived without actual %PDF- bytes, verified source URL, repository path, byte count and SHA-256.
- Distinguish enacted Acts, introduced Bills, explanatory summaries/highlights, commencement notifications, official court listing/viewer pages and third-party copies.
- Coverage still incomplete for full historical corpus (IT Act 1961 + all amendments, Rules, circulars, notifications, case law, GST/CBIC, DTAAs).

Next scheduled run or workflow recovery should continue backfill. No new binary PDF commits in this pass (already present and matching).
