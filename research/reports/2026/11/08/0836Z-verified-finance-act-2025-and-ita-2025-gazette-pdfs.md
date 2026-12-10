# NeuroTrom verification report — 8 November 2026, 08:36 UTC

Direct downloads from this execution environment (with insecure SSL for egazette due to local issuer cert issue) confirmed the following official PDFs:

## Finance Act, 2025 (Act No. 7 of 2025)
- Source URL: https://egazette.gov.in/WriteReadData/2025/262125.pdf
- Gazette ID: CG-DL-E-29032025-262125
- Assent/publication: 2025-03-29
- Local download: 1,280,178 bytes
- SHA-256: 6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6
- Signature: %PDF-1.6
- Pages: 90
- Matches existing LFS pointer in documents/official/income-tax/2025/finance-act-2025-enacted-gazette-6eb45d58a185.pdf
- Distinguishes from explanatory Highlights and Finance Bill.

## Commencement Notification No. 16/2025-Central Tax
- Source URL: https://egazette.gov.in/WriteReadData/2025/266213.pdf
- Gazette ID: CG-DL-E-17092025-266213
- Dated: 2025-09-17
- Appoints 2025-10-01 for specified sections of Finance Act 2025
- Local download: 598,480 bytes
- SHA-256: aa224eb0a469861cbf4817b7d70007d1f05439cfd46944864e0e84752265b8a9
- Signature: %PDF-1.6
- Matches existing LFS pointer in documents/official/income-tax/2025/finance-act-2025-commencement-notification-16-2025-central-tax-aa224eb0a469.pdf
- Separate from the Act itself.

## Income-tax Act, 2025 (Act No. 30 of 2025)
- Source URL: https://egazette.gov.in/WriteReadData/2025/265620.pdf
- Gazette ID: CG-DL-E-22082025-265620
- Assent: 2025-08-21
- Local download: 6,428,678 bytes
- SHA-256: 7acfb16fd7f3db8b4f85fc532b6d6924478ef86fa2e5b7683d282f8825f8017c
- Signature: %PDF-1.6
- Matches existing LFS pointer in documents/official/income-tax/2025/income-tax-act-2025-original-gazette-7acfb16fd7f3.pdf
- This is the new consolidated Act, distinct from the 1961 Act as amended.

All three have verified %PDF- signature, source URL, repository path (via LFS), byte count and SHA-256. They are already represented in the archive.

## Status notes
- egazette.gov.in requires -k (insecure) in this environment due to incomplete local CA chain; connection succeeds and returns valid PDFs.
- incometaxindia.gov.in returns 403 on direct PDF fetches from this environment.
- GitHub Actions runs continue to fail before steps (runner allocation issue); no new collector executions.
- Queue and manifest remain as last reported (874 queue / 2708 manifest). No new media added in this pass because the verified files are already in LFS.
- Full historical coverage of all circulars, corrigenda, case laws, guidance notes remains incomplete per COVERAGE.md and backfill-plan.md. Continue prioritising original Acts, Rules, GST instruments, treaties and substantive case-law with rights verification.

Automation remains enabled. Next hourly checks should proceed once runner allocation succeeds.
