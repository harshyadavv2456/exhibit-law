# Live status checkpoint — 10 November 2026, 13:05 IST (07:35 UTC)

## Current archive state (from live main tree SHA 4393a7e7313374eda5bdd51cfd49ceaab8830c7c and research/LATEST.md)

- Manifest: 2708 records (2707 downloaded-status, 1 pending); ~1.816 GB total declared bytes; 2697 PDF-path records.
- Structured media_verification.status=verified: 33 records / 36,369,157 actual bytes. Most PDF paths are Git LFS pointer texts (~131-132 bytes) or ordinary-Git objects awaiting full payload/hash/first-page audit.
- Queue: 888 unique records; 338 direct PDF URLs; many candidate-only or URL-less historical items.
- Hourly workflow `.github/workflows/ingest-official-pdfs.yml` is active with cron `21 * * * *` UTC (plus workflow_dispatch and path-push triggers). Concurrency group prevents overlapping writers. Recent runs (#912/#914) failed before visible steps (runner_id=0, logs 404 BlobNotFound); no collector execution occurred.
- Source cooldowns: legacy `www.incometaxindia.gov.in` through ~18:38 UTC after repeated HTTP 403; eGazette TLS certificate verification failures; other hosts (NAA, GSTAT, etc.) have prior blockers. No TLS bypass performed.

## Key verified/queued high-value items

- Finance Act 2025 (Act No. 7 of 2025, Gazette CG-DL-E-29032025-262125) and commencement Notification No. 16/2025 (S.O. 4206(E), CG-DL-E-17092025-266213) are queued; LFS pointer for enacted text exists at `documents/official/income-tax/2025/finance-act-2025-enacted-gazette-6eb45d58a185.pdf` (OID 6eb45d58..., size 1,280,178) but lacks full structured media verification and is not counted as fully archived.
- Highlights to Finance Act 2025 (Income Tax Department explanatory) previously archived.
- Income-tax Act 2025 (No. 30 of 2025, CG-DL-E-22082025-265620) available at https://egazette.gov.in/WriteReadData/2025/265620.pdf (comes into force 1 April 2026, repeals 1961 Act).
- Consolidated Income-tax Act 1961 as amended by Finance Act 2025 indexed at https://www.incometaxindia.gov.in/Documents/income-tax-act-1961-as-amended-by-finance-act-2025.pdf (direct fetch currently 403).
- Many case-law LFS pointers present (Mepco Industries, various SC/HC/ITAT).
- Recent notifications (121/2026, 139/2026, 141/2026, DGIT(Systems) 3/2026, etc.) have protected/verified or declared status.

## Highest-value remaining historical gaps

- Original as-enacted Income-tax Act 1961 and full amendment history series.
- Complete Income-tax Rules 1962 / 2026 and all corrigenda.
- Original GST Acts (CGST/IGST/UTGST 2017) full verified payloads (pointers exist).
- Finance Acts / Bills / Memoranda 2009–2014 and earlier.
- Complete CBIC notification/circular/order series and GST Council instruments.
- Full DTAA treaty texts and protocols.
- Substantive body of SC/HC/ITAT/CESTAT/GSTAT decisions (beyond indexed lists and existing pointers).
- Full LFS payload + SHA-256 + %PDF- signature + first-page identity audit across all 2,697 PDF paths.

## Action this pass

No new PDF bytes downloaded or committed. Sandbox curl diagnostics (2026-11-10T07:34Z): eGazette SSL issuer-certificate failure; incometaxindia.gov.in HTTP 403. Matches known runner/source blockers. Do not claim any additional items archived without actual PDF bytes, %PDF- signature, verified final URL, repo path, byte count and SHA-256.

Distinguish: enacted Acts vs Bills vs explanatory Highlights vs commencement notifications vs court listing/viewer pages vs third-party copies.

Automation remains enabled (hourly). Next Actions run expected around minute 21 UTC. Queue and discovery scripts continue to prioritize official sources.

Evidence: live tree, research/LATEST.md (12:47 IST checkpoint), workflow YAML, curl diagnostics, prior LATEST entries.
