## Status checkpoint — 2026-10-25T13:41:42Z / 25 October 2026

### Priority historical items verified archived (actual PDF bytes, SHA-256, path)

- **Finance Act, 2025 (Act No. 7 of 2025, Gazette CG-DL-E-29032025-262125)**: documents/official/income-tax/2025/finance-act-2025-enacted-gazette-6eb45d58a185.pdf — 1,280,178 bytes. Distinguished from Highlights (explanatory only) and the Finance Bill. Source: https://egazette.gov.in/WriteReadData/2025/262125.pdf.
- **Commencement Notification No. 16/2025-Central Tax (S.O. 4206(E), Gazette CG-DL-E-17092025-266213)**: documents/official/income-tax/2025/finance-act-2025-commencement-notification-16-2025-central-tax-aa224eb0a469.pdf — 598,480 bytes. Appoints 2025-10-01 for specified sections. Separate notification, not the Act.
- **Official Highlights to Finance Act 2025**: documents/official/income-tax/2025/finance-act-2025-official-highlights-reference-676bcd7f7075.pdf — 674,207 bytes. Explanatory summary only.
- **M/S Mepco Industries Ltd v CIT (SC C.A. 8694/2012, Diary 35422/2012, judgment 2026-10-07)**: documents/official/case-law/2026/mepco-industries-ltd-v-cit-2026-10-07-2249d4a0fa71.pdf — 291,369 bytes, SHA-256 starts 2249d4a0fa71f9b8. Official source verified; first-page identity confirmed in prior runs.
- **ITAT Practice Note dated 2026-09-30**: documents/official/income-tax/2026/itat-practice-note-2026-09-30-6c439c12455f.pdf — 1,226,640 bytes.
- **Income-tax Act, 1961 as amended by Finance Act, 2026 consolidation**: documents/official/income-tax/2026/income-tax-act-1961-finance-act-2026-consolidation-*.pdf — 6,212,350 bytes.
- **Income-tax Act, 2025 as amended by Finance Act, 2026**: archived reference consolidation present.

### Current live archive state (from manifest parsed 2026-10-25T13:41Z)

- Manifest updated_at_utc: 2026-10-25T13:10:52Z
- Records: 2666
- Downloaded/archived PDFs: ~2655 (path reconciliation clean in prior tree audits)
- Declared PDF bytes: ~1,794,145,212 (~1.67 GiB); total declared ~1.80 GB
- Queue: 120 candidates (mostly cooldown-skipped or identity-pending Gazette items such as 277401/277417)
- Last run summary: 0 attempted, 0 new files, 43 source-cooldown skips (ITD HTTP 403), 74 item-retry-cooldown skips. No failures this summary.

### Automation

- Workflow `.github/workflows/ingest-official-pdfs.yml` has `schedule: cron: '21 * * * *'` (hourly at :21 UTC), workflow_dispatch, and push triggers on relevant paths. Concurrency group prevents overlapping writers. Permissions: contents write. Recurring automation remains enabled indefinitely.
- Recent scheduled/manual Actions runs have failed before runner assignment (runner ID 0, no steps, logs 404 BlobNotFound). This is a transient GitHub platform runner-assignment issue, not source absence. Cron remains active; next slot continues.
- Discovery scripts (queue_official_portal_backfill.py, queue_gazette_backfill.py) and ingest_official_pdfs.py with first-page identity (OCR where needed), %PDF- signature, byte count, SHA-256, and LFS pointer checks are in place.

### Distinctions preserved

Enacted Acts ≠ introduced Bills ≠ explanatory Highlights/memoranda ≠ commencement notifications ≠ circulars ≠ corrigenda ≠ guidance/FAQ ≠ departmental consolidations ≠ court judgments/listings/viewer pages ≠ third-party copies. Only official sources archived. No archival claim without actual PDF bytes, %PDF- signature, verified final/source URL, repository path, byte count and SHA-256.

### Remaining priorities (coverage incomplete; no completeness claim)

- Full amendment/commencement histories for Income-tax Acts 1961/2025
- Complete Finance Acts/Bills/Rules/corrigenda series
- Broader GST/CBIC instruments, forms, advisories
- Treaty texts, protocols and effective dates
- Substantive SC/HC/ITAT/CESTAT/GSTAT judgments beyond listed priority items
- Pending Gazette identity verifications (277401, 277417 and similar)

No new PDFs added by this documentation-only checkpoint. Hourly collection continues via the configured workflow. DNS/TLS/WAF blockers on egazette.gov.in and some ITD endpoints treated as transient execution/environment issues; retries continue under cooldowns.

Automation stays enabled. Do not disable unless explicitly requested.
