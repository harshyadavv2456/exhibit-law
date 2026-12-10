# NeuroTrom AI Tax-Law Collector — live status 2026-10-24T08:35Z

Contributor access confirmed via authenticated GitHub account `harsh070104yadav-oss` with push permissions.

## Current verified inventory (from live main)

- Manifest: 2573 records; 2562 PDF-path records; 1,707,443,878 declared PDF bytes (~1.63 GiB).
- All manifest PDF paths present in the repository tree. 20 additional PDFs under `samples/**` are synthetic fixtures excluded from the official archive.
- Download queue: 105 candidates (historical backfill + pending URL resolution items such as Gazette ID 277082, Supreme Court C.A. 7882/2023, CBIC Instruction 21/2026-Customs).
- Priority LFS media verification continues to pass on configured objects.

## Automation status

- Workflow `.github/workflows/ingest-official-pdfs.yml` runs on `cron: '0 * * * *'` (hourly UTC) plus `workflow_dispatch`.
- Discovery scripts (`queue_official_portal_backfill.py`, `queue_gazette_backfill.py`) execute first on every run, prioritizing new releases then historical items.
- Concurrency group prevents overlapping writers. Cooldowns are respected for TLS/HTTP failures (e.g. taxinformation.cbic.gov.in, incometaxindia.gov.in).
- Recent runs have processed queue items with identity-matching improvements; failures retained for retry. No claim of complete coverage.

## Key archived instruments (examples)

- Finance Act, 2025 (Act No. 7 of 2025, Gazette CG-DL-E-29032025-262125) is archived with verified %PDF-, byte count and SHA-256.
- Income-tax Act, 2025 Gazette and related instruments present where previously retrieved.
- Distinctions maintained: enacted Acts vs Bills vs explanatory Highlights vs commencement notifications vs court listings.

## Next actions (automated)

Hourly runs will continue indefinitely. Eligible queue items will be retried when cooldowns expire. New official releases will be discovered and queued preferentially. Archive remains incomplete pending resolution of source blockers and full historical catalogue reconciliation (Acts/Rules/amendments, Finance Acts, GST, treaties, forms/schemas, substantive case law).

No new PDF media added in this status commit. All prior archives retain verified binaries.
