# Live-first continuation — 7 November 2026, 05:35 UTC

Triggered by contributor session (harsh070104yadav-oss) continuing end-to-end NeuroTrom AI Tax-Law Collector retrieval.

## Current verified state (from live main prior to this commit)
- Queue: ~485 unique metadata candidates (zero duplicate IDs).
- Manifest: 2,707 records (2,706 downloaded-status, 1 pending); ~1,816,191,399 declared bytes.
- Official archive under `documents/official/` uses Git LFS; recent priority LFS audits reverify existing payloads (tens of MB) with zero media failures in recent successful runs.
- Finance Act 2025 (Act No. 7 of 2025, Gazette CG-DL-E-29032025-262125) is present as LFS pointer at `documents/official/income-tax/2025/finance-act-2025-enacted-gazette-6eb45d58a185.pdf` (1,280,178 bytes, SHA-256 prefix 6eb45d58a185). Distinguished from Highlights (explanatory) and Bill.
- Commencement notification, ITAT Practice Note, Mepco SC judgment and many other priority items previously verified in reports.
- Latest completed runs (#818, #819) succeeded but added 0 new PDFs (permission skips ~379, item cooldowns, no eligible attempts).
- Hourly schedule `21 * * * *` UTC remains in `.github/workflows/ingest-official-pdfs.yml`. Separate hourly automation remains enabled.

## Actions this session
- Confirmed contributor access via authenticated account harsh070104yadav-oss.
- Dispatched a fresh `workflow_dispatch` of `ingest-official-pdfs.yml` on main (queued as of ~05:35Z).
- No new PDF bytes were retrieved or claimed in this documentation commit. No items marked archived without %PDF- signature, verified source URL, path, bytes and SHA-256.
- Distinctions preserved: enacted Acts vs Bills vs explanatory Highlights vs commencement notifications vs court listing/viewer pages vs third-party copies.

## Open historical gaps (unchanged)
Original/as-enacted Income-tax Act 1961 + full amendment history; Income-tax Act 2025 / Rules 1962/2026; year-wise Finance Acts/Bills/memoranda (esp. 2009–2013); original GST Acts + amendments; CBIC notifications/circulars/orders (many permission-held); DTAA/treaty texts; annual forms/schemas; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; full LFS payload/hash reconciliation for all legacy items.

Many candidates remain blocked by source reproduction permission requirements, strict TLS failures (GSTAT), host cooldowns (legacy Income Tax), CAPTCHA (CESTAT), or unresolved direct PDF URLs from listing pages.

## Next
Monitor the newly dispatched run. Continue hourly scheduled + dispatch-triggered collection. Do not mark any item archived until all verification criteria are met. Keep automation enabled indefinitely unless explicitly stopped by user.

No commits of media or queue changes in this step.
