## End-to-end NeuroTrom AI Tax-Law Collector Checkpoint — 2 November 2026, 17:35 UTC (23:05 IST)

### Current verified state
- Manifest: 2,703 records / ~1.814 GB declared bytes; 2,691 downloaded PDFs.
- Queue: ~323 unique IDs (post latest sweeps).
- Hourly schedule active: cron `21 * * * *` UTC in `.github/workflows/ingest-official-pdfs.yml`.
- Latest observed scheduled run: #638 at 11:17 UTC; multiple recent manual dispatches (incl. #641) completed with success but 0 new PDFs (permission skips, cooldowns, TLS/timeouts on GSTAT/DGTR, Income Tax 403).
- Workflow_dispatch successfully triggered at this checkpoint (queued).
- Contributor access confirmed for authenticated user harsh070104yadav-oss; authorized writes succeed.

### High-priority historical gaps (still open)
1. **Income-tax Act, 1961 as amended by Finance Act 2025** — official consolidated PDF at https://incometaxindia.gov.in/Documents/income-tax-act-1961-as-amended-by-finance-act-2025.pdf (and variants) returns 403/404 on direct fetch. Indexed on official site but binary not yet archived with verified bytes/SHA-256.
2. **Finance Act, 2025 (Act No. 7 of 2025)** — Gazette ID CG-DL-E-29032025-262125; previously referenced at https://egazette.gov.in/WriteReadData/2025/262125.pdf. Current direct probes return 404. Distinguish from Highlights/explanatory notes and from the Finance Bill.
3. **Income-tax Act, 2025 (Act No. 30 of 2025)** — assented ~21 August 2025. Official Gazette text needed; related candidates (e.g. 265620) also 404 in probes. Commencement mostly 1 April 2026.
4. **Commencement notifications** for Finance Act 2025 sections (e.g. Notification No. 16/2025-Central Tax / S.O. 4206(E) and others).
5. **Year-wise Finance Acts / Bills**, post-2017 GST primary legislation, DTAA treaties (official notified texts), annual ITR schemas/forms, and substantive SC / HC / ITAT / CESTAT / GSTAT decisions (including Mepco Industries Ltd v CIT, C.A. 8694/2012, Diary 35422/2012, uploaded 2026-10-07 — official SCI viewer/API PDFs not yet obtained as verified bytes).
6. 278 archived-but-unindexed records; only 80 of 2,488 LFS objects hash-checked. Full subject/year catalogue incomplete.

### Rules followed
- No item marked archived without actual PDF bytes, %PDF- signature, verified final/source URL, repository path, byte count and SHA-256.
- Enacted Acts distinguished from introduced Bills, explanatory Highlights, commencement notifications, court listing/viewer pages, and third-party copies.
- Transient DNS/SSL/403 blockers treated as environment or cooldown issues, not source absence. Direct retries continue via hourly workflow.
- Never ask user for manual file retrieval.

### Next actions
- Monitor the newly triggered workflow run for any progress on priority queue items.
- Continue discovery and queue expansion for the gaps listed above.
- Once historical corpus is substantially complete and verified, shift emphasis to pure incremental hourly updates.

Automation remains enabled indefinitely until explicitly stopped by the user.
