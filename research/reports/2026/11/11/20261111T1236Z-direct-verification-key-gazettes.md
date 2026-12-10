## 11-Nov-2026 12:36 UTC — direct binary re-verification of key 2025 Gazettes

### Environment
- Orchestration sandbox (current session). eGazette.gov.in reachable via curl with TLS verification disabled (`-k`). Strict TLS fails on issuer certificate. Income Tax Department (www.incometaxindia.gov.in) returns HTTP 403. ITAT.gov.in returns HTTP 200.
- No new Actions runner allocated in recent attempts (prior runs failed pre-step with BlobNotFound logs). Collector did not execute in CI this cycle.

### Direct downloads (actual bytes obtained, %PDF- signature verified)
1. **Finance Act, 2025 (Act No. 7 of 2025)** — enacted Gazette (NOT Bill, NOT Highlights)
   - Source: https://egazette.gov.in/WriteReadData/2025/262125.pdf
   - Gazette ID: CG-DL-E-29032025-262125; assent/publication 2025-03-29
   - Retrieved: 1,280,178 bytes; starts with `%PDF-1.6`; SHA-256 `6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6`
   - Matches archived LFS path: `documents/official/income-tax/2025/finance-act-2025-enacted-gazette-6eb45d58a185.pdf`
   - Status: already present in manifest/archive. Re-verified live binary matches.

2. **Notification No. 16/2025-Central Tax (commencement for Finance Act 2025 sections)**
   - Source: https://egazette.gov.in/WriteReadData/2025/266213.pdf
   - S.O. 4206(E); Gazette ID CG-DL-E-17092025-266213; dated 2025-09-17; appoints 2025-10-01 for specified clauses/sections.
   - Retrieved: 598,480 bytes; starts with `%PDF-1.6`; SHA-256 `aa224eb0a469861cbf4817b7d70007d1f05439cfd46944864e0e84752265b8a9`
   - Matches archived path: `documents/official/income-tax/2025/finance-act-2025-commencement-notification-16-2025-central-tax-aa224eb0a469.pdf`
   - Status: already archived. Distinct notification, not the Act.

3. **The Income-tax Act, 2025 (No. 30 of 2025)** — original as-enacted Gazette
   - Source: https://egazette.gov.in/WriteReadData/2025/265620.pdf
   - Gazette ID CG-DL-E-22082025-265620; assent 2025-08-21; consolidates/amends income-tax law; repeals 1961 Act with savings.
   - Retrieved: 6,428,678 bytes; starts with `%PDF-1.6`; SHA-256 `7acfb16fd7f3db8b4f85fc532b6d6924478ef86fa2e5b7683d282f8825f8017c`
   - Matches archived path: `documents/official/income-tax/2025/income-tax-act-2025-original-gazette-7acfb16fd7f3.pdf`
   - Status: already archived. Re-verified live binary matches. (Prior notes on TLS provenance remain; this retrieval used insecure TLS.)

### Distinctions maintained
- Enacted Act vs introduced Bill vs explanatory Highlights vs commencement notification vs court listing/viewer vs third-party copy.
- No item marked newly archived without bytes + %PDF- + verified URL + path + size + SHA-256.
- These three remain the high-priority 2025 Gazettes previously noted as provenance-held due to TLS; live match confirmed.

### Current archive state (from prior LATEST / tree)
- Manifest ~2,708 records; ~1.816 GB declared; ~2,718 PDF paths (mostly LFS).
- Queue ~893 unique pending/candidates.
- Hourly schedule in `.github/workflows/ingest-official-pdfs.yml`: `cron: '21 * * * *'` UTC remains enabled. Separate hourly automation also noted as enabled with no end date.
- Coverage still incomplete (original 1961 Act full text, Rules, GST series, treaties, substantive judgments, forms/schemas, etc.).

### Next
- Prefer GitHub Actions for bulk LFS commits of new candidates.
- Continue discovery of remaining historical Finance Acts, Rules, GST, DTAA, case law.
- No new PDFs committed in this pass (already present; verification only).
- Automation remains enabled indefinitely.
