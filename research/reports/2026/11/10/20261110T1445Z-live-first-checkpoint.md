# Live-first checkpoint — 10 November 2026, 20:15 IST (14:45 UTC)

## Status

- Repository access confirmed via linked contributor account (harsh070104yadav-oss with write role).
- Current main commit SHA at check: b9a4c6ef718bf276a652057e9d516e4b0aee17ec.
- Manifest remains at 2,708 records (2,707 downloaded-status, 1 pending identity verification); 2,697 PDF paths; ~1.816 GB total declared bytes.
- Structured media verification: 33 records / 36,369,157 actual bytes. Most PDF paths are Git LFS pointers pending full payload re-verification.
- Queue: 888 records / 888 unique IDs.
- Workflow `.github/workflows/ingest-official-pdfs.yml` continues with hourly cron `21 * * * *` UTC (next expected ~15:21 UTC). New-release discovery precedes ingestion. No manual disable.
- Latest Actions run #914 (and prior) failed before runner allocation / visible steps (BlobNotFound on logs). Collector did not execute in those runs. This is a platform issue, not source absence.

## Key source checks this pass

- Finance Act 2025 Gazette URL `https://egazette.gov.in/WriteReadData/2025/262125.pdf`: browser navigation succeeded (title 262125.pdf), but curl with strict TLS failed certificate chain; insecure curl returned HTTP 404. Not accepted as verified binary. Alternate Income Tax Department text views confirm Act No. 7 of 2025 identity and commencement (sections 2–91 etc. from 2025-04-01; others by notification). Binary remains unmanifested / unverified for archive.
- Consolidated Income-tax Act 1961 as amended by Finance Act 2025: direct open 404 / 403 after redirect. Indexed on official site but binary not obtained.
- Commencement notification and other prior candidates remain in queue or deferred due to TLS / 403 / timeout.
- No new official tax-law instruments identified beyond already-queued/represented items in this web-side check. Income Tax host remains under manual cooldown until ~18:38 UTC due to prior 403s.

## Gaps and next

Highest-value incomplete items remain:
1. Original as-enacted Income-tax Act 1961 + full amendment history.
2. Income-tax Act 2025 as-enacted + commencement/version history.
3. Finance Acts 2009–2014 (enacted vs bills vs highlights distinguished).
4. Complete Rules 1962/2026 series, corrigenda, forms.
5. Original GST Acts + full CBIC series.
6. Treaty texts/protocols.
7. Substantive court/tribunal decisions (not indexes).
8. Full LFS payload + %PDF- + first-page + SHA-256 audit.

The hourly workflow will continue retrying eligible queue items when sources are reachable. No items marked archived without actual PDF bytes, %PDF- signature, verified final URL, path, byte count and SHA-256. Third-party copies not used as primary archive.

Evidence: this checkpoint; prior 17:01 IST report; live GitHub tree and workflow YAML.
