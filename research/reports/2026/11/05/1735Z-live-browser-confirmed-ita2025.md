## Live-first checkpoint — 5 November 2026, 23:05 IST / 17:35 UTC (contributor continuation)

**New verified statutory instruments this probe: 0. New PDFs: 0. New LFS bytes: 0.**

### Confirmed prior archival
- Official Income-tax Act, 2025 (Act No. 30 of 2025, Gazette ID CG-DL-E-22082025-265620, assented/published 21 August 2025, general commencement 1 April 2026) at https://egazette.gov.in/WriteReadData/2025/265620.pdf.
- Prior verified archive: %PDF-1.6, 6,428,678 bytes, SHA-256 `7acfb16fd7f3db8b4f85fc532b6d6924478ef86fa2e5b7683d282f8825f8017c`. Present in manifest/reports from October runs.
- Browser session today confirms Content-Type: application/pdf and navigable title; text extraction from search indexes matches the enacted Act text (not a Bill or highlights).

### Environment notes
- Direct sandbox curl to egazette.gov.in still returns HTTP 000 / resolve failure (transient DNS blocker consistent with prior diagnostics). Not evidence of source absence.
- Income Tax Department alternative URLs for Finance Act 2025 continue to return 404 where previously noted.
- Hourly workflow cron `21 * * * *` remains active in `.github/workflows/ingest-official-pdfs.yml`. Latest LATEST.md (22:35 IST) reports Actions #733 success with 0 new media due to cooldowns/permission skips; 2704/2705 records downloaded (~1.815 GB declared).
- Queue ~412 unique; discovery and backfill scripts continue on schedule.

### Distinctions maintained
- Enacted Act (this Gazette) ≠ introduced Bill ≠ CBDT explanatory highlights ≠ commencement notifications ≠ court viewer pages ≠ third-party copies.
- No archival claimed without bytes + %PDF- + verified URL + path + size + SHA-256.

Automation remains enabled indefinitely. Next eligible queue items will be processed after source cooldowns expire. No user retrieval requested.

Repository tree at probe time: aa9ad777d6c6fbf7fe2886394fa4fca88d9d5b3c.
